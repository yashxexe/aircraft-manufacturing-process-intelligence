@echo off
cd /d "%~dp0"
echo ============================================================
echo AEROSPACE MANUFACTURING INTELLIGENCE - EXCEL REFRESH
echo ============================================================
echo Save and close excel\Aerospace_Manufacturing_Master.xlsx first.
echo.
python src\refresh_from_excel.py
if errorlevel 1 (
  echo.
  echo Refresh failed. Check the validation error above.
  pause
  exit /b 1
)
echo.
echo Opening updated dashboards...
start "" "outputs\dashboard.html"
start "" "outputs\materials_planning_dashboard.html"
echo Updated Excel KPI report: outputs\Aerospace_KPI_Report.xlsx
pause
