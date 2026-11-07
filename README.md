# VAECO CiTPD Cabin Engineering Plugin (`vaeco-citpd-plugin`)

Plugin tích hợp toàn diện các kỹ năng tự động hóa nghiệp vụ kỹ thuật hàng không cho **Google Antigravity**, được phát triển chuyên biệt cho **Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO)**.

---

## 📦 Danh Sách Kỹ Năng Tích Hợp (7 Skills)

### 1. `tong-hop-bao-cao-tuan-to-mp` (Mới)
- **Chức năng:**
  - Master Aggregator cấp Chi nhánh: tự động tổng hợp toàn diện từ **11 báo cáo thành phần** (7 tổ chuyên môn RTVD, IFEC, YFC, GALA, LAMINATE, OTHER, GHE C/YD; 2 khối nội trường CIHAB & CISGB; 2 khối ngoại trường CIHAL & CISGL; xưởng sửa chữa CiR&P; tổ Engineering EE).
  - Tự động tích hợp và ghép chuẩn xác **69 bảng biểu** vào Báo cáo Master Word (`BAO CAO TUAN <N>-2026 TO MP.docx`).
  - Tự động cập nhật sheet `Sheet2` trong file Excel theo dõi chỉ số tuần (`CHỈ SỐ HỎNG HÓC CÁC TUẦN...xlsx`), bảo toàn nguyên vẹn 100% công thức `SUM`, trừ và định dạng màu sắc.
- **Thư mục:** `skills/tong-hop-bao-cao-tuan-to-mp/`

### 2. `tong-hop-so-lieu-hong-hoc-c-yd`
- **Chức năng:** 
  - Thay thế macro VBA cũ, tự động chuẩn hóa **12 cột tiêu chuẩn** cho các file thô AMOS (`ADD CLOSED`, `ADD PHAT SINH`, `ADD TON DONG`, `FINDING`, `KPN CAB`).
  - Tự động tra cứu `AC Type` (108 tàu bay hoặc file nội bộ mạng LAN).
  - Phân loại chính xác cột thứ 13 **`PHAN KHOANG`** (`KHOANG C`, `KHOANG YD`, `KHOANG Y`, `COCKPIT`) theo danh mục mã `@MPS` và rules vùng cabin.
- **Thư mục:** `skills/tong-hop-so-lieu-hong-hoc-c-yd/`

### 2. `phan-to-hong-hoc-kpn`
- **Chức năng:**
  - Phân loại chuyên môn hỏng hóc nội thất cabin từ dữ liệu `KPN CAB`, `FINDING CAB`, `FINDING NRC`.
  - Tự động xác định tổ phụ trách (Tổ Ghế, Tổ Composite, Tổ Thiết Bị Buồng Lái, Tổ Vệ Sinh/Thảm...) dựa trên bộ quy tắc chuyên sâu trong `rules_config.json`.
  - Xuất báo cáo có giải trình lý do và quy tắc áp dụng.
- **Thư mục:** `skills/phan-to-hong-hoc-kpn/`

### 3. `tao-chi-so-hong-hoc-thang`
- **Chức năng:**
  - Tự động kiểm tra tính đầy đủ/hợp lệ của 4 file đầu vào hàng tháng.
  - Chuẩn hóa 12 cột, chạy phân tổ KPN, trích xuất phát sinh & tồn đọng từ `ALL ADD`.
  - Kế thừa tồn đầu tháng và kết xuất hoàn chỉnh file báo cáo `CHI SO HONG HOC - T<x> - CT.xlsx` với 100% công thức `SUM`, định dạng màu sắc theo chuẩn Chi nhánh.
- **Thư mục:** `skills/tao-chi-so-hong-hoc-thang/`

### 4. `bao-cao-tuan-to-chuyen-mon`
- **Chức năng:**
  - Tự động đồng bộ số liệu tuần từ Google Sheets (sheet `MAIN1`) về file Excel theo định luật bảo toàn VAECO (`Thiết bị CLDV = ADD CLDV`).
  - Sinh file Word báo cáo tuần chuyên môn (Tổ Galley - Lavatory): Bảng 0 (21 chỉ số), Bảng 1 (phân rã 4 đội tàu A321, A350, B787, A320 kèm bản nháp gợi ý theo Cách A), Bảng 5 (kế hoạch tuần tới) và cập nhật trực tiếp 4 biểu đồ 6 tuần gần nhất.
- **Thư mục:** `skills/bao-cao-tuan-to-chuyen-mon/`

