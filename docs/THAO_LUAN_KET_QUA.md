# M5 — Thảo luận kết quả thực nghiệm chính thức

## 1. Thiết kế và khả năng truy vết

Thực nghiệm trên tập test của dataset-v1, sau khi M4 đã khóa chín ngưỡng phân loại trên validation. Runner M5 chỉ thay loader trong hai module thí nghiệm M4 để lấy tập test; không đổi nội dung các module đã khóa, không chọn lại ngưỡng. Checksum 11 module, manifest, JAR, lock và phiên bản Python/APTED/Java được kiểm tra trước chạy. Mã thực nghiệm M5 đã commit trước khi mở test; runner từ chối ghi đè official_results.json. Đây là một lượt đánh giá chính thức, không phải một lần tái tối ưu.

| Thông tin | Giá trị |
|---|---|
| Bộ dữ liệu | dataset-v1, seed 20261127; 6 gia đình nguồn gốc trong test |
| Test | 174 cặp (87 dương, 87 âm), 119 hàm gồm original/variant |
| Manifest canonical SHA256 | b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a |
| Lock SHA256 | 8f40833b7b010c02e3f340ad650242b1f78a1e5ac2b0bdbfe179ef4f49e41e71 |
| Code checkpoint M4 | 03113577d7bb842cb06c208f2099eea3f2577c3c |
| Runner M5 | e1c610898988226a3c242f131532f41697bdb881 |
| Official results SHA256 (tệp khi tạo) | eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209 |
| Fingerprint điểm/nhãn/log, không timing | 028b0aa34e5883404046ac5a12faaf503f63d06b41f37977cb8a25e70735d4b2 |
| Phiên bản | Python 3.14.7, APTED 1.0.3, JPlag 4.3.0, Java Temurin 17.0.20.1+1 |
| JPlag | python3, AVG, min-tokens 3, report cutoff 0, report limit -1, không clustering |
| Bao phủ | cả 9 phương án 174/174, không missing; tập chung 174 |

Mỗi hàng của official_results.json lưu ID, nhãn, điểm, trạng thái, cấu hình/nhật ký AST; dữ liệu nhóm nguồn và witness nằm trong manifest. M4 giữ nguyên ast-fields-v1, rules-v1, unit cost, similarity=1-d/(n+m-1). Điểm thô JPlag và AST không cùng thang đo. Dự đoán dương khi score >= threshold, mẫu số 0 = null. Giá trị trong bảng làm tròn để đọc; ngưỡng đầy đủ dùng trong lock.

## 2. Kết quả test và RQ1

**RQ1 (đề cương mục 10.2):** Việc áp dụng các quy tắc chuẩn hóa cấu trúc điều khiển có làm thay đổi Recall và F1 so với phương án AST gốc hay không, và mức thay đổi là bao nhiêu?

