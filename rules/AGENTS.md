# Quy Chuẩn Nghiệp Vụ Kỹ Thuật Nội Thất VAECO (CiTPD)

Quy tắc này áp dụng cho toàn bộ các tác vụ xử lý dữ liệu, phân tích chỉ số hỏng hóc, báo cáo và tự động hóa tại Chi nhánh Bảo dưỡng Nội thất máy bay (CiTPD - VAECO).

---

## 1. Nguyên Tắc An Toàn Dữ Liệu
- **Không ghi đè file nguồn AMOS**: Mọi thao tác chuẩn hóa (Format 12 cột) phải xuất ra file mới (`... - sau format.xlsx`) hoặc lưu vào thư mục kết quả riêng biệt (`KET_QUA_PHAN_KHOANG/`). Giữ nguyên vẹn file thô tải từ hệ thống AMOS để đối soát khi cần.
- **Bảo mật dữ liệu nội bộ**: Không chia sẻ thông tin hành khách, số hiệu tàu bay đặc biệt hoặc dữ liệu kỹ thuật nội bộ ra ngoài phạm vi quy định.

---

## 2. Quy Chuẩn Phân Khoang & Mã @MPS
- **Mã phân khoang chuẩn gồm 4 loại**:
  - `KHOANG C`: Khoang Thương gia (Business Class).
  - `KHOANG YD`: Khoang Phổ thông đặc biệt (Premium Economy).
  - `KHOANG Y`: Khoang Phổ thông (Economy).
  - `COCKPIT`: Buồng lái máy bay.
- **Thứ tự ưu tiên phân khoang**:
  1. Tra cứu chính xác theo danh mục mã `@MPS` trong bảng mã chuẩn `code-catalog.md`.
  2. Nếu không khớp mã `@MPS`, đối chiếu quy tắc vùng/hàng ghế cabin (`detect-zone-rules.md`).
  3. Dòng dữ liệu không xác định được khoang phải để trống hoặc đánh dấu rõ ràng, không tự ý suy đoán.

---

## 3. Quy Chuẩn Phân Tổ Chuyên Môn KPN
- Áp dụng bộ từ khóa và quy tắc đã được phê duyệt trong `rules_config.json`.
- Các tổ chuyên môn: Tổ Ghế, Tổ Nhựa Composite, Tổ Thiết Bị Buồng Lái, Tổ Vệ Sinh/Thảm, v.v.
- Khi xuất báo cáo phân tổ, luôn giữ lại cột giải trình: lý do phân tổ, từ khóa nhận diện, và mức độ tin cậy để kỹ sư dễ dàng thẩm định.

---

## 4. Định Dạng Báo Cáo Excel
- Chuẩn hóa cấu trúc 12 cột AMOS đồng bộ.
- Báo cáo chỉ số hàng tháng (`CHI SO HONG HOC - T<x> - CT.xlsx`) phải đảm bảo 100% công thức `SUM`, phép trừ toán học, đường viền (border) và màu sắc nhận diện chuẩn của Trung tâm/Chi nhánh.

---

## 5. Quy Chuẩn Mở Rộng & Thêm Skills Mới
- **Bắt buộc hỏi ý kiến người dùng và chỉ định plugin đích trước khi thêm skill mới**: Trước khi tạo mới, tích hợp hoặc bổ sung bất kỳ kỹ năng (skill) nào, trợ lý/AI **BẮT BUỘC phải hỏi ý kiến người dùng và chỉ được thực hiện khi có sự đồng ý/xác nhận từ người dùng**.
- **Xác định rõ plugin đích**: AI phải luôn hỏi rõ người dùng muốn thêm skill mới này vào plugin nào:
  + `vaeco-citpd-plugin`: Kỹ thuật nội thất máy bay (CiTPD).
  + `vaeco-ai-skill-plugin`: Tổ Chuyển đổi số & Nhóm AI.
- **Khi đề xuất skill mới, cần trình bày rõ**:
  1. Tên skill và mục đích/nghiệp vụ phục vụ.
  2. Plugin đích được đề xuất/chọn để đặt skill.
  3. Cấu trúc thư mục, scripts và tài liệu dự kiến.
  4. Lý do cần bổ sung thay vì cập nhật skill hiện có.
- Tuyệt đối không tự ý tạo thư mục skill hoặc sửa file cấu hình plugin để thêm skill khi chưa có xác nhận từ người dùng.