### 5. `bao-cao-thang-to-chuyen-mon`
- **Chức năng:**
  - Tự động kế thừa số liệu dải 4 tuần gần nhất từ file tuần và định luật bảo toàn VAECO (`ADD tồn cuối = ADD tồn đầu + ADD phát sinh - ADD khắc phục`).
  - Cập nhật số liệu vào file `SO LIEU BAO CAO THANG.xlsx` (bảng mở/đóng, phân rã 4 đội tàu, phát sinh/KPN và KPI mục tiêu).
  - Tự động sinh file thuyết trình PowerPoint 8 slide chuẩn (`.pptx`): cập nhật Bảng S2 & S3, 4 biểu đồ S4, sao chép Bảng đánh giá CLDV S5 từ báo cáo tuần chốt, kết quả kế hoạch S6, phát sinh S7 và kế hoạch tháng mới S8.
- **Thư mục:** `skills/bao-cao-thang-to-chuyen-mon/`

### 6. `viet-code-sql-amos`
- **Chức năng:**
  - Đóng vai trò **Trợ lý Chuyên gia Cơ sở dữ liệu AMOS** cho kỹ sư VAECO.
  - Phân tích yêu cầu nghiệp vụ, đối chiếu dữ liệu Frontend (ảnh chụp lưới AMOS hoặc file Excel xuất từ AMOS như `Workorder Text Overview...xlsx`) và Live Log Console (ghi log APN 8) để **reverse-engineer (dịch ngược)** thành **01 câu lệnh SQL duy nhất (PostgreSQL)** chuẩn xác 100%.
  - Tích hợp sẵn 2 bộ tài liệu nền tảng bất biến:
    1. *Cẩm nang Kiến trúc Dữ liệu AMOS VAECO* (`vaeco_data_structure_manual.md`): bao phủ 33 phân hệ (Requirement, Taskcard, Work Template, Event, Work Order, Work Package, ETLB, ADD/DIL MEL/CDL/NEF, Order, Receiving, Pickslip...).
    2. *Từ điển Dữ liệu AMOS toàn diện* (`amos_schema.db` từ Swiss AviationSoftware): hơn 2.780 bảng, hàng chục nghìn trường dữ liệu, chuẩn khóa `[P]` (Primary Key) và `[I]` (Index/Foreign Key).
  - Tự động áp dụng chuẩn lưu trữ đặc thù AMOS: chuyển đổi ngày tháng integer (neo `1971-12-31`), giờ phút integer/decimal, loại trừ bản ghi xóa mềm `status <> 9`, join chuẩn xác.
- **Thư mục:** `skills/viet-code-sql-amos/`

---

## 📋 Bảng Tra Cứu Nhanh File Cần Chuẩn Bị (Cheatsheet)

Trước khi chạy báo cáo, anh có thể chuẩn bị file theo bảng tóm tắt dưới đây (hoặc nhắn *"Kiểm tra thư mục..."* để trợ lý tự động rà soát):

### 1. Tổng Hợp Báo Cáo Tuần Toàn Diện Về Tổ MP (`tong-hop-bao-cao-tuan-to-mp`)
*Master Aggregator cấp Chi nhánh, tổng hợp từ 11 đơn vị thành Master Word (69 bảng) và Excel Sheet2.*

| STT | Khối báo cáo | File cần có trong thư mục tuần | Từ khóa nhận diện file | Tác dụng |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **7 Tổ Chuyên Môn** | File Word báo cáo tuần của 7 tổ | `RTVD`, `IFEC`, `YFC`, `GALA`, `LAMINATE`, `OTHER`, `GHE C` | Lập Bảng 0 (T00), cập nhật Sheet2 và các Bảng 2–37 |
| **2** | **Nội Trường** | File Excel CIHAB và CISGB | `*FINAL*.xlsx` / `*CIHAB*.xlsx`, `*CISGB*.xlsx` | Trích xuất các Bảng 38–48 (Tàu định kỳ, phát sinh, kế hoạch) |
| **3** | **Ngoại Trường** | File Word CIHAL và CISGL | `*CiHAL*.docx`, `*CiSGL*.docx` | Cập nhật các Bảng 49–60 (PVB, công việc khác, kế hoạch) |
| **4** | **Xưởng & Kỹ Thuật** | File Word xưởng CiR&P và Tổ EE | `*CiR&P*.docx`, `*TO EE*.docx` | Cập nhật các Bảng 61–68 (Sửa chữa sản xuất, SO Engineering) |
| **5** | **File Chỉ Số Tuần** | `CHỈ SỐ HỎNG HÓC CÁC TUẦN...xlsx` | `*CHỈ SỐ*.xlsx` / `*CHI SO*.xlsx` | Cập nhật Sheet2 với 100% công thức SUM bảo toàn |

