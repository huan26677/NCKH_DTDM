# TIẾN ĐỘ NCKH NHÓM 10

> BẢNG TỰ ĐỘNG SINH từ `tracking/roadmap.json` và `tracking/state.json`. KHÔNG sửa trực tiếp file này.
> Mỗi lượt làm việc: đọc file này, đọc `git status`, chọn task chưa xong, làm đủ + kiểm thử + cập nhật bằng chứng.

**Hoàn thành: 37/40 đầu việc (92% theo số việc, KHÔNG phải khối lượng).** **Chưa có task đang làm.**
**Mốc bàn giao được xác nhận: 6/7.** Mốc chỉ đạt sau khi hoàn tất mọi task và có xác nhận nghiệm thu riêng.

| Mốc | Thời gian | Kết quả | Đầu việc | Cổng nghiệm thu |
|---|---|---|---|---|
| M0 — Khởi tạo & đặc tả bài toán | 11/2026 | Môi trường/demo AST và kiểm thử đạt; có đặc tả R1–R3 sơ bộ, tổng quan tài liệu/nguồn tham khảo; phản hồi GVHD được ghi nhận (nếu chưa nhận, trạng thái vẫn blocked); có bản lưu Git cục bộ. | **8/8** | Đã xác nhận |
| M1 — Mô đun AST gốc + APTED hoàn chỉnh | 12/2026 | Một lệnh so sánh 2 hàm trả về khoảng cách cây và điểm tương đồng, có kiểm thử; không tự kết luận đạo văn. | **5/5** | Đã xác nhận |
| M2 — Chuẩn hóa có điều kiện R1–R3 | 01/2027 | Có 3 quy tắc độc lập và tổ hợp, ghi nhận áp dụng/bỏ qua, test hợp lệ và phản ví dụ, so với AST gốc. | **6/6** | Đã xác nhận |
| M3 — Bộ dữ liệu có nhãn và giao diện web | 02/2027 | 120–180 hàm gốc, ít nhất 250 cặp dương và 250 cặp âm có nhãn; chia tập theo nguồn gốc, bản demo Streamlit. | **6/6** | Đã xác nhận |
| M4 — Thực nghiệm sơ bộ và JPlag đối chứng | 03/2027 | Đủ các phương án đối chứng, pipeline đánh giá dùng một cách chia dữ liệu; ngưỡng chọn trên validation. | **5/5** | Đã xác nhận |
| M5 — Thực nghiệm chính thức và phân tích | 04/2027 | Bảng số liệu tái lập được, đủ chỉ số đánh giá, thời gian chạy, lỗi FP/FN và đóng góp R1–R3. | **5/5** | Đã xác nhận |
| M6 — Hoàn thiện sản phẩm và nghiệm thu | 05/2027 | Repo, hướng dẫn, demo, báo cáo, slide và quy trình tái lập được nhóm tự chạy và giải thích. | **2/5** | Chưa đạt |

## Quy tắc chống lặp và nghiệm thu

1. Task `done` không được tự làm lại; muốn làm lại phải ghi lý do `reopen` và không được ảnh hưởng task phụ thuộc đã xong.
2. Chỉ đánh dấu `done` khi đủ tiêu chí, đã kiểm thử, có bằng chứng và đường dẫn sản phẩm.
3. Chỉ có tối đa 1 task `doing` để tránh mở nhiều đầu việc rồi bỏ dở. Gộp các chỉnh sửa cần thiết để giao một chức năng hoàn chỉnh.
4. Chưa được coi đề cương đã phê duyệt. M2-01 phụ thuộc phản hồi thật của GVHD ở M0-06.
5. Tuyệt đối không triển khai Winnowing / k-gram / truy vết Git của đề tài Nhóm 23.
6. Trước khi công bố một mốc xong, kiểm tra cổng nghiệm thu rồi xác nhận riêng kèm biên bản.

## Danh sách công việc và điều kiện hoàn thành

### M0 — Khởi tạo & đặc tả bài toán (11/2026)

**Điều kiện bàn giao mốc:** Môi trường/demo AST và kiểm thử đạt; có đặc tả R1–R3 sơ bộ, tổng quan tài liệu/nguồn tham khảo; phản hồi GVHD được ghi nhận (nếu chưa nhận, trạng thái vẫn blocked); có bản lưu Git cục bộ.

**Cổng nghiệm thu:**
- Demo AST và kiểm thử parser đạt
- Đặc tả R1–R3 nêu tiền điều kiện/phản ví dụ; chưa coi là đặc tả cuối
- Tổng quan tài liệu hỗ trợ khoảng trống nghiên cứu và RQ1–RQ3, không bịa kết quả
- Lưu bản gốc trên Git cục bộ; có thể quay lại phiên bản
- Phản hồi GVHD chưa có thì giữ M0-06 bị chặn, không tự duyệt

