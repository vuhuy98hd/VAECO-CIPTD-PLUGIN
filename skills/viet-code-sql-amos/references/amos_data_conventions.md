# QUY CHUẨN CƠ SỞ DỮ LIỆU AMOS (PostgreSQL)

Tài liệu này tổng hợp toàn bộ các quy chuẩn dữ liệu, cú pháp hàm và các điều kiện lọc bất biến khi viết code SQL cho hệ thống AMOS tại VAECO.

---

## 1. Hệ Quản Trị Cơ Sở Dữ Liệu
- Hệ thống AMOS của VAECO chạy trên nền **PostgreSQL**.
- Hỗ trợ đầy đủ các hàm hiện đại: `STRING_AGG`, `COALESCE`, `TO_CHAR`, `CHR(10)`, CTE (`WITH ... AS ...`).

---

## 2. Quy Chuẩn Lưu Trữ Ngày Tháng (Date Convention)
- **Cơ chế lưu trữ**: Các cột ngày (date) trong AMOS được lưu dưới dạng số nguyên (`INTEGER`) thể hiện **số ngày kể từ ngày mỏ neo chuẩn: `1971-12-31`**.
- **Công thức giải mã trong SQL**:
  ```sql
  -- Chuyển sang kiểu DATE chuẩn:
  DATE '1971-12-31' + tbl.column_name

  -- Chuyển sang chuỗi ngày định dạng DD/MM/YYYY:
  TO_CHAR(DATE '1971-12-31' + tbl.column_name, 'DD/MM/YYYY')

  -- Chuyển sang định dạng AMOS quốc tế (VD: 10.Jul.2024):
  TO_CHAR(DATE '1971-12-31' + tbl.column_name, 'DD.Mon.YYYY')
  ```
- **Ví dụ kiểm chứng**:
  - Giá trị số: `20026`
  - `DATE '1971-12-31' + 20026` = `2026-10-29` (chính xác 100%).

---

## 3. Quy Chuẩn Lưu Trữ Thời Gian (Time Convention)
- **Cơ chế lưu trữ**: Các cột giờ (`issue_time`, `due_at`, `start_time`...) được lưu dưới dạng số nguyên (`INTEGER`) thể hiện **tổng số phút tính từ nửa đêm (00:00)**:
  - 1 ngày = 1440 phút (24 x 60).
- **Công thức giải mã trong SQL (Định dạng HH24:MI)**:
  ```sql
  TO_CHAR(FLOOR(tbl.time_col / 60), 'FM00') || ':' || TO_CHAR(MOD(tbl.time_col, 60), 'FM00')
  ```
- **Ví dụ kiểm chứng**:
  - Giá trị số: `586`
  - Giờ: `FLOOR(586 / 60) = 9` -> `09`
  - Phút: `MOD(586, 60) = 46` -> `46`
  - Kết quả: `09:46`.

---

## 4. Quy Chuẩn Xóa Mềm (Soft Delete - status <> 9)
- Trong AMOS, mọi bảng đều có trường `status`.
- Giá trị `status = 9` quy ước là **bản ghi đã bị xóa (deleted/voided)**.
- **BẮT BUỘC**: Mọi câu lệnh SQL khi truy vấn bất kỳ bảng nào đều phải có điều kiện:
  ```sql
  WHERE table_name.status <> 9
  ```

---

## 5. Quy Chuẩn Khóa Chính / Khóa Ngoại (Naming Convention)
- Tất cả các trường khóa chính/khóa ngoại tự sinh dạng số nguyên bên trong AMOS đều có hậu tố **`...no_i`**:
  - `event_perfno_i`: ID công việc (Workorder / Event / Defect).
  - `descno_i`: ID bảng mô tả chi tiết công việc.
  - `actionno_i`: ID bảng hành động xử lý.
  - `partno_i`: ID danh mục vật tư phụ tùng.
  - `legno_i`: ID chặng bay (Flight Leg).
  - `wpno_i`: ID gói bảo dưỡng (Workpackage).
  - `docno_i`: ID tài liệu kỹ thuật.

---

## 6. Logic Phân Loại Hỏng Hóc Hoãn (Deferred Defect / ADD / DIL)
Áp dụng trên bảng `wo_header`:
```sql
CASE 
    WHEN wh.mel_code = 'F' THEN 'NEF'
    WHEN wh.mel_code = 'L' THEN 'CDL'
    WHEN wh.mel_code IN ('A', 'B', 'C', 'D') THEN 'MEL (' || wh.mel_code || ')'
    WHEN wh.hil = 'Y' THEN 'DD'
    ELSE 'OTHER'
END AS defect_category
```
Điều kiện để lấy toàn bộ hỏng hóc hoãn:
```sql
(wh.mel_code IN ('A', 'B', 'C', 'D', 'L', 'F') OR wh.hil = 'Y')
```
Loại công việc hỏng hóc khoang cabin / line:
```sql
wh.type = 'C' AND wh.event_type NOT IN ('Q', 'T')
```