### 2. Báo Cáo Chỉ Số Hỏng Hóc Hàng Tháng (`tao-chi-so-hong-hoc-thang`)
*Tạo file `CHI SO HONG HOC - T<x> - CT.xlsx` với 100% công thức `SUM` và số dư kế thừa chuẩn.*

| STT | File cần có | Tên file nhận diện | Nguồn xuất dữ liệu | Tác dụng trong báo cáo |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **KPN CAB** | `*KPN*.xlsx`<br>(hoặc `KPN CAB.xlsx`) | AMOS $\rightarrow$ Báo cáo Work Order / Hỏng hóc cabin phát sinh | Tính hỏng hóc KPN phát sinh trong tháng (**Hàng 7**) |
| **2** | **FINDING NRC** | `*FINDING*.xlsx`<br>(hoặc `FINDING NRC.xlsx`) | AMOS $\rightarrow$ Báo cáo Non-Routine Finding định kỳ | Tính finding KPN kiểm tra định kỳ (**Hàng 7**) |
| **3** | **ALL ADD** | `*ALL ADD*.xlsx`<br>(hoặc `*ADD*.xlsx`) | File tổng hợp ADD tháng *(Tự động đồng bộ từ Google Sheets sheet `MAIN1` nếu có mạng)* | Tính ADD phát sinh (**Hàng 8**), tồn đọng (**Hàng 13**), không CLDV (**Hàng 14**), item CLDV (**Hàng 16**) |
| **4** | **Chỉ số tháng trước** | `CHI SO HONG HOC*.xlsx` | File chỉ số tháng liền kề trước đó | Kế thừa số dư tồn đầu tháng (**Hàng 2 - 5**) và PTVT (**Hàng 9**) |

> [!NOTE]
> **Nguyên tắc an toàn:** Nếu thiếu bất kỳ file nào trong 4 file trên, hệ thống sẽ **tự động dừng lại**, thông báo chi tiết file thiếu để anh bổ sung, tuyệt đối không chạy bừa gây sai lệch số liệu.

### 2. Báo Cáo Tuần Tổ Galley - Lavatory (`bao-cao-tuan-to-chuyen-mon`)
*Cập nhật Bảng 0, Bảng 1 (4 đội tàu), Bảng 5 và trực tiếp 4 biểu đồ 6 tuần gần nhất vào file Word.*

| STT | File / Nguồn dữ liệu | Cách chuẩn bị | Ghi chú |
| :---: | :--- | :--- | :--- |
| **1** | **Dữ liệu tuần (Sheet MAIN1)** | Không cần tải file về máy | Plugin tự động kết nối và tải số liệu trực tiếp từ link Google Sheets `MAIN1`. |
| **2** | **Số liệu tuần các kỳ trước** | `SO LIEU BAO CAO HANG TUAN.xlsx` | File lưu lịch sử các tuần để tool ghi tiếp dữ liệu tuần mới $W$. |
| **3** | **File mẫu Word** | `BAO_CAO_TUAN_MAU.docx` | File template mẫu (đã tích hợp sẵn trong plugin). |

### 3. Chuẩn Hóa 12 Cột & Phân Khoang C / YD (`tong-hop-so-lieu-hong-hoc-c-yd`)
*Thay thế macro `.xlam`, tạo 12 cột chuẩn và phân khoang cột 13.*
- **File đầu vào:** Bất kỳ file xuất thô nào từ AMOS: `ADD CLOSED`, `ADD PHAT SINH`, `ADD TON DONG`, `FINDING`, `KPN CAB`.
- **Cột 13 phân loại:** `KHOANG C`, `KHOANG YD`, `KHOANG Y`, `COCKPIT`.

---

## 🚀 Hướng Dẫn Cài Đặt

### Cách 1: Trên máy phát triển (Dev)
1. Chạy file `Cai_Dat_Plugin.bat` (nhấp đúp chuột).
2. Script sẽ tự động sao chép thư mục plugin sang:
   `%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin`
3. Khởi động lại **Google Antigravity**. Plugin sẽ lập tức xuất hiện trong danh sách plugin hoạt động.

