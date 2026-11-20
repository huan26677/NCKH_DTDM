# MỤC TIÊU 1 — M0: Khởi tạo dự án và đặc tả bài toán

**Kế hoạch theo từng mục tiêu. Chỉ M0 được phân rã ở tài liệu này.**

- Hạn mục tiêu theo roadmap: **30/11/2026** (có thể bị phụ thuộc lịch phản hồi GVHD).
- Phạm vi: **nền móng để phát triển AST + APTED + R1–R3**, chưa phải công cụ phát hiện mã trùng lặp hoàn chỉnh.
- Nguồn trạng thái thời gian thực: chạy `python scripts/progress.py status` và xem `TIEN_DO.md`. Không đánh dấu trạng thái trong tài liệu này.

## 1. Khi hoàn thành M0, nhóm LÀM ĐƯỢC GÌ?

1. Mở dự án tại `E:\Du_An\NCKH_DTDM`, chạy được Python và kiểm thử tự động.
2. Đọc **mã nguồn Python dưới dạng văn bản**, phân tích cú pháp thành AST và trích xuất các hàm được định nghĩa trực tiếp ở cấp tệp (giai đoạn đầu **chưa** lấy phương thức của class/hàm lồng nhau).
3. Hiển thị/giải thích được các nút như `FunctionDef`, `If`, `Return`, `Compare`; hiển thị lỗi khi cú pháp sai; không thực thi mã của người dùng.
4. Có tài liệu sơ bộ cho R1/R2/R3 với điều kiện được phép biến đổi và trường hợp phải từ chối; biết chính xác câu hỏi nghiên cứu, hạn chế giả thuyết và những phần cần GVHD chốt.
5. Có bảng tổng quan tối thiểu 5 tài liệu nghiên cứu kiểm tra nguồn thật, chỉ rõ phương pháp đã có và phần khác biệt dự kiến của Nhóm 10.
6. Có bản lưu Git cục bộ có thể tra cứu lại, cùng nhật ký kết quả/ý kiến của GVHD về đề cương.

**Chưa cần trong M0:** APTED, điểm tương đồng, phân loại code clone, R1/R2/R3 chạy được, dataset chính thức, Streamlit, JPlag. Các phần đó nằm ở M1–M6; không lấy chúng làm tiêu chí đánh giá M0.

## 2. Phân rã 8 công việc với kiểm chứng riêng

| ID | Tình trạng tại lần rà soát đầu (20/11/2026) | Việc cần bàn giao | Khi nào được đánh dấu `done`? |
|---|---|---|---|
| **M0-01** | Đã hoàn thành | Kiểm kê Python, Git, VS Code | Ghi nhận phiên bản công cụ thật; kiểm tra máy có thể sử dụng môi trường lập trình |
| **M0-02** | Đã hoàn thành | Repository và cấu trúc thư mục, `.gitignore`, `README.md` | Thư mục Git tồn tại, README ghi cách chạy, không đẩy mã lên GitHub khi chưa được phép |
| **M0-03** | Đã hoàn thành | `ast_clone/parser.py`, `examples/demo_ast.py` | `python -m examples.demo_ast` chạy được, phân tích hai hàm, in AST, không `exec` đầu vào |
| **M0-04** | Đã hoàn thành | `tests/test_parser.py` | Ít nhất 5 ca parser pass (hàm bình thường, async, phạm vi lấy hàm, cú pháp sai, không chạy input) |
| **M0-05** | Chưa làm — **bước ưu tiên** | `docs/DAC_TA_R1_R2_R3.md` | Mỗi quy tắc R1, R2, R3 có **mục đích, mẫu trước/sau, tiền điều kiện, ít nhất 1 ví dụ hợp lệ và 1 phản ví dụ**, cách xử lý khi không đủ điều kiện; liên hệ RQ1–RQ3; ghi rõ đặc tả chỉ sơ bộ |
| **M0-06** | Bị chặn — **chờ GVHD** | `docs/PHAN_HOI_GVHD.md` | Có ngày, nội dung phản hồi thật, quyết định duyệt/yêu cầu chỉnh và hệ quả đối với phạm vi; không ghi `done` khi chưa có phản hồi |
| **M0-07** | Đã hoàn thành | Commit Git và `docs/PHIEN_BAN_NEN.md` | Có ít nhất một commit, ghi hash và cách khôi phục; kiểm thử đạt; không push từ máy |
| **M0-08** | Chưa làm — **sau M0-05** | `docs/TONG_QUAN_TAI_LIEU.md` | Ít nhất 5 nguồn gốc có thể tra cứu, ghi tên tác giả/năm/công trình/phương pháp/giới hạn/liên quan RQ; không phóng đại đóng góp mới; phân biệt nghiên cứu Nhóm 10 với Nhóm 23 |

