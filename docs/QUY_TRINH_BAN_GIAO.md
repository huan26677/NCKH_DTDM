# Quy tắc tiến độ và bàn giao — Nhóm 10

> **Nguồn trạng thái duy nhất:** `tracking/state.json` (sửa qua `python scripts/progress.py`). Kế hoạch/công việc: `tracking/roadmap.json`. Bảng `TIEN_DO.md` là bản xem **tự động sinh** — không sửa bằng tay.

> **Cập nhật 27/11/2026:** Người dùng báo GVHD phản hồi “ok” và yêu cầu tiếp tục; xem `PHAN_HOI_GVHD.md`. Các ghi chú chờ phản hồi tại mốc cơ sở 20/11 bên dưới là lịch sử hoặc điều kiện dự phòng, không phải trạng thái hiện tại. M2-01 vẫn phải chốt chi tiết kỹ thuật; chưa có bằng chứng phê duyệt hành chính riêng.

## Mục tiêu lớn và hạn chót

| Mốc | Hạn | Sản phẩm có thể kiểm chứng | Điểm cần chốt |
|---|---|---|---|
| M0 | 30/11/2026 | Git + parser AST + 5 test + đặc tả R1–R3 + tổng quan tài liệu + checkpoint cục bộ | Phê duyệt đề cương vẫn đang chờ; M0-06 bị chặn thì **chưa thể seal M0**, các việc độc lập vẫn làm tiếp |
| M1 | 31/12/2026 | Demo so 2 hàm Python bằng AST gốc + APTED; kiểm thử | Quy ước gán nhãn AST và cách chuẩn hóa khoảng cách |
| M2 | 31/01/2027 | R1/R2/R3 + log bỏ qua + kiểm thử các ngoại lệ | Chỉ triển khai phạm vi đã được GVHD xác nhận |
| M3 | 28/02/2027 | 120–180 hàm gốc; >=250 cặp dương, >=250 cặp âm; web thử nghiệm | Kiểm tra nguồn dữ liệu và rò rỉ train/validation/test |
| M4 | 31/03/2027 | 8 cấu hình AST + JPlag, metrics, threshold validation | Cố định cấu hình và ngưỡng trước tập test |
| M5 | 30/04/2027 | Bảng kết quả chính thức, ablation, phân tích lỗi, hiệu năng | Không sửa ngưỡng theo tập test |
| M6 | 31/05/2027 | Web, tài liệu tái lập, báo cáo, slide và nghiệm thu | Cả 3 thành viên chạy và giải thích được |

## Không làm 'nhỏ giọt'

- **Một lần làm = một đầu ra nghiệm thu được**: hoàn thành trọn một task (có code + test/bằng chứng) trước khi chuyển sang task khác, không chỉ thêm một tệp rời rạc.
- Với các cụm có quan hệ chặt, xử lý liền một **gói bàn giao**: M1 (AST/APTED); M2 (R1–R3); M3 (data/web); M4 (đối chứng); M5 (đánh giá); M6 (hồ sơ). Không cần nhắn 'tiếp tục' cho từng thay đổi nhỏ nếu cùng yêu cầu hiện tại và công cụ cho phép.
- Không đánh dấu xong chỉ vì mã đã viết. Phải **chạy thử + test + kiểm tra tiêu chí hoàn thành + ghi bằng chứng**.
- Hoàn tất toàn bộ task của một mốc **chưa đồng nghĩa mốc đã nghiệm thu**. Xem điều kiện `gate` và xác nhận bằng `seal` sau kiểm chứng.
- Không làm lại nhiệm vụ đã `done`, trừ khi test hồi quy thất bại hoặc phạm vi đổi. Khi cần sửa, **tạo task mới hoặc ghi quyết định mở lại có lý do**, không xóa lịch sử.
- Trước mọi lượt sử dụng công cụ, **đọc `TIEN_DO.md` / `status` + `next` và kiểm tra Git** để chọn đúng việc chưa xong.
- Mỗi khi hoàn thành, cập nhật tracker ngay, đồng bộ `TIEN_DO.md`, báo cáo `đã làm / kiểm thử / còn lại`.
- **Không tự động đẩy GitHub / chạy mã tải lên / cài đặt toàn máy**. Việc duyệt đề cương là hành động của giảng viên, không giả định đã hoàn tất.
- Chỉ số `done/tổng task` **không phải % khối lượng lao động**; quyết định có đạt mốc lớn theo cổng nghiệm thu, không theo thanh tiến độ.
- Sau mỗi gói có **Git checkpoint cục bộ nếu có quyền và đủ dữ liệu hợp lệ**, không push hoặc xóa công việc chưa lưu. Nếu chưa có commit, ưu tiên M0-07.