### Cách 2: Triển khai cho đồng nghiệp qua GitHub
1. Mở Terminal/CMD trên máy đồng nghiệp:
   ```bash
   git clone https://github.com/vuhuy98hd/VAECO-CIPTD-PLUGIN.git "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin"
   ```
2. Khởi động lại Antigravity.

---

## 🔄 Hướng Dẫn Đẩy Lên GitHub & Đồng Bộ

### 1. Đưa lên GitHub lần đầu (Chủ sở hữu):
```bash
cd "C:\Users\vae03779\.gemini\config\plugins\vaeco-citpd-plugin"
git init
git add .
git commit -m "Initial commit: VAECO skills plugin v1.3.0"
git branch -M main
git remote add origin https://github.com/<tai-khoan>/<ten-repo-private>.git
git push -u origin main
```
*(Lưu ý: Luôn để chế độ **Private Repository** để bảo mật dữ liệu nội bộ VAECO).*

### 2. Cập nhật khi có phiên bản mới:
- **Người phát triển:** Sửa code, sau đó `git add .`, `git commit -m "Cập nhật ..."` và `git push`.
- **Người sử dụng/Đồng nghiệp:** Nhấp đúp vào file `Cap_Nhat_Plugin.bat` (hoặc chạy `git pull`).

---

## 💡 Mẫu Câu Lệnh Sao Chép Nhanh (Copy & Paste)

Dưới đây là các câu lệnh mẫu chuẩn hóa để anh/chị mở GitHub chỉ cần bấm biểu tượng **Copy** và dán vào Chat Antigravity hoặc PowerShell:

### 1. Báo Cáo Tuần Tổ Galley - Lavatory (CiTPD)
> Đã kết nối sẵn thư mục mạng: `\\10.4.4.14\Chi nhanh BD Noi that\...\01. BAO CAO TUAN\2026`  
> Tự động: Đọc MAIN1 $\rightarrow$ Cập nhật Excel `Copy of SO LIEU...` $\rightarrow$ Tự tạo folder `TUAN <W>` $\rightarrow$ Sinh file Word + 4 biểu đồ.

* **Dán vào Chat Antigravity (Khuyên dùng):**
```text
Lập báo cáo tuần 44 cho Tổ Galley - Lavatory
```
*hoặc khi chỉ muốn đồng bộ dữ liệu vào file Excel:*
```text
Đồng bộ số liệu tuần 44 từ sheet MAIN1 vào file Excel Tổ GALA
```

* **Hoặc chạy bằng dòng lệnh (Terminal / PowerShell):**
```powershell
# Bước 1: Đồng bộ dữ liệu Google Sheets vào Excel mạng nội bộ
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\bao-cao-tuan-to-chuyen-mon\scripts\sync_weekly_data.py" --week 44

# Bước 2: Sinh file Word và cập nhật 4 biểu đồ vào folder TUAN 44
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\bao-cao-tuan-to-chuyen-mon\scripts\generate_weekly_report.py" --week 44
```

---

### 2. Báo Cáo Tháng Tổ Galley - Lavatory (CiTPD)
> Đã kết nối sẵn thư mục mạng: `\\10.4.4.14\Chi nhanh BD Noi that\...\02. BAO CAO THANG\2026`  
> Tự động: Đọc 4 tuần gần nhất $\rightarrow$ Bảo toàn Excel tháng $\rightarrow$ Cập nhật PPTX 8 slide (S2, S3, S4 biểu đồ, S5-S8 từ tuần chốt).

* **Dán vào Chat Antigravity (Khuyên dùng):**
```text
Lập báo cáo Tháng 10 cho Tổ Galley - Lavatory (tính từ tuần 41 đến tuần 44)
```

* **Hoặc chạy bằng dòng lệnh (Terminal / PowerShell):**
```powershell
# Tạo báo cáo Tháng 10 (dải tuần 41 -> 44)
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\bao-cao-thang-to-chuyen-mon\scripts\generate_monthly_report.py" --month 10 --start-week 41 --end-week 44
```

---

### 3. Báo Cáo Chỉ Số Hỏng Hóc Hàng Tháng
> Tự động kiểm tra 4 file đầu vào $\rightarrow$ Format 12 cột $\rightarrow$ Phân tổ KPN $\rightarrow$ Kế thừa đầu kỳ $\rightarrow$ Xuất file `CHI SO HONG HOC - T<x> - CT.xlsx`.

