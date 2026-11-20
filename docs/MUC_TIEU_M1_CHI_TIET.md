# MỤC TIÊU 2 — M1: AST gốc + APTED (baseline)

**Đây là kế hoạch M1, chưa phải biên bản triển khai.** Khi người dùng nói "kế hoạch tiếp", tiếp tục phân rã M2; khi nói "triển khai M1", mới chỉnh code và cập nhật `tracking/state.json` qua script. Không tự sửa M0–M6 hoặc đánh dấu hoàn thành trong lúc lập kế hoạch.

- Hạn mục tiêu trong roadmap: **31/12/2026**.
- Phạm vi: so khớp **hai hàm Python** bằng cấu trúc AST gốc và **APTED (tree edit distance)**. Đây là **baseline** để đo đóng góp của R1–R3 sau này; chưa có R1–R3 trong giai đoạn M1.
- Phụ thuộc chính: `M0-04` đã hoàn thành, nên `M1-01` có thể bắt đầu dù `M0-06` vẫn bị chặn vì đề cương chờ GVHD phản hồi.
- Trạng thái thực tế lấy bằng `python scripts/progress.py status` hoặc `TIEN_DO.md`, **không** sử dụng checkbox ở tài liệu này làm nguồn chính thức.

## 1. Hoàn thành M1, nhóm có thể LÀM ĐƯỢC GÌ?

1. Đưa **hai hàm Python hợp lệ** vào một lệnh/chương trình minh họa và nhận được **khoảng cách chỉnh sửa cây APTED** và **điểm tương đồng đã chuẩn hóa**.
2. Nhìn rõ chuỗi xử lý: **mã nguồn → `ast.parse` → chọn `FunctionDef` → cây có nhãn và thứ tự → APTED → khoảng cách → điểm tương đồng**.
3. Kiểm chứng được cây giống nhau có khoảng cách **0**; các ví dụ khác cấu trúc được đo bằng cùng quy ước nhãn và edit cost; kết quả có thể tái hiện trên máy.
4. Biết các giới hạn: kết quả chỉ phản ánh **cấu trúc cây theo quy tắc biểu diễn đã chọn**, không chứng minh hai hàm cùng ngữ nghĩa, không tự kết luận sao chép/đạo văn.
5. Có tài liệu và các bài kiểm thử độc lập để M2 có thể tái sử dụng **đúng cùng baseline**, không tự đổi cách tính cho mỗi phép R1–R3.

**Không thuộc M1:** cài các phép R1–R3; chọn ngưỡng phân loại trên dataset; thực nghiệm Precision/Recall/F1/FPR; JPlag; Streamlit; chạy chương trình Python của người dùng. Chúng được giao ở M2–M6.

## 2. Phân rã 5 công việc có mã và điều kiện nghiệm thu

