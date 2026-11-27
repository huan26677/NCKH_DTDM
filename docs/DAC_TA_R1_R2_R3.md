# M0-05 / M2-01 — Câu hỏi nghiên cứu và đặc tả R1–R3

**Phiên bản 1.0 (rules-v1) — Đặc tả kỹ thuật dùng cho triển khai M2.** Mục 11 là quyết định triển khai hiện hành, thay thế các lựa chọn còn mở trong bản v0.2 bên dưới. Người dùng đã báo GVHD “ok” và yêu cầu triển khai tiếp; ghi nhận phạm vi triển khai theo yêu cầu đó, không ghi thay chữ ký/ý kiến riêng của từng thành viên.

Căn cứ: bản DOCX thuyết minh đề cương Nhóm 10 hiện có trong `docs/` (mục 9, 10.2, 11.2–11.4, 12.1), roadmap và parser hiện tại. Ngày 27/11/2026 người dùng thông báo GVHD phản hồi “ok” và yêu cầu tiếp tục. RQ1–RQ3 dưới đây trích đúng mục 10.2; hướng chuẩn hóa và giới hạn kỹ thuật cụ thể vẫn là đề xuất để M2-01 chốt, không suy diễn rằng GVHD đã duyệt từng điều kiện. M0-05 không cài thuật toán R1–R3.

## 1. Bài toán, mục tiêu và giả thuyết

**Bài toán:** phát hiện cặp hàm Python có quan hệ mã trùng lặp trong phạm vi biến đổi cấu trúc điều khiển đã định nghĩa, thay vì chỉ tìm cấu trúc giống hệt. Một cặp cùng nguồn có thể có AST khác nhau do đổi cách viết if/else, if lồng hoặc return sớm.

**Mục tiêu:** chuẩn hóa có điều kiện một số cấu trúc điều khiển, dùng cùng biểu diễn AST có thứ tự và APTED để đo tương đồng trước/sau. Đánh giá xem có tăng khả năng nhận diện cặp dương do các biến đổi này mà không làm tăng báo nhầm quá mức hay không.

**Giả thuyết làm việc:** chuẩn hóa phù hợp có thể giảm khác biệt cấu trúc không cần thiết trên cặp dương. Tuy nhiên, chuẩn hóa cũng có thể làm các cặp âm giống nhau hơn và tăng chi phí xử lý. Không giả định trước hiệu quả tăng hay kết quả vượt JPlag.

### Câu hỏi nghiên cứu theo đề cương (mục 10.2)

| ID | Câu hỏi | Đối chiếu / phương pháp kiểm chứng | Kết quả cần báo |
|---|---|---|---|
| RQ1 | Việc áp dụng các quy tắc chuẩn hóa cấu trúc điều khiển có làm thay đổi Recall và F1 so với phương án AST gốc hay không, và mức thay đổi là bao nhiêu? | Full so với AST gốc trên cùng cặp có nhãn; ngưỡng riêng chọn trên validation | Recall, F1 và chênh lệch đo được; kèm Precision/FPR |
| RQ2 | Mỗi quy tắc R1, R2 và R3 ảnh hưởng như thế nào đến khả năng phát hiện đúng, phát hiện nhầm và bỏ sót trong từng nhóm dữ liệu? | R1/R2/R3 riêng; Full so với Full bỏ lần lượt R1/R2/R3; Recall theo loại biến đổi; phân tích FP/FN | Chênh lệch chỉ số, số mẫu theo nhóm, tác động bất lợi nếu có |
| RQ3 | Việc chuẩn hóa AST ảnh hưởng như thế nào đến thời gian xử lý và chất lượng nhận diện so với AST gốc và JPlag trong cùng điều kiện thực nghiệm? | Đo lặp parse/normalize/APTED theo cỡ cây, đối chiếu chất lượng và thời gian trên cặp chung có thể đánh giá, báo coverage JPlag | Precision/Recall/F1/FPR, thời gian, độ biến thiên, số ca không đủ điều kiện |

