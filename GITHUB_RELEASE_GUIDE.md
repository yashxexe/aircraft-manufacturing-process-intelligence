# GitHub release guide

Suggested repository name: `aircraft-manufacturing-process-intelligence`

Suggested repository description: `Excel-driven aerospace manufacturing analytics prototype integrating Python, SQLite, material procurement, process planning, CNC screening and light-mode dashboards.`

## Upload using GitHub website
1. Unzip the downloaded project release. The inner project folder is the repository root.
2. Open your GitHub repository (or create one at https://github.com/new). If using the existing project repository, update the source files with Git or carefully replace the existing contents, preserving directory structure.
3. For a fresh repository, choose **Add file > Upload files**, upload the contents of the inner folder (not the outer ZIP), then commit.
4. For an existing repository, prefer Git command-line push instead of the web uploader for updating multiple nested folders.
5. Confirm README.md, docs/, src/, tests/, excel/ and presentation/ render as expected.
6. Run `python -m pip install -r requirements.txt`, `python src/refresh_from_excel.py`, `python -m pytest -q` locally.
7. Consider excluding generated backups, giant HTML/database artifacts, and any local/private file before publication. This package contains synthetic data only.

## PowerShell Git upload (existing local Git repository)
```powershell
git status
git add README.md docs src tests sql excel templates data presentation requirements.txt RUN_ON_WINDOWS.bat powerbi_dax.txt .github .gitignore LICENSE GITHUB_RELEASE_GUIDE.md
git commit -m "Release Excel-integrated aerospace manufacturing intelligence portfolio"
git push origin main
```

If the folder is not a Git repository, first initialize it and set the correct remote URL for **your** repository; do not blindly copy a remote URL. Verify `git status` before commit.

## Disclosure
The model uses fictional records and approximations. It does not contain real OEM data, certified process decisions, a live ERP/MES, or a native Power BI report. The linked presentation cites theoretical/background references, not employer-private sources.
