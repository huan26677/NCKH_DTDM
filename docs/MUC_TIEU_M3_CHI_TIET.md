# MỤC TIÊU 4 — M3: Bộ dữ liệu có nhãn và giao diện Streamlit

**Tài liệu lập kế hoạch, không phải kết quả triển khai.** Chỉ phân rã 6 ID M3 đang có trong roadmap; không tạo dữ liệu, viết ứng dụng hoặc sửa `tracking/state.json` ở lượt lập kế hoạch. Khi người dùng nói **"kế hoạch tiếp"**, chuyển sang phân rã M4. Khi người dùng nói **"triển khai M3"**, thực hiện các ID đã đủ phụ thuộc và nghiệm thu theo tracker.

- **Hạn mục tiêu:** 28/02/2027 (theo roadmap; phụ thuộc GVHD và việc hoàn thành M2).
- **Đầu vào:** đặc tả bài toán (M0-05), bộ chuẩn hóa R1–R3 có kiểm thử (M2-06), baseline AST/APTED (M1-05), cấu hình quy tắc (M2-05).
- **Đầu ra cuối:** **120–180 hàm Python gốc**, **ít nhất 250 cặp dương và 250 cặp âm** có nhãn/nguồn gốc hợp lệ, chia train/validation/test **60/20/20 theo gia đình nguồn gốc**, cộng **web Streamlit chạy cục bộ** để so sánh hai hàm.
- **Trạng thái lúc lập kế hoạch:** M3 = 0/6. M0-05 chưa hoàn thành, M0-06 chờ phản hồi GVHD, M1/M2 chưa triển khai. Do đó **chưa có task M3 nào sẵn sàng để đánh dấu xong**.
- **Nguồn tiến độ duy nhất:** `TIEN_DO.md`, `python scripts/progress.py status`, `tracking/state.json`; checkbox trong tài liệu là tiêu chí tương lai, không phải trạng thái thực tế.

## 1. Hoàn thành M3, nhóm LÀM ĐƯỢC GÌ?

1. Có một bộ dữ liệu kiểm tra được số lượng, nhãn và nguồn gốc từng cặp hàm, thay vì chỉ tự chọn vài ví dụ đẹp.
2. Với **cặp dương**: xác định được mã gốc, biến thể đã được tạo bằng phép biến đổi thuộc R1/R2/R3 hợp lệ và có căn cứ giữ nhãn cùng nguồn; lưu seed/cách sinh và kiểm chứng.
3. Với **cặp âm**: có hai hàm được rà soát **không phải cặp clone theo tiêu chuẩn nhãn của đề tài**; trong đó có các cặp khó (cấu trúc tương tự nhưng khác chức năng/ngữ nghĩa hoặc nguồn). **Khác nguồn không tự chứng minh là âm**, vì hai nguồn vẫn có thể viết mã trùng lặp.
4. Tái tạo được phép chia 60% train, 20% validation, 20% test bằng seed, **không để các hàm cùng gia đình nguồn gốc nằm ở nhiều split**; không sinh cặp âm chéo split rồi vô tình kéo thông tin sang tập khác.
5. Mở trang Streamlit cục bộ, nhập hai hàm Python và xem AST/APTED/điểm tương đồng, cấu hình quy tắc và nhật ký chuẩn hóa; thông báo lỗi rõ ràng; **không thực thi mã người dùng nhập hoặc tải lên**.
6. Có lệnh kiểm đếm/kiểm tra manifest, báo số hàm/cặp theo nhãn, theo phép biến đổi, theo split, số mẫu bị loại và nguyên nhân; nhóm có thể dùng để chuẩn bị đánh giá M4.

**Không thuộc M3:** lựa chọn ngưỡng phân loại dựa trên validation, tính điểm Precision/Recall/F1/FPR chính thức, đối chứng JPlag và kết luận phương pháp đã tăng hiệu quả. Đó là M4–M5.

## 2. Định nghĩa và quy tắc dữ liệu cần chốt ngay ở M3

