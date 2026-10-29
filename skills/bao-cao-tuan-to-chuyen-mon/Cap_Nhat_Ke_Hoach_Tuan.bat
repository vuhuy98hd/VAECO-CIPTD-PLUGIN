@echo off
chcp 65001 >nul
echo ================================================================
echo   [PHA 2] CẬP NHẬT BẢNG 5 KẾ HOẠCH TUẦN TỚI TỪ BẢNG 1 (CiTPD)
echo ================================================================
echo.
echo Lưu ý: Hãy chắc chắn bạn đã lưu file Word sau khi nhập cột Giải pháp Bảng 1.
echo.

cd /d "%~dp0"

set /p WEEK_INPUT="Nhập số tuần báo cáo (ví dụ: 44, để trống mặc định là 44): "
if "%WEEK_INPUT%"=="" set WEEK_INPUT=44

echo.
echo Đang đọc Bảng 1, trích xuất câu hành động và cập nhật Bảng 5...
python "scripts\update_plan_table.py" --week %WEEK_INPUT%
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [LỖI] Có lỗi xảy ra trong quá trình cập nhật Bảng 5!
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo ================================================================
echo   [HOÀN TẤT] ĐÃ CẬP NHẬT XONG BẢNG 5 CHO TUẦN %WEEK_INPUT%!
echo ================================================================
echo.
pause
