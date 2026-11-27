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

**Phản hồi GVHD:** người dùng báo “ok” ngày 27/11/2026; xem `docs/PHAN_HOI_GVHD.md`. Đặc tả kỹ thuật rules-v1 đã triển khai; chưa suy diễn phê duyệt hành chính hoặc nghiệm thu hội đồng.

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

Hiện có: parser, AST/APTED, R1–R3, CLI, dataset-v1, Streamlit, pipeline 8 cấu hình AST + JPlag, metrics và ngưỡng validation đã khóa, kết quả test M5. Tiến độ chính thức xem `TIEN_DO.md`.

## Chuẩn hóa M2

```powershell
.\.venv\Scripts\python.exe -m examples.compare_normalized
.\.venv\Scripts\python.exe -m examples.compare_normalized --rules R1 R2 R3
.\.venv\Scripts\python.exe -m examples.compare_normalized A.py B.py --rules R3 --json
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Demo không truyền tệp mặc định thử từng rule riêng; với hai tệp mặc định bật Full. `--rules` không kèm ID tắt hết; `--left-function`/`--right-function` chọn hàm duy nhất trong tệp. Hiển thị TED và similarity trước/sau, log vị trí và lý do áp dụng/bỏ qua; JSON giữ cả sự kiện already_canonical. Chỉ phân tích cú pháp, không thực thi mã nhập. Tám cấu hình có cùng schema/cost/công thức M1; chuẩn hóa trên bản sao, thứ tự R2 → R3 → R1. Xem [đặc tả rules-v1](docs/DAC_TA_R1_R2_R3.md) mục 11 và [kiểm chứng/giới hạn](docs/GIOI_HAN_QUY_TAC.md). Ngưỡng nghiên cứu được khóa tại M4, không áp ngưỡng vào demo để kết luận đạo văn. Test hành vi chỉ thực thi fixture tin cậy, cố định trong `tests/test_behavior.py`.

## Bộ dữ liệu M3 và giao diện cục bộ

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m experiments.validate_dataset
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Mở http://127.0.0.1:8501 trên máy dự án. Chọn dán mã hoặc tải hai tệp .py, chọn hàm cấp tệp theo tên duy nhất, bật/tắt R1–R3 rồi bấm **So sánh hai hàm**. Chọn mẫu R1/R2/R3 ở sidebar (đổi mẫu thay nội dung ô dán, không thay file tải). Demo dùng fixture từ examples, không lấy tập test. Hai bảng TED/similarity trước/sau, mã/log chuẩn hóa và cây cú pháp Python dạng văn bản dùng backend thật. App chỉ nghe loopback, tắt telemetry, không thực thi mã nhập và không kết luận đạo văn. Dừng server bằng Ctrl+C. Ngưỡng nghiên cứu đã khóa ở M4; giao diện không áp ngưỡng để kết luận đạo văn.

`data/manifest.json` chứa 152 original, 396 variant, 792 cặp (396 dương/396 âm, 180 hard) và 30 nhóm nguồn gốc. 144 original là mẫu thuật toán có AI hỗ trợ, 8 excerpt CPython 3.14.7 đã đối chiếu nguồn và có giấy phép tại `data/licenses`. Train/validation/test chia nhóm 18/6/6 trước sinh lại cặp âm. Mã tạo dữ liệu ở `experiments/corpus.py`, `experiments/generate_pairs.py`, `experiments/negative_pairs.py`; nhãn không dùng matcher hoặc normalizer. Xem [schema](docs/DATASET_SCHEMA.md), [cặp âm](docs/NEGATIVE_PAIRS.md), [rà soát nhãn](docs/RA_SOAT_NHAN_M3.md).

Để tái tạo mà không thay manifest đã bàn giao, chỉ dùng thư mục tạm:

```powershell
.\.venv\Scripts\python.exe -m experiments.split_dataset --output "$env:TEMP\nckh_manifest_rebuilt.json"
.\.venv\Scripts\python.exe -m experiments.validate_dataset --manifest "$env:TEMP\nckh_manifest_rebuilt.json"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Không tự tái chia/thay manifest sau khi khóa thí nghiệm. Tập test chỉ dùng M5 sau khi đã khóa ngưỡng theo validation tại M4. Dữ liệu chủ yếu là synthetic; CPython ít, tập test có cặp dương CPython nhưng không có cặp âm tương thích; không suy rộng kết quả sang toàn bộ mã thực tế. Nhóm cần rà soát nhãn độc lập trước công bố.

