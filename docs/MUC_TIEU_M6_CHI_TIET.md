# MỤC TIÊU 7 — M6: Hoàn thiện sản phẩm và nghiệm thu toàn bộ đề tài

**Bản phân rã kế hoạch, không phải bằng chứng đã triển khai.** Giữ nguyên 5 công việc M6-01…M6-05 trong `tracking/roadmap.json`. Tài liệu này phục vụ xác định kết quả và nghiệm thu, không thay `tracking/state.json`.

- **Hạn mục tiêu:** 31/05/2027 theo roadmap; có thể thay đổi theo phản hồi thật của giảng viên và tiến độ dự án.
- **Đầu vào:** M3-06 (web), M5-05 (phân tích thực nghiệm), bộ dữ liệu, mã nguồn AST/APTED/R1–R3, kế hoạch thí nghiệm và giấy phép/tài liệu có liên quan.
- **Đầu ra:** web chạy được; hướng dẫn tái lập và sao lưu; báo cáo bốn chương + kết luận; slide/kịch bản demo và luyện phản biện; checklist nghiệm thu được nhóm xác nhận.
- **Phụ thuộc:** M6-01 cần M3-06 + M5-05; M6-02 và M6-03 cần M5-05; M6-04 cần M6-01 + M6-03; M6-05 cần M6-02 + M6-04.
- **Trạng thái:** đọc `python scripts/progress.py status` hoặc `TIEN_DO.md`; không dùng ô checklist trong tài liệu này làm nguồn tiến độ.

## 1. Hoàn thành M6 thì nhóm làm được gì?

1. **Tự trình diễn phần mềm** trên Streamlit cục bộ: nhập/chọn hai hàm Python, xem khoảng cách AST/APTED và điểm tương đồng, bật/tắt R1–R3, xem log áp dụng/bỏ qua, xử lý lỗi an toàn và không thực thi mã upload.
2. **Tái lập quy trình nghiên cứu** trên môi trường được mô tả: tạo môi trường Python riêng, cài phiên bản đã ghim, kiểm tra dữ liệu có giấy phép, split chống rò rỉ, chạy thử và đối chiếu kết quả từ các phương án AST và JPlag.
3. **Bàn giao báo cáo bốn chương và kết luận** bám đề cương được duyệt: nghiên cứu liên quan, phương pháp, dữ liệu, 8 cấu hình AST + JPlag, Precision/Recall/F1/FPR/thời gian, phân tích FP/FN/ablation, giới hạn; số liệu có nguồn.
4. **Bảo vệ trước hội đồng:** mỗi thành viên hiểu toàn bộ pipeline và tự trình bày phần được giao, thao tác demo, giải thích R1–R3 có điều kiện, AST/APTED, ngưỡng validation và kết quả nghiên cứu.
5. **Bảo toàn sản phẩm:** commit Git, tài liệu chạy lại, bản sao lưu được phép ở vị trí độc lập với thư mục dự án, quy trình khôi phục và checklist bàn giao.

**M6 không hoàn thành chỉ vì web mở được, có báo cáo nháp hoặc slide đẹp.** Cần kiểm chứng đủ sản phẩm, kết quả, tài liệu và khả năng tự thực hiện của nhóm.

## 2. Năm công việc và điều kiện đánh dấu done

| ID — Phụ trách | Phụ thuộc | Sản phẩm trong roadmap | Chỉ đánh dấu `done` khi… |
|---|---|---|---|
| **M6-01** — Huân + AI: hoàn thiện web và an toàn đầu vào | M3-06, M5-05 | `app.py`, `README.md` | Demo thật cho hai hàm giống, khác cấu trúc, R hợp lệ và ngoài phạm vi, cú pháp sai và file không hợp lệ; web dùng backend thật, báo lỗi rõ, không `exec`/`eval`/`import` mã người dùng và chạy được trên môi trường mô tả. |
| **M6-02** — Thông + AI: đóng gói môi trường và tái lập | M5-05 | `docs/TAI_LAP.md` | Có Python/APTED/JPlag/Java/Streamlit và phiên bản phụ thuộc, lệnh cài môi trường cô lập, dữ liệu/giấy phép và bước chạy; một lần thực hành từ môi trường sạch cho kết quả đối chiếu; có checkpoint Git và bản sao lưu ngoài thư mục làm việc. |
| **M6-03** — Cả nhóm + AI: báo cáo nghiên cứu | M5-05 | `reports/BAO_CAO_TONG_KET.md` | Đủ **bốn chương + kết luận** theo đề cương thực tế được duyệt; có RQ1–RQ3, phương pháp R1–R3/AST/APTED, dataset, thực nghiệm, số liệu và biểu đồ truy nguồn, tài liệu tham khảo, giới hạn và kết luận trung thực; đã được nhóm rà soát. |
| **M6-04** — Cả nhóm + AI: slide và kịch bản demo | M6-01, M6-03 | `reports/DE_CUONG_SLIDE.md` | Có thứ tự thuyết trình, kịch bản demo bằng dữ liệu tin cậy, bộ câu hỏi về thuật toán/nhãn/split/JPlag/kết quả và phương án dự phòng; **ba thành viên** tự chạy demo và giải thích được nội dung. |
| **M6-05** — Cả nhóm: rà soát và chốt bàn giao | M6-02, M6-04 | `docs/CHECKLIST_NGHIEM_THU.md` | Kiểm tra sản phẩm M0–M6, kiểm thử, nguồn/giấy phép, số liệu, bản sao lưu, báo cáo/slide và kinh phí nếu có (theo phê duyệt); lưu ngày và xác nhận thật của thành viên cùng vấn đề còn mở. |