| Thành phần | Quy ước và lý do |
|---|---|
| **Hàm gốc** | Đếm các hàm Python độc lập trước khi tạo biến thể; mục tiêu **120–180 hàm gốc**. Mỗi hàm có mã ID ổn định và nguồn/giấy phép sử dụng. Không đếm bản sao biến thể thành hàm gốc mới. |
| **Gia đình nguồn gốc** | `source_family_id`: một hàm gốc và tất cả biến thể liên quan. Các hàm quá gần nhau hoặc xuất phát từ cùng một mẫu cần được xem xét gộp nhóm để tránh rò rỉ ngầm. |
| **Cặp dương (+)** | Có quan hệ clone theo phạm vi nghiên cứu, gắn ID nguồn/biến thể và loại R1/R2/R3; chỉ tính biến thể được xác nhận hợp lệ, không dùng phép biến đổi không an toàn để gán dương. |
| **Cặp âm (-)** | Được rà soát bằng tiêu chí nhãn rõ ràng; có âm thông thường và **hard negatives** (nhìn khá giống nhưng không có quan hệ clone được chấp nhận). Không lấy mọi cặp khác `source_family_id` làm âm một cách máy móc. |
| **Quyền sử dụng** | Mã nhóm tự viết hoặc mã có điều khoản/giấy phép phù hợp; ghi địa chỉ nguồn nếu có, tên tài liệu, giấy phép, ngày tiếp cận; tránh dữ liệu bài nộp cá nhân chưa được phép. |
| **Tái lập** | Ghi `seed`, phiên bản công cụ/thuật toán, ID cặp, mã nguồn cha-con, phép biến đổi, nhãn, split và kết quả kiểm tra. Không tạo cặp trùng do đảo thứ tự A–B mà tính hai lần. |
| **Chia tập** | Chia **gia đình nguồn gốc** (không chia ngẫu nhiên từng cặp) theo tỷ lệ mục tiêu **60/20/20**; tạo hoặc giữ cặp chỉ khi cả hai đầu thuộc cùng split. Mỗi split cần có cả hai nhãn để đánh giá; tỷ lệ thực tế ghi minh bạch nếu phải làm tròn theo nhóm. |

**Quan trọng về thứ tự công việc trong roadmap:** M3-04 xây dựng/kiểm tra dữ liệu và số lượng sơ bộ; M3-05 thực hiện hoặc tái xác nhận chia theo gia đình nguồn gốc, **loại hoặc tạo lại các cặp chéo split và kiểm đếm lại**. Không tuyên bố bộ dữ liệu nghiệm thu đạt 250+/250+ chỉ dựa trên số cặp **trước** bước chia: con số sau khi chống rò rỉ mới là số liệu bàn giao M3.

## 3. Phân rã đúng 6 công việc M3 và điều kiện đánh dấu `done`

| ID | Công việc / người dẫn dắt | Sản phẩm phải giao | **Chỉ đánh dấu `done` khi…** |
|---|---|---|---|
| **M3-01** | Định nghĩa dữ liệu, nhãn và giấy phép — **Tín + AI** | `docs/DATASET_SCHEMA.md` | Có lược đồ với ID hàm, `source_family_id`, ID cặp, nhãn +/- và căn cứ gán nhãn, R1/R2/R3, nguồn/giấy phép, seed, trạng thái kiểm chứng và split. Có ví dụ bản ghi dương/âm đúng định dạng và giải thích trường hợp nhãn không chắc. |
| **M3-02** | Sinh cặp dương hợp lệ — **Thông + AI** | `experiments/generate_pairs.py` | Chạy được một lệnh sinh biến thể trên hàm gốc từ nguồn được phép, giữ quan hệ gốc→biến thể, ghi R áp dụng và seed. Tạo lại cùng đầu vào/seed cho cùng kết quả; trường hợp biến đổi bị từ chối **không** được ghi nhãn dương hợp lệ. Có kiểm thử và log số cặp đạt/bị loại. |
| **M3-03** | Thiết kế và rà soát cặp âm khó — **Tín + AI** | `docs/NEGATIVE_PAIRS.md` | Có quy trình lấy âm thông thường + hard negatives, tiêu chí phân biệt với cặp clone, ví dụ kiểm tra thủ công và quy tắc loại trường hợp không rõ nhãn; không dùng khác nguồn như bằng chứng âm duy nhất. |
| **M3-04** | Hoàn thiện manifest và kiểm tra nhãn/số lượng — **Cả nhóm + AI** | `data/manifest.json`, `experiments/validate_dataset.py` | Bộ dữ liệu có **120–180 hàm gốc**, **>=250 cặp dương, >=250 cặp âm** trước bước xác nhận split; tất cả ID/nguồn nhãn hợp lệ, không trùng cặp, cú pháp parse được và có báo cáo rà soát mẫu nhãn/ca âm khó. Validator tính ra số lượng thật và báo lỗi khi thiếu. |
| **M3-05** | Chia train/validation/test chống rò rỉ — **Tín + AI** | `experiments/split_dataset.py`, `tests/test_dataset_split.py` | Chia theo `source_family_id` xấp xỉ 60/20/20 với seed; test chứng minh không có gia đình nguồn gốc trong hơn một tập, không giữ cặp chéo tập, không trùng cặp giữa split; **sau khi loại/tạo bù cặp phải còn >=250 dương và >=250 âm tổng cộng**, mỗi tập có cả hai nhãn; có thống kê phân bổ thực tế. |
| **M3-06** | Xây dựng web Streamlit cục bộ — **Tín + AI** | `app.py` | Mở được web, nhập/dán **hai hàm hoặc chọn từ tệp .py**, hiển thị chọn hàm, khoảng cách APTED và điểm tương đồng (theo M1), R1/R2/R3 bật/tắt và log (theo M2); xử lý cú pháp sai, nhiều hàm và đầu vào giới hạn một cách rõ ràng; không `exec`/`eval`/`import` mã upload. Nhóm tự thực hiện được một kịch bản demo hoàn chỉnh. |

