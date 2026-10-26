---
name: tong-hop-so-lieu-hong-hoc-c-yd
description: Tự động hóa quy trình chuẩn bị và xử lý số liệu báo cáo hỏng hóc Khoang C và Khoang YD theo từng tháng. Tự động đọc các file Excel thô từ AMOS (ADD CLOSED, ADD PHÁT SINH, ADD TỒN ĐỌNG, FINDING, KPN CAB), chạy format chuẩn hóa 12 cột (thay thế macro VBA), và phân loại chi tiết vào cột 13 PHÂN KHOANG (KHOANG C, KHOANG YD, KHOANG Y, COCKPIT) theo danh mục mã CODE @MPS và quy tắc vùng cabin.
---

# Kỹ Năng Tự Động Hóa Xử Lý Báo Cáo Hỏng Hóc Khoang C & YD

## 1. Giới thiệu & Phạm vi
Kỹ năng này giải quyết công đoạn tiền xử lý và chuẩn hóa dữ liệu báo cáo hỏng hóc hàng tháng cho Chi nhánh Bảo dưỡng Nội thất (VAECO). 
Thay thế toàn bộ các thao tác thủ công (chạy file macro Excel `.xlam`, chỉnh sửa cột) bằng một pipeline Python khép kín, chính xác và đồng bộ.

### Các loại file Excel đầu vào hàng tháng từ AMOS:
1. `ADD CLOSED T<x>.xlsx` (hoặc `ADD CLOSE...`)
2. `ADD PHAT SINH T<x>.xlsx`
3. `ADD TON DONG T<x>.xlsx`
4. `FINDING T<x>.xlsx` (hoặc `FINDING NRC...`)
5. `KPN CAB T<x>.xlsx`

---

## 2. Quy trình 2 bước tự động

### Bước 1: Chuẩn hóa dữ liệu thô (Format 12 cột)
- **Tự động nhận diện dòng tiêu đề AMOS** (người dùng không cần xóa thủ công các dòng ghi chú/bộ lọc đầu bảng).
- **Tra cứu AC Type tự động**: Kết nối tới file mạng nội bộ công ty `\\10.4.4.16\CN Noi That\04. Engineering - Planning Div\3. Project CiTPD\01. TOOL MARCO FORMAT ADD\AC TYPE.xlsx`. Nếu không có kết nối, tự động chuyển sang danh mục 108 tàu bay tích hợp sẵn.
- **Tạo 12 cột chuẩn hóa**:
  1. `Wo No`: Số Work Order nguyên vẹn (hỗ trợ cả WO 7 và 8 chữ số).
  2. `AC`: Số đăng bạ tàu bay (trích xuất từ Info `AC: ...`).
  3. `AC Type `: Loại tàu (A321 CEO, A321 NEO, B787, A350, ATR72...).
  4. `Open Date`: Định dạng ngày chuẩn của Excel.
  5. `Class`: `CAB` hoặc `IFE` (trích xuất từ 3 ký tự đuôi của CODE).
  6. `ADD Code`: 9 ký tự đầu của Work Steps.
  7. `Info`: Giữ nguyên thông tin nguồn.
  8. `Work Steps`: Đã xóa các ký tự xuống dòng dư thừa đầu chuỗi.
  9. `Description`: Trích xuất từ Actions.
  10. `CODE`: Trích xuất 14 ký tự sau tiền tố `@MPS`.
  11. `PHUONG AN XEP KHACH`: Ký tự thứ 5 của CODE (`A`, `B`, hoặc `C`).
  12. `PHAN LOAI HONG HOC`: Ký tự thứ 7-10 của CODE (`CAT1`, `CAT2`, `CAT3`).
- **Thiết lập giao diện Excel chuyên nghiệp**: AutoFilter toàn dải, font Calibri 11, căn giữa các cột ngày/mã/loại, căn trái phần mô tả, Wrap Text, Zoom 70%, độ rộng cột tối ưu.

### Bước 2: Phân loại hỏng hóc (Thêm cột 13 PHÂN KHOANG)
Áp dụng thứ tự ưu tiên phân loại nghiêm ngặt:
1. **Theo danh mục CODE (`references/code-catalog.md`)**:
   - Khớp mã `@MPS` trích xuất được với danh mục phân khoang chuẩn.
