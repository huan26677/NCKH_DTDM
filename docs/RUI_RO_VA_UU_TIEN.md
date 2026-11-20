# Rủi ro, thứ tự ưu tiên và phương án dự phòng — Nhóm 10

## Nguyên tắc xử lý

- Kế hoạch là **mốc mục tiêu**, không phải cam kết 100% sẽ được duyệt/hoàn thành đúng ngày. Khi có thay đổi, ghi rủi ro, đánh giá ảnh hưởng và cập nhật roadmap công khai.
- Giữ một task kỹ thuật đang làm tại một thời điểm trong tracker để AI tập trung bàn giao trọn chức năng. Các thành viên có thể học, nghiên cứu tài liệu hoặc rà soát độc lập.
- **Không cắt giảm các yêu cầu tối thiểu trong đề cương** khi chưa được GVHD cho phép.
- Nếu một task bị chặn, dùng trạng thái blocked kèm lý do; tiếp tục task khác đã đủ dependency thay vì lặp lại công việc.

| Mã | Rủi ro / tín hiệu | Xử lý | Chủ trì |
|---|---|---|---|
| R-01 | Chưa được duyệt trước lúc cần bắt đầu R1–R3 | Tiếp tục baseline M1 + mô tả dữ liệu M3-01; trao đổi GVHD và ghi M0-06. Không lách M2-01 | Huân |
| R-02 | Python 3.14 có thư viện không tương thích | Dùng venv + phiên bản Python tương thích sau khi kiểm tra; không thay Python toàn máy một cách âm thầm | Huân + AI |
| R-03 | Quy tắc có trường hợp đổi hành vi | Bổ sung tiền điều kiện/bỏ qua, lưu phản ví dụ; không ép chuẩn hóa mọi mã | Thông |
| R-04 | Thiếu nguồn mã đủ 120–180 hàm gốc / giấy phép | Dùng mã tự viết và mã mở có giấy phép; kiểm thử nhãn; báo GVHD sớm nếu thiếu | Tín |
| R-05 | Cặp dữ liệu bị rò rỉ nguồn gốc giữa 60/20/20 | Chia source_family_id trước và tạo cặp chỉ trong split; kiểm thử tự động | Tín |
| R-06 | JPlag không xử lý tốt các hàm quá ngắn / lỗi Java | Cố định phiên bản, log đủ/không đủ input, phân tích coverage; tuyệt đối không dựng số đối chứng | Huân |
| R-07 | Gần hết tháng 3 vẫn chưa chạy được toàn tuyến | Ưu tiên hoàn thành pipeline và khóa ngưỡng; giảm thời gian trang trí giao diện, giữ số liệu và tính đúng | Cả nhóm |
| R-08 | Mất tệp hoặc AI làm lại/làm sai nhiệm vụ | Commit Git cục bộ có kiểm thử, lưu trạng thái & log, không reset/push; làm theo task ID | Huân + AI |
| R-09 | Nhóm không đủ khả năng trình bày dù AI viết code | Cuối mỗi gói có phiên chạy lại và giải thích 10–15 phút/người | Cả nhóm |
| R-10 | Dữ liệu thực tế hoặc upload có mã nguy hiểm | Chỉ parse trong ứng dụng; không exec, eval, import/pytest mã người dùng upload; test hành vi chỉ offline nguồn tin cậy | Cả nhóm |
| R-11 | Dự toán đề cương 4.990.000 đồng (loại C) chưa có bảng chi được phê duyệt | Chỉ chi theo phê duyệt đơn vị; giữ chứng từ/kế hoạch kinh phí phù hợp, không tự giả định được cấp ngân sách | Huân |

## Thứ tự ưu tiên bắt buộc

**P0 — Bảo toàn lõi đề tài:** R1–R3 an toàn có phạm vi, AST+APTED, baseline, dữ liệu có nhãn, ít nhất 250 dương + 250 âm, các phép đo đối chứng, báo cáo.

**P1 — Phần thiết yếu để nghiệm thu:** Streamlit web cục bộ tối thiểu, kiểm thử tự động, tài liệu tái lập, slide và demo.

**P2 — Chỉ thêm khi P0/P1 xong:** biểu đồ trang trí nâng cao, tối ưu hiệu năng ngoài phạm vi, mở rộng loại cú pháp, thêm ngôn ngữ, bản thảo bài báo (nếu đủ điều kiện).

## Mốc cảnh báo

- Cuối **12/2026**: nếu M1-05 chưa xong, phải ưu tiên baseline so cây chạy thật; không dành thời gian trang trí UI.
- Đầu **01/2027**: nếu chưa có phản hồi GVHD, ghi rủi ro R-01 và chủ động xin lịch trao đổi, không tự duyệt.
- Cuối **02/2027**: nếu M3-05 chưa hoàn thành, tập trung dữ liệu/split trước khi mở rộng web.
- Giữa **03/2027**: nếu chưa có kết quả sơ bộ 8 AST + JPlag, dừng phần không thiết yếu; sớm báo hạn chế JPlag.
- Cuối **04/2027**: nếu chưa có số liệu test chính thức, chuyển ưu tiên cao nhất sang pipeline khoa học và trao đổi phương án với GVHD.

## Quy tắc đổi phạm vi

Nếu GVHD yêu cầu sửa: (1) ghi lại yêu cầu/ngày; (2) xác định task và milestone bị ảnh hưởng; (3) cập nhật acceptance và dependency; (4) bổ sung task sửa có mã riêng, không âm thầm xóa trạng thái cũ; (5) chạy lại kiểm thử hồi quy; (6) ghi biên bản trước khi tiếp tục.
