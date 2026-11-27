# Nhóm 10 — Phát hiện mã trùng lặp ở mức hàm bằng AST

Nguyên mẫu khởi động cho đề tài NCKH năm học 2026–2027.

## Xem tiến độ trước khi lập trình

**Nguồn duy nhất để biết việc nào đã xong: [TIEN_DO.md](TIEN_DO.md).** Mọi việc được đánh ID, nêu điều kiện nghiệm thu và bằng chứng.

```powershell
python scripts/progress.py status
python scripts/progress.py next
python scripts/progress.py gate
python scripts/progress.py show M0-05
```

Chỉ sửa trạng thái qua `scripts/progress.py`, không đánh dấu `TIEN_DO.md` bằng tay. **Mốc chỉ được coi là nghiệm thu sau khi mọi task hoàn thành và dùng lệnh `seal`**. Xem quy tắc trong `docs/QUY_TRINH_BAN_GIAO.md`, kiểm toán `docs/KIEM_TOAN_KE_HOACH.md` và kế hoạch chi tiết trong `tracking/roadmap.json`.

**Phản hồi GVHD:** người dùng báo “ok” ngày 27/11/2026; xem `docs/PHAN_HOI_GVHD.md`. M2-01 vẫn cần chốt chi tiết quy tắc.

## Phạm vi nghiên cứu

- Ngôn ngữ: Python 3.
- Đơn vị so sánh: hàm Python.
- Hướng tiếp cận: chuẩn hóa có điều kiện cấu trúc điều khiển R1/R2/R3, sau đó đo Tree Edit Distance bằng APTED.
- Đối chứng: AST gốc và JPlag; đánh giá Precision, Recall, F1, FPR, thời gian chạy.
- Không nghiên cứu Winnowing, k-gram hay truy vết Git như Nhóm 23.

## Khởi động baseline M1 trên Windows PowerShell

Mở terminal tại thư mục này, chạy:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m examples.compare_baseline
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Môi trường đã kiểm thử: Python **3.14.7**, APTED **1.0.3** (ghim trong `requirements.txt`). Cài riêng trong `.venv`, không cài toàn máy. Demo chạy ba cặp hàm và in TED, kích thước cây, similarity, phiên bản. So hai tệp của bạn (chọn tên nếu tệp chứa nhiều hàm cấp tệp):

```powershell
.\.venv\Scripts\python.exe -m examples.compare_baseline A.py B.py --left-function f --right-function g
```

Thêm `--json` để lấy dữ liệu máy đọc; không truyền tệp để chạy mẫu có sẵn. Cú pháp sai, nhiều hàm không chọn tên duy nhất, không có hàm hoặc vượt giới hạn sẽ báo lỗi (exit 2). Chỉ parse/compile để kiểm tra cú pháp, không thực thi hoặc import mã cần phân tích. Các tệp tối đa 256 KiB; cây biểu diễn tối đa 1500 nút, sâu 80. Các giới hạn có thể cần kiểm chứng lại trước thực nghiệm; không loại ca âm thầm.

Đọc [biểu diễn AST](docs/BIEU_DIEN_AST.md) và [công thức điểm](docs/DIEM_TUONG_DONG.md). Điểm `1-d/(n+m-1)` dùng số nút biểu diễn, không phải xác suất clone hay kết luận đạo văn. M1 giữ tên/literal/thứ tự và bỏ vị trí; **chưa áp dụng R1–R3**.

## Cấu trúc ban đầu

```text
ast_clone/          Mô đun phân tích Python
examples/           Ví dụ chạy thử trên các hàm tin cậy do nhóm viết
tests/              Kiểm thử tự động
docs/               Kế hoạch và ghi chú nghiên cứu
```

Hiện có: parser, chuyển cây AST có thứ tự, APTED unit cost, điểm tương đồng baseline, R1–R3 có điều kiện và CLI. Chưa có: dữ liệu nghiên cứu, JPlag và Streamlit. Tiến độ chính thức xem `TIEN_DO.md`.

## Chuẩn hóa M2

```powershell
.\.venv\Scripts\python.exe -m examples.compare_normalized
.\.venv\Scripts\python.exe -m examples.compare_normalized --rules R1 R2 R3
.\.venv\Scripts\python.exe -m examples.compare_normalized A.py B.py --rules R3 --json
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Demo không truyền tệp mặc định thử từng rule riêng; với hai tệp mặc định bật Full. `--rules` không kèm ID tắt hết; `--left-function`/`--right-function` chọn hàm duy nhất trong tệp. Hiển thị TED và similarity trước/sau, log vị trí và lý do áp dụng/bỏ qua; JSON giữ cả sự kiện already_canonical. Chỉ phân tích cú pháp, không thực thi mã nhập. Tám cấu hình có cùng schema/cost/công thức M1; chuẩn hóa trên bản sao, thứ tự R2 → R3 → R1. Xem [đặc tả rules-v1](docs/DAC_TA_R1_R2_R3.md) mục 11 và [kiểm chứng/giới hạn](docs/GIOI_HAN_QUY_TAC.md). Chưa có ngưỡng phân loại hoặc đánh giá trên dataset. Test hành vi chỉ thực thi fixture tin cậy, cố định trong `tests/test_behavior.py`.