M4 dùng validation để chọn ngưỡng/cấu hình; M5 dùng test độc lập. Không dùng nhãn test để điều chỉnh. Báo riêng kết quả JPlag trên tập cặp có thể đánh giá và độ bao phủ; không điền điểm giả.

## 2. Phạm vi và hợp đồng chung

- Đơn vị so sánh: một hàm Python cấp tệp. Parser hiện tại nhận cả FunctionDef và AsyncFunctionDef; bản thảo đề xuất **chỉ chuẩn hóa FunctionDef đồng bộ**, giữ nguyên async, không đi vào hàm/class lồng. Phạm vi chính thức do GVHD xác nhận ở M2-01.
- Đầu vào: AST của một hàm hợp lệ lấy từ mã nguồn, cấu hình tập quy tắc bật. Cú pháp sai hoặc đầu vào không phải hàm phải được báo lỗi. AST parse thành công không bảo đảm chương trình hợp lệ khi biên dịch (ví dụ return ngoài hàm).
- Đầu ra đề xuất: bản sao AST đã chuẩn hóa, danh sách sự kiện áp dụng/bỏ qua, tên quy tắc, lý do, đường dẫn nút và vị trí nguồn nếu có. Không sửa AST gốc; tắt hết quy tắc phải giữ nguyên cấu trúc.
- Mỗi quy tắc có hướng chuẩn cố định; không áp dụng phép thuận/nghịch luân phiên. Không dùng AST normalized như chương trình tự động sửa mã người dùng; mục đích là biểu diễn cho so khớp.
- Đi vào danh sách statement của thân hàm và các nhánh If trong phạm vi cho phép; không tự mở rộng vào loop, try/finally, with, match, class, nested function, async hoặc các phạm vi chưa được đặc tả. Không phân tích xuyên hàm. M2-01 có thể mở rộng có kiểm chứng.
- Giữ nguyên nội dung biểu thức, thứ tự đánh giá, thứ tự các statement và giá trị trả về trong phạm vi mô tả. Không đảo toán tử so sánh thay cho not, không sắp xếp toán hạng, không xóa mã khác ngoài mẫu, không đổi tên biến như đóng góp nghiên cứu.
- So sánh AST bỏ thông tin vị trí theo quy ước sẽ chốt ở M1-01; không loại thuộc tính ngữ nghĩa tùy tiện. Khi cần kiểm tra cấu trúc dùng `ast.dump(..., include_attributes=False)`; không lấy số nút làm điểm tương đồng.
- Tất cả ví dụ mã trong tài liệu do AI soạn cho dự án, chỉ dùng như fixture minh họa. Không thực thi mã upload; test hành vi chỉ được chạy offline trên mã tin cậy do nhóm kiểm soát. Không khẳng định tương đương ngữ nghĩa tổng quát cho Python, đặc biệt với quan sát mã nguồn, traceback, tracing, introspection hoặc hành vi ngoài phạm vi mô hình.

## 3. R1 — Đảo điều kiện và hoán đổi nhánh if/else

**Mục đích:** chuẩn hóa hai cách viết có điều kiện phủ định và hai nhánh đảo vị trí.

**Dạng chuẩn đề xuất:** If với test C không có UnaryOp(Not) ở gốc; If(test=Not(C), body=B, orelse=A) → If(test=C, body=A, orelse=B). Nếu test đã là C thì giữ nguyên. Chỉ loại đúng lớp not rõ ràng, không dùng biến đổi đại số, không suy ra phép phủ định so sánh.

