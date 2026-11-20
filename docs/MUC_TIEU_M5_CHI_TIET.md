# MỤC TIÊU 6 — M5: Thực nghiệm chính thức và phân tích kết quả

**Đây là tài liệu phân rã kế hoạch, không phải báo cáo kết quả đã thực hiện.** Chỉ phân rã đúng 5 ID M5 trong `tracking/roadmap.json`. Trong lượt "kế hoạch tiếp" này không chạy tập test, không viết code thí nghiệm, không đổi `tracking/state.json`, và không đánh dấu ID nào hoàn thành.

- **Hạn mục tiêu:** 30/04/2027 (mục tiêu dự kiến theo roadmap).
- **Phụ thuộc:** `M5-01` chỉ bắt đầu khi `M4-05` đã `done`; các task tiếp theo theo đúng quan hệ phụ thuộc của roadmap.
- **Đầu vào:** dataset với split không rò rỉ từ M3, 8 cấu hình AST + JPlag, phép đo đã kiểm thử và ngưỡng/config đã được chốt **bằng validation** từ M4.
- **Đầu ra chính:** số liệu **test độc lập**, bảng ablation, phân tích lỗi FP/FN, thời gian xử lý theo kích thước cây, biểu đồ và thảo luận RQ1–RQ3.
- **Trạng thái kiểm tra tại thời điểm lập kế hoạch (20/11/2026):** M5 = **0/5**, M4 = **0/5**, chưa có kết quả M5. Bộ 16/16 test hiện tại là parser/tracker, không phải bằng chứng thực nghiệm.
- **Nguồn trạng thái duy nhất:** `TIEN_DO.md`, `tracking/state.json` qua `python scripts/progress.py status`; checkbox trong đây chỉ là điều kiện tương lai.

## 1. M5 xong thì nhóm THỰC SỰ LÀM ĐƯỢC GÌ?

1. Cung cấp một kết quả đánh giá **chính thức trên test chưa dùng để chọn ngưỡng**, với đủ Precision, Recall, F1, FPR và số cặp đánh giá thực tế của từng phương án.
2. Trả lời câu hỏi **quy tắc R1, R2, R3 đóng góp ra sao**, thông qua đối chiếu từng R độc lập, Full và Full thiếu từng R; nếu kết quả giảm hoặc không thay đổi phải ghi đúng sự thật.
3. Giải thích bằng ví dụ có mã cặp/nhãn về **dự đoán nhầm (FP)** và **bỏ sót (FN)**, nêu giới hạn của chuẩn hóa AST và dữ liệu.
4. Đo và trình bày thời gian parse, normalize, APTED trên cây có kích thước khác nhau, có lặp đo và mô tả điều kiện máy.
5. Có bảng/biểu đồ/nhận định **truy ngược được về dữ liệu, ngưỡng, seed, phiên bản công cụ và Git commit**; đủ nền tảng để viết phần thực nghiệm của báo cáo tổng kết M6.

**Không phải mục tiêu:** khiến tất cả chỉ số tăng, sửa kết quả test cho đẹp, bổ sung một thuật toán ngoài R1–R3, hay viết báo cáo 4 chương/slide cuối cùng (thuộc M6).

## 2. Nguyên tắc bảo vệ kết quả nghiên cứu trước khi mở tập test

- **Khóa trước:** mã nguồn và commit, cách gán nhãn AST, chi phí APTED, thang điểm, các phiên bản phụ thuộc, 9 phương án, ngưỡng từng phương án, split và seed; lưu biên bản/chứng cứ khóa từ M4.
- **Chạy tập test độc lập:** chỉ sau khi pipeline đã chốt trên train/validation. Không xem nhãn test để chọn quy tắc, ngưỡng, công thức hoặc loại bỏ ca bất lợi.
- **Báo đủ mẫu:** thống kê TP/FP/FN/TN, số cặp dương/âm, số được xử lý, số thất bại/không đủ điều kiện và nguyên nhân. JPlag không trả điểm thì không gán 0 hoặc tự coi là TN.
- **Đối chiếu công bằng:** báo kết quả trên cặp chung được các phương pháp đánh giá khi cần so trực tiếp, bên cạnh độ bao phủ/hiệu quả trên tập có thể xử lý riêng; không giấu tỷ lệ ca thiếu.
- **Tái lập không phải tái tối ưu:** được chạy lại cùng phiên bản/dữ liệu/cấu hình để kiểm chứng, **không** dùng kết quả test để tinh chỉnh ngược. Nếu phát hiện lỗi ảnh hưởng tới tính hợp lệ, ghi sự cố và phạm vi ảnh hưởng; phân biệt rõ kết quả ban đầu với lần chạy sửa lỗi, không âm thầm ghi đè.
- **Không bịa số liệu:** mọi giá trị công bố đều phải truy lại được tới tệp/kết quả chạy thật; trường hợp không xác định phải ghi rõ.

