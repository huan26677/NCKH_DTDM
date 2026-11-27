# BÁO CÁO TỔNG KẾT ĐỀ TÀI NGHIÊN CỨU KHOA HỌC SINH VIÊN

**TRƯỜNG ĐẠI HỌC THỦ DẦU MỘT — VIỆN CÔNG NGHỆ SỐ**

**Năm học 2026–2027**

**PHÁT HIỆN MÃ TRÙNG LẶP Ở MỨC HÀM BỀN VỚI BIẾN ĐỔI CẤU TRÚC ĐIỀU KHIỂN BẰNG KỸ THUẬT CHUẨN HÓA VÀ SO KHỚP CÂY CÚ PHÁP TRỪU TƯỢNG**

Nhóm 10: Nguyễn Hoàng Anh Huân, Trần Nguyễn Quốc Thông, Hồ Công Tín.

GVHD: ThS. Nguyễn Đình Thọ.

Bản thảo tổng kết kỹ thuật ngày 28/11/2026, chuẩn bị để nhóm rà soát. Bố cục theo mục 12.1 của thuyết minh đề cương; sử dụng kết quả M5 đã khóa. Chưa có xác nhận nghiệm thu cuối cùng của từng thành viên hay hội đồng. Tên trên bìa bám bìa đề cương; mục 1 trong đề cương có cách diễn đạt khác, nhóm cần thống nhất tên chính thức khi nộp.

## TÓM TẮT

Đề tài xây dựng phương pháp phát hiện tương đồng cấu trúc ở mức hàm Python khi cách viết điều kiện và lệnh trả về thay đổi. Ba quy tắc chuẩn hóa có điều kiện (R1 đảo nhánh if/else, R2 gộp if lồng bằng and, R3 chuyển return sớm thành if/else) được kết hợp với biểu diễn cây có nhãn, có thứ tự và thuật toán APTED. Bộ dữ liệu dataset-v1 gồm 152 hàm gốc, 396 biến thể, 396 cặp dương và 396 cặp âm; chia 30 gia đình nguồn gốc theo tỷ lệ 60/20/20. Thực nghiệm so sánh tám cấu hình AST với JPlag 4.3.0 trên 174 cặp test độc lập sau khi khóa ngưỡng bằng validation. AST gốc đạt Recall 89,66% và F1 94,55%; Full đạt 100% cho cả hai chỉ số, FPR bằng 0 trên corpus này; JPlag đạt F1 69,52%. Phép đo không cache trên chín cặp mẫu cho trung vị tổng thời gian AST gốc 517,20 ms và Full 474,67 ms. Kết quả chỉ có giá trị trong thiết kế và phạm vi bộ dữ liệu: phần lớn là mẫu tổng hợp được xây dựng có AI hỗ trợ, ít mã thực, các cặp không độc lập thống kê. Công cụ Streamlit hỗ trợ minh họa kết quả và không thực thi mã nhập. Đây là bằng chứng thực nghiệm có giới hạn, không phải công cụ kết luận đạo văn hay chứng minh tương đương chương trình tổng quát.

Từ khóa: code clone, Python, AST, Tree Edit Distance, APTED, chuẩn hóa cấu trúc điều khiển.

## PHẦN MỞ ĐẦU

### Tính cấp thiết của đề tài

Mã nguồn có thể được sao chép, tái sử dụng hoặc viết lại với cùng cấu trúc hành vi nhưng khác cách thể hiện. Ví dụ, đảo điều kiện và hoán đổi hai nhánh, thay hai if liên tiếp lồng nhau bằng phép and, hoặc viết return sớm thay vì else. Sự khác biệt hình dạng có thể làm giảm điểm tương đồng ngay cả khi hai hàm có nguồn gốc chung. Trong môi trường giảng dạy, công cụ đo tương đồng có thể hỗ trợ người xem xét tập trung vào cặp mã đáng chú ý, song kết quả cấu trúc không tự xác định động cơ hay hành vi sao chép. Cần kiểm tra mức thay đổi chất lượng khi chuẩn hóa có điều kiện thay vì chỉ giả định có lợi.

### Mục tiêu nghiên cứu

Thiết kế và kiểm thử ba quy tắc chuẩn hóa, dùng cùng biểu diễn AST và APTED cho mọi cấu hình; xây dựng corpus có nguồn gốc và nhãn độc lập với bộ so khớp; đánh giá chất lượng và chi phí bằng đối chứng AST gốc/JPlag, ablation và phân tích lỗi; xây dựng demo cục bộ có thể tái lập. Câu hỏi nghiên cứu theo mục 10.2:

- RQ1: Việc áp dụng các quy tắc chuẩn hóa cấu trúc điều khiển có làm thay đổi Recall và F1 so với phương án AST gốc hay không, và mức thay đổi là bao nhiêu?
- RQ2: Mỗi quy tắc R1, R2 và R3 ảnh hưởng như thế nào đến khả năng phát hiện đúng, phát hiện nhầm và bỏ sót trong từng nhóm dữ liệu?
- RQ3: Việc chuẩn hóa AST ảnh hưởng như thế nào đến thời gian xử lý và chất lượng nhận diện so với AST gốc và JPlag trong cùng điều kiện thực nghiệm?

### Đối tượng và phạm vi nghiên cứu

Đơn vị là hàm cấp tệp Python; không xét toàn dự án, lịch sử Git, suy luận tác giả hay Winnowing/k-gram. Quy tắc áp dụng trong miền điều kiện bảo thủ đã đặc tả, không xử lý tổng quát mọi chuyển đổi điều khiển. Các biến thể đổi tên biến, vòng lặp, ngoại lệ phức tạp, async/generator và sự tương đương chức năng tổng quát nằm ngoài đóng góp chính.