**Tiền điều kiện:**
1. Nút là ast.If, body và orelse không rỗng. Không mở rộng elif; bảo thủ loại mẫu có nhánh chỉ chứa một If có cấu trúc có thể là elif (AST không phân biệt elif với else: if tương ứng).
2. Test gốc là ast.UnaryOp với op ast.Not; operand không phải ast.UnaryOp(Not). Với dạng đã chuẩn, ghi already_canonical thay vì đảo lại. Phạm vi sơ bộ loại điều kiện có BoolOp ở gốc, IfExp, NamedExpr, Await, Yield/YieldFrom trong điều kiện hoặc mẫu điều kiện phức tạp chưa phân tích; M2-01 chốt chính xác predicate.
3. Hai nhánh hoán đổi nguyên vẹn trong cùng nút, không di chuyển statement ra khối khác. Nếu có cấu trúc ngoài phạm vi xử lý hoặc không chắc điều kiện, bỏ qua.
4. Khi thực hiện chỉ xây lại test và đổi hai danh sách statement; không tự đổi dấu > thành <=, == thành != v.v. Python cho phép overload phép so sánh và NaN.

**R1-P01 — Cặp hợp lệ (trước / dạng chuẩn).**

<!-- fixture:R1-P01-A -->
```python
def classify(x):
    if not (x > 0):
        return "nonpositive"
    else:
        return "positive"
```

<!-- fixture:R1-P01-B -->
```python
def classify(x):
    if x > 0:
        return "positive"
    else:
        return "nonpositive"
```

Kỳ vọng: R1 đưa A về cùng cấu trúc với B; B giữ nguyên khi chỉ bật R1; x âm, 0, dương, float NaN cho hành vi giống nhau trong ví dụ. Đây không phải số liệu APTED đã đo.

**R1-N01 — Không có else, không được tự thêm nhánh.**

<!-- fixture:R1-N01 -->
```python
def classify(x):
    if not (x > 0):
        return "nonpositive"
    return "positive"
```

Kỳ vọng: khi chỉ bật R1, giữ nguyên (missing_else). Có thể R3 nhận dạng nếu bật R3 và đúng điều kiện; không coi R1 tự có quyền biến đổi R3.

**R1-N02 — Phản ví dụ thay toán tử sai.**

<!-- fixture:R1-N02-A -->
```python
def classify(x):
    if not (x > 0):
        return "nonpositive"
    else:
        return "positive"
```

<!-- fixture:R1-N02-B -->
```python
def classify(x):
    if x <= 0:
        return "nonpositive"
    else:
        return "positive"
```

Với x = float("nan"), A trả nonpositive, B trả positive. Không dùng cách thay toán tử như trên để tạo nhãn dương hợp lệ. Không khẳng định mọi cặp có dạng so sánh đối lập là clone.

**R1-N03 — Điều kiện phủ định nhiều lớp.**

<!-- fixture:R1-N03 -->
```python
def classify(x):
    if not not x:
        return 1
    else:
        return 0
```

Kỳ vọng: bản đặc tả bảo thủ bỏ qua (unsupported_condition); không làm rút gọn tùy ý nếu chưa chốt.

## 4. R2 — Gộp if lồng trực tiếp thành and

**Mục đích:** đưa điều kiện tuần tự lồng nhau về một dạng BoolOp(And) trong ngữ cảnh kiểm tra điều kiện.

**Dạng chuẩn đề xuất:** If(test=A, body=[If(test=B, body=S, orelse=[])], orelse=[]) → If(test=BoolOp(And,[A,B]), body=S, orelse=[]). Với chuỗi if lồng dài hơn, có thể ghép chuỗi tối đa từ ngoài vào trong theo thứ tự A,B,C...; chốt chi tiết tại M2-01. Không biến and thành or; không đổi thứ tự toán hạng; không dùng bitwise &.

