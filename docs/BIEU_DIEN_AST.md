# M1-01 — Biểu diễn cây AST có thứ tự (ast-fields-v1)

Căn cứ mục 11.2–11.4 và 12.1 của đề cương, roadmap M1 và đặc tả R1–R3 v0.2. Quy ước kỹ thuật chọn cho baseline và tất cả cấu hình AST sau này; chưa phải kết quả thực nghiệm.

## Hợp đồng biểu diễn

- Đầu vào: AST của FunctionDef hoặc AsyncFunctionDef cấp tệp được parser trích xuất. Async được so khớp baseline nhưng chưa thuộc phạm vi chuẩn hóa M2. Hàm lồng/class không được chọn độc lập; nếu có trong thân hàm thì giữ cấu trúc của chúng, không bỏ nội dung.
- Cây có gốc, nhãn chuỗi, danh sách con có thứ tự. Mỗi AST node có nhãn `ast:<tên lớp>`. Duyệt `ast.iter_fields` theo thứ tự khai báo của phiên bản Python, mỗi trường tạo một node trung gian `field:<tên>:list` hoặc `field:<tên>:value`; list giữ thứ tự phần tử và có thể rỗng. AST con được chuyển đệ quy; giá trị vô hướng có nhãn `scalar:<tên kiểu>:<repr>`, None cũng có nhãn. Không ghép chuỗi bằng cú pháp ngoặc cây, truyền node trực tiếp cho APTED.
- Giữ các trường AST hiện hữu: tên hàm, tên biến, hằng (phân biệt int/bool/str/None...), toán tử, ngữ cảnh Load/Store, tham số, decorator, annotation, thứ tự statement, nhánh body/orelse, các trường rỗng. Không đổi tên biến hoặc xóa literal. Parser mặc định ast.parse (không thu type comment); khoảng trắng/chú thích thường không đi vào AST; bỏ thuộc tính vị trí lineno, col_offset, end_lineno, end_col_offset và mọi metadata ngoài _fields. Docstring là Constant nên được giữ.
- Ví dụ: Return(Constant(value=1,kind=None)) → ast:Return → field:value:value → ast:Constant, với hai con field:value:value → scalar:int:1 và field:kind:value → scalar:NoneType:None. If có field:test:value, field:body:list, field:orelse:list riêng; không làm phẳng hai nhánh vào cùng list.
- Ví dụ dễ nhầm: return True khác return 1; If đổi body/orelse hoặc đổi thứ tự statement không đồng nhất cây. Thêm dòng trống hoặc chú thích thường không đổi cây.
- Giới hạn triển khai: tối đa 1500 nút biểu diễn (bao gồm node trường và scalar), độ sâu 80 (gốc tính là 1); báo lỗi rõ khi vượt giới hạn. Không thực thi mã đầu vào; không tự động kết luận đạo văn. Các giới hạn và phiên bản phải được báo khi chạy thực nghiệm; không loại ca âm thầm.
- Edit cost: chèn một nút = 1; xóa một nút = 1; đổi nhãn khác = 1, cùng nhãn = 0. TED có thứ tự, dùng APTED thực. Không giả định đổi một trường tương đương thay đổi một nút ngữ nghĩa; wrapper và scalar cũng tính vào kích thước, do đó số nút biểu diễn khác số nút AST thô.
- Điểm tương đồng sẽ chốt tại M1-04; cùng công thức, nhãn, cost và giới hạn cho baseline/R1–R3. Mọi thay đổi về schema phải version hóa và chạy lại toàn bộ các cấu hình, không điều chỉnh theo test. Độ giống cấu trúc không phải xác suất clone hay bằng chứng tương đương ngữ nghĩa.

Quyết định kỹ thuật: ưu tiên giữ trường và giá trị để tránh nhập nhằng cấu trúc; đổi lại cây lớn hơn, nhạy với tên/literal và kích thước. M5 cần phân tích giới hạn này.
