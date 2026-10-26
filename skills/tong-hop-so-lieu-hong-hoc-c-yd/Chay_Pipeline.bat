@echo off
chcp 65001 > nul
title Tool Tu Dong Tong Hop So Lieu Hong Hoc C-YD

echo ==========================================================================
echo   TOOL TU DONG HOA BAO CAO TONG HOP SO LIEU HONG HOC C ^& YD THEO THANG
echo   Chi nhanh Bao duong Noi that - VAECO
echo ==========================================================================
echo.
echo  BUOC 1: Format 12 cot + Phan khoang (ADD TON DONG, PHAT SINH, CLOSE, KPN, FINDING)
echo  BUOC 2: Xay dung file bao cao tong hop (bao gom ADD ITEM CLDV tu Google Sheets)
echo.

if "%~1"=="" (
    python "%~dp0scripts\run_pipeline.py"
    if %errorlevel% neq 0 goto :err
    REM Lấy thư mục vừa nhập (không dùng được nếu chạy GUI mode - skip bước 2)
    echo.
    echo [INFO] De tao bao cao tong hop, chay: Chay_TongHop.bat hoac drag-and-drop thu muc thang vao Chay_TongHop.bat
) else (
    python "%~dp0scripts\run_pipeline.py" "%~1"
    if %errorlevel% neq 0 goto :err
    echo.
    echo [BUOC 2] Dang xay dung file bao cao tong hop...
    python "%~dp0scripts\build_tong_hop_report.py" "%~1"
)

:done
echo.
echo ==========================================================================
echo   HOAN TAT! Nhan phim bat ky de thoat...
echo ==========================================================================
pause > nul
goto :eof

:err
echo [LOI] Qua trinh xu ly gap loi. Kiem tra lai file input.
pause > nul