* **Dán vào Chat Antigravity:**
```text
Kiểm tra xem thư mục [ĐƯỜNG_DẪN_THƯ_MỤC] đã đủ 4 file làm chỉ số hỏng hóc tháng 10 chưa?
```
```text
Tạo báo cáo chỉ số hỏng hóc tháng 10 từ các file trong thư mục [ĐƯỜNG_DẪN_THƯ_MỤC]
```

* **Hoặc chạy bằng dòng lệnh (PowerShell):**
```powershell
# Kiểm tra file đủ/thiếu trước khi chạy
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\tao-chi-so-hong-hoc-thang\scripts\generate_monthly_report.py" --check-only

# Tạo báo cáo tháng mới (ví dụ tháng 10):
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\tao-chi-so-hong-hoc-thang\scripts\generate_monthly_report.py" --month 10 --output "CHI SO HONG HOC - T10 - CT.xlsx"
```

---

### 4. Chuẩn Hóa 12 Cột & Phân Khoang C / YD (Thay Thế Macro VBA)
> Chuẩn hóa 12 cột AMOS, tra cứu AC Type và phân khoang C, YD, Y, Cockpit vào cột 13.

* **Dán vào Chat Antigravity:**
```text
Chuẩn hóa 12 cột và phân khoang cho tất cả các file Excel trong thư mục [ĐƯỜNG_DẪN_THƯ_MỤC]
```
*hoặc xử lý riêng từng file:*
```text
Chuẩn hóa format 12 cột và phân khoang cho file [ĐƯỜNG_DẪN_FILE_EXCEL]
```

---

### 5. Phân Tổ Chuyên Môn KPN (Tổ Ghế, Composite, Buồng lái...)
> Đọc mô tả hỏng hóc cabin, phân tổ kèm cột giải trình lý do và mức độ tin cậy.

* **Dán vào Chat Antigravity:**
```text
Phân tổ chuyên môn hỏng hóc cabin cho file [ĐƯỜNG_DẪN_FILE_KPN_HOẶC_FINDING]
```

---

### 6. Viết Code SQL AMOS Trích Xuất Dữ Liệu (Live Log & Frontend)
> Dịch ngược log APN 8 và file báo cáo AMOS thành câu lệnh SQL PostgreSQL duy nhất, tối ưu hiệu năng.

* **Dán vào Chat Antigravity:**
```text
Tôi có file log APN 8 và file Excel Workorder xuất từ AMOS trong thư mục [ĐƯỜNG_DẪN]. Hãy viết 1 câu lệnh SQL PostgreSQL trích xuất chuẩn xác dữ liệu này.
```
```text
Tra cứu cấu trúc bảng và khóa liên kết trong AMOS cho các bảng liên quan đến Work Package và Task Card.
```
```text
Viết câu lệnh SQL lấy toàn bộ Work Order đang mở của các tàu A321 kèm mô tả Text Header và thông tin Sign-off.
```

* **Hoặc tra cứu nhanh Schema AMOS bằng dòng lệnh (PowerShell):**
```powershell
# Tra cứu chi tiết một bảng cụ thể (ví dụ: event_header)
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\viet-code-sql-amos\scripts\schema_search.py" --table event_header

# Tìm kiếm các bảng theo từ khóa
python "%USERPROFILE%\.gemini\config\plugins\vaeco-citpd-plugin\skills\viet-code-sql-amos\scripts\schema_search.py" --keyword "workorder"
```

---

## ⚠️ Quy Định Mở Rộng & Thêm Kỹ Năng Mới (Skills)

> [!IMPORTANT]
> **Nguyên tắc phê duyệt trước:** Trợ lý AI và các lập trình viên **BẮT BUỘC phải hỏi ý kiến người dùng và nhận được sự đồng ý/xác nhận trước khi thêm bất kỳ kỹ năng (skill) mới nào** vào plugin.
>
> Khi đề xuất kỹ năng mới, cần trình bày rõ:
> 1. Tên kỹ năng và mục tiêu/nghiệp vụ kỹ thuật hỗ trợ.
> 2. Cấu trúc thư mục (`SKILL.md`, `scripts/`, `references/`, `resources/`).
> 3. Lý do cần tạo kỹ năng mới thay vì cập nhật các kỹ năng hiện có.
>
> Tuyệt đối không tự ý khởi tạo thư mục skill hoặc can thiệp cấu hình hệ thống khi chưa có phê duyệt từ người dùng.



