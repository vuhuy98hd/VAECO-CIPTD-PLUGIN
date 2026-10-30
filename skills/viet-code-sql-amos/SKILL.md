---
name: viet-code-sql-amos
description: Tự động hóa phân tích yêu cầu nghiệp vụ, đối chiếu dữ liệu Frontend/Excel xuất từ AMOS và Live Log Console (APN 8) để sinh mã SQL (PostgreSQL) hợp nhất, chuẩn xác 100% cho hệ thống AMOS tại VAECO.
---

# Kỹ Năng Viết Code SQL Trích Xuất Dữ Liệu Hệ Thống AMOS (VAECO)

## 1. Giới thiệu & Phạm vi
Kỹ năng này đóng vai trò là **Trợ lý Chuyên gia Cơ sở dữ liệu AMOS** cho kỹ sư VAECO.
Hệ thống AMOS sử dụng kiến trúc ORM (Java Backend) tương tác với cơ sở dữ liệu PostgreSQL. Khi người dùng thao tác trên giao diện (Frontend) hoặc xuất báo cáo, AMOS không chạy 1 câu truy vấn lớn mà thực hiện hàng loạt truy vấn rời rạc, phân mảnh (N+1 queries / Batch queries).

Kỹ năng này tiếp nhận:
1. **Mô tả yêu cầu nghiệp vụ** (cần trích xuất dữ liệu gì, lọc theo điều kiện nào).
2. **Dữ liệu Frontend**: Ảnh chụp màn hình lưới dữ liệu AMOS HOẶC file Excel/CSV xuất từ AMOS (VD: `Workorder Text Overview...xlsx`).
3. **Live Log Console**: File log ghi nhận quá trình truy vấn nội bộ của AMOS (APN 8 hoặc trích xuất từ file log).

Từ đó, kỹ năng tự động **reverse-engineer (dịch ngược)** thành **01 câu lệnh SQL duy nhất**, tối ưu hóa hiệu năng, xử lý chuẩn xác các quy chuẩn lưu trữ của AMOS (ngày tháng, thời gian, soft-delete `status <> 9`) và giải thích tường minh logic nghiệp vụ.

---

## 2. Hai Nguồn Tài Liệu Tham Chiếu Nền Tảng (Core References)

Kỹ năng này được xây dựng và chuẩn hóa dựa trên **2 tài liệu nền tảng bất biến** của hệ thống AMOS tại VAECO:

### 2.1. Cẩm Nang Kiến Trúc Dữ Liệu AMOS VAECO (`Data structure VAECO.docx`)
- **Vị trí tài liệu**: 
  - Markdown đầy đủ: [vaeco_data_structure_manual.md](references/vaeco_data_structure_manual.md) (kèm mục lục chi tiết).
  - File gốc: `resources/Data structure VAECO.docx`.
- **Giá trị cốt lõi**:
  - Toàn bộ bí kíp nghiệp vụ và cấu trúc liên kết cơ sở dữ liệu do các kỹ sư VAECO đúc kết qua thực tế khai thác hệ thống AMOS.
  - Bao gồm 33 phân hệ trọng yếu:
    1. **Cách lấy ID bản tin qua UI (Copy Link)** và **Ghi log APN 8** để dò SQL.
    2. **Yêu cầu bảo dưỡng (Requirement)** & **Task / Taskcard** (`requirement_header`, `task_header`, `jobcard`).
    3. **Check Type & Internal Check** (`check_type`, `internal_check`).
    4. **Effectivity Link & Effectivity Rules** (`effectivity_link`, `effectivity_rule`).
    5. **Work Template & Work Template Detail** (`worktemplate_header`, `worktemplate_detail`, `workstep_link`).
    6. **Work Step Repository** (`workstep_repository`, `wo_text_description`).
    7. **Time Requirement** (`treq_baseline`, `treq_baseline_threshold`).
    8. **Event Header & Event Execution** (`event_header`, `event_perf`, `event_assignment`).
    9. **Work Order (WO)**: Phân biệt rõ WO thực thi, Work Template (`type = 'T'`), Event Pending (`type = 'PD'`).
    10. **Chương trình bảo dưỡng MMP & OMP** (`mmp`, `omp`).
    11. **Cấu hình tàu bay & Rotable** (`configuration`, `rotable`, `ac_conf_locid`).
    12. **Bộ đếm thời gian (Counter) & Giờ bay tích lũy** (`counter`, `ac_utilization`).
    13. **Work Package (WP)**: Cơ chế hoạt động của `wp_header`, `wp_assignment`, `wp_content`, `wp_history`, `wo_event_chain`, `event_finding`.
    14. **Flight Leg & Log (ETLB)**: Cấu trúc `fl2_header`, `fl2_leg`, `ac_utilization`, `leg_additional`, `fl2_etlb`.
    15. **Deferred Defect (ADD/DIL)**: Phân loại chuẩn xác ADD (MEL, CDL, NEF, DD) qua `mel_code` và `hil`.
    16. **Document Sign-off Tree, Đặt hàng & Nhận hàng (Order & Receiving)**: `order_header`, `order_item`, `receiving`.
    17. **Pickslip, Picking List, Nhân sự & Cấp chứng chỉ (Resources & Approval Control)**: `pickslip`, `resources`, `license`, `approval_control`.
    18. **Lịch sử giao dịch & Chữ ký người dùng (Login Sign vs User Sign)**: `history`, `signature`.

