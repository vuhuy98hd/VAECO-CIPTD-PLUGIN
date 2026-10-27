---
name: bao-cao-tuan-to-chuyen-mon
description: >-
  Tự động hóa lập báo cáo tuần chuyên môn (Tổ Galley - Lavatory) cho Chi nhánh Bảo dưỡng Nội thất (CiTPD).
  Sử dụng kỹ năng này khi người dùng yêu cầu:
  1. Lập hoặc cập nhật báo cáo tuần cho Tổ Galley - Lavatory (GALA).
  2. Đồng bộ số liệu tuần từ Google Sheets (sheet MAIN1) vào file Excel theo định luật bảo toàn VAECO.
  3. Cập nhật Bảng 0 (21 chỉ số), Bảng 1 (phân rã 4 đội tàu A321, A350, B787, A320), Bảng 5 (kế hoạch tuần tới) và 4 biểu đồ 6 tuần gần nhất vào file Word (.docx).
---

# Báo Cáo Tuần Chuyên Môn Tổ Galley - Lavatory (CiTPD)

Kỹ năng này hướng dẫn Agent tự động hóa toàn diện quy trình lập **Báo cáo tuần chuyên môn** cho Tổ Quản lý hỏng hóc Galley – Lavatory (GALA) thuộc Trung tâm / Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO).

---

## 1. Cấu Trúc Kỹ Năng (Directory Structure)

```text
skills/bao-cao-tuan-to-chuyen-mon/
├── SKILL.md                          # Tài liệu chỉ dẫn chính cho Agent
├── scripts/
│   ├── sync_weekly_data.py           # Module 1: Đồng bộ MAIN1 & tính toán Excel
│   └── generate_weekly_report.py     # Module 2: Sinh file Word & cập nhật 4 biểu đồ
├── references/
│   └── quy_tac_bao_toan.md           # Định luật bảo toàn số liệu & quy tắc CLDV
└── resources/
    ├── BAO_CAO_TUAN_MAU.docx         # File Word template mẫu
    └── SO_LIEU_BAO_CAO_HANG_TUAN_MAU.xlsx # File Excel số liệu mẫu
```

---

## 2. Quy Trình Xử Lý Của Agent (Step-by-Step Workflow)

Khi nhận được yêu cầu tạo hoặc cập nhật báo cáo tuần từ người dùng, Agent thực hiện theo quy trình 4 bước chuẩn hóa sau:

```mermaid
flowchart TD
    Step1["BƯỚC 1: Xác Định Tuần & Kiểm Tra Đầu Vào<br>- Xác định số tuần W (mặc định tuần hiện tại)<br>- Kiểm tra file Excel số liệu & file Word template"] --> Step2
    
    Step2["BƯỚC 2: Đồng Bộ Dữ Liệu Từ Google Sheets MAIN1<br>- Chạy: python scripts/sync_weekly_data.py --week W<br>- Bảo toàn: Thiết bị CLDV = ADD CLDV<br>- Ghi vào 2 sheet Excel & cập nhật Sheet1"] --> Step3
    
    Step3["BƯỚC 3: Tạo Báo Cáo Word & Cập Nhật Biểu Đồ<br>- Chạy: python scripts/generate_weekly_report.py --week W<br>- Điền Bảng 0 (21 chỉ số), Bảng 1 (Cách A), Bảng 5<br>- Cập nhật 4 biểu đồ lấy đúng 6 tuần gần nhất"] --> Step4
    
    Step4["BƯỚC 4: Thẩm Định Kết Quả & Bàn Giao<br>- Kiểm tra tính toàn vẹn font chữ Times New Roman 12pt<br>- Báo cáo kết quả và cung cấp link mở file trực tiếp"]
```

---

### Bước 1: Xác Định Tuần & Tiền Kiểm Tra

> [!TIP]
> **Đường dẫn mạng nội bộ chuẩn của Tổ Galley - Lavatory (CiTPD):**
> `\\10.4.4.14\Chi nhanh BD Noi that\CN Noi That\04. Engineering - Planning Div\17. TO GALLEY LAVATORY\02. BAO CAO\01. BAO CAO TUAN\2026`
> - File Excel số liệu: `Copy of SO LIEU BAO CAO HANG TUAN-copy.xlsx` (nằm ở thư mục gốc `2026`).
> - Mỗi tuần mới $W$: script tự động tạo thư mục `TUAN <W>`.
> - File Word template: tự động kế thừa từ `TUAN <W-1>\BAO CAO TUAN <W-1>-2026 TO GALA-Final.docx`.
> - File Word đầu ra: tự động sinh và lưu vào `TUAN <W>\BAO CAO TUAN <W>-2026 TO GALA.docx`.

1. **Xác định số tuần báo cáo ($W$)**:
   - Nếu người dùng chỉ định (ví dụ: *tuần 44*): sử dụng số tuần đó.
   - Nếu không chỉ định: tự động xác định dựa trên lịch bảo dưỡng VAECO (Thứ Năm $\rightarrow$ Thứ Tư).
2. **Kiểm tra file Excel số liệu**:
   - Tìm file `*SO LIEU BAO CAO HANG TUAN*.xlsx` trong thư mục làm việc.
   - Nếu chưa có, sử dụng template tại [`resources/SO_LIEU_BAO_CAO_HANG_TUAN_MAU.xlsx`](./resources/SO_LIEU_BAO_CAO_HANG_TUAN_MAU.xlsx).
