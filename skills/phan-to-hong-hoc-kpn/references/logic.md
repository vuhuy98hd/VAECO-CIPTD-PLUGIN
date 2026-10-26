# Logic thực thi

## Nguồn và thứ tự

Cấu hình kế thừa từ ứng dụng PhanLoaiKpnFindingCab, phiên bản quy tắc 2026-08-14. Danh mục tổ gồm LPPC, IFE, RTVD, SAFRAN/CCYD (ghế C), YSEAT (ghế Y), GALA, OTHER, REVIEW.

Ghép `ADD Code`, `Info`, `Work Steps`, `Description`, chuẩn hóa khoảng trắng và viết hoa. `AC Type` chỉ dùng riêng cho phân khoang, không tự động ghép vào văn bản keyword. `Wo No` chỉ xác định dòng nghiệp vụ, không dùng làm điều kiện phân tổ.

1. Sắp xếp rule theo `priority` tăng dần; xét rule regex có `priority < 120` và không phải `row_rule`. INCLUDE phải khớp và EXCLUDE không khớp trên toàn văn bản ghép; rule đầu tiên thắng.
2. Không khớp thì nhận diện vị trí ghế, đối chiếu `AC Type` với `cabin_rules`. Nếu nhiều hàng thuộc nhiều khoang, logic hiện có chọn Y trước YD trước C. Không tự thay đổi quy ước này.
3. Không nhận diện được khoang thì xét rule regex có `priority >= 120`, bỏ qua `row_rule`.
4. Cuối cùng trả REVIEW. `confidence` là nhãn cấu hình, không phải xác suất thống kê.

`row_rule=true` trong danh sách rules là mô tả, không chạy regex riêng; `cabin_rules` mới quyết định phân khoang. `scope`, `description`, `include_friendly`, `exclude_friendly` không phải điều kiện thực thi. Mốc ưu tiên 120 và thứ tự chọn nhiều khoang nằm trong mã Python.

## Hàng ghế

| Loại máy bay | Hàng | Khoang | Tổ |
|---|---|---|---|
| A350/B787 | 1–8 | C | Ghế C |
| A350/B787 | 10–15 | YD | Ghế C |
| A350/B787 | >=16 | Y | Ghế Y |
| A321 CEO | 1–4 / >=5 | C / Y | Ghế C / Ghế Y |
| A321 NEO | 1–2 / >=3 | C / Y | Ghế C / Ghế Y |
| A320, ATR72, B22x, #N/A, N/A, trống | Có vị trí ghế | Y | Ghế Y |

A350/B787 hàng 9 chưa có khoảng cấu hình; không tự suy đoán khoang. A321 không rõ CEO/NEO cũng không tự suy đoán. Trường hợp này có thể đi tiếp tới rule keyword hoặc REVIEW. Chỉ nhận diện hàng 1–99. Các mẫu gồm SEAT 12A, SEATROW 16ABC, ROW 28, 20ABC, POS Y12, POS 035, SEAT BACK 4D, OVERHEAD LOCKER 16ABC.

## Các điều chỉnh cần giữ

- PED thuộc IFE; cover at seat thuộc RTVD, theo INCLUDE/EXCLUDE và thứ tự trong JSON.
- Đèn ceiling/celling/cieling, cabin/reading light, lamp; overhead/OVH bin, stowage, door bin, latch, panel, handle, hinge, lock, striker, pocket door, literature pocket; kiểm tra/clean cabin, support active, sunvisor: có rule OTHER trước phân ghế. Đây không phải override tuyệt đối lên mọi rule chuyên biệt ưu tiên cao hơn.
- Rule chuyên biệt đã có cho life vest door/seal, seat belt, phần cứng monitor tại ghế và pivot divider; giữ INCLUDE/EXCLUDE hiện hành, không đổi thành ánh xạ WO.

## Đầu ra

10 cột: Tổ đề xuất; REF (TAG NAME); Nhóm hỏng hóc; Rule ID; Keyword khớp; Độ tin cậy; Tổ trưởng; MP phụ trách; Hàng ghế nhận diện; Khoang nhận diện.

Hai sheet tổng hợp lưu thống kê và nội dung rule dễ đọc. File JSON đi kèm skill hoặc cấu hình được chỉ định qua `--rules` mới là bản regex thực thi đầy đủ.