**Đã xác nhận mốc:** Nghiem thu noi bo: 8/8 task; demo AST chay, 16/16 unittest PASS; dac ta v0.2 khop 3 RQ de cuong va 15 fixture parse/compile; 7 nguon nen tang da kiem tra, co DOI/URL; nguoi dung bao GVHD ok ngay ghi nhan 27/11/2026; co checkpoint Git. Khong phai phe duyet hanh chinh cua Vien.

- [x] **M0-01 — Kiểm kê môi trường Python, Git, VS Code** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Ghi nhận phiên bản công cụ trên máy
  - **Nghiệm thu:** Đã chạy lệnh kiểm tra Python/Git/VS Code; không cài đặt thêm nếu chưa cần
  - **Bằng chứng (2026-11-20):** Đã kiểm tra trong E:/Du_An/NCKH_DTDM: Python 3.14.7, Git 2.55.0.windows.5 và VS Code tìm thấy qua Get-Command.
- [x] **M0-02 — Khởi tạo thư mục dự án, Git và README** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Thư mục dự án và repository Git cục bộ
  - **Nghiệm thu:** Có Git, README, .gitignore và cấu trúc thử nghiệm; chưa đẩy mạng
  - **Điều kiện trước:** M0-01
  - **Bằng chứng (2026-11-20):** Đã khởi tạo .git nhánh main, tạo README.md và .gitignore; git remote -v không có remote. Chưa commit/push.
- [x] **M0-03 — Nguyên mẫu parse và trích xuất hàm Python** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Mô đun ast_clone/parser.py và ví dụ chạy
  - **Nghiệm thu:** Đọc mã hợp lệ; phát hiện SyntaxError; lấy các hàm cấp tệp; không thực thi mã đầu vào
  - **Điều kiện trước:** M0-02
  - **Bằng chứng (2026-11-20):** Đã chạy python -m examples.demo_ast: phân tích hai hàm classify bằng ast.parse và in ast.dump; không chạy nội dung hàm.
- [x] **M0-04 — Kiểm thử tự động parser cơ bản** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Bộ kiểm thử parser
  - **Nghiệm thu:** Tối thiểu 5 test chạy thành công với unittest; bao gồm trường hợp cú pháp sai và không thực thi mã
  - **Điều kiện trước:** M0-03
  - **Bằng chứng (2026-11-20):** Đã chạy python -m unittest discover -s tests -v hai lần; 5/5 bài kiểm thử parser đạt.
- [x] **M0-05 — Viết câu hỏi nghiên cứu và đặc tả R1–R3 sơ bộ** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Đặc tả đầu vào, tiền điều kiện, ngoại lệ và dữ liệu minh họa
  - **Nghiệm thu:** Có ví dụ hợp lệ và phản ví dụ cho từng R1/R2/R3; không khẳng định tương đương Python tổng quát
  - **Điều kiện trước:** M0-04
  - **Bằng chứng (2026-11-27T23:36:50+07:00):** Da doi chieu RQ1-RQ3 nguyen van muc 10.2 de cuong DOCX; du tien dieu kien/phan vi du 3 quy tac; 15 fixture parse/compile khong thuc thi, 16/16 unittest PASS; nguoi dung yeu cau tiep tuc 27/11/2026; docs/DAC_TA_R1_R2_R3.md v0.2.
- [x] **M0-06 — Ghi nhận phản hồi duyệt đề cương từ giảng viên** · Đã hoàn thành · Phụ trách: Cả nhóm
  - **Bàn giao:** Nhật ký quyết định duyệt/sửa đề cương
  - **Nghiệm thu:** Có ngày phản hồi, nội dung và quyết định giữ/sửa phạm vi; không đánh dấu khi đang chờ duyệt
  - **Bằng chứng (2026-11-27T23:36:51+07:00):** Ngay 27/11/2026 nguoi dung bao GVHD phan hoi ok va yeu cau lam tiep; da ghi docs/PHAN_HOI_GVHD.md, quyet dinh giu pham vi de cuong; ngay phan hoi truc tiep va van ban ky duyet chua duoc cung cap.
- [x] **M0-07 — Chốt checkpoint Git đầu tiên và cách khôi phục dự án** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Commit Git cục bộ và hướng dẫn ghi phiên bản/khôi phục
  - **Nghiệm thu:** Git có HEAD commit, kiểm thử đạt, ghi hash commit và lệnh khôi phục an toàn vào tài liệu; không push GitHub khi chưa được phép
  - **Điều kiện trước:** M0-04
  - **Bằng chứng (2026-11-20T20:22:26+07:00):** Đã tạo commit Git cục bộ 7c6b479, sau 16/16 unittest PASS, kiểm tra tracker PASS và git diff --cached --check PASS; không push GitHub; xem docs/PHIEN_BAN_NEN.md.