## Thực nghiệm sơ bộ M4

Đã khóa kết quả trên 156 cặp validation; xem [biên bản](docs/KET_QUA_SO_BO.md), `results/m4/validation_metrics.json` và `results/m4/threshold_lock.json`. JPlag 4.3.0 dùng Java Temurin 17.0.20.1, JAR tại `.local-tools/jplag-4.3.0-jar-with-dependencies.jar` (tải bản phát hành chính thức, xác minh SHA256 trong biên bản). Không upload source. Để chạy lại, dùng thư mục repeat, không ghi đè khóa:

```powershell
.\.venv\Scripts\python.exe -m experiments.run_ast_variants --workers 4 --output results/m4/repeat/ast_validation.json
.\.venv\Scripts\python.exe -m experiments.run_jplag --output results/m4/repeat/jplag_validation.json
.\.venv\Scripts\python.exe -m experiments.select_thresholds --input results/m4/repeat --output results/m4/repeat/validation_metrics.json
.\.venv\Scripts\python.exe -m unittest discover -s tests -q
```

Runner M4 chỉ hỗ trợ train/validation; test được giữ cho M5. Kiểm tra hash/phiên bản và tái sử dụng threshold đầy đủ, không chọn lại trên test. AST gốc và Full đều đạt F1 1 trên validation; không kết luận R1–R3 cải thiện F1 hoặc tổng quát hóa từ đó.

## Kết quả chính thức M5

174 cặp test, 87 dương/87 âm. AST gốc F1 94.55%, Full 100%, JPlag 69.52%; chỉ trong corpus đã khóa, không phải cam kết phát hiện hoàn hảo. Xem [thảo luận RQ1–RQ3](docs/THAO_LUAN_KET_QUA.md), [phân tích lỗi](docs/PHAN_TICH_LOI.md), `results/official_results.json`, `results/ablation.csv`, `results/timing.csv` và `results/figures/`. Không ghi đè các kết quả chính thức. Hướng dẫn tái lập trong bản sao riêng: [TAI_LAP.md](docs/TAI_LAP.md).

## Hồ sơ bàn giao M6

- [Báo cáo tổng kết 4 chương](reports/BAO_CAO_TONG_KET.md) (Markdown, bản thảo chờ nhóm rà soát và định dạng theo mẫu trường).
- [Slide bảo vệ 13 trang](reports/SLIDE_BAO_VE.html) (mở bằng Chrome/Edge, không cần server; phím mũi tên/Space, toàn màn hình).
- [Kịch bản demo và 18 câu hỏi phản biện](reports/DE_CUONG_SLIDE.md).
- [Tái lập](docs/TAI_LAP.md), [bằng chứng môi trường sạch](docs/KET_QUA_TAI_LAP_M6.md), [checklist nghiệm thu](docs/CHECKLIST_NGHIEM_THU.md).

127 unittest đạt, 127 pytest và 110 subtests đạt trên venv mới, manifest tái tạo khớp và toàn bộ test tái lập đúng fingerprint. Cài môi trường sạch với `requirements-lock.txt`. Không gọi dự án đã nghiệm thu cuối khi chưa có rà soát báo cáo/nhãn, tập dượt và xác nhận thật của ba thành viên. Bản sao trên ổ D không thay thế sao lưu ngoài thiết bị được phép.
