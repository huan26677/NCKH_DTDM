# Bằng chứng bổ sung cho vấn đáp ngày 10/12/2026

Đợt kiểm tra sau phản hồi, tách riêng khỏi thực nghiệm M5 đã khóa; không thay đổi ngưỡng AST/Full, nhãn hoặc kết quả chính thức. Không ghi nhận đây là nghiệm thu của giảng viên hoặc công việc cá nhân đã xác nhận.

## Cách chạy

Chuẩn bị môi trường đúng phiên bản và JAR theo [hướng dẫn tái lập](TAI_LAP.md), tại root (PowerShell):

```powershell
.\.venv\Scripts\python.exe -m experiments.review_supplement --output results/review_supplement_repeat.json
```

Chạy yêu cầu kết nối mạng để đọc văn bản mã QuixBugs ở commit cố định; không thực thi mã ngoài nhóm. Chọn tên output chưa tồn tại. [Mã chạy](../experiments/review_supplement.py), [kết quả đã lưu](../results/review_supplement.json). Bộ kiểm tra hash xác nhận M5 không thay đổi.

## Câu 1
Ví dụ tổng từ 0 đến n-1: for/while TED 37, S=0.818627; tách hàm TED 50, S=0.626866 (chọn hàm total). Cả hai không đổi sau R1–R3, dưới ngưỡng Full=1. Mã ví dụ và kết quả trong trường demos của JSON.

## Câu 2
[Thực nghiệm chính thức](THAO_LUAN_KET_QUA.md): Full F1 100% trên 174 cặp thiết kế chủ yếu theo R1–R3; không suy rộng. Xem kiểm tra ngoài nhóm bên dưới.

## Câu 3
[Bản gốc JPlag](KET_QUA_SO_BO.md) dùng min-tokens=3 vì mỗi bài nộp chỉ là một hàm ngắn. Chạy lại JPlag 4.3.0 không truyền -t, mặc định Python3=12 (đọc match_sensitivity trong overview). Validation có 43/156 cặp báo cáo, test 0/174; thiếu điểm không phải 0. F1 trên test không xác định, không so trực tiếp như F1 trên đầy đủ cặp. Ngưỡng mặc định được chọn chỉ trên phần validation có điểm; không tối ưu lại bằng test. JSON lưu từng cặp, lý do thiếu và thống kê.

## Câu 4
[24 mẫu sinh](../experiments/corpus.py), mỗi mẫu 6 tham số = 144 hàm tổng hợp; 8 trích đoạn CPython. [Bộ sinh và đối chiếu đầu ra](../experiments/generate_pairs.py), [kiểm tra dữ liệu](../experiments/validate_dataset.py), [nhật ký rà soát](RA_SOAT_NHAN_M3.md). 169 đầu vào mỗi hàm tổng hợp; kiểm thử hữu hạn và AI hỗ trợ, chưa xác nhận từng thành viên rà soát độc lập.

## Câu 5
[Ca kiểm thử R2 short-circuit](../tests/test_behavior.py#L166-L178) so sánh thứ tự gọi và đầu ra ở 4 tổ hợp đúng/sai; chạy lại PASS (trường test_r2 trong JSON).

## Câu 6
Mẫu minh họa hai hàm tìm kiếm nhị phân giống nhau, TED=0, S=1. Không phải hai bài nộp thật đã xác minh độc lập; giống cấu trúc không xác định nguồn gốc hoặc hành vi sao chép.

## Câu 7
[Ứng dụng hiện tại](../app.py) chỉ chạy cục bộ; [hướng dẫn](TAI_LAP.md). Đề xuất, chưa triển khai: EC2, Docker, HTTPS, xác thực và phân quyền; giới hạn tải/kích thước, hàng đợi công việc, phân tích tĩnh, xóa bài sau xử lý; chỉ khi được phép lưu, dùng S3 riêng tư, mã hóa, ẩn danh và quy định thời hạn lưu. Không coi GitHub là triển khai cloud.

## Yêu cầu bổ sung: dữ liệu ngoài nhóm
QuixBugs: [nguồn cố định](https://github.com/jkoppel/QuixBugs/tree/4257f44b0ff1181dedaedee6a447e133219fcebf), [giấy phép MIT](https://github.com/jkoppel/QuixBugs/blob/4257f44b0ff1181dedaedee6a447e133219fcebf/LICENSE). 3 cặp cách viết thay thế có sẵn và 4 cặp lỗi–sửa, nhãn hành vi dựa trên đọc mã (không phải nhãn đạo văn/nguồn độc lập). Không sinh biến thể mới, không thực thi mã ngoài nhóm; không nhập vào manifest M5, không đổi ngưỡng. AST: TP=3, FP=4, FN=0, TN=0, F1=0.6. Full: TP=0, FP=0, FN=3, TN=4, F1=0; precision không xác định. Đây là khảo sát nhỏ, không đại diện bài nộp thật; cho thấy ngưỡng Full=1 bỏ sót các cách viết ngoài phạm vi R1–R3. JSON chứa từng URL và SHA-256 tệp nguồn.
