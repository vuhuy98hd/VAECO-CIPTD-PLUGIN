@echo off
chcp 65001 >nul
echo ================================================================
echo   TỰ ĐỘNG HÓA BÁO CÁO TUẦN TỔ GALLEY - LAVATORY (CiTPD)
echo ================================================================
echo.

cd /d "%~dp0"

set /p WEEK_INPUT="Nhập số tuần báo cáo (ví dụ: 44, để trống mặc định là 44): "
if "%WEEK_INPUT%"=="" set WEEK_INPUT=44

echo.
echo [BƯỚC 1/2] Đang đồng bộ dữ liệu từ Google Sheets MAIN1 vào Excel...
python "scripts\sync_weekly_data.py" --week %WEEK_INPUT%
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [LỖI] Có lỗi xảy ra trong quá trình đồng bộ số liệu Excel!
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo [BƯỚC 2/2] Đang tạo báo cáo Word và cập nhật Biểu đồ 6 tuần gần nhất...
python "scripts\generate_weekly_report.py" --week %WEEK_INPUT%
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [LỖI] Có lỗi xảy ra trong quá trình tạo file Word!
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo ================================================================
echo   [HOÀN TẤT] BÁO CÁO TUẦN %WEEK_INPUT% ĐÃ ĐƯỢC TẠO THÀNH CÔNG!
echo   - File Excel: Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx
echo   - File Word:  BAO CAO TUAN %WEEK_INPUT%-2026 TO GALA.docx
echo ================================================================
echo.
pause