### Phương pháp nghiên cứu

Khảo sát tài liệu về clone, AST và TED; thiết kế quy tắc một chiều, xây dựng kiểm thử cấu trúc/hành vi ngoại tuyến trên fixture cố định; sinh và rà soát corpus, chia theo gia đình nguồn; lựa chọn ngưỡng validation và khóa cấu hình trước test; đối chiếu chín phương án bằng các chỉ số có mẫu số rõ, đo lặp thời gian trên cùng máy. Kết quả không điều chỉnh để đạt giả thuyết. Nguồn số liệu gốc là manifest, khóa M4 và các tệp kết quả M5; xem phụ lục truy vết.

### Ý nghĩa khoa học và ý nghĩa thực tiễn

Đóng góp là quy trình chuẩn hóa có điều kiện, hợp đồng biểu diễn, kiểm chứng và thực nghiệm có thể kiểm tra lại trong phạm vi cụ thể. Không tuyên bố phát minh APTED hoặc tính mới toàn cầu của phép biến đổi. Ứng dụng minh họa cho học tập AST, so khớp và hỗ trợ rà soát cặp hàm; kết quả luôn cần chuyên gia đánh giá theo bối cảnh.

## CHƯƠNG 1. TỔNG QUAN VÀ CƠ SỞ LÝ THUYẾT

### 1.1. Tổng quan bài toán phát hiện mã nguồn trùng lặp

Theo phân loại được khảo sát trong [1], Type-1 chủ yếu khác định dạng/chú thích, Type-2 có thay đổi định danh hoặc literal theo định nghĩa, Type-3 có thêm/bớt/sửa câu lệnh, Type-4 liên quan đến tương đồng chức năng dù cú pháp khác. Các định nghĩa phụ thuộc nghiên cứu và bộ dữ liệu. Đề tài không gán mọi biến thể điều khiển vào Type-4: nhãn dương là quan hệ nguồn gốc với phép viết lại đã kiểm tra, nhãn âm có khác gia đình và witness hành vi.

Đối sánh văn bản/token có thể nhạy với thay đổi thứ tự từ khóa, ví dụ else bị bỏ hoặc not được thêm; đối sánh cây giữ phân cấp cú pháp. Không có đảm bảo phương pháp cây luôn tốt hơn token. Sự tương đương hành vi phụ thuộc môi trường và miền đầu vào; một bộ kiểm thử hữu hạn chỉ kiểm tra các ca đã chọn, không chứng minh tổng quát. Vì vậy công cụ báo điểm cấu trúc thay vì tuyên bố mã tương đương hay đạo văn.

### 1.2. Cơ sở lý thuyết về cây cú pháp trừu tượng

AST mô tả cấu trúc của chương trình, chẳng hạn FunctionDef, arguments, If, Compare, BoolOp, Return và Name [5]. Các trường test, body, orelse thể hiện điều kiện và thứ tự câu lệnh. Python ast.parse tạo cây từ mã; bước compile kiểm tra ràng buộc cú pháp/ngữ cảnh mà không thực thi code object. Vị trí dòng/cột không tham gia đối sánh; giữ tên, kiểu/giá trị literal và thứ tự trường/con. Không loại bỏ thông tin chỉ để tăng similarity.

Đối với phép biến đổi an toàn, phải xét thứ tự đánh giá điều kiện, short-circuit, tác dụng phụ, ngoại lệ, và vị trí lệnh return. Ví dụ not(x>0) không tương đương x<=0 với NaN; vì vậy R1 loại trực tiếp not bằng đảo nhánh, không đổi toán tử so sánh. Các phép chuẩn hóa phải có tiền điều kiện, hướng duy nhất và giới hạn hội tụ.

### 1.3. So khớp cây và phát hiện tương đồng cấu trúc

Cây được biểu diễn bằng nút có nhãn, các con có thứ tự; schema ast-fields-v1 dùng cả các nút biểu diễn field/scalar. Chi phí chèn, xóa, đổi nhãn là 1, giữ nhãn giống là 0. Tree Edit Distance (TED) là chi phí tối thiểu để chuyển một cây thành cây kia theo các phép chỉnh sửa. APTED [3,6] tính khoảng cách cây có thứ tự; không tự nhận biết ngữ nghĩa Python, và đặc trưng của cây phụ thuộc lựa chọn biểu diễn.

Với hai cây có n,m nút, điểm S = 1 − d/(n+m−1), trong đó d là TED và n,m ít nhất 1. Với unit cost, có thể giữ một nút gốc, đổi nhãn khi cần, xóa/chèn các nút còn lại; do đó d không vượt n+m−1. Cây giống nhau có d=0 và S=1. Chuẩn hóa thay đổi cả d lẫn kích thước, nên mức tăng điểm không tự đồng nghĩa mức giảm chi phí tuyến tính. Công thức không phải xác suất clone; cách chọn threshold được xác định bằng validation và phân tích thực nghiệm.

### 1.4. Các công nghệ sử dụng trong đề tài

Python 3.14.7 và ast cung cấp parser; apted 1.0.3 cung cấp APTED; Streamlit 1.67.0 hỗ trợ giao diện cục bộ [5,6,8]. JPlag 4.3.0 sử dụng Java Temurin 17.0.20.1+1 để đối chứng [7]. Git lưu checkpoint. Các chỉ số được cài bằng Python chuẩn với kiểm thử mẫu số, không dùng scikit-learn trực tiếp dù đề cương nêu công cụ này; đây là quyết định triển khai thay thế ở lớp thống kê, không thay định nghĩa chỉ số. Bộ kiểm thử viết bằng unittest; kiểm tra khả năng chạy bằng pytest trong M6. Không sử dụng mạng để phân tích mã.