**Không làm lại M0-01 đến M0-04 hoặc M0-07** nếu kiểm thử vẫn đạt. Bất kỳ lỗi mới nào phải được ghi nhận như một sửa đổi có bằng chứng.

## 3. Trình tự hoàn thành những phần còn lại

1. **M0-05 (AI chủ trì soạn, nhóm rà soát):** đọc các yêu cầu R1–R3 trong đề cương, viết đặc tả và các ca hợp lệ/không hợp lệ; đối chiếu với phạm vi nghiên cứu. `start` trước khi làm, chạy rà soát chất lượng và đánh dấu `done` có bằng chứng sau khi tệp đầy đủ.
2. **M0-08 (AI hỗ trợ tổng quan):** chỉ bắt đầu khi M0-05 đã `done`; xác minh nguồn bài báo/tài liệu, bảng so sánh, khoảng trống nghiên cứu và 3 RQ. Hoàn thành tài liệu và kiểm tra nguồn trước khi `done`.
3. **M0-06 (nhóm cung cấp phản hồi thực tế):** giữ `blocked` tới khi GVHD có kết luận. Khi có phản hồi: `resume`, ghi nhật ký/ngày/kết luận, xác nhận phạm vi sẽ sửa hoặc giữ, rồi `done` nếu đủ bằng chứng. **Không tự tạo phản hồi.**
4. **Nghiệm thu M0:** kiểm tra 8/8 ID `done`, chạy demo + tests + `progress check`, đọc các tài liệu, xác nhận bản Git; dùng `progress gate` và `progress seal M0 --evidence ...` sau khi đã thực sự rà soát tất cả điều kiện.

Nếu GVHD chưa trả lời trước ngày 30/11 thì **không đánh dấu M0 đã nghiệm thu**. Có thể bắt đầu các đầu việc không phụ thuộc M0-06 (như thiết kế/baseline AST/APTED của M1), nhưng không chốt quy tắc R1–R3 chính thức hay bỏ qua phụ thuộc M2-01.

## 4. Minh chứng nghiệm thu có thể chạy lại

Tại thư mục dự án, chạy các lệnh dưới đây (người phụ trách kiểm tra output thực tế):

```powershell
python -m examples.demo_ast
python -m unittest discover -s tests -v
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git log --oneline -3
git status --short
```

**Lưu ý:** 16 test hiện tại gồm 5 test parser và 11 test tracker, không phải 16 test thuật toán phát hiện mã trùng lặp. Git sạch chứng minh có trạng thái lưu hiện thời, không chứng minh kết quả nghiên cứu.

## 5. Định nghĩa hoàn thành M0 (Definition of Done)

- [ ] **Tất cả 8 task M0-01 đến M0-08** được ghi `done` trong tracker và có bằng chứng thật.
- [ ] Demo AST hoạt động đúng phạm vi hiện có; test parser và test tracker đạt; không chạy mã nguồn đầu vào.
- [ ] Đặc tả R1–R3 sơ bộ đủ mẫu hợp lệ, ngoại lệ và giới hạn; tổng quan tài liệu có nguồn xác minh.
- [ ] Có phản hồi GVHD và quyết định xử lý phạm vi được ghi lại, **không tự duyệt**.
- [ ] Git checkpoint hiện hữu, cách khôi phục rõ ràng; kiểm tra không có tệp lạ/secret trong bản commit.
- [ ] Người phụ trách đã kiểm tra từng cổng nghiệm thu; `progress seal M0` thành công với biên bản nghiệm thu cụ thể.

Chỉ khi đủ các điều kiện trên mới báo **"M0 hoàn thành và đã nghiệm thu"**. Nếu đã làm xong các phần kỹ thuật nhưng chưa có phản hồi GVHD, báo đúng là **"M0: kỹ thuật/tài liệu đã hoàn thành; nghiệm thu bị chặn bởi M0-06"**.

## 6. Cách làm theo từng mục tiêu ở các lần trò chuyện

Khi người dùng nói **"kế hoạch tiếp"**, mở roadmap và tracker, chọn **mục tiêu M1** để phân rã theo cùng khuôn mẫu: *kết quả dùng được*, *đầu việc nhỏ*, *thứ tự phụ thuộc*, *tiêu chí đánh dấu*, *demo kiểm chứng*, *cổng nghiệm thu*. **Không tự chuyển sang M1 chỉ vì đã viết xong tài liệu kế hoạch M0**. Muốn thực thi M0, người dùng có thể nói riêng **"triển khai M0"**.
