---
name: tao-chi-so-hong-hoc-thang
description: Tự động hóa tạo file báo cáo chỉ số hỏng hóc hàng tháng (CHI SO HONG HOC - T<x> - CT.xlsx) cho Chi nhánh Bảo dưỡng Nội thất (CiTPD). Tích hợp bước tiền kiểm tra tính đầy đủ/hợp lệ của 4 file đầu vào trước khi chạy, tự động format 12 cột cho KPN CAB và FINDING NRC thô từ AMOS, phân tổ chuyên môn KPN, trích xuất số liệu ADD phát sinh và tồn đọng cuối tháng từ ALL ADD, kế thừa số liệu đầu tháng từ file hiện tại (chuyển hàng 13-16 sang hàng 2-5), và xuất file Excel có đầy đủ công thức SUM, trừ, màu sắc và định dạng chuẩn 100%.
---

# Báo Cáo Chỉ Số Hỏng Hóc Hàng Tháng (CiTPD)

Kỹ năng này tự động hóa toàn diện quy trình lập file báo cáo **Chỉ số hỏng hóc hàng tháng** (`CHI SO HONG HOC - T<x> - CT.xlsx`) của Trung tâm / Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO).

---

## 1. Các File Đầu Vào Hàng Tháng & Tiêu Chí Kiểm Tra

Để tạo được báo cáo hoàn chỉnh, thư mục làm việc bắt buộc phải có đủ **4 file đầu vào**:

| STT | File đầu vào | Mẫu tên nhận diện | Mục đích sử dụng | Tác động nếu thiếu |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **KPN CAB** | `*KPN*.xlsx`<br>(hoặc `KPN CAB.xlsx`) | Hỏng hóc cabin không kế hoạch từ AMOS | Không tính được hỏng hóc KPN phát sinh trong tháng (**Hàng 7**) |
| **2** | **FINDING NRC** | `*FINDING*.xlsx`<br>(hoặc `FINDING NRC.xlsx`) | Finding kiểm tra định kỳ cabin từ AMOS | Không tính được finding KPN kiểm tra định kỳ (**Hàng 7**) |
| **3** | **ALL ADD** | `*ALL ADD*.xlsx`<br>(hoặc `*ADD*.xlsx`) | Tổng hợp ADD tháng (phát sinh, tồn đọng, CLDV).<br>*Hỗ trợ tự động tải từ Google Sheets sheet MAIN1 nếu chưa có file local.* | Không tính được ADD phát sinh (**Hàng 8**), tồn đọng (**Hàng 13**), không CLDV (**Hàng 14**), item CLDV (**Hàng 16**) |
| **4** | **CHI SO HONG HOC** | `CHI SO HONG HOC*.xlsx`<br>(File tháng trước hoặc mẫu) | File chỉ số kỳ trước làm cơ sở kế thừa | Không kế thừa được số liệu đầu tháng (**Hàng 2-5**) và số liệu Không đủ PTVT (**Hàng 9**) |

> [!TIP]
> **Đồng bộ tự động từ Google Sheets (sheet MAIN1):**
> Link trực tuyến: `https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/edit?gid=148593767#gid=148593767`
> Hệ thống hỗ trợ đọc và tải trực tiếp dữ liệu từ sheet `MAIN1` (đã chuẩn hóa tự động cắt khoảng trắng thừa ở các cột như `PHÂN TRÁCH NHIỆM TỔ (sơ bộ)`). Nếu thư mục chưa có file `ALL ADD.xlsx` hoặc bạn dùng tham số `--sync-add`, hệ thống sẽ tự động cập nhật bản mới nhất từ link trên!

---

## 2. Quy Trình Xử Lý Tự Động Khép Kín (6 Bước)

