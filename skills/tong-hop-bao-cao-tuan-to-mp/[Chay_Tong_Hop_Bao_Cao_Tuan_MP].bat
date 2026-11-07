@echo off
chcp 65001 >nul
title TỔNG HỢP BÁO CÁO TUẦN CÁC TỔ VỀ TỔ MP - VAECO CiTPD
color 1F

echo ===============================================================================
echo     CHI NHÁNH BẢO DƯỠNG NỘI THẤT MÁY BAY (CiTPD) - CÔNG TY TNHH MTV VAECO
echo          HỆ THỐNG TỰ ĐỘNG TỔNG HỢP BÁO CÁO TUẦN TOÀN DIỆN VỀ TỔ MP
echo ===============================================================================
echo.

set /p WEEK_FOLDER="Kéo thả thư mục tuần cần tổng hợp vào đây rồi bấm Enter: "
set WEEK_FOLDER=%WEEK_FOLDER:"=%

if "%WEEK_FOLDER%"=="" (
    echo [LỖI] Bạn chưa nhập đường dẫn thư mục tuần!
    pause
    exit /b 1
)

set SCRIPT_DIR=%~dp0
set PY_SCRIPT=%SCRIPT_DIR%scripts\aggregate_weekly_mp.py
set TPL_DOC=%SCRIPT_DIR%resources\TEMPLATE_BAO_CAO_TUAN_MP.docx
set TPL_XLS=%SCRIPT_DIR%resources\TEMPLATE_CHI_SO_TUAN.xlsx

set OUT_DIR=%WEEK_FOLDER%\KET_QUA_TONG_HOP_MP
if not exist "%OUT_DIR%" mkdir "%OUT_DIR%"

set OUT_DOC=%OUT_DIR%\BAO CAO TUAN MASTER TO MP.docx
set OUT_XLS=%OUT_DIR%\CHỈ SỐ HỎNG HÓC CÁC TUẦN (update).xlsx

echo.
echo [*] Đang thực thi tổng hợp tự động từ 11 đơn vị thành phần...
echo.

python "%PY_SCRIPT%" ^
  --week-folder "%WEEK_FOLDER%" ^
  --template-doc "%TPL_DOC%" ^
  --template-xlsx "%TPL_XLS%" ^
  --output-doc "%OUT_DOC%" ^
  --output-xlsx "%OUT_XLS%"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ===============================================================================
    echo [THÀNH CÔNG] Đã tổng hợp thành công báo cáo tuần về Tổ MP!
    echo - Báo cáo Master Word : "%OUT_DOC%"
    echo - File Chỉ số Excel   : "%OUT_XLS%"
    echo ===============================================================================
    start "" "%OUT_DIR%"
) else (
    echo.
    echo [LỖI] Có lỗi trong quá trình tổng hợp. Vui lòng kiểm tra lại log bên trên!
)

echo.
pause