**Không tách thêm ID nhỏ.** Kiểm tra, sửa lỗi, tài liệu và log là điều kiện nghiệm thu bên trong từng ID. Trước mỗi việc, dùng `progress start M6-XX`; chỉ `done M6-XX --evidence "..."` khi có minh chứng và đủ phụ thuộc.

## 3. Kiểm tra trực tiếp kết quả cuối cùng

### Demo phần mềm M6-01

- Hai hàm giống hệt → TED = 0, điểm tương đồng = 1 theo công thức M1 đã chốt.
- Hai hàm khác cấu trúc → chương trình trả điểm APTED **tính thật**, không điền số mẫu sẵn.
- Có biến đổi R1/R2/R3 hợp lệ → log và cây trước/sau đúng theo đặc tả được duyệt.
- Ca không đủ điều kiện → giữ nguyên, ghi lý do bỏ qua.
- Mã sai cú pháp, nhiều hàm hoặc tệp không hợp lệ → báo lỗi không sập web; không chạy mã người dùng.

### Tái lập nghiên cứu M6-02

Một thành viên không trực tiếp viết mã phải làm được từ hướng dẫn:

1. Tạo môi trường Python độc lập và cài đúng phiên bản thư viện; kiểm tra tương thích APTED/Java/JPlag.
2. Chạy demo AST/APTED, R1–R3 và toàn bộ bộ kiểm thử.
3. Kiểm tra dataset, giấy phép, số lượng tối thiểu, split theo `source_family_id`, không rò rỉ.
4. Chạy lại pipeline đã khóa; đối chiếu số liệu và ghi rõ điều kiện gây biến thiên hiệu năng.
5. Khôi phục được dữ liệu/code từ bản lưu Git và **bản sao lưu độc lập**. Git cục bộ trên cùng ổ đĩa không thay thế sao lưu ngoài thư mục/máy.

### Báo cáo và bảo vệ M6-03/M6-04

- Bố cục **theo đề cương đã được giảng viên duyệt**, không tự bịa tên chương.
- Tất cả chỉ số, biểu đồ, kết luận có thể truy ngược tới bảng dữ liệu thật, seed/phiên bản/commit và điều kiện thực nghiệm.
- Các thành viên trả lời được: tại sao dùng AST/APTED, R1–R3 có tiền điều kiện nào, tại sao chọn ngưỡng bằng validation, cách gán nhãn/chống rò rỉ, giới hạn JPlag và FP/FN, những kết quả không thuận lợi.
- Luyện thử có biên bản, không tự đánh dấu hộ một thành viên chưa tham gia.

## 4. Definition of Done — Điều kiện nghiệm thu M6

- [ ] **M6-01:** Streamlit và các tình huống demo chạy trên môi trường thật, test lỗi/safety đạt; không thực thi mã upload.
- [ ] **M6-02:** tái lập thành công theo lệnh/phiên bản đã ghi; có Git checkpoint và bản sao lưu phù hợp.
- [ ] **M6-03:** báo cáo đủ 4 chương + kết luận, có tài liệu tham khảo và kết quả/giới hạn trung thực.
- [ ] **M6-04:** slide/demo/hỏi đáp đầy đủ; ba thành viên tự trình bày và phản biện được.
- [ ] **M6-05:** checklist bàn giao có bằng chứng về test, dữ liệu/giấy phép, số liệu, sao lưu, kinh phí nếu có và xác nhận thật.
- [ ] Tất cả **5/5 task M6** được ghi `done` qua công cụ quản lý tiến độ với bằng chứng.
- [ ] Chạy `python scripts/progress.py check`, `status`, `gate`; rà soát cổng M6 và mới được `seal M6` nếu đủ điều kiện.
- [ ] Toàn dự án chỉ được gọi **hoàn thành và đã nghiệm thu** khi các mốc **M0–M6** đều đạt, không còn blocker về duyệt đề cương.

## 5. Kiểm tra nghiệm thu khi đến giai đoạn M6

```powershell
python -m unittest discover -s tests -v
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
git status --short
git log -3 --oneline
# Chỉ sau khi app được cài đặt thật:
streamlit run app.py
```

Lệnh tái lập dataset/M4/M5 phải được ghi từ chính CLI đã triển khai trong repo, không tự đặt lệnh hoặc số liệu chưa chạy. **16 bài kiểm thử nền hiện tại không phải kiểm thử của sản phẩm M6.**

## 6. Sau kế hoạch M6

Khi người dùng nói **"kế hoạch tiếp"** sau M6, **không lập thêm M7**. Rà soát tổng thể 7 mốc, chỉ sửa những chỗ thiếu thật và chốt **thứ tự triển khai theo tracker**. Khi người dùng muốn bắt đầu làm, ưu tiên `M0-05` và `M1-01` (nếu vẫn đủ phụ thuộc); `M0-06` phải giữ blocked cho tới khi có phản hồi thật của giảng viên. Không tự mở M6, M5 hoặc dùng test độc lập khi các giai đoạn trước chưa đạt.