### 2.2. Từ Điển Dữ Liệu AMOS Toàn Diện (`Database-Description26340304052026_0.csv`)
- **Vị trí tài liệu**: `resources/Database-Description26340304052026_0.csv`.
- **Giá trị cốt lõi**:
  - Tài liệu kỹ thuật chính thức từ Swiss AviationSoftware với hơn **2.780 bảng** và hàng chục nghìn trường dữ liệu.
  - Cung cấp chính xác 100%:
    + Tên bảng, mô tả chức năng của bảng.
    + Tên cột, kiểu dữ liệu PostgreSQL (`int4`, `varchar`, `text`, `DATE_INT`, `TIMI`).
    + Ký hiệu khóa: `[P]` (Primary Key), `[I]` (Foreign Key / Index Key) giúp xác định chính xác cặp khóa `JOIN` giữa các bảng.

---

## 3. Quy Chuẩn Kỹ Thuật Bất Biến Của AMOS DB (PostgreSQL)

Mọi câu lệnh SQL sinh ra BẮT BUỘC phải tuân thủ các quy chuẩn sau:

1. **Quy chuẩn ngày tháng (Date)**:
   - Lưu trữ dạng `INTEGER` (số ngày kể từ mỏ neo `1971-12-31`).
   - Cú pháp đổi ngày: `DATE '1971-12-31' + tbl.date_column`
   - Cú pháp hiển thị: `TO_CHAR(DATE '1971-12-31' + tbl.date_column, 'DD/MM/YYYY')` (hoặc `'DD.Mon.YYYY'`).
2. **Quy chuẩn giờ phút (Time)**:
   - Lưu trữ dạng `INTEGER` (tổng số phút tính từ 00:00).
   - Cú pháp đổi giờ: `TO_CHAR(FLOOR(tbl.time_column / 60), 'FM00') || ':' || TO_CHAR(MOD(tbl.time_column, 60), 'FM00')`
3. **Quy chuẩn xóa mềm (Soft Delete)**:
   - Bản ghi bị xóa mang giá trị `status = 9`.
   - Mọi bảng tham gia truy vấn đều phải có: `WHERE tbl.status <> 9` (hoặc trong điều kiện `JOIN ... AND tbl.status <> 9`).
4. **Quy chuẩn phân loại Hỏng hóc hoãn (Deferred Defect / ADD / DIL)**:
   - `mel_code = 'F'` -> **ADD (NEF)**
   - `mel_code = 'L'` -> **ADD (CDL)**
   - `mel_code IN ('A', 'B', 'C', 'D')` -> **ADD (MEL)**
   - `hil = 'Y'` -> **ADD (DD / Deferred Defect thường)**
5. **Nối chuỗi nhiều dòng (Work Steps / Actions)**:
   - Dùng hàm `STRING_AGG(..., ' / ' ORDER BY ...)` kết hợp với `TRIM` và `COALESCE`.

---

## 4. Công Cụ Hỗ Trợ Tra Cứu (scripts/schema_search.py)