- [x] **M0-08 — Khảo sát công trình liên quan và lập bảng khoảng trống nghiên cứu** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Tổng quan tài liệu khoa học liên kết với RQ1–RQ3 và đóng góp dự kiến
  - **Nghiệm thu:** Tóm tắt và kiểm tra tối thiểu 5 tài liệu nền tảng từ nguồn gốc (code clone, DECKARD, Tree Edit Distance/APTED, JPlag); phân biệt phương pháp sẵn có với đóng góp chuẩn hóa R1–R3; không tuyên bố chưa ai làm khi chưa có bằng chứng
  - **Điều kiện trước:** M0-05
  - **Bằng chứng (2026-11-27T23:37:59+07:00):** docs/TONG_QUAN_TAI_LIEU.md: kiem tra 7 nguon nen tang (4 cong trinh, 3 tai lieu ky thuat); DOI/URL, muc do doc, bang doi chieu va khoang trong gan RQ1-RQ3; ghi ro gioi han truy cap va khong tuyen bo tinh moi toan cau. Kiem tra noi dung/dat chi tieu nguon PASS, 16/16 unittest PASS.

### M1 — Mô đun AST gốc + APTED hoàn chỉnh (12/2026)

**Điều kiện bàn giao mốc:** Một lệnh so sánh 2 hàm trả về khoảng cách cây và điểm tương đồng, có kiểm thử; không tự kết luận đạo văn.

**Cổng nghiệm thu:**
- Tài liệu nhãn nút, thứ tự con, thuộc tính bỏ/giữ, chi phí edit rõ ràng
- Hai AST giống nhau có distance 0; có kiểm thử cây khác nhau và đầu vào sai
- Phiên bản Python/APTED và lệnh chạy mẫu được ghi; demo chạy lại thành công

**Đã xác nhận mốc:** Internal technical acceptance: docs/KET_QUA_M1.md; 5/5 tasks, Python 3.14.7 + APTED 1.0.3, 45/45 tests, demo text and JSON agree, exact TED and explicit costs, instructions verified on project machine. Individual member self-demo remains to be performed.

- [x] **M1-01 — Chốt biểu diễn cây có thứ tự và nhãn nút** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Tài liệu về node labels, attributes, edit costs
  - **Nghiệm thu:** Quy tắc bỏ thuộc tính vị trí nhất quán giữa baseline và các biến thể; nêu rõ điều gì giữ/bỏ
  - **Điều kiện trước:** M0-04
  - **Bằng chứng (2026-11-27T23:39:53+07:00):** docs/BIEU_DIEN_AST.md: schema ast-fields-v1, labels/fields/scalars/order, vi tri bo, literal/identifier giu, unit costs, limits, examples; reviewed against M1 roadmap.
- [x] **M1-02 — Chuyển AST thành cây có nhãn cho APTED** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Module chuyển cây và unit tests
  - **Nghiệm thu:** Chuyển được cây FunctionDef thành cây có thứ tự; cấu trúc và nhãn có test
  - **Điều kiện trước:** M1-01
  - **Bằng chứng (2026-11-27T23:40:28+07:00):** ast_clone/tree.py ast-fields-v1; tests/test_tree.py 9 cases; 25/25 unittest PASS, preserves ordered fields and scalars, no execution.
- [x] **M1-03 — Tích hợp thư viện APTED và kiểm thử khoảng cách** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Module so khớp và dependencies
  - **Nghiệm thu:** Kiểm tra tương thích Python 3.14 hoặc sử dụng môi trường Python riêng được ghi rõ; cố định phiên bản phụ thuộc; cây giống nhau có khoảng cách 0, các edit cost được test và công bố
  - **Điều kiện trước:** M1-02
  - **Bằng chứng (2026-11-27T23:41:17+07:00):** Python 3.14.7 .venv; apted==1.0.3 installed, pip check PASS. UnitCostConfig explicit insert/delete/rename. 8 matcher tests including identical=0, known edit costs, order and symmetry; 33/33 unittest PASS.
- [x] **M1-04 — Chuẩn hóa khoảng cách thành điểm tương đồng baseline** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Công thức điểm và test ở trường hợp biên
  - **Nghiệm thu:** Điểm và cách diễn giải được mô tả; không lấy cỡ cây làm điểm tương đồng
  - **Điều kiện trước:** M1-03
  - **Bằng chứng (2026-11-27T23:41:54+07:00):** docs/DIEM_TUONG_DONG.md: similarity=1-d/(n+m-1), valid bound proof and limitations; 4 additional similarity tests; 37/37 unittest PASS in .venv.
- [x] **M1-05 — Bàn giao demo baseline end-to-end** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** CLI/demo so 2 hàm, log và hướng dẫn chạy
  - **Nghiệm thu:** Chạy được một lệnh so 2 hàm; kiểm thử xanh; nhóm tự tái hiện được
  - **Điều kiện trước:** M1-04
  - **Bằng chứng (2026-11-27T23:43:08+07:00):** CLI examples.compare_baseline text and JSON ran successfully on project .venv, demo A/A TED=0 score=1, A/B TED=4 score=0.966942, A/C TED=18 score=0.828571. README instructions; 45/45 tests; technical evidence docs/KET_QUA_M1.md; member self-demo not yet individually observed.

