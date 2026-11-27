# M0-08 — Tổng quan tài liệu và khoảng trống nghiên cứu

**Bản tổng quan nền tảng, 27/11/2026.** Bám mục 10, 11 và tài liệu tham khảo mục 14 của bản thuyết minh đề cương Nhóm 10 trong docs. Đây là khảo sát có định hướng, không phải tổng quan hệ thống đầy đủ; không khẳng định tính mới toàn cầu. Phân biệt kết luận của nguồn với định hướng của nhóm. Chưa có số liệu thực nghiệm của đề tài.

## 1. Mục đích và phương pháp khảo sát

Câu hỏi: (i) biểu diễn mã và cách đối sánh nào đã có; (ii) TED/APTED cung cấp gì và không cung cấp gì; (iii) cần thiết kế phép chuẩn hóa và đánh giá R1–R3 như thế nào để trả lời đúng RQ1–RQ3.

Đọc bản tác giả, trang công trình/abstract và tài liệu chính thức của dự án. Mỗi mục có địa chỉ tra cứu, mức đọc thực tế, nhận định về đóng góp sẵn có và liên hệ với nghiên cứu. Không suy ra một phương pháp không hỗ trợ quy tắc nào chỉ từ việc abstract không nhắc tới quy tắc đó.

## 2. Nền tảng khái niệm

Theo hệ thống phân loại thường dùng trong [1], clone Type-1 gần như đồng nhất ngoài khác biệt định dạng/chú thích; Type-2 có các thay đổi định danh hoặc literal theo định nghĩa; Type-3 có sửa đổi, chèn/xóa câu lệnh; Type-4 liên quan đến tương đồng chức năng mặc dù cú pháp có thể khác. Các định nghĩa cụ thể phụ thuộc công trình và tập chuẩn. R1–R3 có thể thay đổi hình dạng AST, nhưng không tự động gán mọi cặp vào Type-4 hoặc mọi cặp giống AST vào nhãn dương. Trong đề tài, cặp dương được xác định bằng nguồn gốc và phép biến đổi hợp lệ; cặp âm cần rà soát độc lập. Không lấy điểm APTED làm nhãn thật.

Phương pháp theo văn bản/token có thể nhạy với cách viết lại; phương pháp cấu trúc có thể khai thác phân cấp cú pháp. Không có bảo đảm chung rằng một họ phương pháp luôn thắng họ còn lại. Cần kiểm chứng trên cặp và nhãn chung.

## 3. Nguồn đã kiểm tra và bảng đối chiếu

| Nguồn (ID theo đề cương) | Đóng góp sẵn có / nội dung xác minh | Liên hệ với đề tài và giới hạn |
|---|---|---|
| [1] Roy, Cordy & Koschke (2009) | Khung phân loại kỹ thuật phát hiện clone, quy trình phát hiện và đánh giá định tính theo kịch bản chỉnh sửa Type-1 đến Type-4. | Căn cứ để phân loại biến thể và thiết kế đối chứng. Không phải số liệu định lượng riêng về R1–R3 của nhóm. |
| [2] Jiang và cộng sự (2007), DECKARD | Biểu diễn cây con bằng vector số, phân cụm theo khoảng cách Euclid để tìm cây tương đồng; công trình thử nghiệm trên các hệ mã C/Java. | Minh họa giá trị biểu diễn AST; không đồng nhất DECKARD với APTED. Chưa có bằng chứng trực tiếp từ abstract về hiệu quả của chính bộ R1–R3 trên dữ liệu Python của nhóm. |
| [3] Pawlik & Augsten (2016) | AP-TED nhằm tính tree edit distance với chiến lược tính toán hiệu quả về bộ nhớ; tài liệu của nhóm tác giả xác nhận bài toán cây có nhãn/thứ tự, ba thao tác chèn/xóa/đổi nhãn. | Thuật toán nền để đo khoảng cách. Cách gán nhãn AST, chi phí edit, điểm quy đổi và chuẩn hóa điều khiển là quyết định của ứng dụng, không phải bảo đảm ngữ nghĩa do APTED cung cấp. |
| [4] Falleri và cộng sự (2014), GumTree | Tính edit script mức AST có thao tác di chuyển, hướng đến phản ánh thay đổi mã nguồn giữa các phiên bản. | Cơ sở tham khảo phân tích cấu trúc, không phải APTED hay bài toán phân loại cặp clone đã gán nhãn. Không triển khai thêm công cụ diff/trace trong phạm vi đề tài. |
| [5] Python Software Foundation, ast | Đặc tả các nút AST và giao diện phân tích cú pháp của Python. | Cần dùng đúng trường và thứ tự trong cây; cấu trúc có thể thay đổi theo phiên bản Python. Parse không đồng nghĩa thực thi hoặc chứng minh tương đương. Ghim phiên bản và kiểm tra lỗi. |
| [6] apted trên PyPI | Gói hiện có triển khai APTED bằng Python, trang gói công bố bản 1.0.3 ngày 08/11/2017. | Tái sử dụng, không phát minh TED. Tuổi bản phát hành và classifier cũ không chứng minh tương thích Python 3.14; M1-03 phải kiểm thử trong môi trường riêng, ghi phiên bản. |
| [7] JPlag Project | Tính độ tương đồng từng cặp bài nộp, hỗ trợ Python qua frontend python3; tùy chọn min-tokens tác động độ nhạy và báo nhầm; xử lý cục bộ. | Đối chứng độc lập. M4-02 phải thử khả năng phân tích hàm, phiên bản Java/JPlag, tham số độ dài và các cặp không đủ điều kiện. Không so trực tiếp điểm thô AST với điểm JPlag, báo tỷ lệ bao phủ và dùng tập cặp chung để so công bằng. |