**Tiền điều kiện:**
1. If ngoài không có else; body chứa đúng một If trong; If trong không có else. Không có bất kỳ statement trung gian nào.
2. Trong phiên bản sơ bộ, mỗi điều kiện thành phần là biểu thức đơn giản (Name/Constant/Compare/Call hoặc biểu thức được M2-01 xác nhận), không có BoolOp, IfExp, NamedExpr, Await, Yield/YieldFrom bên trong. Không giả định Call không có tác dụng phụ: giữ đúng thứ tự, số lần đánh giá và cơ chế short-circuit trong ngữ cảnh if. Không thực thi Call để đoán an toàn.
3. Có thể chuẩn hóa chuỗi if liên tiếp đúng mẫu thành một and phẳng, chỉ ghép các điều kiện thuộc chuỗi đã kiểm tra; không gộp các biểu thức and lồng sẵn không rõ cấu trúc. Dạng đã là and phẳng được giữ nguyên nếu không có mẫu if lồng để xử lý.
4. Bảo toàn toàn bộ S, phạm vi statement, nhánh sai và thứ tự kiểm tra. Không đưa biểu thức and vào ngữ cảnh gán giá trị, nơi kết quả có thể là một toán hạng chứ không phải bool.

**R2-P01 — Cặp hợp lệ.**

<!-- fixture:R2-P01-A -->
```python
def eligible(a, b):
    if a:
        if b:
            return True
    return False
```

<!-- fixture:R2-P01-B -->
```python
def eligible(a, b):
    if a and b:
        return True
    return False
```

Kỳ vọng: A và B có cùng AST chuẩn khi chỉ bật R2; kiểm tra bốn cặp bool. B không được bị tách ngược thành if lồng. Test hành vi M2 phải kiểm chứng thứ tự và số lần gọi __bool__/Call, kể cả ngoại lệ và short-circuit.

**R2-N01 — Có else ở if trong.**

<!-- fixture:R2-N01 -->
```python
def eligible(a, b):
    if a:
        if b:
            return 1
        else:
            return 2
    return 0
```

Kỳ vọng: giữ nguyên (inner_else). Nếu gộp bừa, trường hợp a=True,b=False mất nhánh trả 2.

**R2-N02 — Có statement trung gian.**

<!-- fixture:R2-N02 -->
```python
def eligible(a, b, events):
    if a:
        events.append("a")
        if b:
            return True
    return False
```

Kỳ vọng: giữ nguyên (intervening_statement). Với a=True,b=False, việc bỏ/di chuyển append làm thay đổi tác dụng phụ.

## 5. R3 — Return sớm và if/else

**Mục đích:** thống nhất dạng return sớm với if/else có hai nhánh return.

**Dạng chuẩn đề xuất:** trong cùng danh sách statement, If(test=C, body=[Return(A)], orelse=[]), Return(B) liền kề → If(test=C, body=[Return(A)], orelse=[Return(B)]). Không tự chuyển ngược. Giữ nguyên các statement trước/sau.

**Tiền điều kiện:**
1. Hai node là ast.If và ast.Return kề nhau tại cùng danh sách statement, không có else ở If.
2. Body của If chứa đúng một ast.Return; không chấp nhận thân có các đường thoát phức tạp hoặc các statement thêm.
3. Return ngay sau thuộc cùng hàm đồng bộ và cùng khối được phép; không nhấc return qua loop, try/finally, with, match, scope hàm lồng hoặc biên khối.
4. Chuyển nguyên vẹn giá trị return (kể cả None nếu M2-01 xác nhận); không đánh giá/di chuyển giá trị ra khỏi nhánh, không thay đổi thứ tự đánh giá điều kiện. Dạng if/else có hai return đã chuẩn thì giữ nguyên.

**R3-P01 — Cặp hợp lệ.**

<!-- fixture:R3-P01-A -->
```python
def label(x):
    if x > 0:
        return "positive"
    return "nonpositive"
```

<!-- fixture:R3-P01-B -->
```python
def label(x):
    if x > 0:
        return "positive"
    else:
        return "nonpositive"
```

Kỳ vọng: AST chuẩn giống nhau khi chỉ bật R3; với x=-1,0,1, cùng kết quả. Không dùng số TED đoán trước; M1/M2 sẽ đo thật.

**R3-N01 — Thân if không phải return duy nhất.**