| ID | Công việc / người dẫn dắt | Việc phải làm để có đầu ra dùng được | Đủ điều kiện đánh dấu `done` khi… | Tệp bàn giao |
|---|---|---|---|---|
| **M1-01** | **Thiết kế cách biểu diễn cây AST** — Huân + AI | Xác định nhãn cho `FunctionDef`, `If`, `Return`, `Compare`, `Name`, `Constant`…; chọn giữ/bỏ tên hàm, tên biến, giá trị hằng, thuộc tính vị trí; giữ đúng thứ tự nhánh/con; quy ước đơn giá chèn/xóa/đổi nhãn; mô tả các trường hợp ngoài phạm vi. | Tài liệu nêu **quy tắc có thể lập trình**, ví dụ AST → cây được gán nhãn, ít nhất một trường hợp dễ nhầm; thống nhất áp dụng một quy tắc cho baseline và mọi biến thể sau này. | `docs/BIEU_DIEN_AST.md` |
| **M1-02** | **Chuyển AST sang cây có nhãn** — Huân + AI | Cài `ast_clone/tree.py` để nhận một nút hàm đã được parser lấy ra, tạo cây có nhãn/thứ tự dùng được cho APTED; kiểm soát đầu vào không phải hàm; viết test đối chiếu nhãn và thứ tự con. | Test chứng minh cây đầu ra đúng cấu trúc, nhãn, thứ tự; không nhầm hàm lồng/phương thức class là hàm cấp tệp; không thực thi mã đầu vào. | `ast_clone/tree.py`, `tests/test_tree.py` |
| **M1-03** | **Tích hợp APTED và đo khoảng cách** — Huân + AI | Kiểm tra tương thích phiên bản Python hiện có với gói APTED, dùng môi trường ảo cô lập; ghim phiên bản thư viện, chuyển biểu diễn cây cho API; công bố chi phí edit; xây hàm so hai cây và xử lý lỗi. | Có `ast_clone/matcher.py`; **cây giống nhau = 0**; thử cây khác nhau và tình huống lỗi; test chạy đạt; ghi phiên bản APTED/Python và cách cài lại mà không thay Python toàn máy nếu không cần. | `ast_clone/matcher.py`, `tests/test_matcher.py` và ghi dependency trong tài liệu/cấu hình |
| **M1-04** | **Chuyển khoảng cách thành điểm tương đồng** — Tín + AI | Chọn và ghi rõ **một công thức** từ TED sang thang điểm dễ diễn giải; giải thích mẫu số/giới hạn và ví dụ số học; xác định xử lý cùng cây, cây khác, đầu vào sai, biên của công thức. | Điểm được định nghĩa nhất quán (dự kiến 0–1), điểm 1 khi khoảng cách 0, có test biên; cách tính không chỉ dựa trên số nút hay tự coi là xác suất sao chép; chuẩn hóa sử dụng chung cho các cấu hình về sau. | `docs/DIEM_TUONG_DONG.md`, `tests/test_matcher.py` |
| **M1-05** | **Demo hoàn chỉnh từ hai hàm đến kết quả** — Cả nhóm + AI | Viết `examples/compare_baseline.py`, nối parser→tree→APTED→score; ví dụ tối thiểu một cặp giống nhau và một cặp khác nhau; cập nhật README cách chạy và phạm vi xử lý. | **Một lệnh chạy** hiển thị tên/chọn hàm, kích thước cây, TED, điểm tương đồng và thông báo lỗi có ý nghĩa; nhóm tự chạy lại; toàn bộ test đều xanh; log có phiên bản, không chạy mã cần phân tích. | `examples/compare_baseline.py`, `README.md` |

**Chỉ có năm ID `M1-01`…`M1-05`.** Các bước con trong bảng là tiêu chí nghiệm thu của ID tương ứng, **không** tách thành 10–20 nhiệm vụ riêng để tính tiến độ ảo.

## 3. Thứ tự thực hiện để bàn giao trọn gói

1. **M1-01 → thiết kế:** viết rõ quy ước nhãn, thứ tự và edit costs. Không bỏ qua thiết kế, vì nếu đổi quy ước sau này, toàn bộ so sánh với R1–R3 sẽ mất tính nhất quán.
2. **M1-02 → cây thực tế:** code chuyển AST và kiểm thử ví dụ. Phải so với tài liệu M1-01, không tự tùy tiện chọn nhãn khi lập trình.
3. **M1-03 → khoảng cách:** kiểm tra môi trường, tích hợp APTED và test TED. Không thay đổi hệ thống Python toàn máy; chỉ cài thư viện cần thiết sau khi kiểm tra tương thích.
4. **M1-04 → điểm:** chốt công thức trên kết quả APTED, thử biên, ghi giới hạn diễn giải.
5. **M1-05 → giao sản phẩm:** viết demo/CLI, kết nối toàn tuyến, chạy lại tất cả bài kiểm thử và cập nhật tài liệu. Cuối gói tạo checkpoint Git cục bộ phù hợp; ghi trạng thái từng task ngay khi đạt nghiệm thu.