**Đầu việc con là bài nghiệm thu, không phải ID mới.** Khi chạy thực tế, bắt đầu bằng `start M3-XX`, bàn giao đủ sản phẩm, chạy các test phù hợp rồi mới `done M3-XX --evidence "..."`.

## 4. Trình tự phụ thuộc và cách tránh làm việc nhỏ giọt

1. **M3-01** chỉ bắt đầu sau **M0-05**: chốt định nghĩa nguồn/nhãn và lược đồ; bảng schema là nền tảng chung của toàn bộ bộ dữ liệu.
2. **M3-02** sau **M2-06 và M3-01**: tự động tạo cặp dương có kiểm tra. **M3-03** có thể tiến hành sau M3-01 để thiết kế cặp âm và quy trình rà soát (không cần đợi M3-02).
3. **M3-04** sau **M3-02 và M3-03**: gom mã gốc/cặp, rà soát nhãn, chạy validator, tạo manifest có số liệu nguồn rõ ràng.
4. **M3-05** sau **M3-04**: split theo gia đình, lọc/cân đối các cặp và chạy kiểm thử chống rò rỉ; kiểm lại mục tiêu số lượng và hai nhãn trong từng tập. Đây là điều kiện bắt buộc để đưa bộ dữ liệu vào M4.
5. **M3-06** chỉ cần **M1-05 và M2-05**: có thể xây web song song về mặt kỹ thuật khi hai mô đun chạy được. Tuy nhiên, tracker của nhóm chỉ ghi **tối đa một công việc `doing` cùng lúc** để AI hoàn tất trọn chức năng thay vì mở nhiều việc dở dang.

Nếu việc tạo dữ liệu dương phụ thuộc M2 đang bị chặn bởi chưa có phản hồi GVHD, **không gán dữ liệu giả là đã sinh thành công**; có thể tập trung hoàn thiện schema hoặc baseline AST khi đủ phụ thuộc, và giữ nguyên trạng thái các task M3 còn lại.

## 5. Demo nghiệm thu M3 phải trông như thế nào?

### A. Dữ liệu và phép chia có thể kiểm tra được

Ví dụ **chỉ minh họa quy mô mục tiêu**, không phải dữ liệu thật:

| Thành phần | Chỉ tiêu | Cách nghiệm thu |
|---|---:|---|
| Hàm Python gốc | **120–180** | Đếm ID hàm gốc duy nhất trong manifest, trích kiểm nguồn/giấy phép |
| Cặp dương sau split | **>=250** | Kiểm nhãn đúng, provenance và biến đổi R hợp lệ |
| Cặp âm sau split | **>=250** | Kiểm nhãn độc lập và rà soát hard negatives |
| Train / validation / test | **60/20/20** theo gia đình nguồn | Validator kiểm tách biệt gia đình, ghi số lượng thực tế |
| Số nhóm nguồn gốc xuất hiện ở hai split | **0** | Tự động quét `source_family_id` và các cặp chéo split |

