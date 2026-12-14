@echo off
chcp 65001 >nul
setlocal
set "SCRIPT_DIR=%~dp0scripts"
set "NET_DIR=\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026"
set "EXCEL_FILE=%NET_DIR%\SO LIEU BAO CAO.xlsx"

echo ========================================================
echo   PHA 2 - TINH LAI BANG 0 & CAP NHAT BANG 5 (VERSION 2)
echo ========================================================
set /p WEEK="Nhap so tuan bao cao (VD: 51): "
if "%WEEK%"=="" exit /b 1

set "DOCX_FILE=%cd%\BAO CAO TUAN %WEEK%-2026 TO GALA.docx"
if not exist "%DOCX_FILE%" (
    set "DOCX_FILE=%NET_DIR%\TUAN %WEEK%\BAO CAO TUAN %WEEK%-2026 TO GALA.docx"
)

python "%SCRIPT_DIR%\update_plan_table.py" --week %WEEK% --docx "%DOCX_FILE%" --excel "%EXCEL_FILE%"
if errorlevel 1 goto :err

echo.
echo [HOAN TAT] Da tinh lai Bang 0 (1.6, 4.6, 5.2) va cap nhat Bang 5.
pause
exit /b 0

:err
echo.
echo [LOI] Qua trinh gap su co. Vui long kiem tra lai thong bao o tren.
pause
exit /b 1