## Quy trình đánh dấu

```powershell
python scripts/progress.py status
python scripts/progress.py next
python scripts/progress.py gate
python scripts/progress.py show M1-01
python scripts/progress.py start M1-01
# ... làm đủ chức năng, kiểm thử và kiểm tra tệp đầu ra ...
python scripts/progress.py done M1-01 --evidence "Mô tả kết quả kiểm thử cụ thể và lệnh đã chạy"
# Nếu bị kẹt:
python scripts/progress.py block M1-01 --reason "Thiếu phản hồi từ giảng viên"
python scripts/progress.py resume M1-01
# Khi toàn bộ task của mốc đã xong, rà soát gate rồi xác nhận:
python scripts/progress.py seal M1 --evidence "Đã kiểm tra các đầu ra và nghiệm thu đủ cổng M1 kèm log kiểm thử"
```

`done` chỉ được chạy khi task đang `doing`, không còn dependency thiếu, có bằng chứng được nhập và các đường dẫn sản phẩm đã tồn tại. `start` từ chối task đã hoàn thành hoặc task chưa đủ điều kiện. `seal` từ chối khi còn task chưa xong.

**Giới hạn quan trọng:** kiểm tra tự động chỉ xác nhận trạng thái, phụ thuộc và sự hiện diện của file. Một đoạn mô tả bằng chứng không tự chứng minh code đúng. Khi nghiệm thu vẫn phải xem nội dung, chạy lệnh kiểm thử thực tế, thẩm định kết quả và ghi đúng những gì đã kiểm chứng.

## Gói làm việc và kiểm soát thay đổi

Mỗi lần tiếp tục, ưu tiên hoàn tất **một gói có kết quả chạy được**, nhưng đánh dấu từng ID trong gói ngay sau khi kiểm thử. Khi nhóm bận hoặc GVHD chưa duyệt, vẫn làm được gói baseline M1 độc lập với M0-06. Nếu bị chặn phải đánh dấu blocked và lý do; không bỏ qua dependency để báo tiến độ đẹp.

Xem báo cáo các thiếu sót đã được phát hiện: `docs/KIEM_TOAN_KE_HOACH.md`. Rủi ro và cách ưu tiên: `docs/RUI_RO_VA_UU_TIEN.md`.

## Căn cứ trạng thái hiện tại (20/11/2026)

- Đã kiểm chứng: Python/Git/VS Code trên máy; Git cục bộ; parser AST và ví dụ; 5/5 test parser.
- Chưa hoàn thành: R1/R2/R3, APTED, bộ dữ liệu chính thức, Streamlit, JPlag, thực nghiệm và báo cáo cuối.
- Đề cương đang chờ duyệt. Không tự đánh dấu `M0-06` hoặc `M2-01` trước khi có thông tin thật từ GVHD.

## Bám đề cương và tránh Nhóm 23

Chỉ tập trung ở mức **hàm Python**, các phép chuẩn hóa điều khiển **R1–R3**, biểu diễn **AST**, so khớp **APTED** và thực nghiệm đối chứng **JPlag**. Không thêm tính năng **Winnowing/k-gram**, **truy vết commit/tác giả** hoặc lấy **đổi tên biến** làm đóng góp chính như đề tài Nhóm 23.
