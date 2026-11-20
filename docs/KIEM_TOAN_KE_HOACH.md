# Kiểm toán kế hoạch NCKH Nhóm 10 — 20/11/2026

## Kết luận

Kế hoạch cũ đã đủ **các phần chính trong đề cương**, gồm Python AST, 3 quy tắc R1–R3, APTED, dữ liệu 120–180 hàm gốc, >=250 cặp dương, >=250 cặp âm, đối chứng AST gốc/JPlag, bộ chỉ số Precision/Recall/F1/FPR/thời gian, Streamlit và báo cáo 4 chương.

Tuy nhiên **không được coi là hoàn chỉnh về quản trị** trước khi bổ sung các điểm dưới đây. Kiểm toán này chỉ cải thiện kế hoạch và bộ theo dõi; không xem bất cứ mục nghiên cứu nào là đã lập trình hay có số liệu thực nghiệm.

## Lỗ hổng phát hiện và thay đổi đã thực hiện

| Vấn đề | Mức độ | Bổ sung/khắc phục | Mục kiểm soát |
|---|---|---|---|
| Chưa có commit Git đầu tiên; trạng thái có thể mất nếu thư mục lỗi | Cao | Thêm checkpoint cục bộ và hướng dẫn khôi phục; không tự push | M0-07 |
| Chưa có đầu ra riêng cho rà soát công trình và khoảng trống nghiên cứu | Cao | Bổ sung bảng tổng quan nguồn gốc, đối chiếu RQ1–RQ3 và giới hạn đóng góp mới | M0-08 |
| Nhầm 10% số việc với 10% khối lượng | Trung bình | Bảng tiến độ ghi **tỷ lệ theo đầu việc**, thêm số **mốc nghiệm thu đã chốt** | tracking / TIEN_DO.md |
| Chỉ kiểm các đầu việc, chưa có cổng nghiệm thu mốc lớn | Cao | Mỗi M0–M6 có điều kiện nhận bàn giao; có lệnh gate và seal | tracking/roadmap.json |
| Chờ GVHD có thể chặn việc cài R1–R3 | Cao | M0-06 blocked; làm độc lập M1 và thiết kế dữ liệu sơ bộ; nếu phê duyệt muộn, không bỏ qua chốt đặc tả | M0-06, M2-01, đăng ký rủi ro |
| Dữ liệu âm tạo trước khi split dễ tạo cặp chéo train/val/test | Cao | Phân nhóm nguồn gốc trước, chỉ giữ/tạo cặp thuộc cùng tập; kiểm thử rò rỉ và kiểm đếm sau split | M3-05 |
| Cấu hình AST gốc và chuẩn hóa có thể không công bằng | Cao | Cùng cách gán nhãn nút/chi phí APTED/dữ liệu, chỉ khác bật tắt R1–R3 | M1-01, M4-01 |
| R1–R3 có thể gây đổi nghĩa/hội tụ không ổn định | Cao | Ràng buộc tiền điều kiện/ngoại lệ; kiểm thử trường hợp phản chứng, thứ tự và idempotence | M2-01, M2-05, M2-06 |
| Không kiểm tra trước tương thích Python 3.14/APTED/JPlag | Trung bình | Kiểm tra phiên bản, cô lập môi trường, ghim phụ thuộc theo môi trường thực tế | M1-03, M4-02 |
| Bằng chứng hoàn tất mới chỉ là mô tả và file tồn tại | Trung bình | Yêu cầu log lệnh, test thực chạy và người rà soát trước khi xác nhận mốc | Quy trình + cổng nghiệm thu |
| Chưa chốt quy trình một lần dùng tập test cuối | Cao | Khóa ngưỡng theo validation, lưu seed/version/dataset checksum trước tập test, tránh chỉnh ngược | M4-04, M5-01 |
| So sánh JPlag có thể bỏ qua nhiều hàm ngắn | Trung bình | Ghi số ca đủ/không đủ điều kiện, không tự suy luận điểm hay độ bao phủ thiếu | M4-02, M4-05 |
| Không có dự phòng thời gian hoặc ưu tiên cốt lõi | Cao | Lịch theo gói, quy tắc cắt giảm phần mở rộng trước, dự phòng và escalations | docs/RUI_RO_VA_UU_TIEN.md |
| Các phiên AI có thể quên trạng thái | Trung bình | AGENTS.md + bảng TIEN_DO.md tự sinh; bắt buộc status/next/check trước thao tác | AGENTS.md, scripts/progress.py |

## Cấu trúc gói để không làm việc nhỏ giọt

1. **Gói A — Kiến trúc nghiên cứu và baseline (M0–M1):** đặc tả sơ bộ + AST gốc + APTED + một lệnh so sánh thật, kiểm thử. Không dừng ở việc 'đã tạo file'.
2. **Gói B — Chuẩn hóa điều khiển (M2):** R1, R2, R3, tổ hợp, kiểm thử âm/hợp lệ, báo cáo phạm vi. Chỉ chốt sau ý kiến GVHD.
3. **Gói C — Dữ liệu và ứng dụng (M3):** nguồn/nhãn, biến thể, âm khó, split chống rò rỉ, Streamlit.
4. **Gói D — Đối chứng và ngưỡng (M4):** 8 cấu hình AST + JPlag, đo lường chung, chọn ngưỡng trên validation, chạy thử toàn tuyến.
5. **Gói E — Kết quả nghiên cứu (M5):** test chính thức một lần sau khi khóa, ablation, FP/FN, thời gian, biểu đồ có dữ liệu nguồn.
6. **Gói F — Bàn giao và nghiệm thu (M6):** web, chạy lại trên môi trường sạch, tài liệu, báo cáo và slide.

Nhóm có thể học đồng thời với cách AI triển khai, nhưng mọi gói chỉ coi xong khi đạt điều kiện exit/gate. Các task nhỏ bên trong là **kiểm soát chất lượng**, không phải yêu cầu phát sinh thêm 38 lần giao việc rời rạc.

## Năng lực và thời lượng

- Ba thành viên **đang bắt đầu từ số 0**; giả định lịch có thể thay đổi theo lịch học thực tế, chưa có số giờ/tuần được người dùng chốt.
- AI hỗ trợ lập trình và thử nghiệm trên máy, nhưng thành viên phải học cách chạy/giải thích và cùng rà soát nhãn, điều kiện đúng sai, số liệu khoa học.
- Nếu căng tiến độ: giữ R1–R3 cốt lõi, baseline, dataset đủ ngưỡng và thí nghiệm công bằng; cắt giảm trang trí giao diện trước. Bản thảo bài báo chỉ thực hiện **nếu đủ điều kiện**, đúng đề cương.
- Ngay khi nhận phê duyệt hoặc yêu cầu sửa, cập nhật phạm vi/rủi ro/dependency trước khi bắt đầu M2.

## Việc quan trọng tiếp theo

- **M0-05**: hoàn thành tài liệu đặc tả sơ bộ và ví dụ hợp lệ/ngoại lệ R1–R3.
- **M0-07**: đã có checkpoint Git cục bộ và hướng dẫn phục hồi (xem tracker).
- **M0-08**: rà soát tài liệu và khoảng trống nghiên cứu sau M0-05.
- **M1-01**: chốt cách gán nhãn cây và chi phí để baseline công bằng.
- **M0-06**: giữ blocked đến khi có phản hồi thật từ GVHD.

Không có yêu cầu bổ sung thuật toán ngoài đề cương Nhóm 10; không triển khai Winnowing/k-gram/Git commit tracing như Nhóm 23.
