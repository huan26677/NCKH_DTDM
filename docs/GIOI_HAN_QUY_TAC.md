# M2-06 — Giới hạn quy tắc và kiểm chứng kỹ thuật

## Phiên bản và phạm vi

Python 3.14.7, APTED 1.0.3 trong .venv, ast-fields-v1 và rules-v1. Không đổi schema cây/cost/công thức M1. Căn cứ hợp đồng ở mục 11 của DAC_TA_R1_R2_R3.md. Ba rule chỉ phục vụ so khớp cấu trúc, không phải công cụ tự sửa mã hay chứng minh tương đương chương trình. Người dùng yêu cầu triển khai tiếp theo phản hồi GVHD “ok”; chưa xác minh độc lập chữ ký của từng thành viên hoặc phê duyệt từng predicate.

## Phản ví dụ, quyết định bỏ qua

| Quy tắc | Giới hạn / lý do | Kiểm chứng |
|---|---|---|
| R1 | Không else; nhánh đơn If (elif/else:if mơ hồ); Not lồng, BoolOp/IfExp/walrus và điều kiện ngoài predicate; nhánh chứa scope phức tạp. Không đổi > thành <=. | R1Tests; NaN cho phản ví dụ cụ thể: not(x>0) đúng còn x<=0 sai; test truth count, nhánh và ngoại lệ. |
| R2 | Else trong/ngoài; câu lệnh xen; điều kiện phức tạp; thân chứa scope không duyệt. Không thay thứ tự toán hạng hoặc dùng bitwise &. Chuỗi >2 chỉ ghép cặp cục bộ, không tự làm phẳng. | R2Tests; test Call/__bool__ theo thứ tự, short-circuit, Not, lỗi khi đánh giá; cặp không đủ điều kiện giữ hành vi. |
| R3 | If thân khác một Return; else sẵn có; Return không liền kề/khác khối; không chuyển qua biên scope. | R3Tests; test return trống, None, giá trị/ngoại lệ của biểu thức return, tác dụng phụ xen, try/finally không duyệt. |
| Chung | Async, generator (kể cả Yield lồng được loại bảo thủ), loop, try/with/match, class, hàm lồng; không duyệt decorator/default/annotation. Không xử lý tổng quát tương đương hành vi. | NormalizerTests: giữ nguyên scope, log skipped; kiểm tra cấu hình/lỗi input/giới hạn, không thực thi mã đầu vào. |

Không suy rộng kết quả sang introspection, tracing, dòng traceback, thời gian, bytecode, resource constraints, cơ chế quan sát mã nguồn hoặc đối tượng tùy biến có khả năng quan sát ngữ cảnh thực thi. Kiểm thử hữu hạn không phải chứng minh ngữ nghĩa tổng quát. Một cặp có AST chuẩn giống nhau cũng không tự động là clone có quan hệ nguồn gốc. Nhãn thật cần độc lập với điểm đo.

## Kiểm chứng hành vi ngoại tuyến

`tests/test_behavior.py` chỉ chấp nhận tập TRUSTED gồm chuỗi fixture cố định viết cho dự án. Không đọc mã người dùng, không tải/exec tệp ngoài; compile và exec trong namespace test riêng, chỉ ở test offline. API sản phẩm và demo chỉ parse/compile kiểm tra cú pháp, không thực thi mã đầu vào. Mỗi lần chạy dùng đối tượng mới, so kiểu và giá trị return hoặc loại/thông điệp ngoại lệ, đồng thời so log lời gọi và __bool__. Đã thử 8 cấu hình x 8 bộ đầu vào boolean trên mẫu tổ hợp (64 ca con), cùng ca NaN, short-circuit, exception, return trống, phản ví dụ và từ chối fixture không đăng ký.

Lệnh chạy thật:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m examples.compare_normalized
.\.venv\Scripts\python.exe -m examples.compare_normalized --rules R1 R2 R3
```

81/81 unittest PASS (45 từ M1, 15 test rule độc lập, 12 test tích hợp, 9 test hành vi). Unittest là runner hiện tại; chưa kiểm tra runner pytest của đề cương. Không tuyên bố chứng minh mọi chương trình.

## Kết quả demo thực tế

| Cặp mẫu | Quy tắc bật riêng | TED trước | TED sau | Similarity trước | Similarity sau |
|---|---|---:|---:|---:|---:|
| Đảo nhánh | R1 | 6 | 0 | 0.942857 | 1.000000 |
| If lồng / and | R2 | 10 | 0 | 0.924812 | 1.000000 |
| Return sớm / else | R3 | 4 | 0 | 0.960396 | 1.000000 |

Lượt Full (R2,R3,R1) cũng cho TED 0 ở cả ba cặp, có log applied/skipped, R2 tạo cơ hội R3 và R3 tạo cơ hội R1 trên mẫu kiểm thử riêng. Đây là các fixture thiết kế để kiểm chứng dạng chuẩn, không phải mẫu đại diện dữ liệu, Precision/Recall/F1 hoặc bằng chứng vượt JPlag. Không đặt ngưỡng tại M2.

## Hội tụ và vận hành

Mỗi phép R2 giảm If, R3 tạo else trên If chưa có else, R1 bỏ Not; số phép hữu hạn theo mục 11. Quét theo thứ tự cố định; log đường dẫn ở thời điểm quét (không phải ID bất biến). Khi không hội tụ, lỗi rõ và không trả kết quả từng phần; cây gốc không đổi. AST đầu vào/đầu ra có giới hạn M1; một số cây có thể vượt giới hạn sau biến đổi, phải ghi lỗi riêng khi chạy thực nghiệm. Log lặp giữa các lượt không phải số cặp clone; thống kê applied riêng và đếm theo cặp/hàm ở M3–M5. Tám cấu hình cùng quy ước APTED.

## Nghiệm thu và bước tiếp theo

Đặc tả rules-v1 bám đề cương, có đủ R1–R3, test đúng/sai, cấu hình/log, idempotence, test hành vi offline. Đã kiểm chứng kỹ thuật trên máy dự án, nhóm cần đọc và chạy lại; không ghi thay xác nhận riêng từng người. M3 phải tạo dữ liệu có provenance và kiểm tra độc lập, không gán nhãn dương chỉ vì normalizer trả AST giống nhau; kiểm tra coverage, giấy phép, tránh rò rỉ và đếm sau split. Không đưa bộ dữ liệu lớn vào M2.