Số cặp từng tập có thể khác tỷ lệ 60/20/20 vì kích thước gia đình/cặp không bằng nhau; phải báo thống kê thực tế và đảm bảo không rò rỉ, không cưỡng ép số cặp bằng cách chuyển biến thể giữa các tập.

### B. Web Streamlit chạy cục bộ

- Hai ô nhập mã nguồn Python hoặc lựa chọn hai hàm từ tệp hợp lệ.
- Tùy chọn AST gốc / R1 / R2 / R3 / tổ hợp, chỉ khi backend tương ứng đã có thật.
- Hiển thị tên hàm, TED, điểm tương đồng và nhật ký áp dụng/bỏ qua quy tắc.
- Khi đầu vào sai cú pháp: hiển thị thông báo lỗi, không làm web sập. Khi có nhiều hàm: cho người dùng chọn đúng cặp hàm.
- Không thực thi mã người dùng nhập hoặc tệp tải lên. Giới hạn kích thước/loại tệp và xử lý lỗi an toàn; không coi giao diện hiển thị số giả là hoàn thành.

**Kịch bản kiểm tra:** một cặp hàm giống nhau, một cặp khác nhau, một cặp có biến đổi R hợp lệ, một mã sai cú pháp, một trường hợp ngoài phạm vi. Nhóm mở web và chạy lại được các trường hợp trên.

## 6. Các lệnh sẽ dùng khi triển khai và nghiệm thu (chưa chạy cho M3)

```powershell
# Khi đã tạo các tệp M3 tương ứng:
python experiments/validate_dataset.py
python experiments/split_dataset.py
python -m unittest discover -s tests -v
streamlit run app.py
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
```

**Lưu ý:** các lệnh dataset/Streamlit là **đề xuất quy ước chạy khi viết mã**, chưa được xác minh hiện hoạt; chỉ chạy theo cú pháp thật đã được ghi trong README lúc triển khai. Không lấy 16/16 test parser/tracker hiện tại làm bằng chứng cho dataset hay web.

## 7. Cổng nghiệm thu M3 — Definition of Done

- [ ] **M3-01:** schema chứa đầy đủ nhãn, nguồn gốc, giấy phép, seed, quan hệ biến thể và split.
- [ ] **M3-02:** sinh cặp dương hợp lệ và tái lập được, có log kiểm tra biến đổi.
- [ ] **M3-03:** quy trình âm/hard negatives có tiêu chí loại cặp không chắc nhãn và bằng chứng rà soát.
- [ ] **M3-04:** 120–180 hàm gốc; >=250 dương, >=250 âm; manifest hợp lệ và validator chạy thật.
- [ ] **M3-05:** 60/20/20 theo gia đình nguồn, không rò rỉ; **sau split còn >=250 dương và >=250 âm**, cả ba tập có hai nhãn; có kiểm thử tự động.
- [ ] **M3-06:** Streamlit chạy được cục bộ, cho phép so hai hàm và xem R/APTED/log thật, báo lỗi tốt, không chạy mã đầu vào.
- [ ] **6/6 task** được ghi `done` với bằng chứng; nhóm có thể chạy lại bộ kiểm tra và demo.
- [ ] Đã xem `python scripts/progress.py gate`, kiểm tra toàn bộ cổng M3 trong roadmap và chỉ sau đó mới dùng `seal M3` với biên bản.

**Không đánh dấu nghiệm thu M3 chỉ vì đã có đủ số cặp trước split hoặc chỉ vì trang web mở được.** Nhãn, nguồn gốc, chống rò rỉ, kết quả đo thật và khả năng tái lập đều bắt buộc.

## 8. Bàn giao mục tiêu và mục tiêu tiếp theo

Lượt này **chỉ lập kế hoạch M3**, giữ nguyên roadmap 40 task và trạng thái chính thức M3 = 0/6. Khi người dùng nói **"kế hoạch tiếp"**, chuyển sang **M4 — Pipeline đối chứng 8 cấu hình AST + JPlag, metrics và chọn ngưỡng validation**, theo đúng cấu trúc: *sản phẩm dùng được, phân rã ID, điều kiện hoàn thành, kiểm chứng, cổng nghiệm thu*.
