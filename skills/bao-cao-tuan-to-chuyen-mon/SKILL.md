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

## 2. Quy Trình Xử Lý Chuẩn Hóa 2 Pha (Standard 2-Phase Workflow)

Để đảm bảo số liệu chuẩn xác và tính linh hoạt trong điều hành thực tế, quy trình được chia thành **2 Pha rõ ràng**:

```mermaid
flowchart TD
    subgraph Pha1["PHA 1: Khởi Tạo Báo Cáo Tuần (Tự động)"]
        S1["Đồng bộ Google Sheets MAIN1 vào Excel<br>python scripts/sync_weekly_data.py --week W"] --> S2["Sinh file Word sơ bộ & cập nhật 4 Biểu đồ 6 tuần<br>python scripts/generate_weekly_report.py --week W"]
        S2 --> S3["Dựng Bảng 1 (điền sẵn thông tin nền từ cột VƯỚNG MẮC & Kế hoạch)"]
    end
    
    subgraph Review["KỸ SƯ RÀ SOÁT & NHẬP GIẢI PHÁP (Thao tác trên Word)"]
        R1["Kỹ sư mở file Word, chỉnh sửa Bảng 1 theo cú pháp chuẩn:<br>&lt;Tàu&gt; &lt;Mã ADD&gt; &lt;KP/TS&gt; [tại] &lt;Trạm&gt; &lt;Ngày&gt;<br>Ví dụ: A619 C415 KP tại HAN 29/10, A506 C226 T/S SGN 28/10/26<br>Bấm Lưu (Ctrl+S) file Word"]
    end
    
    subgraph Pha2["PHA 2: Chốt Kế Hoạch Tuần Tới (Bảng 5)"]
        P2["Chạy: python scripts/update_plan_table.py --week W<br>(hoặc chạy Cap_Nhat_Ke_Hoach_Tuan.bat)"] --> P3["Đọc trực tiếp Bảng 1, parse câu hành động<br>Map với Description từ Sheet1 của Excel<br>Ghi đè Bảng 5 & đồng bộ ổ mạng 10.4.4.14"]
    end

    Pha1 --> Review --> Pha2
```

---

### PHA 1: Khởi Tạo Báo Cáo & Dựng Khung Số Liệu

1. **Đồng bộ Google Sheets `MAIN1` vào Excel**:
   ```bash
   python scripts/sync_weekly_data.py --week <W>
   ```
   - Lọc dữ liệu Tổ Galley - Lavatory.
   - Bảo toàn số liệu: Thiết bị CLDV = ADD CLDV; ADD không CLDV = Tồn - CLDV.
   - Cập nhật số liệu tuần $W$ vào `SO LIEU BAO CAO TUAN 2026`, `ADD DONG MO THEO TUAN` và làm mới danh sách ADD CLDV open vào `Sheet1`.

2. **Sinh file Word báo cáo và cập nhật biểu đồ**:
   ```bash
   python scripts/generate_weekly_report.py --week <W>
   ```
   - **Bảng 0 (21 chỉ số)**: Cập nhật đầy đủ số liệu kỳ trước ($W-1$) và kỳ này ($W$).
   - **4 Biểu đồ (Dải 6 tuần gần nhất $W-5 \rightarrow W$)**: Cập nhật cả công thức `<c:f>` và bộ đệm OpenXML `<c:numCache>`, `<c:strCache>`. Xử lý tự động tính toán tổng `ADD phát sinh + KPN` và `ADD khắc phục + KPN` để chống trắng/lỗi biểu đồ.
   - **Bảng 1 (Cách A - Động theo đội tàu)**: Gom nhóm theo 4 đội tàu, đếm số lượng item. Điền sẵn bản nháp thông tin gợi ý từ cột `VƯỚNG MẮC/GIẢI PHÁP` và `Kế hoạch khắc phục` của Excel để kỹ sư có cơ sở rà soát.
   - **Quy chuẩn chống giãn bảng (WordprocessingML)**: Khi merge ô STT và Tên đội tàu, bắt buộc xóa triệt để các thẻ đoạn văn rỗng (`p._p.getparent().remove(p._p)`) thay vì chỉ gán chuỗi rỗng `p.text = ""` để tránh cộng dồn dòng trống `<w:p>` gây giãn chiều cao bảng.

---

### GIAI ĐOẠN ĐỆM: Kỹ Sư Rà Soát Bảng 1 Trên Word

- Kỹ sư mở file Word `BAO CAO TUAN <W>-2026 TO GALA.docx`.
- Tại cột **Giải pháp** của Bảng 1, kỹ sư rà soát và chỉnh sửa các hành động cụ thể cho tuần tới theo cú pháp chuẩn:
  ```text
  <Tàu> <Mã ADD> [:] <KP / Khắc phục / T/S> [tại] <Trạm> <Ngày>
  ```
  *Ví dụ chuẩn:*
  - `A619 C415 KP tại HAN 29/10`
  - `A506 C226 T/S SGN 28/10/26`
  - `A339 C920 T/S SGN 28/10/26`
  - `A605 C972: T/S và KP tại SGN 29/10`
  - `A331 C1109 T/S tại HAN 29/10`
  - `A894 C/10006247 Khắc phục HAN 29/10`
  - `A892 C/10006276 KP tại SGN 30/10/26`
- Bấm **Lưu (Ctrl + S)** file Word.

---

### PHA 2: Chốt Kế Hoạch Tuần Tới (Bảng 5)

Kỹ sư chạy script hoặc file batch tiện ích:
```bash
python scripts/update_plan_table.py --week <W>
# Hoặc nhấp đúp file: Cap_Nhat_Ke_Hoach_Tuan.bat
```
*Nhiệm vụ của script:*
1. Tự động tìm và đọc file Word (ưu tiên phiên bản mới nhất giữa Local và Ổ mạng nội bộ `10.4.4.14`).
2. Quét toàn bộ cột Giải pháp của Bảng 1 bằng Regex nhận diện cú pháp chuẩn.
3. Đối chiếu `Tàu` và `Mã ADD` với `Sheet1` trong file Excel:
   - Cột **DEFECT**: Lấy trọn vẹn nội dung cột `Description` từ `Sheet1`.
   - Cột **PLAN**: Có `KP` hoặc `Khắc phục` $\rightarrow$ gán `RECTIFY ADD`; có `T/S` $\rightarrow$ gán `T/S ADD`.
   - Cột **DATE**: Lấy ngày từ câu (chuẩn hóa `DD/MM/YY`).
   - Cột **STATION**: Lấy trạm (`HAN` hoặc `SGN`).
   - Cột **Wo No** & **OPEN DATE**: Lấy chính xác từ `Sheet1`.
4. Ghi đè vào Bảng 5 (clone row bảo toàn 100% border, font Times New Roman 12pt, căn giữa các cột ngày/trạm/loại, căn trái WO/Defect).
5. Tự động đồng bộ 2 chiều: lưu cục bộ và ghi vào thư mục `TUAN <W>` trên ổ mạng CiTPD.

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