### 1.5. Các phương pháp so khớp dùng làm đối chứng

AST gốc dùng biểu diễn và unit cost như Full nhưng không chuẩn hóa cấu trúc điều khiển. Bảy cấu hình còn lại chỉ khác tập R được bật: ba rule riêng, Full, ba leave-one-out. JPlag được dùng với Python3 Parser và AVG similarity, mỗi hàm là một bài nộp độc lập, không wrapper chung. Không so điểm thô giữa các phương pháp như cùng thang đo; so chỉ số phân loại theo ngưỡng riêng và cohort chung.

### 1.6. Các chỉ số đánh giá phương pháp

TP là dương đúng, FP là âm bị dự đoán dương, FN là dương bị bỏ sót, TN là âm đúng. Precision = TP/(TP+FP); Recall = TP/(TP+FN); F1 = 2TP/(2TP+FP+FN); FPR = FP/(FP+TN). Mẫu số 0 báo không xác định; thiếu điểm không gán 0, phải báo coverage (số đánh giá được/tổng). Recall nhóm tính trên cặp dương chứa biến đổi đó; một cặp tổ hợp có thể nằm trong nhiều nhóm. Đo thời gian parse, normalize, tạo cây, APTED và tổng, với lặp đo và số nút. Nhãn dương kiểm tra nguồn gốc/phép biến đổi và hành vi; nhãn âm có witness khác kết quả trên cùng input. Không dùng score của hệ thống làm nhãn.

### 1.7. Các công trình liên quan và khoảng trống nghiên cứu

Roy, Cordy và Koschke [1] khảo sát, phân loại và đối chiếu kỹ thuật phát hiện clone. DECKARD [2] dùng vector đặc trưng từ cây và phân cụm, minh họa khả năng khai thác cấu trúc; không đồng nhất với TED. Pawlik và Augsten [3] nghiên cứu chiến lược tính TED, là nền tảng thuật toán APTED. GumTree [4] hướng tới edit script cấu trúc giữa các phiên bản, có thao tác di chuyển, không phải bài toán phân loại cặp của đề tài. Python ast và thư viện apted [5,6] hiện thực các công cụ nền; JPlag [7] là đối chứng phù hợp với bài toán token. Khảo sát nền tảng được ghi mức độ đọc tại docs/TONG_QUAN_TAI_LIEU.md; một số công trình chỉ đọc abstract/phần mở đầu. Trong các nguồn khảo sát, chưa có số liệu trực tiếp trả lời RQ1–RQ3 cho corpus Python và ba biến đổi cụ thể của đề tài. Đây là khoảng trống bằng chứng thực nghiệm, không phải tuyên bố chưa ai từng dùng chuẩn hóa điều khiển.

## CHƯƠNG 2. PHÂN TÍCH VÀ THIẾT KẾ PHƯƠNG PHÁP

### 2.1. Phân tích bài toán và yêu cầu công cụ

Chức năng: nhận hai chuỗi hoặc tệp .py, chọn hàm cấp tệp theo tên duy nhất, cấu hình R1–R3, trả TED và similarity trước/sau, code/AST và log; chạy batch trên manifest và xuất kết quả. Phi chức năng: xác định, có kiểm thử, tái lập, báo rõ lỗi, không thực thi mã nhập. Giới hạn 256 KiB mỗi mã, 1500 nút biểu diễn mỗi cây, độ sâu 80. Không tự phân tích tệp ngoài phạm vi, không triển khai dịch vụ công khai. Web chạy localhost; thời gian so khớp có thể lớn với cây gần giới hạn. Các giới hạn không phải sandbox chống mọi tấn công tài nguyên; không nhận input tùy ý từ Internet.

### 2.2. Xây dựng bộ dữ liệu mã nguồn có nhãn

dataset-v1 dùng 144 hàm từ 24 recipe tham số hóa có AI hỗ trợ và 8 excerpt từ CPython 3.14.7 (6 module). Nguồn CPython được đối chiếu nguyên văn trên bản cài, giữ source/license/phiên bản/notice và giấy phép PSF; mã tự xây dựng chỉ dùng nội bộ nghiên cứu, không mạo nhận do từng thành viên viết tay. 152 original không phải 152 nguồn độc lập. 396 biến thể tạo độc lập bằng phép viết lại có guard (R1, R2, R3 và tổ hợp), kiểm tra hành vi trên miền input cố định, 84 cấu hình không có vị trí hợp lệ bị loại, không có mismatch trong các biến thể giữ lại. Không gọi normalizer/APTED để quyết định nhãn. Cặp âm khác family/contract, có input chung cho kết quả khác nhau. Hard negative dùng cosine histogram loại node AST >=0,94 làm tiêu chí lấy mẫu, không dùng làm ngưỡng phân loại; 180 cặp âm khó sau split. Có 4 lần thay variant endpoint vì không có cặp âm tương thích, được ghi rõ.

| Tập | Gia đình | Original | Dương | Âm | Hard negative |
|---|---:|---:|---:|---:|---:|
| Train | 18 | 89 | 231 | 231 | 99 |
| Validation | 6 | 31 | 78 | 78 | 44 |
| Test | 6 | 32 | 87 | 87 | 37 |
| Tổng | 30 | 152 | 396 | 396 | 180 |

