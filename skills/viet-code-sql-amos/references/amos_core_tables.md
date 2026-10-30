# CÁC BẢNG CỐT LÕI TRONG CƠ SỞ DỮ LIỆU AMOS (CORE TABLES)

Tài liệu tra cứu nhanh các bảng thường dùng nhất trong AMOS phục vụ trích xuất dữ liệu và viết code SQL.

---

## 1. Phân Hệ Work Order & Defect (Công Việc & Hỏng Hóc)

| Tên Bảng | Khóa Chính | Ý Nghĩa / Nghiệp Vụ | Cột Quan Trọng |
| :--- | :--- | :--- | :--- |
| `wo_header` | `event_perfno_i` | Bảng đầu việc Work Order chính | `workorderno_display`, `ac_registr`, `type`, `state`, `ata_chapter`, `issue_date`, `issue_time`, `issue_station`, `issue_sign`, `mel_code`, `hil`, `closing_date` |
| `workstep_link` | `workstep_linkno_i` | Bảng cầu nối giữa Workorder và Bước việc | `event_perfno_i`, `descno_i`, `sequenceno` |
| `wo_text_description` | `descno_i` | Nội dung mô tả hỏng hóc/bước việc | `header`, `text`, `workstep_main` |
| `wo_text_action` | `actionno_i` | Nội dung hành động khắc phục (Action Taken) | `event_perfno_i`, `header`, `text`, `action_date`, `sign_performed` |
| `forecast` | `event_perfno_i` | Kế hoạch bảo dưỡng / Hạn chót (Due Date) | `expected_date`, `expected_time`, `relative_due_at`, `togo`, `calculation_status` |
| `wo_header_more` | `event_perfno_i` | Thông tin mở rộng hỏng hóc (ăn mòn, class...) | `corrosion`, `corrosion_level`, `wo_class`, `frm_code` |
| `wo_header_crx` | `event_perfno_i` | Thông tin bổ sung riêng của hãng (CRX/VNA) | `add_ata_chapter`, `feedback_req`, `customer` |

---

## 2. Phân Hệ Tàu Bay & Đội Bay (Aircraft)

| Tên Bảng | Khóa Chính | Ý Nghĩa / Nghiệp Vụ | Cột Quan Trọng |
| :--- | :--- | :--- | :--- |
| `aircraft` | `ac_registr` | Thông tin từng tàu bay cụ thể | `ac_registr` (A861...), `ac_typ`, `owner` (HVN), `operator` (HVN), `status` |
| `ac_typ` | `ac_type_i` | Định nghĩa chủng loại tàu | `ac_typ` (787, 350, 321), `description`, `main_typ` |

---

## 3. Phân Hệ Nhật Ký Kỹ Thuật (Flight Log & Leg)

| Tên Bảng | Khóa Chính | Ý Nghĩa / Nghiệp Vụ | Cột Quan Trọng |
| :--- | :--- | :--- | :--- |
| `flg_leg` | `legno_i` | Từng chặng bay thực tế | `ac_registr`, `flight_number`, `dep_station`, `arr_station`, `block_off_date`, `block_on_date`, `block_hours` |
| `flg_header` | `flgno_i` | Trang nhật ký bay (Logbook Page) | `ac_registr`, `logbook_number`, `date` |

---

## 4. Phân Hệ Vật Tư & Yêu Cầu Phụ Tùng (Parts & Logistics)

| Tên Bảng | Khóa Chính | Ý Nghĩa / Nghiệp Vụ | Cột Quan Trọng |
| :--- | :--- | :--- | :--- |
| `part_header` | `partno_i` | Danh mục Part Number chuẩn | `partno`, `description`, `ata_chapter`, `ac_type` |
| `part_req` | `reqno_i` | Yêu cầu cấp vật tư (Part Request) | `event_perfno_i`, `partno_i`, `qty_requested`, `qty_issued`, `req_status` |
| `rot_detail` | `serialno_i` | Chi tiết từng vật tư luân chuyển (Rotable) | `partno_i`, `serialno`, `location`, `status`, `tah`, `tac` |

---

## 5. Phân Hệ Gói Công Việc (Workpackage)

| Tên Bảng | Khóa Chính | Ý Nghĩa / Nghiệp Vụ | Cột Quan Trọng |
| :--- | :--- | :--- | :--- |
| `wp_header` | `wpno_i` | Gói công việc bảo dưỡng (Check/A-Check/C-Check) | `wpno`, `ac_registr`, `start_date`, `end_date`, `station`, `state` |
| `wp_assignment` | `assignmentno_i`| Gán Workorder vào Gói công việc | `wpno_i`, `event_perfno_i` |