| Method | Threshold | TP | FP | FN | TN | Precision (%) | Recall (%) | F1 (%) | FPR (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AST | 0.919679 | 78 | 0 | 9 | 87 | 100 | 89.66 | 94.55 | 0 |
| R1 | 0.919679 | 86 | 0 | 1 | 87 | 100 | 98.85 | 99.42 | 0 |
| R2 | 0.919679 | 78 | 0 | 9 | 87 | 100 | 89.66 | 94.55 | 0 |
| R3 | 0.935743 | 78 | 0 | 9 | 87 | 100 | 89.66 | 94.55 | 0 |
| Full | 1 | 87 | 0 | 0 | 87 | 100 | 100 | 100 | 0 |
| No_R1 | 0.935743 | 78 | 0 | 9 | 87 | 100 | 89.66 | 94.55 | 0 |
| No_R2 | 0.971671 | 73 | 0 | 14 | 87 | 100 | 83.91 | 91.25 | 0 |
| No_R3 | 0.919679 | 86 | 0 | 1 | 87 | 100 | 98.85 | 99.42 | 0 |
| JPlag | 0.571429 | 73 | 50 | 14 | 37 | 59.35 | 83.91 | 69.52 | 57.47 |

![Chỉ số trên test](../results/figures/test_metrics.svg)

Full so với AST: Recall tăng 10.3448 điểm phần trăm, F1 tăng 5.4545 điểm phần trăm, TP tăng 9 và FN giảm 9; Precision/FPR không đổi. Full đạt điểm 1 cho cả 87 cặp dương theo threshold=1, không có âm vượt ngưỡng. Kết quả ủng hộ giả thuyết **trong corpus và giao thức đã khóa**, không phải bằng chứng hiệu quả tuyệt đối. Validation từng có cả 8 cấu hình AST đạt F1=1; test phân biệt được các cấu hình, nhưng vẫn có thiên lệch do dữ liệu được tạo từ loại biến đổi nghiên cứu.

## 3. RQ2 — Ablation, theo nhóm và lỗi

**RQ2:** Mỗi quy tắc R1, R2 và R3 ảnh hưởng như thế nào đến khả năng phát hiện đúng, phát hiện nhầm và bỏ sót trong từng nhóm dữ liệu?

| So sánh | Chênh TP | Chênh Recall (điểm %) | Chênh F1 (điểm %) |
|---|---:|---:|---:|
| R1 - AST | +8 | +9.20 | +4.88 |
| R2 - AST | 0 | 0 | 0 |
| R3 - AST | 0 | 0 | 0 |
| Full - No_R1 | +9 | +10.34 | +5.45 |
| Full - No_R2 | +14 | +16.09 | +8.75 |
| Full - No_R3 | +1 | +1.15 | +0.58 |

Các chênh lệch FP/FPR đều 0 trong 6 đối chiếu trên. R1 có cải thiện rõ khi chạy độc lập; R2 và R3 đơn lẻ không tăng tổng Recall/F1. Full thiếu R2 kém cả AST gốc (F1 giảm 3.30 điểm %); No_R2 dùng ngưỡng riêng cao hơn AST nên không quy mọi chênh lệch cho riêng rule. Ví dụ P-25b772ea7a640209f16b551d: AST và No_R2 cùng score 0.970845, nhưng threshold AST thấp hơn nên TP còn No_R2 FN; Full và R2 đưa TED về 0. Chênh lệch ablation đo toàn cấu hình cộng ngưỡng đã khóa, không cô lập hiệu ứng nhân quả thuần túy. Không sửa threshold sau test.

| Method | R1 (37 cặp) | R2 (21 cặp) | R3 (37 cặp) |
|---|---:|---:|---:|
| AST | 28/37 | 21/21 | 36/37 |
| R1 | 36/37 | 21/21 | 36/37 |
| R2 | 28/37 | 21/21 | 36/37 |
| R3 | 28/37 | 21/21 | 36/37 |
| Full | 37/37 | 21/21 | 37/37 |
| No_R1 | 28/37 | 21/21 | 36/37 |
| No_R2 | 35/37 | 7/21 | 35/37 |
| No_R3 | 36/37 | 21/21 | 36/37 |
| JPlag | 31/37 | 18/21 | 25/37 |

![Recall từng nhóm](../results/figures/rule_recall.svg)

Cặp tổ hợp được tính vào mỗi nhóm tương ứng, tổng số mẫu nhóm không bằng 87. Recall trên nhóm R1 của Full so AST tăng từ 75.68% lên 100%; nhóm R2 baseline đã đạt trần; nhóm R3 tăng từ 97.30% lên 100%. Nguồn gốc và hard negatives: 170 cặp tổng hợp (83 dương, 87 âm), 4 cặp dương CPython, không có cặp âm CPython. AST/Full/JPlag nhận diện lần lượt 76/83, 83/83, 73/83 dương tổng hợp và 2/4, 4/4, 0/4 dương CPython. Không tính FPR cho stratum CPython (mẫu số 0); không coi bốn mẫu là đại diện. JPlag FP 31/37 hard negatives và 19/50 âm còn lại; cả tám AST không FP. Hardness là heuristic histogram chứ không phải TED. Xem [phân tích lỗi](PHAN_TICH_LOI.md) và results/error_cases.json: ví dụ có ID, nhãn, điểm, threshold và witness; Full không có lỗi quan sát được, không tạo lỗi giả.

## 4. RQ3 — Chất lượng và chi phí

**RQ3:** Việc chuẩn hóa AST ảnh hưởng như thế nào đến thời gian xử lý và chất lượng nhận diện so với AST gốc và JPlag trong cùng điều kiện thực nghiệm?

Trên 174 cặp chung, Full so JPlag tăng Recall 16.09 điểm %, F1 30.48 điểm %, Precision 40.65 điểm %, giảm FPR 57.47 điểm %. Đây chỉ là đối chiếu JPlag 4.3.0/min-tokens=3 đã cố định trên corpus này, không kết luận ưu thế mọi cấu hình JPlag hay mọi loại clone.

**Timing:** máy Windows 10 AMD64, Xeon E3-1230 v3 3.30 GHz, 4 lõi/8 luồng, RAM vật lý 34,308,403,200 bytes. Chọn 9 cặp bằng thứ tự tổng số nút biểu diễn AST gốc và pair ID (3 nhóm theo rank, lấy đầu/giữa/cuối mỗi nhóm); không chọn theo score/nhãn. Một warmup mỗi cặp/phương án, 3 lượt đo, thứ tự AST/Full luân phiên, chạy tuần tự, không cache, không chạy đồng thời thí nghiệm khác; tải hệ điều hành không kiểm soát. 54 lượt đo, toàn bộ TED và score khớp kết quả chính thức. Phân đoạn parse bao gồm kiểm tra compile, normalize Full gồm kiểm tra compile lại, tree là chuyển cây, APTED gồm kiểm tra kích thước; tổng không gồm IO/JVM.

| Nhóm cỡ cây gốc (tổng 2 cây) | AST median (ms) | Full median (ms) | AST SD (ms) | Full SD (ms) |
|---|---:|---:|---:|---:|
| Small (192–272) | 322.408 | 309.928 | 122.802 | 90.941 |
| Medium (272–344) | 517.200 | 474.671 | 129.882 | 187.780 |
| Large (344–380) | 802.277 | 754.497 | 94.717 | 115.620 |
| Toàn bộ mẫu (27 lượt/phương án) | 517.200 | 474.671 | 238.465 | 251.285 |

| Công đoạn | AST median (ms) | Full median (ms) |
|---|---:|---:|
| Parse | 0.3508 | 0.3514 |
| Normalize | 0.0004 (no-op) | 2.1539 |
| Tree | 0.3736 | 0.3376 |
| APTED | 516.4862 | 471.9755 |
| Total | 517.1995 | 474.6707 |

![Timing theo cỡ cây](../results/figures/timing_by_size.svg)

Các trung vị thành phần không nhất thiết cộng bằng trung vị tổng. Trung vị tổng Full thấp hơn AST trong từng nhóm đã đo, dù có thêm chi phí normalize; APTED chiếm phần lớn thời gian. SD giữa các phép đo gồm biến thiên giữa cặp và giữa lần đo, không phải khoảng tin cậy. Mẫu nhỏ, kết quả không khẳng định luôn nhanh hơn, không suy ra độ phức tạp thuật toán từ ba nhóm. Cỡ cây là cỡ biểu diễn có field/scalar, không phải số AST node thô.

Lượt test chính thức AST (8 config) wall=71.722 s, 4 worker, 376 lần APTED thật + 1016 cache hits = 1392 điểm; JPlag wall=58.657 s, 119 bài nộp, 7021 so khớp all-pairs, trích 174 cặp; gồm JVM/parse/report, field execution_time của tool 231 ms. Hai scope không đồng nhất, không chia wall cho 174 để tuyên bố tốc độ đối chứng. RQ3 trả lời đầy đủ về chất lượng trên cặp chung và chi phí AST theo kích thước; so sánh tốc độ trực tiếp với JPlag vẫn là giới hạn chưa giải quyết do phép đo khác phạm vi.

## 5. Giới hạn khoa học và nghiệm thu

- Dữ liệu chủ yếu được sinh từ các recipe AI hỗ trợ và biến thể R1–R3 có guard; 6 gia đình test, cặp dùng chung hàm, không độc lập thống kê. Kết quả có thể dễ hơn mã thật; không báo khoảng tin cậy giả hoặc tuyên bố ý nghĩa thống kê.
- Nhãn dương theo provenance và finite behavior test, âm theo contract/witness; không loại trừ mọi clone từng phần. Chưa có rà soát nhãn độc lập bởi ba thành viên; cần làm trước công bố. CPython ít và thiếu âm trong test.
- Các scope ngoài rules-v1, đổi tên/literal, introspection, generator, async, cây vượt giới hạn chưa được nghiên cứu tổng quát. Không dùng công cụ để kết luận đạo văn.
- JPlag một phiên bản/thiết lập, không tối ưu min-tokens theo test. Kết quả Full=100% trong corpus không bảo đảm hoàn hảo ngoài corpus. Mọi nghiên cứu mở rộng cần dataset/split/lock mới, không ghi đè kết quả M5.
- M5 đã chạy một lượt test chính thức; M4 có kiểm chứng tái lập hai lượt validation, M5 có kiểm tra hash và 54 lượt đo uncached đối chiếu điểm, **chưa tái chạy toàn bộ holdout**. Không giả nhận đã chạy lại test toàn bộ, hay có nghiệm thu hành chính/GVHD.

## 6. Tệp và lệnh thực tế

- results/official_results.json: kết quả chính thức, lock, metadata, từng pair/method và metrics/strata.
- results/ablation.csv, ablation_contrasts.csv, error_cases.json; timing.csv, timing_summary.csv, timing_metadata.json.
- results/figures/test_metrics.svg, rule_recall.svg, timing_by_size.svg: tạo từ JSON/CSV bằng experiments/plot_official.py, không nhập tay.
- Code: experiments/run_official.py, analyze_official.py, benchmark_timing.py, plot_official.py. Python tests: 124/124 PASS (117 trước M5 + 5 runner + 2 timing). Streamlit bare-mode warnings không làm fail test.

Các lệnh đã chạy từ thư mục dự án (PowerShell, .venv):

```powershell
.\.venv\Scripts\python.exe -m experiments.run_official
.\.venv\Scripts\python.exe -m experiments.analyze_official ablation
.\.venv\Scripts\python.exe -m experiments.analyze_official errors
.\.venv\Scripts\python.exe -m experiments.benchmark_timing
.\.venv\Scripts\python.exe -m experiments.plot_official
.\.venv\Scripts\python.exe -m unittest discover -s tests -q
```

Không chạy lại các lệnh sinh kết quả lên tệp đã có: runner, phân tích và timing từ chối ghi đè; dùng bản sao repo sạch có lock/JAR đúng nếu cần tái lập. M5 bàn giao kỹ thuật nội bộ; M6 sẽ hoàn thiện hồ sơ, hướng dẫn môi trường sạch và nhóm tự demo/giải thích, chưa thể xác nhận thay thành viên.
