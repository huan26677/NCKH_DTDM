# MỤC TIÊU 3 — M2: Chuẩn hóa có điều kiện R1–R3

**Đây là bản phân rã mục tiêu, không phải báo cáo cài đặt.** Chỉ làm rõ M2, không triển khai `rules.py`, không thay roadmap/state/tiến độ. Khi người dùng nói **"kế hoạch tiếp"**, chuyển sang M3; khi nói **"triển khai M2"**, mới thực hiện các task đủ điều kiện.

- **Hạn mục tiêu theo roadmap:** 31/01/2027; có thể phải điều chỉnh nếu GVHD phản hồi chậm.
- **Đầu vào:** mã nguồn hàm Python và baseline AST/APTED đã nghiệm thu ở M1.
- **Đầu ra:** ba quy tắc chuẩn hóa cấu trúc điều khiển R1/R2/R3, cấu hình độc lập/tổ hợp và log; kiểm thử các trường hợp áp dụng/bỏ qua.
- **Phụ thuộc cứng:** M2-01 cần M0-05 (đặc tả sơ bộ) và M0-06 (phản hồi thật của giảng viên); M2-02 còn cần M1-05 (demo baseline). **Không lách phụ thuộc** chỉ để chạy trước thuật toán.
- **Trạng thái kiểm tra ngày 20/11/2026:** M2 = 0/6, M1 = 0/5; M0-05 chưa làm, M0-06 `blocked` vì đề cương chờ duyệt; 16/16 kiểm thử hiện tại thuộc parser/tracker, không chứng minh R1–R3 đúng.
- **Trạng thái thật:** `TIEN_DO.md` và `python scripts/progress.py status`, không sửa trực tiếp những ô trạng thái trong tài liệu này.

## 1. Hoàn thành M2, nhóm làm được gì?

Chương trình có thể lấy hai hàm Python và **so sánh bằng AST/APTED theo hai hướng**: (a) cây gốc chưa chuẩn hóa (baseline M1), (b) cây được chuẩn hóa bởi các quy tắc R1/R2/R3 mà người dùng bật. Chương trình **không thực thi mã nguồn được phân tích**.

Với các phép biến đổi được hỗ trợ, chương trình hướng tới đưa những biểu diễn cấu trúc khác nhau về một **dạng chuẩn thống nhất** để APTED đo được khoảng cách theo cùng cách. Với mã không đủ tiền điều kiện, chương trình giữ nguyên và ghi lý do bỏ qua; không biến đổi bằng phỏng đoán.

Sản phẩm phải hỗ trợ bật/tắt R1/R2/R3, ghi vết áp dụng/bỏ qua và cho phép chạy lại ổn định. Phần **đo Precision/Recall/F1/FPR và chốt ngưỡng trên bộ dữ liệu lớn** thuộc M4–M5, không phải M2. Không tuyên bố thuật toán tương đương ngữ nghĩa tổng quát hay đã có cải thiện F1 khi chưa thực nghiệm.

## 2. Đặc tả chức năng của ba quy tắc

### R1 — Đảo điều kiện và hoán đổi hai nhánh `if/else`

Ví dụ đầu vào 1:

```python
if x > 0:
    return "positive"
else:
    return "nonpositive"
```

Biểu diễn cấu trúc tương ứng:

```python
if not (x > 0):
    return "nonpositive"
else:
    return "positive"
```

**Tiêu chí thiết kế:** phát hiện đúng `if` có hai nhánh phù hợp, chọn **dạng chuẩn cố định** thay vì cứ mỗi lần chạy lại đảo nhánh; bảo toàn cấu trúc và thứ tự nhánh, không biến đổi dạng không được cho phép. Phép phủ định ở đây phải dùng AST của Python, không chỉ thay văn bản `>` thành `<=` vì có thể sai với kiểu dữ liệu đặc biệt hoặc giá trị NaN. Các ngoại lệ/ngữ cảnh cần được chốt trong M2-01.

**Phản ví dụ tối thiểu:** một `if` không có `else` hoặc nằm trong cấu trúc ngoài phạm vi R1; không tự thêm nhánh để áp dụng quy tắc.

### R2 — Gộp hai `if` lồng nhau trực tiếp thành `and`

```python
if a:
    if b:
        work()
```

và

```python
if a and b:
    work()
```

**Tiêu chí thiết kế:** hai `if` lồng trực tiếp, không có `else`, **không có câu lệnh xen giữa**, giữ nguyên thứ tự đánh giá `a` rồi `b`, bảo toàn đặc tính short-circuit. Chọn hướng chuẩn hóa thống nhất và kiểm thử không đổi khi áp dụng lần thứ hai.

**Phản ví dụ tối thiểu:** có `else` ở `if` trong/ngoài; có một lệnh trung gian; chỉ giống mặt chữ nhưng không đúng mẫu AST. Các trường hợp này phải được bỏ qua và ghi lý do.

### R3 — Chuyển `return` sớm thành `if/else` (hoặc về dạng chuẩn đã chốt)

