# Hướng dẫn bắt buộc cho AI/coding agent làm việc trên dự án Nhóm 10

1. **TRƯỚC khi sửa bất kỳ mã nguồn nào:** đọc `TIEN_DO.md`, `docs/QUY_TRINH_BAN_GIAO.md`, chạy `python scripts/progress.py check`, `python scripts/progress.py status`, `python scripts/progress.py next`, `python scripts/progress.py gate` và kiểm tra `git status --short`. Nếu bảng chưa đồng bộ: `sync` rồi `check`.
2. **KHÔNG LÀM LẠI task đã `done`.** Nếu phát hiện lỗi hồi quy, nêu bằng chứng và tạo hạng mục sửa mới hoặc `reopen` kèm lý do; không tự xóa lịch sử nghiệm thu.
3. Trước khi viết code mới, xác định **task ID**, tiêu chí nghiệm thu và đầu ra. Đánh dấu `start` và cố hoàn thành trọn task (code, kiểm thử, tài liệu) trong lượt làm việc, không chia nhỏ thành nhiều thông điệp nếu có thể hoàn thành.
4. Sau khi chạy kiểm thử và xác thực tệp sản phẩm, ghi `done --evidence "..."` với bằng chứng cụ thể. Nếu bị chặn, dùng `block --reason "..."`; không tuyên bố hoàn thành khi chưa đủ điều kiện.
5. `tracking/roadmap.json` chứa kế hoạch và phụ thuộc; `tracking/state.json` chứa trạng thái. `TIEN_DO.md` được tự tạo bởi script, **không sửa bằng tay**.
6. **Kiểm tra trạng thái M0-06 và nhật ký phản hồi GVHD** trước khi chốt R1–R3. Ngày 27/11/2026 người dùng báo GVHD phản hồi “ok”, cho phép tiếp tục; xem `docs/PHAN_HOI_GVHD.md`. Không suy diễn đã duyệt chi tiết kỹ thuật hoặc phê duyệt hành chính; M2-01 phải chốt phạm vi theo đề cương và xác nhận của nhóm, M2-02 cần M1-05.
7. Phạm vi: phát hiện mã tương đồng **ở mức hàm Python**, chuẩn hóa **R1 đảo nhánh if/else, R2 if lồng nhau/and, R3 return sớm/else**, APTED và JPlag đối chứng. **Tránh trùng Nhóm 23**: không triển khai Winnowing, k-gram, hash token, truy vết commit/tác giả hoặc biến đổi đổi tên biến như đóng góp chính.
8. Không chạy mã người dùng tải lên. Không đẩy mã lên GitHub, cài đặt toàn máy, gửi dữ liệu lên mạng hoặc xử lý dữ liệu bên thứ ba khi chưa được cho phép.
9. Với mọi bàn giao, báo ngắn: **đã hoàn thành task nào**, **lệnh kiểm thử và kết quả**, **task tiếp theo**, **vấn đề chưa giải quyết**. Không nhầm % theo số task với % khối lượng; chỉ gọi **mốc đã nghiệm thu** khi mọi task đạt và mốc đã `seal` có bằng chứng.
10. Kiểm tra `docs/KIEM_TOAN_KE_HOACH.md`, `docs/RUI_RO_VA_UU_TIEN.md` khi thay đổi phạm vi, tiến độ hoặc đặc tả nghiên cứu. Ưu tiên bàn giao trọn gói M1/M2/M3/M4/M5/M6, không chỉ thêm file từng mẩu.

Lệnh bắt đầu: `python scripts/progress.py next`; xem chi tiết: `python scripts/progress.py show M0-05`.