Kỹ năng trang bị công cụ dòng lệnh tích hợp để tra cứu tức thì cả 2 nguồn tài liệu:

```bash
# 1. Tra cứu logic nghiệp vụ và SQL mẫu từ VAECO Data Structure Manual:
python scripts/schema_search.py -v "work package"
python scripts/schema_search.py -v "deferred defect"
python scripts/schema_search.py -v "taskcard"

# 2. Xem toàn bộ cấu trúc bảng và kiểu dữ liệu từ Data Dictionary:
python scripts/schema_search.py -t wo_header

# 3. Chỉ xem các khóa chính [P] và khóa ngoại [I] của bảng để tìm điều kiện JOIN:
python scripts/schema_search.py -t fl2_leg -k

# 4. Tìm kiếm từ khóa trong tên bảng hoặc tên cột:
python scripts/schema_search.py -s defect
python scripts/schema_search.py -s intervalno_i
```

---

## 5. Quy Trình 4 Bước Tạo Code SQL Hợp Nhất

Khi tiếp nhận yêu cầu từ kỹ sư, Agent thực hiện tuần tự:

### Bước 1: Lọc Nhiễu Log Console
Chạy script `scripts/log_parser.py` để loại bỏ các câu truy vấn hệ thống (session, user setting, xml rule, form config, hardware workplace) và trích xuất danh sách các câu SELECT nghiệp vụ cốt lõi:
```bash
python scripts/log_parser.py <duong_dan_file_log.xlsx>
```

### Bước 2: Xác Định Khóa Liên Kết & Bảng Nghiệp Vụ
- Nhận diện bảng trung tâm (Driver Table): thường là `wo_header` (cho Work Order), `fl2_leg` (cho Chặng bay), `wp_header` (cho Work Package), `part_req` (cho Vật tư).
- Tra cứu bảng và cột liên quan bằng `scripts/schema_search.py`:
  + Dùng `-v <nghiệp_vụ>` để đọc các ví dụ SQL thực tế và mô hình liên kết từ VAECO manual.
  + Dùng `-t <tên_bảng> -k` để lấy danh sách khóa ngoại `[I]` liên kết.
- Nhận diện các bảng chi tiết liên kết qua khóa `...no_i`:
  + `workstep_link` JOIN `wo_text_description` (qua `descno_i`) để lấy nội dung mô tả bước việc.
  + `wo_text_action` (qua `event_perfno_i`) để lấy hành động xử lý.
  + `forecast` (qua `event_perfno_i`) để lấy hạn chót `expected_date`.

### Bước 3: Ánh Xạ Cột Frontend $\leftrightarrow$ Cột Database
Lập bảng đối chiếu rõ ràng:
- Cột hiển thị trên Frontend / Excel xuất ra gồm những trường thông tin gì.
- Công thức ghép cột (VD: Cột `Info` gồm AC, ATA, Station, Date, Time, Sign ghép bằng `CHR(10)`).

### Bước 4: Xuất Mã SQL Hợp Nhất (Luôn Cung Cấp 2 Phiên Bản)
Luôn xuất cho kỹ sư 2 định dạng:
1. **Phiên bản 1 (Exact Report Format)**: Cấu trúc số cột và cách format hiển thị giống 100% file báo cáo AMOS xuất ra (phục vụ đối soát, thay thế tác vụ xuất báo cáo từ AMOS).
2. **Phiên bản 2 (Analytical Flat Format)**: Tách riêng từng trường dữ liệu độc lập (WO, Status, AC, ATA, Station, Date, Time, Sign, Description, Action...) để kỹ sư dễ dàng lọc, phân tổ KPN, phân khoang C/YD hoặc nạp vào PowerBI/Excel.

---

## 6. Tài Liệu Tham Khảo Kèm Theo
- [Cẩm nang kiến trúc dữ liệu AMOS VAECO](references/vaeco_data_structure_manual.md)
- [Quy chuẩn dữ liệu AMOS](references/amos_data_conventions.md)
- [Danh mục bảng cốt lõi](references/amos_core_tables.md)
- [Từ điển dữ liệu AMOS Data Dictionary](resources/Database-Description26340304052026_0.csv)
- [Tài liệu gốc Data structure VAECO.docx](resources/Data%20structure%20VAECO.docx)
