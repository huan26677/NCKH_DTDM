# MỤC TIÊU 5 — M4: Thực nghiệm sơ bộ, đối chứng JPlag và chọn ngưỡng validation

**Đây là tài liệu kế hoạch M4, không phải báo cáo thực nghiệm đã chạy.** Giữ nguyên đúng 5 công việc M4 trong `tracking/roadmap.json`; không tạo công việc nhỏ lẻ, không viết mã thực nghiệm hoặc đánh dấu `done` trong lượt lập kế hoạch.

- **Hạn mục tiêu:** 31/03/2027 (theo roadmap, có thể chịu ảnh hưởng từ các mốc trước).
- **Đầu vào bắt buộc:** bộ quy tắc R1–R3 đã qua M2-06, bộ dữ liệu/split chống rò rỉ M3-05, và demo Streamlit M3-06 cho cổng chạy thử toàn tuyến. M4-01 phụ thuộc M2-06 + M3-05; M4-02 phụ thuộc M3-05; M4-03 phụ thuộc M4-01 + M4-02; M4-04 phụ thuộc M4-03; M4-05 phụ thuộc M4-04 + M3-06.
- **Đầu ra cuối:** pipeline đánh giá **8 cấu hình AST + 1 đối chứng JPlag**, đo Precision/Recall/F1/FPR và thời gian, chọn ngưỡng bằng **validation**, chạy thử có thể tái lập và khóa cấu hình trước khi đụng đến **test** của M5.
- **Trạng thái được kiểm tra khi lập tài liệu (20/11/2026):** M4 = **0/5**, M3 = 0/6, M2 = 0/6; M0-06 còn bị chặn bởi phản hồi GVHD. **16/16 kiểm thử hiện hữu** chỉ là các kiểm thử nền/parser/tracker, **không** phải kiểm thử M4.
- **Nguồn tiến độ chính thức:** `python scripts/progress.py status`, `TIEN_DO.md` và `tracking/state.json` — không cập nhật từ checkbox trong tài liệu kế hoạch này.

## 1. Hoàn thành M4, nhóm có thể LÀM ĐƯỢC GÌ?

1. Chạy **một quy trình thực nghiệm** trên các cặp hàm đã được chia tập và gán nhãn: so sánh kết quả giữa AST gốc, các chế độ R1–R3 và JPlag.
2. Có bảng **điểm đầu ra thực tế** cho từng cặp, từng chế độ; ghi ID cặp, nhãn thật, split, quy tắc áp dụng, phiên bản/cấu hình, thời gian và tình trạng chạy thành công/thất bại. Không bịa dữ liệu.
3. Từ các điểm và ngưỡng tương ứng, tính **TP, FP, FN, TN, Precision, Recall, F1, FPR** với kiểm thử công thức; kiểm tra Recall riêng theo các nhóm biến đổi R1, R2, R3.
4. Dùng **tập validation** để chốt cách chọn ngưỡng và cấu hình thực nghiệm, không dùng nhãn test. Các ngưỡng có thể khác nhau theo phương pháp vì điểm APTED và JPlag không chung thang đo.
5. Chạy lại thí nghiệm sơ bộ với cùng split, seed, phiên bản thư viện và cấu hình để thu được số liệu/định dạng nhất quán; ghi những trường hợp **không thể so công bằng** (đặc biệt ca quá ngắn hoặc không được JPlag xử lý).

**Chưa thuộc M4:** công bố kết quả kiểm thử chính thức trên tập test, phân tích tác động cuối cùng của từng quy tắc và kết luận hiệu quả nghiên cứu. Chúng thuộc M5. M4 chưa được phép điều chỉnh ngưỡng dựa vào kết quả test.

## 2. Chín phương án đánh giá phải có

Trong M4 có **8 cấu hình dùng AST/APTED** và **1 phương pháp đối chứng JPlag**:

