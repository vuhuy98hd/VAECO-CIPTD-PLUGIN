@echo off
chcp 65001 >nul
title TỰ ĐỘNG HÓA BÁO CÁO THÁNG - TỔ GALLEY LAVATORY (CiTPD)
echo =====================================================================
echo    HỆ THỐNG TỰ ĐỘNG LẬP BÁO CÁO THÁNG - TỔ GALLEY LAVATORY (CiTPD)
echo =====================================================================
echo.

set DEFAULT_MONTH=10
set DEFAULT_START_W=41
set DEFAULT_END_W=44

set /p MONTH_INPUT="Nhập Tháng báo cáo [Mặc định: %DEFAULT_MONTH%]: "
if "%MONTH_INPUT%"=="" set MONTH_INPUT=%DEFAULT_MONTH%

set /p START_W_INPUT="Nhập Tuần bắt đầu [Mặc định: %DEFAULT_START_W%]: "
if "%START_W_INPUT%"=="" set START_W_INPUT=%DEFAULT_START_W%

set /p END_W_INPUT="Nhập Tuần kết thúc [Mặc định: %DEFAULT_END_W%]: "
if "%END_W_INPUT%"=="" set END_W_INPUT=%DEFAULT_END_W%

echo.
echo ---------------------------------------------------------------------
echo Đang xử lý Báo cáo Tháng %MONTH_INPUT% (dải 4 tuần: Tuần %START_W_INPUT% -> Tuần %END_W_INPUT%)...
echo ---------------------------------------------------------------------
echo.

python "%~dp0scripts\generate_monthly_report.py" --month %MONTH_INPUT% --start-week %START_W_INPUT% --end-week %END_W_INPUT%

echo.
echo =====================================================================
echo Xử lý hoàn tất. Nhấn phím bất kỳ để thoát...
echo =====================================================================
pause >nul