3. **Kiểm tra file Word template**:
   - Tìm file `BAO CAO TUAN *.docx` của kỳ trước.
   - Nếu chưa có, sử dụng template tại [`resources/BAO_CAO_TUAN_MAU.docx`](./resources/BAO_CAO_TUAN_MAU.docx).

---

### Bước 2: Đồng Bộ Dữ Liệu Từ Google Sheets Vào Excel
Agent chạy script [**`sync_weekly_data.py`**](./scripts/sync_weekly_data.py):
```bash
python scripts/sync_weekly_data.py --week <W>
```
*Nhiệm vụ của script:*
- Kết nối URL trực tuyến Google Sheets `MAIN1`:
  `https://docs.google.com/spreadsheets/d/1h--7S7f4idpAiwg2Vsia-09dCJyeV0mZOC8K3rZ5gGY/export?format=csv&gid=148593767`
- Lọc các bản ghi của `Tổ Lavatory / Galley`.
- Áp dụng các quy tắc bảo toàn tại [**`references/quy_tac_bao_toan.md`**](./references/quy_tac_bao_toan.md):
  - `Thiết bị ảnh hưởng CLDV = ADD ảnh hưởng CLDV`
  - `ADD không ảnh hưởng CLDV = ADD tồn - ADD CLDV`
  - `ADD khắc phục = ADD tồn(W-1) + ADD phát sinh(W) - ADD tồn(W)`
  - `Item CLDV đóng = Item tồn(W-1) + Item mở(W) - Item tồn(W)`
  - `KPN`: dao động tự nhiên quanh mức 30 ($28 - 32$).
- Tự động ghi vào dòng tuần $W$ trên 2 sheet: `SO LIEU BAO CAO TUAN 2026` và `ADD DONG MO THEO TUAN`.
- Làm mới danh sách chi tiết các ADD CLDV open vào `Sheet1`.

---

### Bước 3: Tạo File Báo Cáo Word & Cập Nhật Biểu Đồ
Agent chạy script [**`generate_weekly_report.py`**](./scripts/generate_weekly_report.py):
```bash
python scripts/generate_weekly_report.py --week <W>
```
*Nhiệm vụ của script:*
1. **Điền Bảng 0 (21 chỉ số)**: Lấy số liệu tuần $W-1$ và tuần $W$, tính toán chênh lệch ADD và Item CLDV.
2. **Cập nhật 4 Biểu đồ (Dải 6 tuần gần nhất)**:
   - Cắt đúng 6 tuần: từ tuần $W - 5$ đến tuần $W$ (ví dụ Tuần 44 lấy `T39` đến `T44`).
   - Cập nhật cả công thức `<c:f>` và bộ đệm số liệu OpenXML `<c:numCache>`, `<c:strCache>`.
3. **Xây dựng Bảng 1 (Cách A - Động theo đội tàu & thiết bị)**:
   - Gom nhóm tự động từ `Sheet1` theo 4 đội tàu (`A321`, `A350`, `B787`, `A320`) và loại thiết bị.
   - Tự động merge ô STT và ô Tên đội tàu theo chuẩn Word.
   - Điền sẵn bản nháp Nguyên nhân & Giải pháp gợi ý.
4. **Điền Bảng 5 (Kế hoạch tuần tới W+1)**:
   - Clone row bảo toàn 100% đường viền (border), màu nền và căn lề.
5. **Bảo toàn định dạng văn bản**:
   - 100% font **Times New Roman**.
   - Cỡ chữ nội dung & bảng: **12pt**; Tiêu đề mục lớn: **14pt Đậm**.

---

### Bước 4: Thẩm Định Kết Quả & Bàn Giao
1. Kiểm tra file Word kết quả: `BAO CAO TUAN <W>-2026 TO GALA.docx`.
2. Xác nhận độ cân bằng số liệu: độ lệch bảo toàn **Diff = 0**.
3. Cung cấp đường dẫn file có thể nhấp mở trực tiếp (`file:///...`) cho người dùng.
4. Nhắc người dùng rà soát cột Giải pháp của Bảng 1 trên Word (nếu cần bổ sung ghi chú phát sinh).

---

## 3. Các Tham Số Dòng Lệnh Của Script

### `sync_weekly_data.py`:
- `--week <W>`: Số tuần cần cập nhật (bắt buộc, ví dụ: `--week 44`).
- `--excel <path>`: Đường dẫn file Excel số liệu (mặc định tìm file `*SO LIEU BAO CAO HANG TUAN*.xlsx`).
- `--kpn <number>`: Chỉ định cụ thể số lượng KPN (nếu không truyền sẽ chọn ngẫu nhiên 28-32).
- `--dry-run`: Chạy thử nghiệm tính toán, không ghi đè vào Excel.

### `generate_weekly_report.py`:
- `--week <W>`: Số tuần cần tạo báo cáo (bắt buộc, ví dụ: `--week 44`).
- `--excel <path>`: Đường dẫn file Excel đã đồng bộ số liệu.
- `--template <path>`: File Word mẫu kỳ trước.
- `--out <path>`: Đường dẫn file Word đầu ra mong muốn.