Seed 20261127. Chia theo source_family_id, không theo cặp; variant đi cùng original, sinh lại cặp âm trong split, kiểm tra nguồn/AST hash, cặp không đảo trùng, không gia đình chéo. 548 hàm tổng cộng. Test không sử dụng cho chọn ngưỡng, nhưng mã/nhãn là fixture dự án tạo và rà soát trước khi khóa: không phải thử nghiệm mù trên mã tự nhiên. Không thu bài nộp sinh viên. Chi tiết schema, kiểm tra witness và rà soát mẫu tại docs/DATASET_SCHEMA.md, NEGATIVE_PAIRS.md, RA_SOAT_NHAN_M3.md.

### 2.3. Thiết kế kiến trúc tổng thể công cụ

Luồng xử lý: nguồn A/B → parser/selector → AST gốc; nhánh gốc chuyển ast-fields-v1 trực tiếp, nhánh chuẩn hóa sao chép AST → rules-v1 → chuyển cây. Cả hai nhánh → APTED → điểm, kích thước, log. Web gọi cùng API compare_normalized_sources, không tự tính điểm. Batch runner dùng biểu diễn/cost/normalizer đã khóa; JPlag độc lập. Dataset generator/validator tách biệt matcher; pipeline calibration và test tách entrypoint, khóa chứa checksum dữ liệu, 11 module, cấu hình và môi trường.

### 2.4. Thiết kế quy trình chuẩn hóa AST

Parser dùng ast.parse và compile kiểm tra, lựa chọn function/async function cấp tệp theo tên. Cây gốc được giữ nguyên; chuẩn hóa trên deepcopy. Trường AST gốc vẫn giữ vị trí cho log, còn biểu diễn so khớp bỏ metadata vị trí. Chỉ quét các danh sách statement được hỗ trợ, bỏ scope phức tạp.

**R1 – đảo nhánh if/else.** Nhận if có else và điều kiện dạng not trực tiếp của biểu thức đơn giản (Name, Constant, Compare, Call, không chứa điều kiện/biểu thức phức tạp đã loại), hai nhánh không mơ hồ if lồng/elif và không chứa scope opaque. Bỏ Not, đổi toàn bộ hai nhánh. Không biến đổi toán tử so sánh. Ví dụ:

```python
if not x:
    return 0
else:
    return 1
# Dạng chuẩn:
if x:
    return 1
else:
    return 0
```

**R2 – if lồng và and.** If ngoài không else, thân chỉ một if trong không else, hai điều kiện hợp lệ (có thể not trực tiếp), giữ thứ tự đánh giá. Dùng BoolOp(And,[c1,c2]), thân if trong. Không đổi vị trí tác dụng phụ, không dùng &, không ghép khi có câu lệnh xen; chuỗi sâu chỉ xử lý cục bộ theo guard.

```python
if a:
    if b:
        return 1
# Dạng chuẩn:
if a and b:
    return 1
```

**R3 – return sớm và else.** If có body đúng một Return, không else, statement ngay kế tiếp cùng danh sách là Return. Đưa Return thứ hai vào orelse, không đổi giá trị, không chuyển qua biên scope; return trống được giữ. Không áp dụng nếu có câu lệnh xen.

```python
if x:
    return 1
return 0
# Dạng chuẩn:
if x:
    return 1
else:
    return 0
```

Thứ tự quét R2 → R3 → R1, bật/tắt độc lập, lặp tới không đổi với giới hạn lượt. R2 giảm số If, R3 thêm else cho if thiếu else, R1 loại Not; không sinh phép ngược. Mỗi sự kiện ghi rule, trạng thái applied/skipped/already_canonical, lý do, vị trí/lượt. Không chuẩn hóa trong loop, try/with/match, class/hàm lồng; async/generator bị bỏ qua theo chính sách bảo thủ. Khi không hội tụ, báo lỗi, không trả kết quả từng phần. Idempotence được kiểm tra trên các fixture, không phải chứng minh mọi chương trình.

### 2.5. Thiết kế thuật toán tính và chuẩn hóa khoảng cách

Mỗi AST được ánh xạ sang cây có nhãn/thứ tự ast-fields-v1, giữ cấu trúc field, list, scalar để không mất thông tin. Đưa hai cây vào APTED với unit cost, lấy d rồi quy đổi S theo mục 1.3. Trả n,m cùng distance/similarity; đối chiếu các cấu hình trên cùng cặp. Cache chính xác chỉ trong từng cặp khi hai cây biểu diễn bằng nhau, không tái dùng theo hash xấp xỉ. Benchmark tách riêng không cache. Điểm có thể tăng hoặc giảm; không áp giới hạn chỉ cho phép tăng.

### 2.6. Thiết kế giao diện web và báo cáo kết quả

Hai panel A/B nhập hoặc tải file, chọn hàm tên duy nhất; sidebar chọn mẫu và rule. Kết quả gồm TED, similarity, cỡ cây, thay đổi điểm, mã chuẩn hóa, log lý do, AST dạng text trước/sau. Khi chọn mẫu sẽ thay nội dung ô dán; lỗi cú pháp, tên không rõ, file/encoding sai, vượt giới hạn được thông báo. Không kết luận đạo văn hoặc tự áp threshold nghiên cứu vào mã nhập. AST hiển thị là cây cú pháp Python, không đồng nhất số nút với cây ast-fields-v1 dùng matcher.

### 2.7. Thiết kế các phương án đối chứng thực nghiệm