```python
if condition:
    return a
return b
```

và

```python
if condition:
    return a
else:
    return b
```

**Tiêu chí thiết kế:** mẫu `if` chưa có `else`, thân nhánh được chấp nhận theo đặc tả (mẫu cơ bản là một lệnh `return`), kế tiếp ngay bằng một `return` **trong cùng khối lệnh**; không kéo câu lệnh nằm ở cấp lồng nhau khác vào nhánh `else`. Chọn một dạng chuẩn cố định, không lặp biến đổi vô hạn.

**Phản ví dụ tối thiểu:** `if` có nhánh chưa chắc thoát, giữa `if` và `return` có câu lệnh khác, hoặc `return` tiếp theo nằm ở khối khác. Không áp dụng R3.

## 3. Phân rã chính xác 6 công việc của roadmap

| ID | Công việc & người dẫn dắt | Đầu ra bàn giao | **Chỉ đánh dấu `done` khi…** |
|---|---|---|---|
| **M2-01** | Chốt đặc tả R1–R3 — **Cả nhóm** | Cập nhật `docs/DAC_TA_R1_R2_R3.md` theo phản hồi GVHD | Có phản hồi thật của GVHD ở M0-06, mẫu trước/sau, tiền điều kiện, ngoại lệ và ca thử cho **cả 3 quy tắc**; nhóm xác nhận phạm vi chính thức, ghi ngày và người kiểm tra. |
| **M2-02** | Cài **R1** — **Huân + AI** | `ast_clone/rules.py`, `tests/test_rules.py` | Quy tắc nhận đúng mẫu đảo nhánh, hai cách viết hợp lệ đưa về dạng chuẩn tương ứng, trường hợp ngoài phạm vi giữ nguyên; kiểm thử ca đúng và phản ví dụ đều đạt. |
| **M2-03** | Cài **R2** — **Thông + AI** | Mở rộng `ast_clone/rules.py`, `tests/test_rules.py` | Mẫu `if` lồng trực tiếp được chuẩn hóa đồng nhất với `and` theo hướng chốt; giữ thứ tự và short-circuit; từ chối `else`/câu lệnh xen giữa; kiểm thử đạt. |
| **M2-04** | Cài **R3** — **Thông + AI** | Mở rộng `ast_clone/rules.py`, `tests/test_rules.py` | Chỉ nhận mẫu `return` sớm và `return` liền kề cùng khối, chuẩn hóa đồng nhất với `if/else`; bỏ qua ca sai mẫu; test hợp lệ và phản ví dụ đạt. |
| **M2-05** | Kết hợp và cấu hình ba quy tắc — **Huân + AI** | `ast_clone/normalizer.py`, `tests/test_normalizer.py` | Có thể bật/tắt từng R; kiểm thử baseline không quy tắc, R đơn, full và bỏ từng R; thứ tự áp dụng xác định, không vòng lặp, **idempotence** trên ca hỗ trợ; log quy tắc áp dụng/bỏ qua. |
| **M2-06** | Kiểm chứng hành vi và giới hạn — **Thông + AI** | `tests/test_behavior.py`, `docs/GIOI_HAN_QUY_TAC.md` | Kiểm thử trên **mã mẫu tin cậy do nhóm kiểm soát**, so kết quả/ngoại lệ trước–sau với bộ đầu vào phù hợp; ghi ca phản chứng, ca bỏ qua và giới hạn; tất cả unit tests/hồi quy đạt. Không coi các test này là chứng minh tương đương Python nói chung. |

**Không thêm ID nhỏ:** Các ca hợp lệ, phản ví dụ và test theo quy tắc là **tiêu chí nghiệm thu bên trong** từng task. Không được tính một file chưa chạy được là một đầu việc đã hoàn thành.

## 4. Thứ tự và cách kiểm chứng đầu ra

1. **M2-01** chỉ bắt đầu khi **M0-05 và M0-06 đều done**. Cập nhật nội dung yêu cầu/chỉnh sửa của giảng viên; lưu quyết định. Nếu chưa được duyệt, M2-01 tiếp tục chờ, không tự đánh dấu hay viết mã quy tắc chính thức.
2. **M2-02** chỉ bắt đầu sau M2-01 và **M1-05 done**. R1 phải hoạt động qua giao diện AST của baseline; không thay đổi quy ước nhãn cây của M1 cho đẹp kết quả.
3. **M2-03 → M2-04**: kiểm thử độc lập từng R2 và R3 cùng các trường hợp không áp dụng; không sửa R1 đã nghiệm thu trừ khi có lỗi hồi quy được ghi nhận.
4. **M2-05**: áp dụng tổ hợp theo quy tắc thứ tự đã chốt, thử chạy chuẩn hóa hai lần có cùng kết quả, log lý do bỏ qua. Kiểm tra các cấu hình: 0 quy tắc, từng R, đầy đủ R1+R2+R3, và bỏ từng R (tổng cộng **8 cấu hình AST**, còn JPlag là đối chứng riêng tại M4).
5. **M2-06**: thử trên dữ liệu nhóm tự viết/tin cậy theo quy trình offline, chạy hồi quy cả phần M0–M1, ghi giới hạn và kiểm tra khác biệt đầu ra/ngoại lệ. Không thực thi mã đầu vào web/tệp không tin cậy.