### M2 — Chuẩn hóa có điều kiện R1–R3 (01/2027)

**Điều kiện bàn giao mốc:** Có 3 quy tắc độc lập và tổ hợp, ghi nhận áp dụng/bỏ qua, test hợp lệ và phản ví dụ, so với AST gốc.

**Cổng nghiệm thu:**
- GVHD đã phản hồi và nhóm chốt phạm vi/ngoại lệ
- R1–R3 có các ca hợp lệ/bất hợp lệ; không đổi ngoài phạm vi
- Kết hợp quy tắc theo thứ tự xác định và kiểm thử tính ổn định/idempotence
- Kiểm thử hành vi chỉ chạy offline trên mã tin cậy nhóm kiểm soát

**Đã xác nhận mốc:** Internal technical acceptance: rules-v1 aligned with proposal section 11.2 and user authorization after reported GVHD ok; all 6 tasks, 81 tests PASS, isolated and full demos, 8 configurations/idempotence, logs, offline trusted fixtures only. Individual member review not independently verified.

- [x] **M2-01 — Xác nhận đặc tả an toàn R1–R3 sau phản hồi GVHD** · Đã hoàn thành · Phụ trách: Cả nhóm
  - **Bàn giao:** Đặc tả quy tắc được cập nhật
  - **Nghiệm thu:** Mỗi quy tắc có tiền điều kiện, ngoại lệ, ca kiểm thử; nhóm xác nhận phạm vi cuối
  - **Điều kiện trước:** M0-05, M0-06
  - **Bằng chứng (2026-11-27T23:47:02+07:00):** Re-read DOCX section 11.2; rules-v1 in DAC_TA_R1_R2_R3.md section 11 defines precise guards, skip reasons, fixed order, convergence and tests. User authorized continued implementation following reported GVHD ok; individual team signatures not asserted.
- [x] **M2-02 — Cài R1 đảo nhánh if/else có điều kiện** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Mô đun R1 cùng unit tests
  - **Nghiệm thu:** Ca đảo nhánh hợp lệ chuẩn hóa; ngoài phạm vi giữ nguyên; test đối chứng
  - **Điều kiện trước:** M2-01, M1-05
  - **Bằng chứng (2026-11-27T23:47:32+07:00):** R1 direct not removal and whole branch swap with guards; 5 structural tests including NaN-sensitive comparison unchanged, missing else, complex and elif/opaque; 50/50 unittest PASS.
- [x] **M2-03 — Cài R2 if lồng trực tiếp ↔ and** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Bổ sung R2 và unit tests
  - **Nghiệm thu:** Không gộp khi có else/câu lệnh trung gian; có các ca test của R2
  - **Điều kiện trước:** M2-02
  - **Bằng chứng (2026-11-27T23:48:03+07:00):** R2 direct nested if to ordered and, guards for both else branches, intermediate statements, complex conditions and opaque scope; 5 new tests, 55/55 unittest PASS.
- [x] **M2-04 — Cài R3 return sớm ↔ if/else** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Bổ sung R3 và unit tests
  - **Nghiệm thu:** Chỉ biến đổi đúng mẫu return sớm rồi return liền kề cùng khối; có phản ví dụ
  - **Điều kiện trước:** M2-03
  - **Bằng chứng (2026-11-27T23:48:29+07:00):** R3 moves exactly adjacent Return in same statement list; 5 new tests including bare return, existing else, non-return body, intervening/different scope; 60/60 unittest PASS.
- [x] **M2-05 — Cấu hình quy tắc độc lập/tổ hợp và ghi log** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Bộ chuẩn hóa lựa chọn R1/R2/R3 có log
  - **Nghiệm thu:** Bật/tắt từng quy tắc; thứ tự chuẩn hóa xác định và dừng, kiểm thử idempotence; log áp dụng/bỏ qua; không tự thực thi mã người dùng
  - **Điều kiện trước:** M2-04
  - **Bằng chứng (2026-11-27T23:49:17+07:00):** normalize_function and compare_normalized_sources; 12 integration tests covering 8 combinations, idempotence, logs, rule order, opaque scopes, limits, simulated nonconvergence and no input execution; 72/72 unittest PASS.
- [x] **M2-06 — Kiểm thử hành vi ngoại tuyến trên mã nhóm kiểm soát** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Test hành vi và báo cáo giới hạn
  - **Nghiệm thu:** Test đầu ra/ngoại lệ và các ca sát ranh giới trên mã tin cậy offline; lưu trường hợp không an toàn; không coi kiểm thử là chứng minh tương đương tổng quát
  - **Điều kiện trước:** M2-05
  - **Bằng chứng (2026-11-27T23:50:50+07:00):** 81/81 unittest PASS; 9 trusted offline behavior tests including 64 combination subcases, truth counts, short-circuit, exceptions, NaN and skipped cases; real demo TED R1 6->0, R2 10->0, R3 4->0. Limits in docs/GIOI_HAN_QUY_TAC.md.

