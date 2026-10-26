---
name: phan-to-hong-hoc-kpn
description: Phân tổ chuyên môn hỏng hóc cabin từ Excel KPN CAB, FINDING CAB, FINDING NRC hoặc dữ liệu tương tự; xuất Excel có tổ đề xuất, lý do, thống kê và quy tắc áp dụng. Dùng khi phân tổ hoặc điều chỉnh bộ quy tắc KPN; không thay thế quy trình phân khoang ADD theo danh mục CODE.
---

# Phân Tổ Hỏng Hóc KPN

Sử dụng bộ quy tắc đã chốt trong [references/rules_config.json](references/rules_config.json) và bộ máy Python đi kèm. Không cần ứng dụng web hay EXE.

## Phân Loại Excel

- **Kiểm tra file đầu vào trước khi chạy**:
  - Đảm bảo file nguồn tồn tại trong thư mục, đúng định dạng Excel (`.xlsx`), không phải file tạm khóa (`~$...`).
  - Kiểm tra dữ liệu: có dòng tiêu đề cột và có các dòng hỏng hóc nghiệp vụ. Nếu file chưa có hoặc người dùng đưa sai đường dẫn, thông báo ngay và yêu cầu bổ sung trước khi chạy.
- Xác định đúng file người dùng cung cấp. Không phụ thuộc đường dẫn của dự án cũ.
- Chạy script dưới đây bằng Python có `openpyxl`. Nếu thiếu thư viện, dùng runtime được cấu hình trong môi trường hoặc cài khi được phép.
- Script tự chọn sheet dữ liệu duy nhất. Khi có nhiều sheet phù hợp, xem danh sách và chỉ định `--sheet`; không âm thầm bỏ qua các sheet còn lại. Đọc dữ liệu từ dòng tiêu đề đầu tiên. Nếu cấu trúc khác, kiểm tra và tạo bản chuẩn hóa riêng, không sửa file gốc.

```powershell
python "<skill-dir>/scripts/classify_kpn.py" "<input.xlsx>" --output "<output-dir>/<input-stem>_phan_loai_to_chuyen_mon.xlsx"
```

Tùy chọn: `--sheet "Tên sheet"`, `--rules "<config.json>"`. Không ghi đè file đầu vào. Nếu đầu ra tồn tại, chọn tên khác; chỉ dùng `--overwrite` khi người dùng cho phép.

Giữ dữ liệu nguồn và các sheet khác; thêm/cập nhật 10 cột phân loại và hai sheet `Thong ke phan loai`, `Quy tac ap dung`. Nếu những tên sheet này đã có, chúng sẽ được tạo lại trong bản đầu ra. Tổng số dòng được phân loại phải bằng số dòng có dữ liệu nghiệp vụ, không phải số WO duy nhất.

Sau chạy, kiểm tra tổng dòng, thống kê tổ, số dòng REVIEW, và một số mẫu PED/cover/đèn cabin/hàng ghế nếu có. Nếu có REVIEW, báo rõ và giữ kết quả để rà soát; không ép vào một tổ để đạt 100%. Gửi liên kết tuyệt đối tới file kết quả và tóm tắt ngắn bằng tiếng Việt.

## Điều Chỉnh Quy Tắc

Đọc [references/logic.md](references/logic.md) trước khi sửa. Cấu hình JSON là nguồn thực thi; nội dung dễ đọc chỉ để giải thích, không tự trở thành regex.

- Chỉnh quy tắc tổng quát INCLUDE/EXCLUDE, ưu tiên, danh mục tổ hoặc khoảng hàng ghế. Không thêm override theo WO.
- Giữ các điều chỉnh PED → IFE và cover at seat → RTVD; các keyword OTHER phải được xử lý trước suy luận tổ từ hàng ghế.
- Không mặc định sửa quy tắc ADD hoặc skill phân khoang khác. Thay đổi cấu hình của skill khi người dùng yêu cầu thay đổi quy tắc dùng lại; nếu chỉ thử nghiệm, dùng bản cấu hình trong workspace qua `--rules`.
- Không tự đổi tên tổ, tổ trưởng hoặc MP phụ trách. Đây là danh mục cấu hình được kế thừa, không phải thông tin nhân sự đã được xác minh hiện tại.
- Kiểm thử thay đổi với các mẫu liên quan và hồi quy bằng `python "<skill-dir>/scripts/test_classifier.py"`. Khi có file chuẩn, so sánh kết quả và giải thích chênh lệch, không âm thầm thay đổi logic khác.