Các dòng giới hạn/liên hệ là phân tích của nhóm cho thiết kế hiện tại, không phải trích dẫn rằng tác giả đã kiểm chứng R1–R3 hay xác nhận phương pháp của nhóm tốt hơn.

## 4. Hồ sơ nguồn và mức độ kiểm tra

1. **[1]** Roy, C. K., Cordy, J. R., & Koschke, R. (2009). Comparison and evaluation of code clone detection techniques and tools: A qualitative approach. *Science of Computer Programming*, 74(7), 470–495. DOI: [10.1016/j.scico.2009.02.007](https://doi.org/10.1016/j.scico.2009.02.007). [Bản tác giả tại University of Saskatchewan](https://www.cs.usask.ca/~croy/papers/2009/RCK_SCP_Clones.pdf). Đã xem bản tác giả, abstract và phần mở đầu; không tuyên bố đã đọc hết bài. Trang nhà xuất bản trả 403 khi mở trực tiếp.
2. **[2]** Jiang, L., Misherghi, G., Su, Z., & Glondu, S. (2007). DECKARD: Scalable and accurate tree-based detection of code clones. *ICSE 2007*, 96–105. DOI: [10.1109/ICSE.2007.30](https://doi.org/10.1109/ICSE.2007.30). [Hồ sơ công trình và abstract trên hệ thống nghiên cứu SMU](https://smusg.elsevierpure.com/en/publications/deckard-scalable-and-accurate-tree-based-detection-of-code-clones/). Đã đối chiếu tác giả, năm, DOI, abstract và nội dung phương pháp ở mức abstract.
3. **[3]** Pawlik, M., & Augsten, N. (2016). Tree edit distance: Robust and memory-efficient. *Information Systems*, 56, 157–173. DOI: [10.1016/j.is.2015.08.004](https://doi.org/10.1016/j.is.2015.08.004). [Trang công trình](https://www.sciencedirect.com/science/article/pii/S0306437915001611); [trang chính thức nhóm nghiên cứu TED](https://tree-edit-distance.dbresearch.uni-salzburg.at/). Đã xác minh nội dung abstract xuất hiện trong kết quả tra cứu và trang tác giả; nhà xuất bản trả 403 khi mở trực tiếp; không tuyên bố đã thẩm định toàn bộ bài hoặc các định lý phức tạp.
4. **[4]** Falleri, J.-R., Morandat, F., Blanc, X., Martinez, M., & Monperrus, M. (2014). Fine-grained and accurate source code differencing. *ASE 2014*, 313–324. DOI: [10.1145/2642937.2642982](https://doi.org/10.1145/2642937.2642982). [Bản tác giả tại LaBRI](https://www.labri.fr/perso/xblanc/data/papers/ASE14.pdf). Đã đọc abstract và introduction, đối chiếu thông tin công trình.
5. **[5]** Python Software Foundation. [ast — Abstract syntax trees](https://docs.python.org/3/library/ast.html). Tài liệu kỹ thuật chính thức (trang động); đối chiếu lại tài liệu đúng phiên bản Python lúc triển khai.
6. **[6]** [apted — Python APTED algorithm for the Tree Edit Distance, PyPI](https://pypi.org/project/apted/). Đã xem trang gói và metadata phát hành. Phân biệt tác giả thuật toán [3] với người duy trì gói Python; không gán tên tác giả gói nếu chưa kiểm chứng metadata.
7. **[7]** JPlag Project. [JPlag repository chính thức](https://github.com/jplag/JPlag), [hướng dẫn CLI](https://github.com/jplag/JPlag/wiki/1.-How-to-Use-JPlag). Đã đọc README, bảng ngôn ngữ và tùy chọn min-tokens. Trang động; không mặc định phiên bản này tương thích với máy.

Ngày kiểm tra nguồn: 27/11/2026. Các ID [8] Streamlit, [9] scikit-learn, [10] pytest và [11] khảo sát Roy–Cordy (2007) trong đề cương được giữ là tài liệu cần nghiên cứu tiếp khi triển khai chức năng liên quan, chưa tính vào 7 nguồn đã kiểm tra ở đây. Không sao chép nguyên văn bài báo.

## 5. Khoảng trống giới hạn và đóng góp dự kiến

Trong **phạm vi các nguồn đã kiểm tra**, chưa có số liệu trực tiếp đủ để trả lời ba câu hỏi của đề tài trên một tập hàm Python có quan hệ nguồn gốc và ba loại biến đổi được định nghĩa ở mục 11.2 đề cương. Đây là khoảng trống **bằng chứng thực nghiệm cụ thể**, không phải tuyên bố chưa ai từng chuẩn hóa cấu trúc điều khiển hoặc phát minh thuật toán mới.

Đóng góp dự kiến gồm: (1) đặc tả R1–R3 có tiền điều kiện, phản ví dụ và log bỏ qua; (2) quy trình AST chuẩn hóa + APTED nhất quán với baseline; (3) dữ liệu có nhãn và split theo nguồn gốc, có thể tái lập; (4) bằng chứng thực nghiệm về chất lượng, lỗi và chi phí. Giá trị đóng góp còn phụ thuộc kết quả thật.

| Khoảng trống cần kiểm chứng | Câu hỏi | Thiết kế để trả lời |
|---|---|---|
| Thay đổi chất lượng sau chuẩn hóa so với AST gốc | RQ1 | Full so AST gốc, cùng cặp/nhãn/cost; chênh lệch Recall và F1 trên test khóa |
| Mức tác động riêng và tương tác từng quy tắc | RQ2 | 8 cấu hình AST; từng R và leave-one-out; Recall theo nhóm R, FP/FN |
| Đánh đổi chất lượng và chi phí, giới hạn của đối chứng | RQ3 | AST gốc/Full/JPlag trên điều kiện so sánh phù hợp, báo coverage; đo lặp từng bước parse/normalize/APTED và cỡ cây |

RQ nguyên văn lưu tại docs/DAC_TA_R1_R2_R3.md, lấy từ mục 10.2 đề cương; bảng này là ánh xạ phương pháp đo, không thay RQ.

## 6. Yêu cầu đưa sang M1–M5

- M1-01: cùng một biểu diễn cây có nhãn/thứ tự và cost cho tất cả cấu hình AST; ghi rõ thuộc tính phi cấu trúc bị bỏ. M1-03/04: xác minh APTED, công thức và trường hợp biên; test cây giống nhau distance=0.
- M2: chốt tiền điều kiện theo đề cương, ca phản ví dụ, thứ tự và idempotence. Không coi finite test là chứng minh ngữ nghĩa tổng quát.
- M3: 120–180 hàm gốc, >=250 cặp dương và >=250 cặp âm sau split; nguồn/giấy phép rõ, hard negatives, seed, kiểm tra hành vi trên mẫu tin cậy; split theo gia đình 60/20/20. Tránh dùng cùng bộ chuẩn hóa để tự xác định nhãn dương và đánh giá chính nó.
- M4: tất cả cấu hình AST chỉ khác bật/tắt quy tắc; JPlag có threshold riêng chọn trên validation, kiểm tra thiếu điểm, không tự điền 0. Báo Precision/Recall/F1/FPR=FP/(FP+TN), Recall nhóm, thời gian và mẫu số.
- M5: test độc lập sau khi khóa, báo số ca đánh giá và thiếu, ablation, FP/FN, hiệu năng. Không ép kết quả phải tăng; nếu mẫu ít hoặc kết quả bất lợi ghi rõ. Không lấy điểm cao để kết luận đạo văn.
- M6: viết báo cáo theo đúng bốn chương trong mục 12.1 của đề cương; số liệu truy được về dữ liệu/phiên bản/commit. Pytest là công cụ nêu trong đề cương, cần chuẩn bị ở môi trường riêng khi triển khai; giữ test unittest đang có và kiểm tra tương thích runner.

## 7. Kết luận và điều kiện nghiệm thu M0-08

Đã kiểm tra 7 nguồn nền tảng (4 công trình và 3 tài liệu kỹ thuật chính thức), đối chiếu đóng góp/phạm vi, ánh xạ cả RQ1–RQ3, xác định khoảng trống có giới hạn và các yêu cầu thực nghiệm. M0-08 hoàn tất ở mức khảo sát nền tảng; cần đọc sâu và bổ sung tài liệu trong quá trình nghiên cứu, không coi đây là tổng quan hệ thống hoặc bằng chứng tính mới toàn cầu. Chưa có kết quả nghiên cứu để khẳng định hiệu quả R1–R3.