```
                       [ BƯỚC 0: TIỀN KIỂM TRA FILE ĐẦU VÀO (PRE-FLIGHT CHECK) ]
                                            │
                                ┌───────────┴───────────┐
                                │ Có đủ 4 file đầu vào? │
                                └───────────┬───────────┘
                                            │
                        ┌───────────────────┴───────────────────┐
                 [KHÔNG ĐỦ FILE]                         [ĐỦ 4 FILE]
                        │                                       │
        ┌───────────────┴───────────────┐                       ▼
        │ DỪNG QUY TRÌNH & THÔNG BÁO:   │          Bắt đầu luồng xử lý:
        │ - Bảng trạng thái ĐÃ CÓ / THIẾU│
        │ - Nêu rõ tác động từng file   │
        │ - Nhắc người dùng bổ sung     │
        └───────────────────────────────┘
                                                                │
    ┌───────────────────────┬───────────────────────────────────┼───────────────────────────────────┐
    ▼                       ▼                                   ▼                                   ▼
[KPN CAB.xlsx]     [FINDING NRC.xlsx]                    [ALL ADD.xlsx]                [CHI SO HONG HOC T(cũ)]
    │                       │                                   │                                   │
    ▼                       ▼                                   ▼                                   ▼
┌───────────────────────────────────────┐                 ┌───────────────────┐               ┌───────────────────┐
│ BƯỚC 1: format_add_report.py          │                 │ BƯỚC 3: Trích xuất│               │ BƯỚC 4: Kế thừa   │
│ - Nhận diện tiêu đề dòng 4            │                 │ - ADD phát sinh T8│               │ - R13-R16 -> R2-R5│
│ - Tra cứu AC Type (A321, A350, B787)  │                 │ - ADD open R13    │               │ - Giữ Hàng 9 PTVT │
│ - Xuất file '- sau format.xlsx'       │                 │ - ADD ko CLDV R14 │               │   để sửa tay sau  │
└───────────────────┬───────────────────┘                 │ - Item CLDV R16   │               └─────────┬─────────┘
                    │                                     └─────────┬─────────┘                         │
                    ▼                                               │                                   │
┌───────────────────────────────────────┐                           │                                   │
│ BƯỚC 2: classifier_engine             │                           │                                   │
│ - Phân loại về 7 tổ chuyên môn        │                           │                                   │
│ - Tính tổng -> HÀNG 7 (Hỏng hóc KPN)  │                           │                                   │
└───────────────────┬───────────────────┘                           │                                   │
                    │                                               │                                   │
                    └───────────────────────┬───────────────────────┴───────────────────────────────────┘
                                            ▼
                          ┌───────────────────────────────────┐
                          │ BƯỚC 5: Lập công thức & Render    │
                          │ - R6 = R7 + R8 (Phát sinh)        │
                          │ - R10 = R8 - R9 (Downtime)        │
                          │ - R11 = 0 (Nhân lực)              │
                          │ - R12 = R2 + R8 - R13 (Khắc phục) │
                          │ - R15 = R13 - R14 (CLDV cuối)     │
                          │ - R17 = R13 - R2 (Thay đổi ADD)   │
                          │ - R18 = R16 - R5 (Thay đổi Item)  │
                          │ - Cột I = SUM(B:H)                │
                          │ - Nền vàng, xanh, chữ đỏ, border  │
                          └─────────────────┬─────────────────┘
                                            ▼
                          [CHI SO HONG HOC - T<mới> - CT.xlsx]
```

---

## 3. Nguyên Tắc Kiểm Tra File Của Agent

Khi người dùng yêu cầu tạo báo cáo (hoặc hỏi kiểm tra số liệu), Agent **BẮT BUỘC** thực hiện theo quy tắc:

1. **Luôn kiểm tra trước khi chạy**:
   - Chạy lệnh kiểm tra nhanh: `python "generate_monthly_report.py" --check-only`.