### M3 — Bộ dữ liệu có nhãn và giao diện web (02/2027)

**Điều kiện bàn giao mốc:** 120–180 hàm gốc, ít nhất 250 cặp dương và 250 cặp âm có nhãn; chia tập theo nguồn gốc, bản demo Streamlit.

**Cổng nghiệm thu:**
- Có giấy phép/nguồn gốc và bảng kiểm nhãn; tối thiểu 250 cặp dương, 250 cặp âm sau chia
- Các gia đình nguồn gốc không xuất hiện chéo train/validation/test; các cặp được đặt trong cùng split
- Web chạy cục bộ, nhận mã lỗi an toàn và không thực thi mã upload

**Đã xác nhận mốc:** Technical acceptance: manifest 152 originals, 396+396 pairs after split, 180 hard negatives, 18/6/6 family split, exact reproducibility and validator PASS; 98/98 tests, Streamlit local HTTP 200 and AppTest PASS. docs/KET_QUA_M3.md; independent human review pending.

- [x] **M3-01 — Định nghĩa lược đồ dữ liệu/nguồn gốc và giấy phép** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Quy ước ID nguồn gốc, nhãn, giấy phép
  - **Nghiệm thu:** Schema chứa source_family_id, cặp dương/âm, phép biến đổi, giấy phép/quyền sử dụng, seed, kết quả kiểm thử và split; không dùng dữ liệu sinh viên thật không phép
  - **Điều kiện trước:** M0-05
  - **Bằng chứng (2026-11-27T23:56:05+07:00):** docs/DATASET_SCHEMA.md: dataset-v1 defines origin, source_family_id, labels, witnesses, source and AST hashes, licenses, fixed seed, verification, split and no student submissions; proposal section 11.2 checked.
- [x] **M3-02 — Bộ sinh cặp dương R1/R2/R3 và kiểm tra** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Mã tạo biến thể với seed cố định
  - **Nghiệm thu:** Nhận diện được nguồn gốc và kiểu biến đổi; ca không an toàn không được gán dương hợp lệ
  - **Điều kiện trước:** M2-06, M3-01
  - **Bằng chứng (2026-11-27T23:57:24+07:00):** experiments/generate_pairs.py and corpus.py: independent guarded transforms, 152 originals, 396 positive pairs, 84 no-eligible-site exclusions, no behavior mismatches; 8/8 exact local CPython excerpts verified; trusted finite behavior observations, no matcher/normalizer used as label oracle.
- [x] **M3-03 — Tạo cặp âm gồm cả hard negatives** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Quy trình lấy cặp âm độc lập nguồn gốc
  - **Nghiệm thu:** Có trường hợp tương đồng cấu trúc cao nhưng khác nguồn, kiểm tra nhãn và nguồn
  - **Điều kiện trước:** M3-01
  - **Bằng chứng (2026-11-27T23:58:25+07:00):** docs/NEGATIVE_PAIRS.md and experiments/negative_pairs.py: sampled 396 witnessed negatives; 187 hard by AST-node histogram overlap >=0.94, 4 fallback endpoints; no TED/normalizer labels, no same-family negatives.
- [x] **M3-04 — Hoàn thiện số lượng và rà soát nhãn** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Manifest dataset kèm thống kê và kiểm tra
  - **Nghiệm thu:** Có 120–180 hàm gốc, >=250 cặp dương và >=250 cặp âm có nguồn gốc; kiểm tra thủ công mẫu nhãn/âm khó và ghi các trường hợp không rõ
  - **Điều kiện trước:** M3-02, M3-03
  - **Bằng chứng (2026-11-27T23:59:34+07:00):** Manifest pool and validator PASS: 152 originals, 548 functions, 396 positive/396 negative, 187 hard; all witnesses/provenance/AST hashes checked, 7 direct AI sample reviews in docs/RA_SOAT_NHAN_M3.md; independent human review pending.
- [x] **M3-05 — Chia 60/20/20 theo nhóm nguồn gốc, chống rò rỉ** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Chương trình split và kiểm tra trùng nhóm
  - **Nghiệm thu:** Chia gia đình nguồn gốc 60/20/20 trước khi tạo/giữ cặp trong từng tập; cặp âm chéo tập phải loại hoặc tạo lại; kiểm thử không rò rỉ và rà soát số lượng sau split; chỉ chọn ngưỡng trên validation
  - **Điều kiện trước:** M3-04
  - **Bằng chứng (2026-11-28T00:00:17+07:00):** Final manifest validator PASS, deterministic family split 18/6/6, 89/31/32 originals, 231+231 train, 78+78 validation, 87+87 test, 180 hard negatives; 9 split and integrity tests, 90/90 unittest PASS. No cross-split family/pair or duplicate hashes.