Trong lượt **triển khai M2** tương lai, mỗi khi task đủ tiêu chí: chạy `python scripts/progress.py start M2-XX`, thực hiện code và kiểm thử, sau đó `done M2-XX --evidence "..."`. Nếu bị chặn, dùng `block` ghi nguyên nhân. Trong lượt **lập kế hoạch hiện tại** không chạy `start`/`done`.

## 5. Minh họa demo nghiệm thu dự kiến

**Input:** Hai hàm Python hợp lệ viết khác cấu trúc điều khiển theo một trong ba mẫu R1–R3.

**Output khi có M2:** chương trình trình bày (a) quy tắc bật, (b) có áp dụng hay bỏ qua và tại sao, (c) AST trước–sau ở dạng có thể kiểm chứng, (d) khoảng cách APTED/điểm tương đồng trước và sau chuẩn hóa, dùng đúng cách đo từ M1.

Ví dụ R2: nếu cùng logic dạng `if a: if b: ...` và `if a and b: ...`, hệ thống cần đưa hai AST về biểu diễn chuẩn phù hợp. Khoảng cách **kỳ vọng** của các cây sau chuẩn hóa có thể bằng 0 cho ví dụ thiết kế khớp hoàn toàn, nhưng phải **đo bằng APTED thật**, không điền số giả. Các cặp có nội dung khác biệt không bị ép về giống nhau.

**Các bài kiểm tra tối thiểu** khi nghiệm thu: từng R hợp lệ, từng R không hợp lệ, tổng hợp các quy tắc, bật/tắt 8 cấu hình AST, chạy lần thứ hai không đổi kết quả trên ca được hỗ trợ, cú pháp lỗi, không thay đổi baseline khi tắt hết quy tắc, không thực thi mã đầu vào. R1–R3 phải có test kiểm tra bảo toàn hành vi trên những ví dụ tin cậy, nhưng báo đúng rằng độ bao phủ kiểm thử hữu hạn.

Sau khi thực sự triển khai, chạy:

```powershell
python -m unittest discover -s tests -v
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
```

Không báo "M2 test đạt" chỉ nhờ 16 bài test nền hiện tại; chúng chưa chứa R1–R3.

## 6. Cổng nghiệm thu M2 — Definition of Done

- [ ] M0-05, M0-06 và M1-05 đều đã hoàn thành; nhóm chốt đặc tả cuối từ phản hồi GVHD.
- [ ] **M2-01** có văn bản phạm vi, tiền điều kiện, ngoại lệ và ca kiểm tra ba quy tắc đã được duyệt/ghi nhận.
- [ ] **M2-02, M2-03, M2-04** hiện thực R1, R2, R3; test ca đúng và ca không áp dụng đều đạt; không tự thay đổi mã ngoài phạm vi.
- [ ] **M2-05** có bật/tắt riêng, tổ hợp theo thứ tự xác định, dừng, idempotence với các trường hợp được hỗ trợ và ghi log.
- [ ] **M2-06** có kiểm thử hành vi ngoại tuyến trên mã tin cậy, ghi ví dụ lỗi/giới hạn và tất cả kiểm thử hồi quy đạt.
- [ ] **6/6 task M2** ở trạng thái `done` với bằng chứng chạy thật; nhóm đã tự kiểm tra các kết quả.
- [ ] Xem `python scripts/progress.py gate`, rà soát cổng M2, chỉ xác nhận **`seal M2`** sau khi các điều kiện trên đúng.

**Phân biệt:** "viết được R1/R2/R3" chưa đủ để gọi là hoàn thành M2; **bắt buộc có kiểm thử phản chứng, tổ hợp, log và xác nhận nghiệm thu**.

## 7. Phần chưa thuộc M2 và bước tiếp theo

- Không tự đánh giá phương pháp vượt baseline về Recall/F1; điều đó cần bộ dữ liệu, ngưỡng và thực nghiệm từ M3–M5.
- Không xây thuật toán mới khác R1–R3, không nghiên cứu Winnowing/k-gram/Git commit tracing của Nhóm 23.
- **Hiện tại M2 vẫn 0/6 và chưa đủ phụ thuộc.** Có thể tiếp tục M0-05 hoặc phần baseline M1-01 theo thứ tự tracker; không bỏ qua chờ GVHD để bắt đầu M2.
- Khi người dùng nói **"kế hoạch tiếp"**, phân rã **M3 — Bộ dữ liệu có nhãn và giao diện Streamlit** với cùng khuôn mẫu: *kết quả dùng được, ID, trình tự, demo, tiêu chí done, cổng nghiệm thu*. Không tự triển khai M3 nếu chỉ được yêu cầu lập kế hoạch.
