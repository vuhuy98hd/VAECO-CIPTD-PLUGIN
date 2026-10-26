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

if exist "%TARGET_DIR%" (
    echo [THONG BAO] Da tim thay lien ket hoac thu muc cu tai:
    echo "%TARGET_DIR%"
    echo Dang lam moi lien ket...
    rmdir "%TARGET_DIR%" 2>nul
)

mklink /J "%TARGET_DIR%" "%SOURCE_DIR%"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================================
    echo   [THANH CONG] Da ket noi VAECO Skills Plugin thanh cong!
    echo   Thu muc nguon: %SOURCE_DIR%
    echo   Dich den:      %TARGET_DIR%
    echo   Vui long khoi dong lai Antigravity de nhan dien Plugin.
    echo ========================================================
) else (
    echo.
    echo [THAT BAI] Khong the tao Junction. Vui long chay voi quyen phu hop.
)

echo.
pause
