# Kế hoạch phối hợp cùng ChatGPT / Chat On Steroids — Nhóm 10

## Nguyên tắc

1. Ngày 27/11/2026 người dùng báo GVHD phản hồi “ok”, cho phép tiếp tục theo đề cương; xem `PHAN_HOI_GVHD.md`. Không coi mọi quyết định về R1–R3, dữ liệu, ngưỡng hoặc phê duyệt hành chính là đã chốt. Kiểm tra trạng thái thật qua tracker.
2. ChatGPT hỗ trợ trực tiếp trong thư mục dự án được cấp quyền: tạo mã, chạy thử, kiểm thử, sửa lỗi, viết hướng dẫn.
3. Thành viên nhóm xem demo, tự chạy lại, giải thích từng mô đun và phản hồi. Mọi phần được đưa vào báo cáo phải được nhóm kiểm chứng.
4. Không tự ý đẩy mã lên mạng, cài phần mềm toàn máy, chạy mã không tin cậy hay xử lý dữ liệu riêng tư chưa được phép.
5. Giữ khác biệt với Nhóm 23: chuẩn hóa AST / APTED / cấu trúc điều khiển, KHÔNG băm trượt / commit tracing.

## Mốc bàn giao

| Mốc | ChatGPT hỗ trợ trực tiếp | Thành viên kiểm tra / học | Điều kiện đạt |
| --- | --- | --- | --- |
| 20–30/11/2026 | Khởi tạo repo, ví dụ `ast.parse`, kiểm thử cơ bản | Chạy ví dụ và giải thích Module, FunctionDef, If, Return | Demo và tests chạy được |
| 12/2026 | Trích xuất hàm, biểu diễn cây có nhãn; tích hợp APTED và AST gốc | Hiểu chi phí edit distance, kiểm thử với mẫu nhỏ | So được hai cây và báo khoảng cách |
| 01/2027 | Đặc tả/cài đặt R1, R2, R3 với điều kiện, trường hợp bỏ qua | Kiểm tra ví dụ phản chứng và kiểm thử hành vi trên dữ liệu nhóm kiểm soát | Các quy tắc qua kiểm thử; không khẳng định tương đương tổng quát |
| 02/2027 | Bộ sinh biến thể, cặp có nhãn, chia tập; bản đầu Streamlit | Kiểm tra nguồn gốc, nhãn và dữ liệu không rò rỉ | Dữ liệu có nhãn, giao diện thử nghiệm |
| 03/2027 | Tích hợp, chạy AST gốc/R1–R3/JPlag; chọn ngưỡng từ validation | Kiểm tra cấu hình, các điều kiện đầu vào JPlag | Kịch bản so sánh chạy tái lập được |
| 04/2027 | Thực nghiệm chính thức, đo Precision/Recall/F1/FPR/thời gian, ablation | Phân tích trường hợp đúng/nhầm/bỏ sót | Bảng số liệu và biểu đồ có nguồn |
| 05/2027 | Hoàn thiện web, tài liệu, báo cáo, slide | Tự demo, giải thích các quyết định nghiên cứu | Hồ sơ và mã chạy lại được |

## Chỉ mục kế hoạch chi tiết 7 mục tiêu — đã phân rã đủ

Tất cả 7 mục tiêu có tài liệu riêng về **kết quả dùng được, công việc con theo ID, tiêu chí `done`, kiểm thử và cổng nghiệm thu**. Đây là tài liệu triển khai kế hoạch, **không phải bằng chứng các mục tiêu đã hoàn thành**:

| Mốc | Tài liệu kế hoạch chi tiết | Sản phẩm phải bàn giao |
|---|---|---|
| M0 | [MUC_TIEU_M0_CHI_TIET.md](MUC_TIEU_M0_CHI_TIET.md) | Parser AST, đặc tả sơ bộ, tổng quan tài liệu và phản hồi GVHD |
| M1 | [MUC_TIEU_M1_CHI_TIET.md](MUC_TIEU_M1_CHI_TIET.md) | Baseline AST/APTED so hai hàm chạy được |
| M2 | [MUC_TIEU_M2_CHI_TIET.md](MUC_TIEU_M2_CHI_TIET.md) | R1–R3, bộ chuẩn hóa có điều kiện và kiểm thử |
| M3 | [MUC_TIEU_M3_CHI_TIET.md](MUC_TIEU_M3_CHI_TIET.md) | Dữ liệu gán nhãn/chia tập và Streamlit |
| M4 | [MUC_TIEU_M4_CHI_TIET.md](MUC_TIEU_M4_CHI_TIET.md) | 8 cấu hình AST + JPlag, metrics, ngưỡng validation |
| M5 | [MUC_TIEU_M5_CHI_TIET.md](MUC_TIEU_M5_CHI_TIET.md) | Test chính thức, ablation, FP/FN, thời gian, biểu đồ |
| M6 | [MUC_TIEU_M6_CHI_TIET.md](MUC_TIEU_M6_CHI_TIET.md) | Sản phẩm hoàn thiện, tái lập, báo cáo, slide và nghiệm thu |

**Sau khi phân rã xong M0–M6, không lập M7 hoặc tiếp tục tăng task nếu không có khoảng trống thực tế.** Trước khi triển khai phải chạy `python scripts/progress.py check`, `status`, `next`, `gate` và kiểm tra Git. Tại lượt rà soát ngày 20/11/2026, hai ID có thể bắt đầu là **M0-05** (đặc tả sơ bộ R1–R3) và **M1-01** (thiết kế biểu diễn AST); sau M0-05 có thể làm M0-08/M3-01. **M0-06** đang bị chặn bởi phản hồi GVHD; không bắt đầu lập trình chính thức M2 khi chưa chốt điều kiện và hoàn thành M1-05. Trạng thái thực tế về sau luôn lấy từ tracker, không dựa trên đoạn ghi chú ngày này.

## Chu trình làm việc cho mỗi chức năng

1. Nêu mục tiêu và ví dụ đầu vào/đầu ra.
2. ChatGPT giải thích thiết kế ngắn trước khi sửa tệp.
3. ChatGPT sửa trong thư mục được phép, chạy kiểm thử và ghi kết quả trung thực.
4. Thành viên tự chạy lại, nêu lỗi hoặc điểm chưa hiểu.
5. Chỉ chuyển sang phần mới khi chức năng cũ đã có kiểm thử và tài liệu tối thiểu.

## Quyết định chưa chốt (đưa giảng viên xem)

- Python version hỗ trợ và phạm vi hàm lồng nhau / phương thức class / async function.
- Đặc tả an toàn của từng R1, R2, R3 và các ngoại lệ.
- Quy tắc biểu diễn/gán nhãn AST cho APTED, chi phí phép chỉnh sửa.
- Nguồn dữ liệu và quy trình phân chia 60/20/20 theo nguồn gốc.
- Cách chọn ngưỡng và đánh giá công bằng với JPlag.
