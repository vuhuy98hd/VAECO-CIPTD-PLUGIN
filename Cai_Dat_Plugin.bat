@echo off
chcp 65001 >nul
echo ========================================================
echo   CAI DAT VAECO SKILLS PLUGIN CHO GOOGLE ANTIGRAVITY
echo ========================================================
echo.

set "TARGET_DIR=%USERPROFILE%\.gemini\config\plugins\vaeco-skills-plugin"
set "SOURCE_DIR=%~dp0"
if "%SOURCE_DIR:~-1%"=="\" set "SOURCE_DIR=%SOURCE_DIR:~0,-1%"

if not exist "%USERPROFILE%\.gemini\config\plugins" (
    mkdir "%USERPROFILE%\.gemini\config\plugins"
)

rem Neu da ton tai lien ket Junction cu thi xoa
if exist "%TARGET_DIR%" (
    echo Dang kiem tra va lam moi thu muc cai dat...
    rmdir "%TARGET_DIR%" 2>nul
)

rem Sao chep thu muc sang plugins (Antigravity yeu cau thu muc vat ly, khong dung Junction)
echo Dang dong bo du lieu vao Antigravity Plugins...
robocopy "%SOURCE_DIR%" "%TARGET_DIR%" /MIR /XD .git /XF .gitignore Cai_Dat_Plugin.bat /NFL /NDL /NJH /NJS /nc /ns /np

if %ERRORLEVEL% LEQ 1 (
    echo.
    echo ========================================================
    echo   [THANH CONG] Da cai dat VAECO Skills Plugin thanh cong!
    echo   Thu muc nguon: %SOURCE_DIR%
    echo   Dich den:      %TARGET_DIR%
    echo   Plugin da san sang hoat dong ngay lap tuc!
    echo ========================================================
) else (
    echo.
    echo [THAT BAI] Khong the sao chep thu muc. Vui long kiem tra quyen truy cap.
)

echo.
pause