- [x] **M3-06 — Streamlit nhập mã và hiển thị so khớp** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Web chạy cục bộ
  - **Nghiệm thu:** Nhập hai mã hoặc tệp .py; hiển thị hàm, điểm, log quy tắc; tuyệt đối không exec mã upload
  - **Điều kiện trước:** M1-05, M2-05
  - **Bằng chứng (2026-11-28T00:04:00+07:00):** app.py with real AST/APTED R1-R3 backend; Streamlit 1.67.0 localhost health and app HTTP 200, 8 app/input tests PASS, full 98/98 unittest PASS; source never executed. See docs/KET_QUA_M3.md.

### M4 — Thực nghiệm sơ bộ và JPlag đối chứng (03/2027)

**Điều kiện bàn giao mốc:** Đủ các phương án đối chứng, pipeline đánh giá dùng một cách chia dữ liệu; ngưỡng chọn trên validation.

**Cổng nghiệm thu:**
- Đủ 8 cấu hình AST + 1 JPlag (hoặc có biên bản loại trừ ca JPlag không chạy được)
- Các cấu hình dùng cùng cặp/nhãn/chia dữ liệu, cố định cách chuyển distance thành similarity
- Ngưỡng và phiên bản thư viện được khóa bằng validation trước test
- Chạy lại thí nghiệm sơ bộ cho kết quả đúng định dạng và không sai nhãn

**Đã xác nhận mốc:** Technical acceptance: 5/5 tasks, 8 AST + actual JPlag, validation-only 156 common pairs, 117 tests PASS, repeat identical scores/metrics, frozen threshold_lock.json and code checkpoint 0311357, report and limitations. No test scoring or administrative approval claimed.

- [x] **M4-01 — Pipeline cho AST gốc, R1, R2, R3, full và ablation** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** 8 cấu hình AST, lưu điểm và log cho cùng các cặp dữ liệu
  - **Nghiệm thu:** AST gốc, R1, R2, R3, full, bỏ R1, bỏ R2, bỏ R3 chạy cùng dữ liệu, cùng cách gán nhãn AST/chi phí, chỉ khác bật tắt quy tắc
  - **Điều kiện trước:** M2-06, M3-05
  - **Bằng chứng (2026-11-28T00:11:02+07:00):** Validation 156 pairs x 8=1248 scores, all ok, pair IDs/labels exact, 6 unit tests PASS; 333 exact APTED calls, 915 exact ordered-tree cache hits; no test scoring. results/m4/ast_validation.json.
- [x] **M4-02 — Tích hợp và cố định phiên bản JPlag** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Wrapper JPlag và log trường hợp không đủ điều kiện
  - **Nghiệm thu:** Kiểm tra phiên bản Java/JPlag; đóng gói mỗi hàm thành bài nộp độc lập; log số ca đủ/không đủ đầu vào; dùng cùng nhãn, so chỉ số chung chứ không so thang điểm thô
  - **Điều kiện trước:** M3-05
  - **Bằng chứng (2026-11-28T00:11:02+07:00):** Java Temurin 17.0.20.1, JPlag 4.3.0 official JAR pinned SHA; real Python3 AVG report 109 submissions 5886 comparisons; all 156 requested pairs scored, no failures, zero vs missing report test PASS. results/m4/jplag_validation.json.
- [x] **M4-03 — Tính Precision, Recall, F1, FPR và thời gian** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Mô đun metrics với kiểm thử
  - **Nghiệm thu:** Có confusion matrix TP/FP/FN/TN, Precision, Recall, F1, FPR=FP/(FP+TN); xử lý mẫu số 0, Recall theo từng nhóm R1–R3 và số cặp có thể đánh giá
  - **Điều kiện trước:** M4-01, M4-02
  - **Bằng chứng (2026-11-28T00:11:45+07:00):** 8/8 metric unit tests pass: exact confusion matrix, P/R/F1/FPR, undefined denominator null, missing coverage, multi-rule recall, invalid labels/duplicate IDs and common cohort.
- [x] **M4-04 — Chọn ngưỡng riêng trên tập validation** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Ngưỡng/phương án được cố định trước test
  - **Nghiệm thu:** Không dùng nhãn test để chọn ngưỡng hoặc cấu hình
  - **Điều kiện trước:** M4-03
  - **Bằng chứng (2026-11-28T00:14:01+07:00):** Nine validation-only thresholds selected by exact max F1/min FPR/max threshold; 4 threshold tests pass; repeat produces same values and score fingerprint. threshold_lock.json verified code/data hashes and code commit 0311357.