<!-- fixture:R3-N01 -->
```python
def label(x, events):
    if x > 0:
        events.append(x)
    return "done"
```

Kỳ vọng: giữ nguyên (body_not_single_return). Nếu bừa đưa return "done" vào else, x>0 không còn trả "done".

**R3-N02 — Có câu lệnh xen giữa.**

<!-- fixture:R3-N02 -->
```python
def label(x, events):
    if x > 0:
        return "positive"
    events.append(x)
    return "nonpositive"
```

Kỳ vọng: giữ nguyên (not_adjacent_return); không tự kéo lệnh append hoặc return vào else.

**R3-N03 — Return ở khối khác.**

<!-- fixture:R3-N03 -->
```python
def label(x, enabled):
    if enabled:
        if x > 0:
            return "positive"
    return "nonpositive"
```

Kỳ vọng: R3 không gộp if trong với return ngoài; if ngoài cũng không có body chỉ chứa Return. Nếu bật R2 riêng có thể gộp hợp lệ if lồng, sau đó cấu hình tổ hợp cần kiểm tra R3 trên AST mới.

## 6. Kết hợp quy tắc và nhật ký (đề xuất để M2-01/M2-05 chốt)

- Thực hiện trên bản sao sâu của AST. Bật riêng từng R hoặc tổ hợp; dùng thứ tự đề xuất **R2 → R3 → R1**, theo traversal xác định. R2 có thể mở mẫu R3, R3 tạo if/else cho R1; khi R1 thay cấu trúc nhánh có thể tạo cơ hội cho lần quét sau.
- Thực hiện các lượt quét xác định tới khi AST ổn định; yêu cầu chứng minh tiến triển hữu hạn đối với mẫu được hỗ trợ (giảm số If lồng/Return liền kề chưa chuẩn/Not có thể loại; kiểm tra lại các tương tác). Có giới hạn số lượt hoặc phát hiện trạng thái lặp, báo lỗi hội tụ và giữ nguyên AST gốc của hàm nếu không đạt. Không coi chạy tới giới hạn là thành công.
- Yêu cầu idempotence: với cùng tập quy tắc, normalize(normalize(T)) có cấu trúc như normalize(T); baseline tắt hết bằng AST gốc; chuẩn hóa không làm hỏng AST.
- Log tối thiểu: rule, status (applied/skipped/already_canonical/error), reason, node_path, pass_index, vị trí nguồn nếu còn xác định. Ví dụ reason: missing_else, unsupported_condition, inner_else, outer_else, intervening_statement, body_not_single_return, not_adjacent_return, unsupported_scope, already_canonical, nonconvergent.
- Chỉ quy tắc đang bật mới được biến đổi; khi lỗi không được trả điểm trên một AST lỗi hoặc coi đầu vào ngoài phạm vi là clone. Đánh giá R1/R2/R3 riêng và tổ hợp đúng 8 cấu hình của roadmap; log là thông tin giải thích, không trực tiếp làm đặc trưng tính điểm.

## 7. Danh mục ca kiểm thử chuyển giao sang M2

