# Kết quả nghiệm thu kỹ thuật M3

## Môi trường và bằng chứng

Python 3.14.7, APTED 1.0.3, Streamlit 1.67.0 trong .venv. `pip check` không phát hiện xung đột. Manifest dataset-v1 tái tạo bằng seed cố định; so sánh JSON đã lưu với make_dataset(True): True. SHA256 JSON canonical (UTF-8, sort_keys=True, ensure_ascii=True, separators=(',',':')): b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a.

| Split | Gia đình | Original | Dương | Âm | Hard negative |
|---|---:|---:|---:|---:|---:|
| train | 18 | 89 | 231 | 231 | 99 |
| validation | 6 | 31 | 78 | 78 | 44 |
| test | 6 | 32 | 87 | 87 | 37 |
| Tổng | 30 | 152 | 396 | 396 | 180 |

548 hàm gồm 152 original và 396 variant. 144 original được sinh từ 24 recipe có AI hỗ trợ; 8 original là excerpt CPython từ 6 module, đối chiếu nguyên văn với bản cài 3.14.7 và lưu giấy phép. 84 cấu hình không có vị trí hợp lệ bị loại; không gán nhãn dương. 4 negative endpoint phải đổi do không có ứng viên tương thích. Validator chạy thành công trước và sau split; chứng cứ nhãn và mẫu đọc mã tại RA_SOAT_NHAN_M3.md. Không có gia đình/cặp chéo tập; hash AST và source duy nhất. Không chạy matcher trên test, không chọn threshold.

## Web và kiểm thử

- Streamlit thực chạy tại http://127.0.0.1:8501; endpoint health HTTP 200 ok, trang app HTTP 200. Đã dừng tiến trình thử sau kiểm tra.
- 8 kiểm thử UI/input đạt: 5 AppTest (R3, giống hệt, khác/multi-function, cú pháp sai, async/không thực thi mã) và 3 bài kiểm tra adapter (encoding upload, giới hạn/extension, chọn tên). Lượt đầu AppTest lỗi đường dẫn tương đối, sửa dùng đường dẫn tuyệt đối, chạy lại đạt. Chưa kiểm tra bằng thao tác trình duyệt thật; upload đã kiểm tra ở adapter, không giả định đã thử tương tác file picker.
- Toàn bộ 98/98 unittest PASS, gồm 81 bài M0–M2, 9 bài split/integrity và 8 bài web/input. progress check PASS. Kiểm tra whitespace phần mã/tài liệu staged đạt; chỉ tệp giấy phép CPython gốc có trailing whitespace/dòng trống cuối, giữ nguyên bản sao (đã đối chiếu byte với LICENSE.txt của Python cài đặt). Git có cảnh báo chuyển EOL.
- Chạy lại theo README: python -m experiments.validate_dataset; python -m unittest discover -s tests -q; python -m streamlit run app.py trong .venv. Mã người dùng chỉ parse/compile kiểm tra cú pháp, không thực thi; hành vi chỉ thử offline trên fixture tin cậy.

## Giới hạn và điều kiện tiếp theo

Nghiệm thu kỹ thuật nội bộ, chưa phải nghiệm thu của GVHD hoặc xác nhận độc lập bởi ba thành viên. 24 recipe có các biến thể tham số, không phải 144 nguồn độc lập; corpus chủ yếu synthetic, CPython chỉ bổ sung nhỏ. Nhãn định nghĩa theo provenance/phép biến đổi/witness, không chứng minh mọi dạng clone hay tương đương tổng quát. Test CPython có 4 cặp dương nhưng không có cặp âm tương thích; báo phân tầng, không tính chỉ số riêng khi thiếu lớp. Hardness theo histogram node type, không phải similarity APTED. Cần rà soát nhãn độc lập trước công bố. M4 chỉ chạy train/validation để chọn ngưỡng và cố định phiên bản; M5 mới đánh giá test. Chưa chạy JPlag, chưa đo hiệu quả nghiên cứu.