- [x] **M4-05 — Chạy thử end-to-end và tái lập kết quả sơ bộ** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Log chạy thử, seed/versions, checklist lỗi
  - **Nghiệm thu:** Tái chạy pipeline trên dữ liệu validation và ghi phiên bản, seed, số cặp, tỷ lệ thiếu dữ liệu, kết quả; khóa kế hoạch test trước khi mở test; JPlag thất bại thì ghi thật
  - **Điều kiện trước:** M4-04, M3-06
  - **Bằng chứng (2026-11-28T00:15:19+07:00):** Two full validation runs: all 9 methods score all 156 pairs; exact same score/label/log fingerprint and thresholds/metrics; 117/117 unittest PASS; code, JAR, manifest lock verified. docs/KET_QUA_SO_BO.md and results/m4/reproducibility.json; test not scored; independent team review pending.

### M5 — Thực nghiệm chính thức và phân tích (04/2027)

**Điều kiện bàn giao mốc:** Bảng số liệu tái lập được, đủ chỉ số đánh giá, thời gian chạy, lỗi FP/FN và đóng góp R1–R3.

**Cổng nghiệm thu:**
- Tập test độc lập được chạy sau khi cố định ngưỡng và cấu hình
- Báo đủ Precision/Recall/F1/FPR, Recall theo biến đổi và điều kiện thiếu đầu vào
- Có phân tích FP/FN, ablation, thời gian chạy và giới hạn kết quả
- Kết quả/biểu đồ truy ngược được về dữ liệu, seed, phiên bản, commit

**Đã xác nhận mốc:** Internal technical acceptance: five tasks completed; frozen M4 lock and 174 test pairs, all nine methods scored; metrics, ablation, FP/FN, uncached timing and charts traceable to raw artifacts; 124/124 tests passed. Independent human label review and full holdout rerun not yet performed; no administrative approval claimed.

- [x] **M5-01 — Khóa pipeline và chạy tập test độc lập** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Kết quả chính thức có metadata
  - **Nghiệm thu:** Không chỉnh threshold theo test; lưu hash/phiên bản dữ liệu, seed, Python/APTED/JPlag, Git revision, số cặp và cấu hình; không bịa số liệu thiếu
  - **Điều kiện trước:** M4-05
  - **Bằng chứng (2026-11-28T00:19:41+07:00):** 174 held-out pairs 87 positive/87 negative, 9 methods scored 174 each; lock verified before scoring, no retuning; official_results.json SHA256 eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209; runner e1c6108, 5 unit tests passed.
- [x] **M5-02 — Phân tích ablation và Recall từng quy tắc** · Đã hoàn thành · Phụ trách: Tín + AI
  - **Bàn giao:** Bảng so AST gốc/R1/R2/R3/full/leave-one-out/JPlag
  - **Nghiệm thu:** Nêu tác động thực đo; không ép kết quả phải tăng
  - **Điều kiện trước:** M5-01
  - **Bằng chứng (2026-11-28T00:19:59+07:00):** ablation.csv and ablation_contrasts.csv generated from frozen 174 common pairs; all 9 methods, per-rule recall, differences including zero/negative outcomes.
- [x] **M5-03 — Phân tích FP/FN và trường hợp ngoại lệ** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** Báo cáo trường hợp phát hiện nhầm và bỏ sót
  - **Nghiệm thu:** Có ví dụ cụ thể, nêu nguyên nhân và giới hạn phương pháp
  - **Điều kiện trước:** M5-01
  - **Bằng chứng (2026-11-28T00:20:40+07:00):** error_cases.json contains all FP/FN/missing; PHAN_TICH_LOI.md examines actual AST FN, No_R2 FN, JPlag FP with witness and CPython FN, source strata and caveats; no relabeling.
- [x] **M5-04 — Đo thời gian parse/normalize/APTED theo cỡ cây** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Kết quả timing và điều kiện máy
  - **Nghiệm thu:** Đo lặp lại, tách parse/normalize/APTED, lưu cấu hình máy, kích thước AST và thống kê độ biến thiên; không so thời gian thô khi cấu hình khác nhau
  - **Điều kiện trước:** M5-01
  - **Bằng chứng (2026-11-28T00:21:33+07:00):** 54 uncached serial measurements, 9 size-stratified pairs x 3 repeats x 2 methods, warmup excluded; timing.csv, timing_summary.csv, timing_metadata.json; exact score/TED equality with official rows, machine and phase metrics recorded.
- [x] **M5-05 — Tạo biểu đồ và thảo luận kết quả** · Đã hoàn thành · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Các biểu đồ có dữ liệu nguồn và thảo luận RQ1–RQ3
  - **Nghiệm thu:** Mỗi nhận định bám bảng số liệu; ghi nhận cả kết quả bất lợi
  - **Điều kiện trước:** M5-02, M5-03, M5-04
  - **Bằng chứng (2026-11-28T00:23:17+07:00):** docs/THAO_LUAN_KET_QUA.md answers RQ1-RQ3 using frozen test results, ablation, four real error examples and 54 uncached timings; 3 source-derived SVG charts validated as XML; official fingerprint, lock and timing provenance verified; 124/124 tests passed.

