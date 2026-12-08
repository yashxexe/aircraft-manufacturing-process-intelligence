"""Small dependency-free XLSX XML reader and template KPI updater.
Designed for the fixed-schema workbook shipped with this educational repository.
Not a general Excel engine: no formula recalculation, macros, pivots, tables or structural edits.
"""
from __future__ import annotations
from datetime import datetime,timedelta
from pathlib import Path
import zipfile,xml.etree.ElementTree as ET,re,os,tempfile
N='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P='http://schemas.openxmlformats.org/package/2006/relationships'
NS={'x':N,'r':R,'p':P}

def _index(ref):
    m=re.match(r'([A-Z]+)(\d+)$',ref)
    if not m:return None
    col=0
    for c in m.group(1):col=col*26+ord(c)-64
    return int(m.group(2))-1,col-1

def _col(i):
    i+=1;s=''
    while i:i,rem=divmod(i-1,26);s=chr(65+rem)+s
    return s

def _workbook_map(z):
    w=ET.fromstring(z.read('xl/workbook.xml'))
    rels=ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    targets={r.attrib['Id']:r.attrib['Target'] for r in rels}
    result={}
    for sheet in w.findall('.//x:sheet',NS):
        target=targets[sheet.attrib[f'{{{R}}}id']]
        if target.startswith('/'):target=target.lstrip('/')
        elif not target.startswith('xl/'):target='xl/'+target
        result[sheet.attrib['name']]=target
    return result

def read_input_sheets(path,sheet_names):
    with zipfile.ZipFile(path) as z:
        names=_workbook_map(z)
        shared=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            root=ET.fromstring(z.read('xl/sharedStrings.xml'))
            shared=[''.join(t.text or '' for t in s.iter(f'{{{N}}}t')) for s in root.findall('x:si',NS)]
        results={}
        for name in sheet_names:
            if name not in names:raise ValueError(f'Workbook missing required tab: {name}')
            tree=ET.fromstring(z.read(names[name]))
            out=[]
            for row in tree.findall('.//x:sheetData/x:row',NS):
                values={};highest=-1
                for c in row.findall('x:c',NS):
                    ij=_index(c.attrib.get('r',''))
                    if ij is None:continue
                    idx=ij[1];highest=max(highest,idx)
                    v=c.find('x:v',NS);t=c.attrib.get('t','')
                    if t=='inlineStr':val=''.join(x.text or '' for x in c.iter(f'{{{N}}}t'))
                    elif v is None:val=''
                    elif t=='s':val=shared[int(v.text)]
                    elif t=='b':val='True' if v.text=='1' else 'False'
                    else:val=v.text or ''
                    values[idx]=val
                if highest>=0:out.append([values.get(i,'') for i in range(highest+1)])
            results[name]=out
        return results

def patch_workbook(template,output,changes):
    """Change existing cell values in a styled XLSX template, keeping charts and formatting."""
    with zipfile.ZipFile(template) as src:
        names=_workbook_map(src)
        replace={names[s]: cells for s,cells in changes.items()}
        fd,tmp=tempfile.mkstemp(suffix='.xlsx',dir=str(Path(output).parent));os.close(fd)
        try:
            with zipfile.ZipFile(tmp,'w') as dst:
                for item in src.infolist():
                    content=src.read(item.filename)
                    if item.filename in replace:
                        root=ET.fromstring(content)
                        lookup={c.attrib.get('r'):c for c in root.findall('.//x:sheetData/x:row/x:c',NS)}
                        for ref,value in replace[item.filename].items():
                            if ref not in lookup:raise ValueError(f'Template missing cell {ref} in {item.filename}')
                            cell=lookup[ref]
                            for n in list(cell):
                                if n.tag in (f'{{{N}}}v',f'{{{N}}}is',f'{{{N}}}f'):cell.remove(n)
                            if isinstance(value,(int,float)):
                                cell.attrib.pop('t',None)
                                ET.SubElement(cell,f'{{{N}}}v').text=str(value)
                            else:
                                cell.attrib['t']='inlineStr'
                                ins=ET.SubElement(cell,f'{{{N}}}is');ET.SubElement(ins,f'{{{N}}}t').text=str(value)
                        content=ET.tostring(root,encoding='utf-8',xml_declaration=True)
                    dst.writestr(item,content)
            os.replace(tmp,output)
        finally:
            if os.path.exists(tmp):os.unlink(tmp)