8 AST: AST, R1, R2, R3, Full, No_R1, No_R2, No_R3. JPlag 4.3.0/Python3/AVG/min-tokens 3 chọn trước chạy validation để phù hợp hàm ngắn và Java có sẵn, không tối ưu tham số theo test. Thử các ngưỡng điểm duy nhất trên validation, kể cả biên 0,1 và sentinel trên 1; score >= threshold là dương. Tối đa F1, hòa chọn FPR thấp hơn rồi threshold cao hơn. Khóa threshold đầy đủ, mã, phiên bản, seed, dữ liệu và cấu hình trước test. Mỗi phương án có ngưỡng riêng, do vậy ablation đo cả quy tắc và ngưỡng, không phải phân lập nhân quả hoàn toàn.

## CHƯƠNG 3. XÂY DỰNG VÀ TRIỂN KHAI CÔNG CỤ

### 3.1. Môi trường và công nghệ triển khai

Windows 10 AMD64, Intel Xeon E3-1230 v3 3,30 GHz, 4 lõi/8 luồng, RAM 34.308.403.200 byte. Python 3.14.7 trong venv; APTED 1.0.3, Streamlit 1.67.0; Java Temurin 17.0.20.1+1, JPlag 4.3.0; Git. requirements.txt chứa phụ thuộc trực tiếp, requirements-lock.txt ghi phiên bản môi trường tái lập. JAR lấy từ release chính thức, lưu .local-tools, kiểm tra SHA256 theo khóa. Streamlit chỉ nghe 127.0.0.1 và tắt telemetry, không triển khai public. Cài/chạy theo docs/TAI_LAP.md.

### 3.2. Xây dựng các mô đun phân tích AST

| Mô đun | Chức năng và hợp đồng |
|---|---|
| ast_clone/parser.py, baseline.py | Parse, kiểm tra cú pháp, giới hạn nguồn, chọn hàm duy nhất, không exec/eval/import code nhập |
| ast_clone/tree.py | Biểu diễn ast-fields-v1, giới hạn số nút/độ sâu |
| ast_clone/rules.py | R1/R2/R3 độc lập và lý do không áp dụng |
| ast_clone/normalizer.py | Deepcopy, thứ tự rule, log và hội tụ; so sánh trước/sau |
| ast_clone/matcher.py | APTED, distance, kích thước và similarity theo công thức đã khóa |
| ast_clone/ui_inputs.py | Kiểm tra extension/encoding/size, tên hàm không mơ hồ |

Kiểm tra cú pháp compile không thực thi code object. Normalizer có thể báo lỗi nếu cây sau biến đổi vượt giới hạn. Lệnh CLI examples.compare_baseline và examples.compare_normalized dùng backend thật, in metadata/kết quả. Các test cấu trúc và behavior kiểm tra ca hợp lệ, không hợp lệ và tổ hợp; hành vi chỉ thực thi fixture cố định tin cậy, không thực thi source đọc từ web/upload/manifest.

### 3.3. Tích hợp phương pháp và giao diện web