## 3. Phân rã chính xác 5 công việc M5 và điều kiện được đánh dấu done

| ID | Công việc / người phụ trách | Sản phẩm theo roadmap | Chỉ được đánh dấu `done` khi… |
|---|---|---|---|
| **M5-01** | Khóa pipeline và chạy test chính thức — **Cả nhóm + AI** | `results/official_results.json` | M4-05 `done`; có bằng chứng khóa ngưỡng/cấu hình trước test; pipeline đánh giá trên **test độc lập** bằng số liệu thật; lưu ID/hash dữ liệu, seed, Python/APTED/JPlag, Git revision, phiên bản cấu hình/ngưỡng, số cặp, số thất bại và confusion matrix/metrics; không dùng test để thay ngưỡng. |
| **M5-02** | Ablation và Recall theo quy tắc — **Tín + AI** | `results/ablation.csv` | Có bảng AST gốc, R1, R2, R3, Full, không R1, không R2, không R3, JPlag từ cùng kết quả test; đối chiếu **Full với Full bỏ mỗi R** và từng R với baseline; Recall theo nhóm biến đổi và số cặp trong nhóm; xử lý trường hợp nhóm không đủ mẫu; kết luận dựa trên chênh lệch đo được, kể cả âm/0. |
| **M5-03** | Phân tích FP/FN và ngoại lệ — **Thông + AI** | `docs/PHAN_TICH_LOI.md` | Trích ID cặp minh họa FP/FN từ kết quả test thật, nêu nhãn/dự đoán/phương pháp, mô tả vì sao hệ thống nhầm hoặc bỏ sót và đánh giá giới hạn của biểu diễn AST/R1–R3; nếu nghi ngờ nhãn sai thì ghi lại để rà soát khoa học, không âm thầm đổi nhãn để tối ưu. |
| **M5-04** | Thời gian parse/normalize/APTED — **Huân + AI** | `results/timing.csv` | Đo **nhiều lần** trên môi trường được ghi rõ; có kích thước AST và thời gian từng phân đoạn parse/normalize/APTED, số lần lặp, thống kê trung tâm và biến thiên; ghi cấu hình máy/Python/thư viện, phương pháp làm nóng và điều kiện chạy; không suy diễn hơn/thua từ một mẫu hoặc máy khác nhau. |
| **M5-05** | Biểu đồ và thảo luận kết quả — **Cả nhóm + AI** | `docs/THAO_LUAN_KET_QUA.md` | M5-02/03/04 đã `done`; có bảng/biểu đồ truy về kết quả/CSV, phân tích Precision/Recall/F1/FPR, ablation, FP/FN, thời gian; thảo luận theo **RQ1–RQ3 khi chúng được chốt ở M0-05/M2-01**; ghi giới hạn dataset, JPlag coverage, tính đúng đắn và kết quả bất lợi, không khẳng định hơn đối chứng nếu số liệu không chứng minh. |

**Không lập thêm task nhỏ.** Các ca kiểm thử, kiểm tra chất lượng và lưu metadata là điều kiện nghiệm thu của năm ID này.

## 4. Thứ tự thực hiện và điểm chặn

1. **M5-01:** kiểm tra M4-05 và bản khóa cấu hình từ M4, xác định đúng tệp test độc lập; chạy một chiến dịch test chính thức và lưu dữ liệu gốc không ghi đè. Nếu thiếu/nghi vấn data leakage, **dừng** và ghi vấn đề thay vì tạo số liệu giả.
2. **M5-02, M5-03, M5-04:** đều phụ thuộc M5-01, có thể thực hiện theo nội dung độc lập, nhưng tracker hiện chỉ cho **một ID `doing`** mỗi lần để tránh dở dang; mỗi ID được hoàn tất trọn vẹn và ghi bằng chứng trước khi chuyển tiếp.
3. **M5-05:** tổng hợp kết quả từ ba ID trên, trả lời các câu hỏi nghiên cứu và ghi rõ giới hạn.
4. **Nghiệm thu:** cả 5/5 ID `done`, kiểm tra `progress gate` và chỉ khi đã thật sự đủ điều kiện mới xác nhận `progress seal M5 --evidence "..."`.

Trường hợp cần sửa phương pháp khi đã xem kết quả test: không tối ưu thầm trên test. Ghi phiên bản, lý do, tình trạng mất tính độc lập và xin ý kiến hướng xử lý của nhóm/GVHD trước khi công bố.

## 5. Kiểu kết quả bắt buộc khi nghiệm thu (chưa có số liệu thật)

### A. Bảng test chính thức