### M6 — Hoàn thiện sản phẩm và nghiệm thu (05/2027)

**Điều kiện bàn giao mốc:** Repo, hướng dẫn, demo, báo cáo, slide và quy trình tái lập được nhóm tự chạy và giải thích.

**Cổng nghiệm thu:**
- Bản demo Streamlit và bộ kiểm thử chạy trên môi trường được mô tả
- Báo cáo trả lời RQ1–RQ3 bằng số liệu thật; trích dẫn/cấp phép rõ
- Hướng dẫn tái lập trên môi trường sạch; snapshot Git và bản lưu dự phòng
- Ba thành viên tự demo và trả lời được các câu hỏi về R1–R3, AST, APTED và giới hạn

- [x] **M6-01 — Kiểm tra lại web và an toàn đầu vào** · Đã hoàn thành · Phụ trách: Huân + AI
  - **Bàn giao:** Web hoàn thiện, tài liệu chạy
  - **Nghiệm thu:** Demo hai hàm và quy tắc, báo lỗi đúng, không thực thi mã upload
  - **Điều kiện trước:** M3-06, M5-05
  - **Bằng chứng (2026-11-28T00:32:11+07:00):** Real browser R3 demo TED 4->0, score 0.9604->1.0000; UI R1/R2/R3 selector, AST dumps, no execution, invalid size/encoding tests; 127/127 unittest passed. File picker not manually exercised; upload adapter tested.
- [x] **M6-02 — Đóng gói lệnh tái lập và tài liệu kỹ thuật** · Đã hoàn thành · Phụ trách: Thông + AI
  - **Bàn giao:** README, cấu hình dependency, bước chạy thực nghiệm
  - **Nghiệm thu:** Ghi phiên bản và lệnh cài môi trường riêng, tái tạo số liệu bằng dữ liệu có quyền sử dụng; thử quy trình trên môi trường sạch và lập bản sao lưu Git/dữ liệu
  - **Điều kiện trước:** M5-05
  - **Bằng chứng (2026-11-28T00:38:48+07:00):** Clean D: clone and isolated venv, pip check PASS, pytest 127 + 110 subtests PASS, exact dataset regeneration, 9 methods x 174 holdout repeat exact stable score fingerprint/metrics; initial bundle verified and restored, canonical manifest and official SHA match. docs/TAI_LAP.md and KET_QUA_TAI_LAP_M6.md.
- [ ] **M6-03 — Viết báo cáo tổng kết 4 chương + kết luận** · Bị chặn · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Bản báo cáo đầy đủ nội dung đề cương
  - **Nghiệm thu:** Có tài liệu tham khảo, phương pháp, số liệu, đánh giá hạn chế; không bịa hiệu quả
  - **Điều kiện trước:** M5-05
  - **Lý do bị chặn:** Technical draft complete: 6204 words, four proposal chapters, all 9 metric rows verified against official JSON, 3 linked charts, 10 references. Detailed M6 plan requires actual team review; no independent confirmation yet. M6-04 slide HTML and script prepared, but rehearsal and M6-05 member sign-off pending.
- [ ] **M6-04 — Chuẩn bị slide, kịch bản demo và hỏi đáp** · Chưa làm · Phụ trách: Cả nhóm + AI
  - **Bàn giao:** Slide và kịch bản trình diễn
  - **Nghiệm thu:** Mỗi thành viên tự giải thích AST, R1–R3, APTED và kết quả
  - **Điều kiện trước:** M6-01, M6-03
- [ ] **M6-05 — Rà soát toàn bộ và chốt bàn giao** · Chưa làm · Phụ trách: Cả nhóm
  - **Bàn giao:** Checklist nghiệm thu cuối
  - **Nghiệm thu:** Kiểm thử đạt, dữ liệu nguồn/giấy phép rõ, các bảng tái lập, kinh phí (nếu có) đối chiếu với phê duyệt theo quy định và các thành viên xác nhận
  - **Điều kiện trước:** M6-02, M6-04

## Lệnh sử dụng

```powershell
python scripts/progress.py status
python scripts/progress.py next
python scripts/progress.py gate
python scripts/progress.py show M0-05
python scripts/progress.py start M0-05
# Sau khi hoàn thành sản phẩm và kiểm thử:
python scripts/progress.py done M0-05 --evidence "Đã viết đặc tả ba quy tắc và rà soát ví dụ/ngoại lệ"
# Khi mọi task trong M0 hoàn thành, xác nhận mốc kèm biên bản:
python scripts/progress.py seal M0 --evidence "Đã kiểm tra và nghiệm thu toàn bộ điều kiện M0"
```

**Quy trình thao tác:** `docs/QUY_TRINH_BAN_GIAO.md`. **Bản kế hoạch cho máy:** `tracking/roadmap.json`.