| ID | Mục tiêu | Kỳ vọng |
|---|---|---|
| R1-P01 | Phủ định một lớp, hai nhánh | AST dạng chuẩn như B; giữ kết quả với -1, 0, 1, NaN; lần 2 không đổi |
| R1-N01 | Thiếu else | R1 không sửa |
| R1-N02 | NaN và đổi toán tử sai | Hai cách thay dấu cho hành vi khác; cấm rewrite dấu |
| R1-N03 | not lồng | Bỏ qua theo đặc tả bảo thủ |
| R1-E01 | elif và else chứa if | Bỏ qua mẫu không phân biệt chắc chắn |
| R2-P01 | if lồng trực tiếp | Cùng dạng and, bốn tổ hợp bool |
| R2-N01 | else trong hoặc ngoài | Không gộp |
| R2-N02 | Lệnh xen giữa | Không gộp, giữ tác dụng phụ |
| R2-E01 | Call/__bool__ có dấu vết và ngoại lệ | Đánh giá đúng thứ tự, số lần, không gọi b khi a sai |
| R2-E02 | Chuỗi lồng 3 if | Nếu thuộc phạm vi được duyệt, dạng and phẳng và idempotent |
| R3-P01 | Return liền kề | Cùng dạng if/else, giữ giá trị trả về |
| R3-N01/N02/N03 | Không phải return duy nhất, lệnh xen, khác khối | Giữ nguyên |
| R3-E01 | Return None, biểu thức có tác dụng phụ | Chỉ biến đổi nếu được duyệt; giữ nhánh và thứ tự |
| C-01 | R3 tạo cơ hội R1, R2 tạo cơ hội R3 | Kết hợp dừng, kết quả ổn định và đúng ngữ cảnh |
| C-02 | Tắt hết R, từng R, 3 tổ hợp 2 R, Full | Đúng 8 cấu hình; chỉ bật R được chọn; AST gốc không bị sửa |
| C-03 | Gọi chuẩn hóa lần hai, nhiều hàm/async/nested | Idempotence trên ca hỗ trợ; bỏ qua phạm vi ngoài đặc tả |
| C-04 | Cú pháp lỗi, giới hạn độ sâu/kích thước | Báo lỗi có kiểm soát, không thực thi mã upload |

Các ca trên là yêu cầu kiểm thử, không phải kết quả kiểm thử thuật toán. Kiểm tra cú pháp các fixture của tài liệu và thử hành vi trực tiếp trên ví dụ tin cậy chỉ xác nhận tính hợp lý của ví dụ, không xác nhận bộ chuẩn hóa đã chạy.

## 8. Thiết kế dữ liệu và đối chứng liên quan

- M3 xây dựng 120–180 hàm gốc và tối thiểu 250 cặp dương + 250 cặp âm **sau chia**, theo nguồn gốc/giấy phép, nhãn được rà soát. Cặp dương từ biến đổi hợp lệ phải có provenance, không tạo bằng chính điểm tương đồng để gán nhãn.
- Không dùng chính bộ chuẩn hóa cần đánh giá để mặc nhiên chứng nhận mọi cặp dương: kiểm tra mẫu sinh độc lập, kiểm chứng hành vi trên fixture tin cậy, có ca biến đổi tổ hợp và hard negatives. Phân biệt kết quả trên dữ liệu tổng hợp R1–R3 với khả năng khái quát ngoài phạm vi.
- Chia theo source_family_id 60/20/20, không để biến thể cùng nguồn ở nhiều tập; không để cặp chéo split. M1-01 chốt nhãn/chi phí; M1-04 chốt công thức điểm. M4 giữ nguyên các yếu tố đó, chỉ thay tập quy tắc; JPlag dùng thang điểm và ngưỡng riêng.
- Không mặc nhiên xem điểm tương đồng cao là tương đương ngữ nghĩa hoặc bằng chứng đạo văn.

## 9. Các quyết định nhóm/GVHD cần rà soát

| Nội dung | Đề xuất hiện tại | Trạng thái |
|---|---|---|
| RQ1–RQ3 | Nguyên văn mục 10.2 đề cương | Đã đối chiếu ngày 27/11/2026 |
| Phạm vi cú pháp | Hàm đồng bộ cấp tệp; thân hàm và nhánh if; loại ngữ cảnh phức tạp | Chờ GVHD xác nhận |
| R1 | Dạng chuẩn không có Not gốc; không thay toán tử | Chờ M2-01 |
| R2 | Gộp chuỗi if trực tiếp không else; giữ thứ tự, không gộp ngoài predicate | Chờ M2-01 |
| R3 | If một Return và Return kế tiếp cùng khối → if/else | Chờ M2-01 |
| Tổ hợp | R2 → R3 → R1, quét xác định, điều kiện hội tụ/idempotence | Chờ M2-01/M2-05 kiểm chứng |
| Nhãn, thang điểm và cost APTED | Giữ nhất quán giữa baseline và các biến thể | Chốt M1-01/M1-04 |