| Mã thí nghiệm | Bật R1 | Bật R2 | Bật R3 | Vai trò |
|---|:---:|:---:|:---:|---|
| **AST** | — | — | — | Baseline AST gốc, không chuẩn hóa |
| **R1** | ✓ | — | — | Đo quy tắc R1 độc lập |
| **R2** | — | ✓ | — | Đo quy tắc R2 độc lập |
| **R3** | — | — | ✓ | Đo quy tắc R3 độc lập |
| **Full** | ✓ | ✓ | ✓ | Tổ hợp đầy đủ R1+R2+R3 |
| **Không R1** | — | ✓ | ✓ | Ablation: đóng góp của R1 |
| **Không R2** | ✓ | — | ✓ | Ablation: đóng góp của R2 |
| **Không R3** | ✓ | ✓ | — | Ablation: đóng góp của R3 |
| **JPlag** | Không dùng | Không dùng | Không dùng | Đối chứng độc lập, cùng tập cặp khi có thể |

**Tính công bằng:** 8 cấu hình AST phải dùng **cùng nhãn nút, chi phí chỉnh sửa cây APTED, cách chuyển khoảng cách thành điểm**, cùng dữ liệu và cùng quy trình chọn ngưỡng; chỉ khác cách bật/tắt R1–R3. JPlag có bộ xử lý và thang điểm riêng nên **không so sánh số điểm thô như thể chúng tương đương**; chỉ so các chỉ số phân loại trên những cặp được xác định là có thể đánh giá và báo rõ số ca bị loại.

## 3. Phân rã chính xác 5 task M4 — chỉ ghi done khi có bằng chứng thật

| ID | Công việc / người dẫn dắt | Sản phẩm | **Điều kiện đánh dấu `done`** |
|---|---|---|---|
| **M4-01** | Chạy 8 biến thể AST — **Huân + AI** | `experiments/run_ast_variants.py` | Có lệnh chạy được trên danh sách cặp validation từ M3-05; đủ đúng **8 chế độ AST**, không dùng nhãn để tính điểm; mỗi chế độ trả kết quả/điểm và log theo ID cặp; cùng quy ước APTED, chỉ thay đổi tập R bật. Có trường hợp test cho cấu hình không chuẩn hóa khớp baseline M1. |
| **M4-02** | Tích hợp JPlag — **Huân + AI** | `experiments/run_jplag.py` | Kiểm tra Java/JPlag thực tế, ghi phiên bản và cấu hình; đóng gói hai hàm thành các bài nộp riêng theo định dạng công cụ chấp nhận; chạy thử thật trên ca phù hợp; log **đủ điều kiện / không đủ điều kiện / lỗi**, không tự điền kết quả khi JPlag không thể xử lý; xác định tập cặp chung có thể so sánh. |
| **M4-03** | Tính metrics có kiểm thử — **Tín + AI** | `experiments/metrics.py`, `tests/test_metrics.py` | Có confusion matrix **TP, FP, FN, TN** và các công thức Precision, Recall, F1, FPR đúng; có test mẫu số 0, dự đoán toàn dương/toàn âm, nhãn sai và nhóm R1–R3; đo thời gian sơ bộ theo thống nhất phạm vi; thống kê số cặp hợp lệ, không hợp lệ và kết quả theo nhóm biến đổi. |
| **M4-04** | Chọn và khóa ngưỡng trên validation — **Tín + AI** | `experiments/select_thresholds.py` | Có quy tắc chọn ngưỡng rõ, nhất quán (ví dụ tối ưu F1 trên validation và quy tắc phá hòa cố định, nếu nhóm chấp thuận); chọn ngưỡng **riêng cho từng phương pháp/cấu hình cần đánh giá**; lưu giá trị/nguyên tắc, ID dữ liệu và seed; không truy cập hay tối ưu theo nhãn test; thử lại thu cùng ngưỡng. |
| **M4-05** | Chạy thử toàn tuyến, tái lập và chốt phương án — **Cả nhóm + AI** | `docs/KET_QUA_SO_BO.md` | Chạy được pipeline trên validation, ghi **lệnh thực chạy, số cặp, phân bố nhãn, chế độ, phiên bản, seed, thời gian, điểm/chỉ số và lỗi**; báo riêng độ bao phủ JPlag, kiểm tra kết quả ổn định qua chạy lại; ghi ngưỡng và cấu hình **đóng băng trước M5**, có checklist vấn đề còn tồn tại. M3-06 đã xong theo dependency roadmap. |

