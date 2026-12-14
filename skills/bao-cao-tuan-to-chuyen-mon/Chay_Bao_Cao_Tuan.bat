@echo off
chcp 65001 >nul
setlocal
set "SCRIPT_DIR=%~dp0scripts"
set "NET_DIR=\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
set "EXCEL_FILE=%NET_DIR%\SO LIEU BAO CAO.xlsx"
set "TEMPLATE_FILE=%~dp0resources\BAO_CAO_TUAN_MAU_T12.docx"

echo ========================================================
echo   PHA 1 - BAO CAO TUAN TO GALA (VERSION 2 - FORMAT T12)
echo ========================================================
set /p WEEK="Nhap so tuan can tao bao cao (VD: 51): "
if "%WEEK%"=="" exit /b 1

set /p CHART_WEEKS="So tuan hien thi bieu do [6-8, mac dinh 7]: "
if "%CHART_WEEKS%"=="" set "CHART_WEEKS=7"

echo.
echo [1/2] Dong bo MAIN1 vao SO LIEU BAO CAO.xlsx...
python "%SCRIPT_DIR%\sync_weekly_data.py" --week %WEEK% --excel "%EXCEL_FILE%"
if errorlevel 1 goto :err

echo.
echo [2/2] Sinh file Word bao cao tuan %WEEK%...
python "%SCRIPT_DIR%\generate_weekly_report.py" --week %WEEK% --excel "%EXCEL_FILE%" --template "%TEMPLATE_FILE%" --chart-weeks %CHART_WEEKS% --interactive --out "%cd%\BAO CAO TUAN %WEEK%-2026 TO GALA.docx"
if errorlevel 1 goto :err

echo.
echo [HOAN TAT] Da tao BAO CAO TUAN %WEEK%-2026 TO GALA.docx
pause
exit /b 0

:err
echo.
echo [LOI] Qua trinh gap su co. Vui long kiem tra lai thong bao o tren.
pause
exit /b 1
