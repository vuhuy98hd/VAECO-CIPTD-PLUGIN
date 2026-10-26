@echo off
chcp 65001 > nul
title Tao Bao Cao Tong Hop So Lieu Hong Hoc C-YD

echo ==========================================================================
echo   XAY DUNG BAO CAO TONG HOP SO LIEU HONG HOC C ^& YD
echo   (Yeu cau da chay Chay_Pipeline.bat truoc de co thu muc KET_QUA_PHAN_KHOANG)
echo ==========================================================================
echo.

if "%~1"=="" (
    python "%~dp0scripts\build_tong_hop_report.py"
) else (
    python "%~dp0scripts\build_tong_hop_report.py" "%~1"
)

echo.
echo ==========================================================================
echo   HOAN TAT! Nhan phim bat ky de thoat...
echo ==========================================================================
pause > nul