**Không tách thêm công việc chỉ để tăng tỷ lệ tiến độ.** Kiểm thử, ghi log, xử lý lỗi và viết tài liệu là **điều kiện nghiệm thu** của ID tương ứng.

## 4. Chỉ số bắt buộc và cách hiểu

Với **cặp dương** là clone theo nhãn đề tài và **cặp âm** là không-clone theo nhãn đã rà soát:

- **TP:** cặp dương được dự đoán dương.
- **FP:** cặp âm bị dự đoán dương.
- **FN:** cặp dương bị dự đoán âm.
- **TN:** cặp âm được dự đoán âm.

\[
Precision=\frac{TP}{TP+FP},\quad Recall=\frac{TP}{TP+FN}
\]

\[
F1=\frac{2PR}{P+R},\quad FPR=\frac{FP}{FP+TN}
\]

**Điều kiện nghiệm thu M4-03:** hàm tính metrics phải ghi rõ chính sách xử lý **mẫu số bằng 0** (trả giá trị xác định hoặc báo không xác định, không chia cho 0/bịa kết quả); có test công thức và confusion matrix. Báo Recall theo **nhóm cặp biến đổi R1/R2/R3**, không phải chia tùy ý theo kết quả dự đoán. Khi cần so sánh công bằng, báo rõ metrics trên **tập cặp chung được các phương pháp xử lý** và metrics/tỷ lệ bao phủ riêng, tránh giấu cặp JPlag thất bại.

**Thời gian sơ bộ:** định nghĩa điểm bắt đầu/kết thúc và cấu hình máy cho từng lần chạy, phân biệt thời gian khởi động công cụ với thời gian thuật toán khi có thể. Phép đo phân đoạn parse/normalize/APTED và phân tích hiệu năng chính thức thuộc M5-04.

## 5. Đảm bảo không rò rỉ dữ liệu và không chọn ngưỡng bằng test

1. Dùng dữ liệu do M3-05 bàn giao: cùng phiên bản manifest và cách chia theo `source_family_id`, các cặp hai nhãn đã kiểm chứng.
2. **Train:** dùng trong phát triển, thử quy trình và kiểm tra kỹ thuật nếu cần. **Validation:** dùng để đánh giá sơ bộ và lựa chọn ngưỡng/cấu hình. **Test:** giữ độc lập tới M5-01, không dùng nhãn để đổi ngưỡng, chọn công thức, chọn quy tắc hay sắp xếp phương pháp.
3. Các thuật toán so cặp không được dùng nhãn thật để tính điểm tương đồng; nhãn chỉ đưa vào bước đánh giá sau khi có điểm.
4. Nếu có cặp không chạy được với JPlag: ghi ID, lý do, số lượng và ảnh hưởng tới mẫu đánh giá; **không được tự coi là TN, dự đoán âm hay điểm 0**.
5. Khóa **ngưỡng, cấu hình, phiên bản, seed, định danh/số băm dữ liệu và Git commit** trước khi bước sang tập test. Các điều chỉnh sau khi mở tập test phải được báo rõ là thay đổi thiết kế, không coi là kết quả test độc lập ban đầu.

## 6. Kiểm chứng trực quan cuối M4 (số liệu chỉ minh họa dạng bảng)

Pipeline cần tạo được bảng tương tự sau — các ô dưới đây là **tên trường cần thu**, không phải số liệu đo thật:

