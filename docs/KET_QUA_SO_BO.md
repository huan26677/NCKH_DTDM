# M4 — Kết quả thực nghiệm sơ bộ và khóa giao thức M5

**Nghiệm thu kỹ thuật nội bộ trên validation, không phải kết quả test chính thức.** M4 dùng đúng manifest dataset-v1 của M3, không thay nhãn, split, schema AST, chi phí chỉnh sửa hoặc công thức. Tập test không được chấm điểm trong M4; đọc manifest toàn bộ chỉ để xác minh checksum trước khi lọc validation.

## Môi trường và đối chứng

- Windows 10 AMD64; Intel Xeon E3-1230 v3 @ 3.30 GHz, 4 lõi/8 luồng, RAM vật lý 34,308,403,200 bytes. Python 3.14.7, APTED 1.0.3, Streamlit 1.67.0.
- JPlag 4.3.0: [bản phát hành chính thức](https://github.com/jplag/JPlag/releases/tag/v4.3.0) chọn vì Java 17 có sẵn; không phải bản mới nhất. Java Temurin 17.0.20.1+1. JAR trong .local-tools (không commit binary, không cài toàn máy), tải từ https://github.com/jplag/JPlag/releases/download/v4.3.0/jplag-4.3.0-jar-with-dependencies.jar . SHA256 quan sát: 85925b179d6626f1e2d5ff1ce269e636f33a392a8b66e51cc8cf90a383021049.
- CLI thực tế 4.3.0: -l python3 -t 3 -m 0 -n -1 --cluster-skip -r <report> <submissions>. Chọn min-tokens 3 trước khi chấm validation do hàm ngắn; không tìm tối ưu tham số này. Mỗi hàm một thư mục/bài nộp, main.py chứa source, chỉ thêm newline cuối. Không dùng wrapper chung, không upload code, không mở report viewer online. Đọc AVG trong overview.json và đối chiếu file so sánh trong ZIP (v4.3.0 không có CSV export trong --help). Probe có lỗi parser ở mẫu thiếu newline, nên luôn bảo đảm newline và fail closed nếu có diagnostic parser không định vị được. Log v4.3.0 báo omitted nhưng ZIP có đủ 5.886 mục AVG và file cho 156 cặp yêu cầu; kiểm tra trực tiếp cấu trúc thay vì dựa vào thông báo đó. Missing không được coi là 0.
- Seed 20261127, manifest canonical SHA256 b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a. 156 cặp validation (78+/78−), 109 hàm; mỗi AST config cùng 156 ID/nhãn. JPlag 109 bài nộp, 5.886 phép so khớp, trích đúng 156 cặp. Cả 9 phương án đủ 156/156, coverage 100%, tập chung 156; không loại cặp nào.
- AST dùng ast-fields-v1, rules-v1, APTED unit cost, similarity=1-d/(n+m-1). Tám cấu hình chỉ khác tập rule bật. Chấm điểm độc lập nhãn. Chạy 4 tiến trình, cache trong **một cặp** chỉ khi hai TreeNode có nhãn và thứ tự con bằng nhau chính xác; lưu cache_hit/log từng config. 333 lần APTED thật, 915 cache hits trong 1.248 kết quả; test cache và baseline M1 đạt. Lượt đầu tuần tự bị dừng sau baseline vì quá chậm, không dùng kết quả chưa lưu để báo số liệu. Hai lượt chính thức M4 dùng cùng pipeline song song/cache.

## Quy trình ngưỡng và metrics

Dự đoán dương khi score >= threshold, dùng tất cả ngưỡng điểm duy nhất, 0, 1 và sentinel ngay trên 1. Tối ưu F1 theo phân số chính xác trên validation riêng từng method; nếu hòa chọn FPR thấp hơn, nếu vẫn hòa chọn threshold cao hơn. Mẫu số 0 trả null (không xác định), không bịa giá trị. Nhóm R1/R2/R3 bao gồm cặp tổ hợp có rule tương ứng, nhóm có thể chồng nhau. Hiển thị coverage riêng, metrics trên toàn cohort đủ điều kiện và cohort chung. Quy ước do AI chọn trong phạm vi kế hoạch, cần nhóm đọc lại; không suy diễn GVHD đã duyệt từng tham số.

| Phương án | Ngưỡng (làm tròn hiển thị) | TP | FP | FN | TN | Precision | Recall | F1 | FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AST | 0.919679 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| R1 | 0.919679 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| R2 | 0.919679 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| R3 | 0.935743 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| Full | 1.000000 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| No_R1 | 0.935743 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| No_R2 | 0.971671 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| No_R3 | 0.919679 | 78 | 0 | 0 | 78 | 1 | 1 | 1 | 0 |
| JPlag | 0.571429 | 77 | 20 | 1 | 58 | 0.793814 | 0.987179 | 0.88 | 0.256410 |

Recall theo nhóm: tất cả AST = R1 35/35, R2 14/14, R3 36/36; JPlag = R1 34/35, R2 13/14, R3 35/36. Một FN thuộc nhóm tổ hợp nên có thể xuất hiện ở nhiều nhóm. Không so điểm thô JPlag/AST như cùng thang đo. Ngưỡng đầy đủ nằm trong threshold_lock.json (không dùng số làm tròn).

**Diễn giải giới hạn:** F1 validation của AST gốc đã 1 nên Full không cải thiện F1/Recall tại đây. Min similarity dương AST gốc 0.9196787148594378, max âm 0.902127659574468; Full min dương 1, max âm 0.9191489361702128. Đây là dấu hiệu tách điểm trên validation, không phải bằng chứng cải thiện test. Ngưỡng Full 1 là hệ quả tie-break đã chọn; có nguy cơ bỏ sót khi test không chuẩn hóa về cây đồng nhất. Không đổi ngưỡng để ép cải thiện. Dữ liệu chủ yếu 24 recipe tổng hợp có tham số; 8 excerpt CPython, test CPython thiếu cặp âm tương thích; nhãn witness không loại trừ mọi clone cú pháp. Có nguy cơ thiên lệch sinh biến thể đúng quy tắc và bài toán quá dễ. M5 phải báo cả kết quả bất lợi, phân tầng và không khẳng định tổng quát. Nếu cần dataset mở rộng, xem như nghiên cứu bổ sung có phiên bản/split/lock riêng, không sửa thiết kế test hiện hành sau khi mở test.

## Thời gian sơ bộ và tái lập

| Lượt | AST 8 cấu hình wall time | JPlag batch JVM + báo cáo |
|---|---:|---:|
| 1 | 67.169573 s | 51.136860 s |
| 2 | 67.410290 s | 45.048330 s |

AST wall gồm 4 worker, parse/normalize/tree/APTED và cache đúng cây; per-row parse_ms, prepare_ms, apted_ms, elapsed_ms và cache_hit lưu đầy đủ; không dùng tổng thời gian từng config để so nhanh/chậm do thứ tự cache và đồng thời. JPlag timing gồm 5.886 so khớp ngoài 156 cặp mục tiêu, JVM, parse, ZIP; execution_time gốc của tool lượt 1 = 181 ms theo field report, không tương đương wall. M5-04 đo lại uncached và phân đoạn theo kích thước, cùng máy; không dùng timing trên để kết luận ưu thế.

Hai lượt chạy thực tế (PowerShell từ root, dùng .venv):

```powershell
.\.venv\Scripts\python.exe -m experiments.run_ast_variants --workers 4
.\.venv\Scripts\python.exe -m experiments.run_jplag
.\.venv\Scripts\python.exe -m experiments.select_thresholds
.\.venv\Scripts\python.exe -m experiments.run_ast_variants --workers 4 --output results/m4/repeat/ast_validation.json
.\.venv\Scripts\python.exe -m experiments.run_jplag --output results/m4/repeat/jplag_validation.json
.\.venv\Scripts\python.exe -m experiments.select_thresholds --input results/m4/repeat --output results/m4/repeat/validation_metrics.json
.\.venv\Scripts\python.exe -m unittest discover -s tests -q
```

Tái lập PASS: fingerprint điểm/nhãn/log/config và status (bỏ timing) giống nhau chính xác 32f859f9ec06df882a50fc26c6f11675d770c213cb1ca60ad15177430b2ea3e1; ngưỡng, ID tập chung và metrics phân loại giống nhau. Cả 117/117 unittest PASS (98 nền + 6 AST/cache/split + 1 parser report JPlag + 8 metrics + 4 threshold). Không dùng test để hiệu chỉnh.

## Khóa trước M5

- Code checkpoint 03113577d7bb842cb06c208f2099eea3f2577c3c. results/m4/threshold_lock.json chứa hash 11 module, 9 threshold full precision, phương pháp, seed/manifest/validation fingerprint, phiên bản Java/JPlag và SHA JAR, Python/APTED, metric/tie-break/coverage. SHA256 tệp lock khi tạo 8f40833b7b010c02e3f340ad650242b1f78a1e5ac2b0bdbfe179ef4f49e41e71. Hash module đã kiểm tra khớp.
- M5-01 phải xác minh lock/manifest/module/env và git checkpoint trước khi dùng **tập test**. Runner M4 cố ý từ chối split test; M5 bổ sung entrypoint riêng tái dùng thuật toán đã khóa, giữ nguyên ngưỡng/cấu hình, không chạy select_thresholds trên test. Nếu cần thay đổi thiết kế, ghi rõ trước khi chạy, không âm thầm chỉnh. Báo điểm thiếu/null và cohort chung, số cặp theo nhãn/nguồn; đánh giá test là độc lập với calibration, không retune.
- Bằng chứng: results/m4/ast_validation.json, jplag_validation.json, validation_metrics.json, threshold_lock.json, reproducibility.json. Bản repeat đầy đủ lưu cục bộ trong results/m4/repeat/ (không commit bản lặp); reproducibility.json lưu fingerprint và thời gian hai lượt.
- Nhóm chưa tự rà soát độc lập và chưa xác nhận kết quả với GVHD. Chỉ nghiệm thu kỹ thuật nội bộ. Không chạy thực nghiệm chính thức M5 ở lượt này.