app.py dùng Streamlit, source_panel, show_result và API so sánh. Có lựa chọn tệp/dán mã, hàm cấp tệp, cấu hình rule và mẫu R1/R2/R3; kết quả metric trước/sau và AST dump dạng text; xem log từng hàm. Đã mở trình duyệt thực tế ở localhost, mẫu R3 TED 4→0, điểm 0,9604→1,0000; sau bổ sung AST dump, AppTest hồi quy vẫn đạt. Upload adapter kiểm tra file và encoding; chưa ghi nhận thao tác file picker thủ công. Không nhập cặp test để demo. Các cặp giống hệt, khác nhau, cú pháp sai, opaque, quá cỡ cây và encoding sai đều có kiểm thử.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
.\.venv\Scripts\python.exe -m examples.compare_normalized
```

### 3.4. Xây dựng bộ sinh biến thể và dữ liệu có nhãn

experiments/corpus.py lưu recipe/excerpt cố định; generate_pairs.py xây dựng biến thể, quan sát kết quả theo miền fixture, loại trường hợp không hợp lệ; negative_pairs.py dùng witness và histogram sampling; dataset.py tạo manifest; split_dataset.py gán nhóm; validate_dataset.py kiểm tra nguồn, hash, compile và witness bằng tái tạo fixture tin cậy. Kiểm tra metadata không chạy mã trong manifest. Đầu ra data/manifest.json và data/licenses. Manifest giữ nguồn, label, transformation, split, family, hash và bằng chứng.

### 3.5. Xây dựng kiểm thử tự động và lưu kết quả đo

Kiểm thử unittest từ M0 đến M5 có 124 bài; M6 bổ sung ba kiểm thử UI/input, đạt 127 bài. Tách kiểm thử độc lập với điểm thực nghiệm. M4 chạy 156 cặp validation, lặp hai lần cho cùng điểm/nhãn/log/ngưỡng/chỉ số; kết quả lưu results/m4. M5 verify lock, chạy 174 cặp, ghi official_results.json chỉ một lần trên repo gốc (từ chối ghi đè); analyze_official tạo bảng và error_cases; benchmark_timing đo lặp; plot_official tạo SVG từ bảng nguồn. M6 tái lập trên clone riêng với venv mới: pytest 9.2.0 đạt 127 bài và 110 subtest, manifest tái tạo bằng bản gốc; toàn bộ 1566 điểm/nhãn/log và metrics test khớp fingerprint (bỏ timing). Bằng chứng tại docs/KET_QUA_TAI_LAP_M6.md. Không thay chính sách đo/threshold sau test. Hướng dẫn chạy và báo cáo lỗi giúp người khác kiểm tra số liệu.

## CHƯƠNG 4. THỰC NGHIỆM VÀ ĐÁNH GIÁ KẾT QUẢ

### 4.1. Thiết lập môi trường và kịch bản thử nghiệm

Môi trường mục 3.1; dataset-v1 và seed 20261127; validation 156 cặp (78+/78−), test 174 cặp (87+/87−), 119 hàm trong test. 6 gia đình test. Validation: cả 8 AST có F1=1, JPlag F1=0,88. Kết quả validation chỉ dùng khóa ngưỡng, không được gọi là đánh giá độc lập. Ngưỡng Full=1 theo tie-break; nguy cơ bỏ sót nếu không đưa cặp về cây giống nhau. Test sử dụng code checkpoint M4 03113577d7bb842cb06c208f2099eea3f2577c3c, runner e1c610898988226a3c242f131532f41697bdb881, checksum lock đã kiểm tra trước chạy; chín phương án đủ 174/174 cặp, không thiếu điểm. Cùng split, label và cặp; không loại cặp bất lợi.

### 4.2. Kiểm thử tính hợp lệ của quy tắc

Các cặp demo cố định (không phải test) được chạy riêng từng rule:

| Rule | TED trước | TED sau | Similarity trước | Sau |
|---|---:|---:|---:|---:|
| R1 | 6 | 0 | 0,942857 | 1 |
| R2 | 10 | 0 | 0,924812 | 1 |
| R3 | 4 | 0 | 0,960396 | 1 |

R1 test NaN, số lần gọi __bool__, nhánh và ngoại lệ; phản ví dụ not(x>0) so x<=0. R2 kiểm tra thứ tự gọi hàm, short-circuit, else và statement xen. R3 kiểm tra return trống, None, ngoại lệ biểu thức return và không chuyển qua scope. Các trường hợp async/generator, try/finally, match và hàm lồng giữ nguyên theo policy. 8 cấu hình được kiểm thử idempotence và hành vi; 64 ca con tổ hợp trên fixture boolean, không là chứng minh ngữ nghĩa mọi đầu vào. Không sử dụng mã người dùng để test thực thi.

### 4.3. Đánh giá chất lượng phát hiện

| Phương án | Ngưỡng (làm tròn) | TP | FP | FN | TN | Precision % | Recall % | F1 % | FPR % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AST | 0,919679 | 78 | 0 | 9 | 87 | 100 | 89,66 | 94,55 | 0 |
| R1 | 0,919679 | 86 | 0 | 1 | 87 | 100 | 98,85 | 99,42 | 0 |
| R2 | 0,919679 | 78 | 0 | 9 | 87 | 100 | 89,66 | 94,55 | 0 |
| R3 | 0,935743 | 78 | 0 | 9 | 87 | 100 | 89,66 | 94,55 | 0 |
| Full | 1 | 87 | 0 | 0 | 87 | 100 | 100 | 100 | 0 |
| No_R1 | 0,935743 | 78 | 0 | 9 | 87 | 100 | 89,66 | 94,55 | 0 |
| No_R2 | 0,971671 | 73 | 0 | 14 | 87 | 100 | 83,91 | 91,25 | 0 |
| No_R3 | 0,919679 | 86 | 0 | 1 | 87 | 100 | 98,85 | 99,42 | 0 |
| JPlag | 0,571429 | 73 | 50 | 14 | 37 | 59,35 | 83,91 | 69,52 | 57,47 |

![Hình 4.1 — Chỉ số test](../results/figures/test_metrics.svg)

Nguồn: official_results.json, ablation.csv; ngưỡng làm tròn chỉ để hiển thị. Precision của tám AST đạt 100% trong corpus, không có FP; Full nhận diện đủ 87 cặp, baseline bỏ sót 9. RQ1: Full tăng Recall 10,34 và F1 5,45 điểm phần trăm, không tăng FPR. Điều này ủng hộ giả thuyết trên corpus, không bảo đảm kết quả hoàn hảo ở mã thực tế. Ví dụ P-0b25d1a3ef911109f0e97c3a: điều kiện x+y<-7 đảo với not, nhánh return hoán đổi; AST d=29, score 0,851282 dưới ngưỡng, Full d=0, score 1. JPlag báo nhầm P-076985eee6756e7e3e0819ea, hai contract khác, witness (-12,-12) trả -2 và -19; AVG 0,625 vượt ngưỡng 0,571429. Có thể do cấu trúc token giống nhau, không có phân tích exact spans; không suy diễn nguyên nhân chắc chắn. Full không có ca lỗi quan sát được, không tạo lỗi giả.

### 4.4. Đánh giá hiệu năng phương pháp

Timing M5-04: chọn 9 cặp theo rank tổng số nút biểu diễn AST gốc (đầu/giữa/cuối mỗi nhóm cỡ), không dùng nhãn/score; 3 lần đo mỗi cặp/phương án, 1 warmup loại khỏi thống kê, luân phiên thứ tự, một tiến trình, không cache. 54 lượt đo; score/TED khớp official. Tải OS không được kiểm soát. Phân đoạn parse gồm compile kiểm tra; normalize gồm compile sau biến đổi; tree chuyển biểu diễn; APTED so khớp và kiểm tra cỡ; tổng không có I/O/JVM.

| Công đoạn (ms, median 27 lượt/phương án) | AST | Full |
|---|---:|---:|
| Parse | 0,3508 | 0,3514 |
| Normalize | 0,0004 (no-op) | 2,1539 |
| Tree | 0,3736 | 0,3376 |
| APTED | 516,4862 | 471,9755 |
| Total | 517,1995 | 474,6707 |

| Tổng nút hai cây gốc | AST median ms | Full median ms | AST SD ms | Full SD ms |
|---|---:|---:|---:|---:|
| 192–272 | 322,408 | 309,928 | 122,802 | 90,941 |
| 272–344 | 517,200 | 474,671 | 129,882 | 187,780 |
| 344–380 | 802,277 | 754,497 | 94,717 | 115,620 |
| Tất cả | 517,200 | 474,671 | 238,465 | 251,285 |

![Hình 4.2 — Timing](../results/figures/timing_by_size.svg)

Nguồn timing.csv và timing_summary.csv. APTED chiếm phần lớn thời gian; chi phí chuẩn hóa nhỏ trong mẫu. Full có trung vị thấp hơn ở cả 3 nhóm, nhưng số cặp nhỏ, biến thiên cao, không khẳng định luôn nhanh hoặc suy ra độ phức tạp tiệm cận. SD phản ánh biến thiên giữa cặp và lần đo, không phải CI. Trung vị thành phần không nhất thiết cộng bằng trung vị tổng.

### 4.5. Đánh giá đóng góp của các quy tắc

| Đối chiếu | ΔTP | ΔRecall (điểm %) | ΔF1 (điểm %) |
|---|---:|---:|---:|
| R1 − AST | +8 | +9,20 | +4,88 |
| R2 − AST | 0 | 0 | 0 |
| R3 − AST | 0 | 0 | 0 |
| Full − No_R1 | +9 | +10,34 | +5,45 |
| Full − No_R2 | +14 | +16,09 | +8,75 |
| Full − No_R3 | +1 | +1,15 | +0,58 |

| Method | R1 (37) | R2 (21) | R3 (37) |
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

![Hình 4.3 — Recall theo nhóm](../results/figures/rule_recall.svg)

Nguồn ablation.csv, ablation_contrasts.csv. RQ2: R1 cải thiện rõ khi chạy riêng; R2/R3 không tăng tổng Recall/F1 độc lập vì baseline có mức Recall cao ở nhóm tương ứng. Khi bỏ R2 khỏi Full, F1 giảm 8,75 điểm phần trăm; nhưng No_R2 có ngưỡng validation cao hơn, nên không kết luận R2 có hiệu ứng nhân quả lớn nhất. P-25b772ea7a640209f16b551d: AST và No_R2 cùng score 0,970845; AST TP, No_R2 FN do threshold 0,971671; Full d=0. Nhóm R có thể chồng nhau. Kết quả bất lợi được giữ: No_R2 thấp hơn AST gốc 3,30 điểm % F1, R2/R3 riêng không tăng chất lượng tổng.

### 4.6. So sánh với các phương pháp đối chứng

Full so JPlag trên 174 cặp chung: ΔPrecision +40,65, ΔRecall +16,09, ΔF1 +30,48, ΔFPR −57,47 điểm %. JPlag FP 50 (31/37 hard negatives, 19/50 âm thường), FN 14. Mẫu P-1cee0cae51e7e1dea7548135 là CPython calendar._nextmonth và biến thể R3, JPlag AVG 0,428571 dưới ngưỡng; AST d=4, S=0,981043 là TP, Full d=0. Corpus có 170 cặp synthetic (83+/87−), 4 CPython dương, 0 CPython âm. AST/Full/JPlag nhận diện 76/83,83/83,73/83 cặp dương tổng hợp; 2/4,4/4,0/4 dương CPython. FPR CPython không xác định; không suy rộng kết quả từ 4 ca.

JPlag chạy 119 bài nộp, 7021 phép so khớp all-pairs, trích 174 cặp, wall 58,657 s gồm JVM, parse và report; AST 8 cấu hình wall 71,722 s với 4 worker, 376 APTED thật, 1016 cache hits. Hai phạm vi không đồng nhất; không kết luận nhanh/chậm trực tiếp từ hai wall time. RQ3: Full có chất lượng cao hơn trong corpus, thêm chi phí chuẩn hóa nhỏ và trung vị thời gian AST thấp hơn trên mẫu không cache; so sánh thời gian đồng phạm vi với JPlag chưa giải quyết.

### 4.7. Thảo luận kết quả thực nghiệm

Khóa ngưỡng trước test, không retune; validation hai lượt tái lập chính xác, test chính thức ghi fingerprint, số cặp và coverage; M6 chạy tái lập trong clone riêng, không ghi đè bản chính. Hạn chế về validity: corpus sinh đúng loại biến đổi nghiên cứu nên có thiên lệch; 6 family test, nhiều cặp dùng chung hàm, không phải quan sát độc lập để suy diễn ý nghĩa thống kê; nhãn chứng thực hữu hạn và witness không loại trừ clone một phần; chưa có rà soát độc lập bởi từng thành viên. Ngoại lệ R1–R3 và scope bị bỏ qua hạn chế phạm vi; tên/literal giữ nguyên, có thể bỏ sót biến thể ngoài thiết kế. JPlag là một version/cấu hình duy nhất, không tối ưu theo test. Benchmark nhỏ, chưa đo trên máy khác, không kết luận hiệu năng chung. Không dùng kết quả F1 100% để cam kết không có lỗi. Web có giá trị giáo dục, giúp minh họa ảnh hưởng thay đổi điều khiển và hỗ trợ người rà soát; không dùng kết quả tự động để xử lý kỷ luật hay kết luận tác giả.

## KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN

Đề tài đã có các sản phẩm kỹ thuật: 3 rule có điều kiện và kiểm thử hành vi, mô đun AST/APTED, corpus 152 original và 792 cặp, 8 AST + JPlag, khóa validation, kết quả test và giao diện cục bộ. RQ1: Recall tăng 10,34 điểm % và F1 tăng 5,45 điểm % so AST gốc trên corpus. RQ2: R1 có ích độc lập, Full có lợi so ablation trong giao thức đã khóa, cần tách ảnh hưởng ngưỡng; R2/R3 độc lập không tăng tổng F1. RQ3: đối chứng chất lượng trên cùng cặp có lợi cho Full; chi phí normalize nhỏ trong mẫu và trung vị APTED/total thấp hơn, nhưng so thời gian trực tiếp với JPlag chưa tương đương. Không đánh đồng kết quả với chứng minh tương đương hành vi hoặc ưu thế trên mọi Python.

Hướng phát triển: mở rộng corpus nguồn mở đa dạng và nhãn độc lập có quyền, tăng số gia đình/mẫu thật, bổ sung hard negatives cùng miền; thiết kế benchmark JPlag/AST đồng phạm vi; thử các ca ngoài guard theo nghiên cứu riêng; phân tích độ nhạy threshold bằng một giao thức mới, không retune trên test hiện hành. Trước khi công bố, nhóm rà soát nhãn, phương pháp, nguồn, các bảng và luyện bảo vệ. Các quyết định/kinh phí phải đối chiếu phê duyệt thực tế; không xác nhận chi tiêu hay chữ ký chưa có bằng chứng.

## TÀI LIỆU THAM KHẢO

[1] Roy, C. K., Cordy, J. R., Koschke, R. (2009). Comparison and evaluation of code clone detection techniques and tools: A qualitative approach. Science of Computer Programming, 74(7), 470–495. https://doi.org/10.1016/j.scico.2009.02.007

[2] Jiang, L., Misherghi, G., Su, Z., Glondu, S. (2007). DECKARD: Scalable and accurate tree-based detection of code clones. ICSE, 96–105. https://doi.org/10.1109/ICSE.2007.30

[3] Pawlik, M., Augsten, N. (2016). Tree edit distance: Robust and memory-efficient. Information Systems, 56, 157–173. https://doi.org/10.1016/j.is.2015.08.004

[4] Falleri, J.-R., Morandat, F., Blanc, X., Martinez, M., Monperrus, M. (2014). Fine-grained and accurate source code differencing. ASE, 313–324. https://doi.org/10.1145/2642937.2642982

[5] Python Software Foundation. ast — Abstract syntax trees, Python 3.14. https://docs.python.org/3.14/library/ast.html

[6] apted 1.0.3, PyPI. https://pypi.org/project/apted/1.0.3/

[7] JPlag Project. JPlag release v4.3.0. https://github.com/jplag/JPlag/releases/tag/v4.3.0

[8] Streamlit Documentation. https://docs.streamlit.io/ (tài liệu kỹ thuật; phiên bản chạy 1.67.0)

[9] CPython source, v3.14.7. https://github.com/python/cpython/tree/v3.14.7/Lib ; trích đoạn/notice chi tiết trong manifest; data/licenses/PSF-Python-3.14.7.txt.

[10] pytest documentation. https://docs.pytest.org/ (công cụ kiểm thử tương thích với unittest, không phải thư viện tính metrics).

Tài liệu nền [1]–[7] được khảo sát tại docs/TONG_QUAN_TAI_LIEU.md với mức độ đọc và giới hạn cụ thể; [8]–[10] là nguồn kỹ thuật của công cụ/dữ liệu, không phải căn cứ chứng minh kết quả. Không tuyên bố khảo sát hệ thống toàn bộ công trình. Các tài liệu scikit-learn và khảo sát Roy–Cordy 2007 nêu trong đề cương chưa được dùng trực tiếp để tính metrics hoặc hỗ trợ kết luận.

## PHỤ LỤC — TRUY VẾT VÀ BÀN GIAO

| Sản phẩm | Đường dẫn |
|---|---|
| Đặc tả | docs/DAC_TA_R1_R2_R3.md; docs/BIEU_DIEN_AST.md; docs/DIEM_TUONG_DONG.md |
| Dữ liệu, provenance, giấy phép | data/manifest.json; data/licenses/; docs/DATASET_SCHEMA.md; docs/RA_SOAT_NHAN_M3.md |
| Khóa validation | results/m4/threshold_lock.json; validation_metrics.json; reproducibility.json |
| Test | results/official_results.json; ablation.csv; ablation_contrasts.csv; error_cases.json |
| Timing | results/timing.csv; timing_summary.csv; timing_metadata.json |
| Hình | results/figures/test_metrics.svg; rule_recall.svg; timing_by_size.svg |
| Hướng dẫn | README.md; docs/TAI_LAP.md; docs/KET_QUA_TAI_LAP_M6.md |
| Thảo luận/lỗi | docs/THAO_LUAN_KET_QUA.md; docs/PHAN_TICH_LOI.md |

Manifest canonical SHA256: b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a.

Threshold lock SHA256: 8f40833b7b010c02e3f340ad650242b1f78a1e5ac2b0bdbfe179ef4f49e41e71.

Official results SHA256 khi tạo: eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209.

Fingerprint điểm/nhãn/log (không timing): 028b0aa34e5883404046ac5a12faaf503f63d06b41f37977cb8a25e70735d4b2.

Git bàn giao M5: 5ba5b76. Hướng dẫn và bằng chứng M6 nằm ở các checkpoint tiếp theo; nhóm xác nhận trước khi nộp. Bản báo cáo Markdown này là bản nội dung tổng kết, chưa áp mẫu trình bày hành chính cuối của trường, không có chữ ký giả hoặc xác nhận nghiệm thu giả.
