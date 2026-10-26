@echo off
chcp 65001 >nul
echo ========================================================
echo   DONG BO / CAP NHAT VAECO SKILLS PLUGIN TU GITHUB
echo ========================================================
echo.

cd /d "%~dp0"

git status >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [CHU Y] Thu muc chua duoc khoi tao Git hoac chua ket noi voi GitHub.
    echo Vui long kiem tra lai ket noi Git.
    echo.
    pause
    exit /b
)

echo Dang tai ban cap nhat moi nhat tu GitHub (git pull)...
git pull origin main

if %ERRORLEVEL% NEQ 0 (
    git pull origin master
)

echo.
echo ========================================================
echo   Hoan tat qua trinh dong bo!
echo ========================================================
echo.
pause