2. **Nếu phát hiện THIẾU file**:
   - **Tuyệt đối KHÔNG chạy tiếp** pipeline tạo báo cáo để tránh sinh ra dữ liệu khuyết tật hoặc sai lệch công thức.
   - Hiển thị bảng tổng hợp chi tiết: file nào **ĐÃ CÓ** `[OK]`, file nào **ĐANG THIẾU** `[THIẾU]`.
   - Giải thích rõ ràng cho người dùng lý do vì sao file đó cần thiết (ví dụ: thiếu `ALL ADD.xlsx` sẽ không có số liệu ADD phát sinh và tồn đọng).
   - Hướng dẫn người dùng copy hoặc kéo thả các file còn thiếu vào thư mục.
3. **Nếu ĐỦ 4/4 file**:
   - Hiển thị bảng xác nhận 4 file đã sẵn sàng.
   - Tự động tiếp tục chạy lệnh tạo báo cáo.

---

## 4. Cách Sử Dụng

### Cách 1: Ra Lệnh Cho Agent (Antigravity Chat)
Bạn chỉ cần nhắn:
> *"Hãy kiểm tra xem các file đầu vào đã đủ chưa"* hoặc *"Hãy lập file báo cáo chỉ số hỏng hóc tháng 11"*

Agent sẽ tự động kiểm tra danh sách file trước, thông báo trạng thái đủ/thiếu và chỉ thực hiện tạo báo cáo khi đã đầy đủ 100%.

---

### Cách 2: Chạy Bằng Dòng Lệnh (Powershell / CMD)

```powershell
# 1. Chỉ kiểm tra xem các file đầu vào đã đủ/chưa đủ (không chạy xử lý):
python "generate_monthly_report.py" --check-only

# 2. Chạy tạo báo cáo tháng mới (mặc định tháng 11):
python "generate_monthly_report.py" --month 11 --output "CHI SO HONG HOC - T11 - CT.xlsx"

# 3. Khi muốn chạy lại/tái tạo chính tháng cũ mà giữ nguyên số liệu đầu tháng:
python "generate_monthly_report.py" --month 10 --keep-beginning --output "CHI SO HONG HOC - T10 - CT.xlsx"
```

---

### Cách 3: 1-Click Trên Windows
Nhấp đúp chuột vào file `Chay_Bao_Cao_Chi_So.bat` trong thư mục dự án:
- File bat sẽ tự động kích hoạt **Bước 0: Kiểm tra file đầu vào**.
- Nếu thiếu file, hệ thống sẽ cảnh báo chi tiết tên file thiếu và dừng lại an toàn để bạn bổ sung.
- Nếu đủ file, hệ thống sẽ hỏi tháng cần làm và tự động xử lý.

---

## 5. Tham Số Của Script `generate_monthly_report.py`

| Tham số | Ý nghĩa | Mặc định |
| :--- | :--- | :--- |
| `--check-only` | **Chỉ kiểm tra tính đầy đủ/hợp lệ của 4 file đầu vào (không chạy pipeline)** | `False` |
| `--sync-add` | **Tải và đồng bộ dữ liệu mới nhất từ Google Sheets (sheet MAIN1) về ALL ADD.xlsx** | `False` |
| `--month` | Tháng báo cáo (1 - 12) | Tự nhận diện hoặc 10 |
| `--year` | Năm báo cáo | 2026 |
| `--keep-beginning` | Giữ nguyên Hàng 2, 3, 4, 5 của file gốc (thay vì lấy Hàng 13-16) | `False` |
| `--kpn` | Đường dẫn file KPN CAB (nếu tên khác) | Tự tìm `*KPN*.xlsx` |
| `--finding` | Đường dẫn file FINDING NRC (nếu tên khác) | Tự tìm `*FINDING*.xlsx` |
| `--add` | Đường dẫn file ALL ADD (nếu tên khác) | Tự tìm `*ALL ADD*.xlsx` |
| `--prev` | Đường dẫn file mẫu chỉ số hiện có | Tự tìm `CHI SO HONG HOC*.xlsx` |
| `--output` | Đường dẫn file kết quả xuất ra | `CHI SO HONG HOC - T<month> - CT.xlsx` |
| `--workspace` | Thư mục làm việc chứa các file | Thư mục hiện tại (`.`) |