**Điều kiện hoàn tất M0-05:** đủ RQ1–RQ3 theo đề cương, phạm vi/đầu vào/đầu ra, tiền điều kiện, ví dụ hợp lệ và phản ví dụ từng R, xử lý bỏ qua, kế hoạch kiểm thử, giới hạn. Người dùng đã yêu cầu tiếp tục sau phản hồi “ok” của GVHD; ghi nhận đồng ý tiếp tục công việc, không ghi thay xác nhận của từng thành viên. M2-01 vẫn phải xác nhận thiết kế kỹ thuật cuối. Chuỗi if dài hơn hai chỉ là khả năng mở rộng cần duyệt, không phải yêu cầu cốt lõi. Mục 11.4 đề cương nêu pytest; bộ unittest hiện có vẫn được giữ, bổ sung/kiểm tra pytest trong môi trường riêng ở giai đoạn triển khai, không cài toàn máy ở M0.

## 10. Bằng chứng rà soát kỹ thuật bản thảo

- Đã đối chiếu nội dung với roadmap và kế hoạch chi tiết M0/M2: đủ RQ1–RQ3, ba quy tắc có mẫu đúng và phản ví dụ, danh mục kiểm thử và giới hạn; không có tuyên bố kết quả thực nghiệm đã đo.
- Đã trích chính xác 15 khối `fixture` (theo ID trong tài liệu), kiểm tra ID không trùng, từng khối có đúng một `FunctionDef` cấp tệp, `ast.parse` và `compile` đều thành công. Chỉ phân tích/biên dịch, không thực thi các fixture. Lần kiểm tra đầu đặt nhầm số lượng 14; đã sửa điều kiện đếm thành danh sách đủ 15 ID và chạy lại thành công.
- `python -m unittest discover -s tests -v`: 16/16 kiểm thử nền đạt (5 parser, 11 tracker). `python scripts/progress.py check`: đạt; 40 task, không lỗi ID/phụ thuộc vòng. Chưa có triển khai hoặc test thuật toán R1–R3.
- Cập nhật 27/11/2026: đã đọc DOCX đề cương có trong docs, đối chiếu mục 10.2 và 11.2–11.4; sửa RQ đúng nguyên văn. Người dùng báo GVHD “ok” và yêu cầu làm tiếp. Chưa có biên bản/ký duyệt của đơn vị quản lý hoặc xác nhận riêng từng chi tiết kỹ thuật; chưa chốt M2-01.

## 11. M2-01 — Chốt hợp đồng triển khai rules-v1

Đã đọc lại mục 11.2 của DOCX đề cương và nhật ký phản hồi GVHD. Ba hướng biến đổi đúng đề cương, không mở rộng sang phép đổi tên, phủ định toán tử, hoặc tương đương tổng quát. Baseline M1 giữ nguyên schema ast-fields-v1, unit cost và công thức điểm. Các lựa chọn dưới đây do AI triển khai bảo thủ theo yêu cầu tiếp tục của người dùng; nhóm cần tự rà soát khi bàn giao, không suy diễn GVHD đã phê duyệt từng predicate.

**Phạm vi:** FunctionDef đồng bộ, không chứa Yield/YieldFrom (bảo thủ kể cả trong hàm lồng). Chỉ duyệt danh sách statement thân hàm và các nhánh If; loop, try/try-star, with, match, class, hàm lồng là khối không duyệt. Không chuẩn hóa decorator, default, annotation hay biểu thức độc lập. Không di chuyển nhánh chứa các khối không duyệt ở R1/R2. Giữ nguyên AsyncFunctionDef. API nhận AST đã hợp lệ do select_function cung cấp; dùng giới hạn nguồn/cây của M1. Không thực thi mã người dùng. AST là biểu diễn nghiên cứu, không tự sửa tệp nguồn.