| Phương án | Số cặp đánh giá | Precision | Recall | F1 | FPR | Thời gian |
|---|---|---|---|---|---|---|
| AST gốc | Đo | Đo | Đo | Đo | Đo | Đo |
| R1 / R2 / R3 | Đo riêng từng chế độ | Đo | Đo | Đo | Đo | Đo |
| Full | Đo | Đo | Đo | Đo | Đo | Đo |
| Không R1 / R2 / R3 | Đo riêng từng chế độ | Đo | Đo | Đo | Đo | Đo |
| JPlag | Đo số xử lý / không xử lý | Đo khi đủ điều kiện | Đo | Đo | Đo | Đo |

**Lưu ý:** không nhập số giả. Bảng chỉ là danh mục trường phải thu.

### B. Ablation

- Đóng góp theo R1: so **Full** với **Không R1** trên cùng tập cặp, cùng quy trình và ngưỡng đã khóa.
- Đóng góp theo R2: so **Full** với **Không R2**.
- Đóng góp theo R3: so **Full** với **Không R3**.
- So độc lập R1, R2, R3 với AST gốc và ghi Recall các cặp thuộc từng nhóm biến đổi. Nếu nhóm không có cặp đủ điều kiện, báo không xác định thay vì chia cho 0.
- Đây là **ảnh hưởng đo được trong bộ dữ liệu và thiết kế thí nghiệm này**, không tự suy rộng thành bằng chứng mọi chương trình Python.

### C. Báo cáo lỗi và thời gian

- **FP:** hệ thống báo trùng nhưng nhãn gốc là âm; nêu đoạn cấu trúc làm AST giống nhau sai lệch hoặc giới hạn cách gán nhãn nếu có.
- **FN:** nhãn là dương nhưng mô hình không phát hiện; nêu biến đổi điều khiển/biểu diễn không được chuẩn hóa, ngưỡng hoặc các giới hạn cấu trúc.
- **Timing:** thời gian parse, normalize và APTED theo số nút AST, các lần lặp đo, điều kiện máy, độ biến thiên. Không so trực tiếp thời gian của cấu hình máy hoặc bộ cặp khác nhau.

## 6. Lệnh kiểm tra sẽ dùng khi triển khai (không chạy test M5 bây giờ)

```powershell
# Sau khi M4 đã đủ nghiệm thu và có kết quả M5 thật:
python -m unittest discover -s tests -v
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
```

Lệnh đánh giá test chính thức sẽ được ghi theo **CLI thật của pipeline M4**, không tự đặt một câu lệnh chưa tồn tại rồi coi như đã chạy. Các phép đo/biểu đồ phải lưu đối tượng nguồn thực tế để nhóm tái hiện.

## 7. Cổng nghiệm thu M5 — Definition of Done

- [ ] **M4-05** đã hoàn thành và cấu hình, ngưỡng, phiên bản dữ liệu được khóa trước khi mở tập test.
- [ ] **M5-01** đã chạy test độc lập bằng pipeline thật; ghi metadata, nhãn/số cặp/độ bao phủ và kết quả đầy đủ; không chỉnh ngưỡng theo test.
- [ ] **M5-02** có bảng 8 cấu hình AST + JPlag, ablation và Recall từng quy tắc dựa trên số liệu đo, không ép kết quả phải tăng.
- [ ] **M5-03** có trường hợp FP/FN minh họa từ dữ liệu thật, phân tích nguyên nhân và giới hạn.
- [ ] **M5-04** có phép đo thời gian phân đoạn với số lần lặp, cấu hình máy, kích thước cây và độ biến thiên.
- [ ] **M5-05** có các biểu đồ/bảng truy về dữ liệu gốc và thảo luận RQ1–RQ3 trung thực.
- [ ] **5/5 task** M5 đều `done` với bằng chứng và nhóm đã đối chiếu kết quả.
- [ ] Kiểm tra đủ cổng trong roadmap và dùng `seal M5` với biên bản kiểm chứng sau khi tất cả điều kiện đạt.

**Không nghiệm thu M5** chỉ vì đã có biểu đồ đẹp hoặc một số F1 cao. M5 chỉ hoàn thành khi số liệu là **kết quả thật, không bị rò rỉ và có thể tái lập, giải thích được**.

## 8. Bàn giao kế hoạch

Chỉ lập kế hoạch M5, giữ nguyên 40 task và trạng thái chính thức. Khi người dùng nói **"kế hoạch tiếp"**, tiếp tục phân rã **M6 — Hoàn thiện sản phẩm, báo cáo, slide và nghiệm thu cuối cùng** theo cùng cách. Nếu người dùng yêu cầu **"triển khai M5"**, trước tiên phải kiểm tra phụ thuộc, tránh mở tập test trước khi khóa cấu hình và hoàn thành M4.