Nếu việc cài APTED thất bại, đánh dấu `M1-03` **blocked** với lỗi và phiên bản thực tế, không chế ra khoảng cách để tiến độ trông hoàn tất; các việc không phụ thuộc có thể chuẩn bị riêng theo tracker.

## 4. Bài kiểm tra người dùng nhìn thấy khi M1 hoàn thành

### Ví dụ đầu vào

Hàm A:

```python
def classify(x):
    if x > 0:
        return 1
    return 0
```

Hàm B (giống hệt A):

```python
def classify(x):
    if x > 0:
        return 1
    return 0
```

**Kết quả mong đợi A–B:** TED = **0**, điểm tương đồng = **1** theo công thức được chốt tại M1-04. Đây là *kỳ vọng nghiệm thu*, không phải kết quả đã chạy.

Hàm C (có cấu trúc khác):

```python
def classify(x):
    return x > 0
```

**Kết quả mong đợi A–C:** tính ra TED thực bằng APTED và một điểm tương đồng theo cùng công thức; không ấn định trước con số chưa chạy. Ngoài ra phải test cú pháp sai, số hàm trong tệp không đúng phạm vi lựa chọn và các lỗi API khi có.

Chương trình cuối có thể nhận đầu vào qua mã mẫu hoặc tệp tin cậy, **chỉ phân tích** bằng AST — không chạy hàm người dùng. Kết quả phải ghi được phiên bản/cấu hình để tái hiện.

### Các lệnh sẽ được chạy để nghiệm thu (chưa có file demo M1 ở hiện tại)

```powershell
python -m unittest discover -s tests -v
python -m examples.compare_baseline
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
```

Không được dùng lệnh demo M1 như bằng chứng ở thời điểm chưa tạo tệp `examples/compare_baseline.py`.

## 5. Cổng nghiệm thu M1 — Definition of Done

- [ ] **M1-01** có đặc tả nhãn AST và chi phí sửa cây được rà soát.
- [ ] **M1-02** tạo được cây có thứ tự/nhãn đúng và có unit tests.
- [ ] **M1-03** chạy APTED thật, cây giống nhau cho khoảng cách 0, ghi version và edit costs; test đạt.
- [ ] **M1-04** có công thức TED → điểm tương đồng nhất quán, thử trường hợp biên; diễn giải đúng giới hạn.
- [ ] **M1-05** có demo end-to-end chạy bằng một lệnh, README hướng dẫn, toàn bộ test đạt.
- [ ] Cả **5/5 task** được đánh dấu `done` qua `scripts/progress.py` với bằng chứng cụ thể; nhóm tự tái hiện và kiểm tra.
- [ ] Xem `python scripts/progress.py gate`, rà soát đủ ba điều kiện nghiệm thu M1 trong roadmap, sau đó mới `seal M1` có biên bản.

Chỉ báo **"M1 đã nghiệm thu"** khi đủ các điều kiện trên. Nếu code mới có nhưng test chưa đạt, ghi **"M1 đang thực hiện"** thay vì đánh dấu xong.

## 6. Trạng thái hiện tại và khi nào chuyển kế hoạch tiếp

Tại thời điểm lập tài liệu: **M1 = 0/5, chưa có task đang làm, 16/16 test nền hiện tại đạt**. `M1-01` có thể bắt đầu vì `M0-04` đã `done`; `M0-05`/`M0-08` của M0 còn chưa làm và `M0-06` đang blocked. Tất cả cần tiếp tục giữ nguyên sự thật trong tracker.

Tài liệu này chỉ làm rõ M1, không viết thuật toán, không đánh dấu bất kỳ task M1 nào, không sửa trạng thái M0. Khi người dùng nói **"kế hoạch tiếp"** sau M1, chuyển sang **M2 — Chuẩn hóa có điều kiện R1–R3** theo đúng cấu trúc. Khi muốn bắt đầu lập trình, người dùng nói **"triển khai M1"**.