2. **Theo quy tắc nội suy thông minh (`references/detect-zone-rules.md`)**:
   - *Cockpit*: Từ khóa `COCKPIT`, `FLIGHT DECK`, `PILOT`, `CAPT`, `F/O`... -> `COCKPIT`.
   - *Tên hạng ghế tường minh*: `BUSINESS CLASS`, `C CLASS`, `C SEAT` -> `KHOANG C`; `YD CLASS` -> `KHOANG YD`; `ECONOMY`, `Y CLASS` -> `KHOANG Y`.
   - *Số hàng ghế theo chủng loại tàu bay*:
     - A350 / B787: Hàng 1-8 -> `KHOANG C`; Hàng 10-15 -> `KHOANG YD`; Hàng 16+ -> `KHOANG Y`.
     - A321 CEO: Hàng 1-4 -> `KHOANG C`; Hàng 5+ -> `KHOANG Y`.
     - A321 NEO: Hàng 1-2 -> `KHOANG C`; Hàng 3+ -> `KHOANG Y`.
     - A320 / ATR72 -> `KHOANG Y`.
   - *Thiết bị an toàn (Equipment)*: `FAK`, `EMK`, `LIFE VEST`, `OXYGEN`... -> `KHOANG Y`.
   - *Vị trí Lavatory & Galley*:
     - A321: `LAV A`, `L01`, `G1`, `G2`, `FWD GALLEY` -> `KHOANG C`.
     - A350/B787: `L11`, `L14`, `G1`, `G2` -> `KHOANG C`; `L35-L38`, `G3`, `MID GALLEY` -> `KHOANG YD`; các vị trí còn lại -> `KHOANG Y`.

---

## 3. Cách thức sử dụng

### Cách 1: Chạy qua Agent (Trong Antigravity)
Yêu cầu Agent:
> *"Hãy chạy pipeline xử lý các file Excel thô trong thư mục `F:\DU AN\2026\...\11. SO LIEU THANG 10`"*

Agent sẽ gọi script tổng hợp `scripts/run_pipeline.py` và báo cáo kết quả tổng hợp.

### Cách 2: Chạy trực tiếp từ dòng lệnh (Command Line)
```bash
# Xử lý toàn bộ các file trong 1 thư mục tháng
python "scripts/run_pipeline.py" "đường_dẫn_thư_mục_tháng"

# Ví dụ thực tế:
python "scripts/run_pipeline.py" "F:\DU AN\2026\25. CHI SO HONG HOC KHOANG C YD T 3\T5\10. SO LIEU THANG 9 (01 09 30 09)"
```

### Cách 3: 1-Click trên Windows
- Nhấp đúp vào file `Chay_Pipeline.bat`: Cửa sổ chọn thư mục sẽ mở ra, người dùng chỉ cần chọn thư mục tháng chứa file Excel thô.
- Hoặc kéo & thả (Drag and Drop) thư mục tháng vào biểu tượng file `Chay_Pipeline.bat`.

---

## 4. Cấu trúc thư mục Skill
```text
36. AGENT SKILL KHOANG C YD/
├── SKILL.md                          # Tài liệu mô tả và hướng dẫn skill
├── Chay_Pipeline.bat                 # File thực thi nhanh trên Windows
├── scripts/
│   ├── run_pipeline.py               # Master script điều phối toàn bộ luồng
│   ├── format_add_report.py          # Script chuẩn hóa 12 cột (thay thế VBA)
│   └── add_phan_khoang.py            # Script tính toán cột PHÂN KHOANG
└── references/
    ├── code-catalog.md               # Bảng tra cứu mã CODE @MPS sang Khoang
    └── detect-zone-rules.md          # Quy tắc nhận diện khoang dự phòng
```

---

## 5. Kết quả đầu ra (Output)
- Toàn bộ file đã hoàn thiện 13 cột được lưu trong thư mục con `KET_QUA_PHAN_KHOANG/` của tháng, giữ nguyên tên file gốc sạch sẽ:
  - `ADD CLOSED T...xlsx`
  - `ADD PHAT SINH T...xlsx`
  - `ADD TON DONG T...xlsx`
  - `FINDING T...xlsx`
  - `KPN CAB T...xlsx`
- Bảng tổng hợp số liệu theo từng file (Tổng số dòng, Khoang C, Khoang YD, Khoang Y, Cockpit, Trống) hiển thị trực quan ngay trên màn hình.