| Chế độ | Số cặp hợp lệ | Precision | Recall | F1 | FPR | Thời gian |
|---|---|---|---|---|---|---|
| AST gốc | Đo thực tế | Đo | Đo | Đo | Đo | Đo |
| R1 / R2 / R3 | Đo thực tế từng chế độ | Đo | Đo | Đo | Đo | Đo |
| Full | Đo thực tế | Đo | Đo | Đo | Đo | Đo |
| Không R1 / R2 / R3 | Đo thực tế từng chế độ | Đo | Đo | Đo | Đo | Đo |
| JPlag | Đo số được xử lý / loại | Đo khi đủ điều kiện | Đo | Đo | Đo | Đo |

**Ví dụ test metrics đơn vị (giả định, không phải kết quả nghiên cứu):** TP=8, FP=2, FN=2, TN=8 thì Precision=0,8; Recall=0,8; F1=0,8; FPR=0,2. Các test phải xác minh đúng các phép tính; riêng FPR không được nhầm thành FP/(FP+FN).

Các lệnh sau là **quy ước dự kiến**, sẽ phải dùng đúng đối số thật khi viết CLI; hiện **chưa có các file thí nghiệm M4**:

```powershell
# Sau khi tạo chương trình M4, xem -h/README để chạy đúng trên validation:
python experiments/run_ast_variants.py --help
python experiments/run_jplag.py --help
python experiments/select_thresholds.py --help
python -m unittest discover -s tests -v
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
```

Không đưa các lệnh trên vào bằng chứng `done` khi tệp chưa tồn tại hoặc chưa chạy đạt.

## 7. Cổng nghiệm thu M4 — Definition of Done

- [ ] M2-06 và M3-05 đã hoàn thành đúng phụ thuộc, và các tệp dữ liệu, bộ chuẩn hóa thật chạy được.
- [ ] **M4-01:** đủ 8 chế độ AST chạy cùng cặp/nhãn/split, cùng biểu diễn/chi phí APTED, có điểm/log từng cặp và test baseline.
- [ ] **M4-02:** JPlag tích hợp và có log phiên bản, điều kiện đầu vào, các ca chạy được/không chạy được; không thay số liệu thiếu bằng giá trị bịa.
- [ ] **M4-03:** Precision, Recall, F1, FPR, confusion matrix và thời gian có test công thức, xử lý trường hợp biên và thống kê số cặp được đánh giá.
- [ ] **M4-04:** ngưỡng/cấu hình được chọn chỉ trên validation bằng quy tắc rõ ràng, có giá trị khóa và bằng chứng không dùng test.
- [ ] **M4-05:** thí nghiệm sơ bộ toàn tuyến đã chạy và tái lập được; có log/metadata, checklist hạn chế, M3-06 đã hoàn thành theo phụ thuộc.
- [ ] **5/5 task** đã được đánh dấu `done` với bằng chứng, sản phẩm bắt buộc tồn tại và nhóm đã rà soát thực tế.
- [ ] `python scripts/progress.py gate` xác nhận đủ cổng M4; chỉ khi đó mới `python scripts/progress.py seal M4 --evidence "..."` với biên bản nghiệm thu có thật.

**Không nghiệm thu M4** chỉ vì chạy được một số phương án, có bảng mẫu, hoặc đạt F1 cao trên validation. Cổng bắt buộc là **tính công bằng, đầy đủ phương án, ngưỡng khóa trước test, và kết quả tái lập được**.

## 8. Bàn giao kế hoạch, chưa thay tiến độ

Lượt này chỉ tạo tài liệu chi tiết M4. Giữ nguyên `tracking/roadmap.json`, `tracking/state.json`, `TIEN_DO.md`, không triển khai thí nghiệm, không mở hay đánh dấu công việc M4. Khi người dùng nói **"kế hoạch tiếp"**, phân rã **M5 — Thực nghiệm chính thức và phân tích kết quả**, với cùng cấu trúc *kết quả làm được, phân rã công việc, điều kiện done, kiểm chứng, cổng nghiệm thu*.
