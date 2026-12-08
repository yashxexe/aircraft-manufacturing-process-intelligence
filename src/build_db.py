"""Import synthetic manufacturing CSV tables into normalized SQLite tables.
Usage: python src/build_db.py
"""
from pathlib import Path
import csv, sqlite3
ROOT=Path(__file__).resolve().parents[1]
def build(destination=None):
    destination=Path(destination) if destination else ROOT/'outputs'/'portfolio.db'
    destination.parent.mkdir(exist_ok=True,parents=True)
    if destination.exists(): destination.unlink()
    with sqlite3.connect(destination) as db:
        for path in sorted((ROOT/'data').glob('*.csv')):
            with path.open(newline='',encoding='utf-8') as f:
                reader=csv.DictReader(f); cols=reader.fieldnames
                db.execute('CREATE TABLE "'+path.stem+'" ('+', '.join('"'+c+'" TEXT' for c in cols)+')')
                db.executemany('INSERT INTO "'+path.stem+'" VALUES ('+','.join(['?']*len(cols))+')', ([row[c] for c in cols] for row in reader))
        db.commit()
    return destination
if __name__=='__main__':
    print('Database created:',build())