**Điều kiện đơn giản P(C):** gốc Name, Constant, Compare hoặc Call; bên trong không có BoolOp, IfExp, NamedExpr, Await, Yield/YieldFrom, Lambda, comprehension/generator expression. Không tự đánh giá biểu thức. R2 chấp nhận thêm một Not trực tiếp trên P(C). Không tuyên bố Call thuần khiết; bảo toàn thứ tự và số lần kiểm tra chân trị trong ngữ cảnh if, kiểm thử với đối tượng __bool__, hàm gọi, ngoại lệ.

| Quy tắc | Predicate và dạng chuẩn | Trường hợp bỏ qua |
|---|---|---|
| R1 | If hai nhánh không rỗng; test là Not(C) với P(C); không có nhánh chỉ chứa một If; không chứa khối không duyệt trong hai nhánh. Loại Not và đổi nguyên vẹn body/orelse. | Thiếu else, elif/else:if mơ hồ (kể cả nhánh body chỉ có If), not lồng/điều kiện ngoài P, khối phức tạp; dạng không có Not giữ nguyên. |
| R2 | If ngoài chỉ có một If trong; cả hai không else; A/B thỏa P hoặc một Not trực tiếp trên P; thân If trong không chứa khối không duyệt. Thay test bằng And(A,B), lấy nguyên thân trong. | Else ở một trong hai If, statement xen, điều kiện phức tạp; không làm phẳng chuỗi >2 thành and nhiều toán hạng. Nếu có chuỗi dài, có thể áp dụng cặp cục bộ đúng mẫu, kết quả còn if lồng và and, không gộp tiếp với BoolOp sẵn có. |
| R3 | If không else, thân đúng một Return, statement kế tiếp là Return cùng danh sách; chuyển nguyên Return kế tiếp thành orelse. Return None/return trống được chấp nhận; giữ nguyên test và cả hai biểu thức trả về, kể cả BoolOp từ R2. | Có else, thân khác mẫu, có lệnh xen, khác khối, generator/async hoặc vị trí không duyệt. |

**Tổ hợp:** deep copy; duyệt tiền thứ tự, danh sách statement từ trái sang phải, xử lý các rule bật theo R2 → R3 → R1, lặp lượt nếu còn phép biến đổi. Mỗi phép R2 giảm số If, R3 giảm một Return ở danh sách ngoài bằng cách chuyển vào else (không giảm tổng Return, nhưng tăng số If có else), R1 giảm một Not; không có rule tạo If hoặc Not mới, R3 không xóa else, R2 chỉ bỏ If trong không else. Tổng số bước hữu hạn: R2 tối đa số If ban đầu, R3 tối đa số If ban đầu, R1 tối đa số Not ban đầu. Dùng giới hạn lượt dựa số nút AST ban đầu (3*n+1), lỗi rõ khi không hội tụ; không trả điểm trên kết quả lỗi. Kiểm tra cây đầu vào/đầu ra theo giới hạn M1, fix_missing_locations chỉ cho AST mới; compile kiểm tra cú pháp trong API so nguồn, không exec. Log rule/status/reason/node_path/pass_index/lineno; rule tắt không có log; scope bị chặn ghi skipped ở biên khối. So sánh lần 2 phải cùng AST bỏ vị trí; log có thể khác.

**Ca nghiệm thu:** toàn bộ mẫu §7 áp dụng theo giới hạn mới; R2-E02 kiểm tra ghép cục bộ chứ không and phẳng; R3-E01 kiểm tra return trống, tác dụng phụ; tổ hợp R2 mở cơ hội R3, R3 mở cơ hội R1; 8 cấu hình, lỗi input, giữ nguyên AST gốc, kiểm thử hành vi offline chỉ trên fixture do nhóm/AI viết. Xem báo cáo giới hạn và test M2-06 sau triển khai.
