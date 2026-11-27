# ĐỀ CƯƠNG SLIDE, DEMO VÀ PHẢN BIỆN — NHÓM 10

Bản chuẩn bị bảo vệ, không phải biên bản nhóm đã tập dượt. Mở **SLIDE_BAO_VE.html** bằng Chrome/Edge, dùng phím mũi tên hoặc Space để chuyển trang, F11 để toàn màn hình. Slide không truy cập mạng, sử dụng số liệu M5; không dùng test để demo. Thời lượng dưới đây đề xuất 12–15 phút, cần điều chỉnh theo yêu cầu thực tế của hội đồng.

## Phân công dự kiến

| Thành viên | Slide / nội dung | Thời lượng gợi ý |
|---|---|---:|
| Huân | 1–5: vấn đề, RQ, kiến trúc, AST/APTED, R1 | 4 phút |
| Thông | 6–9: R2/R3, dữ liệu, giao thức, kết quả | 4 phút |
| Tín | 10–13: ablation, timing, demo, giới hạn/kết luận | 5 phút |

Phân công chỉ là gợi ý; cả ba phải tự trả lời về mọi phần. Không ghi thay ý kiến của thành viên.

## Kịch bản từng slide

| Slide | Trọng tâm | Lời dẫn / điều cần nói |
|---|---|---|
| 1 | Đề tài và nhóm | Giới thiệu Trường Đại học Thủ Dầu Một, Viện Công nghệ số, GVHD ThS. Nguyễn Đình Thọ; nhấn mạnh so khớp cấu trúc mức hàm Python. |
| 2 | Vấn đề | Hai cách viết điều kiện có thể cùng hành vi trên phạm vi xác định nhưng AST khác; không dùng kết quả như phán quyết đạo văn. |
| 3 | RQ1–RQ3 | Đo thay đổi Recall/F1; ablation và lỗi; hiệu năng và đối chứng. Không giả định trước cải thiện. |
| 4 | Pipeline | Parse/compile kiểm tra (không chạy), chọn hàm; AST gốc / chuẩn hóa → cây có thứ tự → APTED → điểm, log. |
| 5 | R1 | Bỏ not trực tiếp và hoán đổi hai nhánh; không đổi > thành <=; NaN là phản ví dụ. |
| 6 | R2 và R3 | R2 giữ thứ tự short-circuit, không else/statement xen; R3 chỉ return liền kề cùng khối; thứ tự R2→R3→R1. |
| 7 | Dataset | 152 original, 396 variant, 792 cặp, 30 family; 144 original AI-assisted từ recipe + 8 CPython, không gán nhãn bằng APTED. |
| 8 | Giao thức | 18/6/6 family, 156 validation và 174 test; 8 AST + JPlag; threshold riêng khóa trước test, không retune. |
| 9 | Kết quả RQ1 | Full Recall 100%, F1 100%, AST Recall 89,66%, F1 94,55%; +9 TP, +5,45 điểm % F1; không FP trên corpus. |
| 10 | RQ2 / ablation | R1 độc lập +4,88 điểm % F1; Full bỏ R2 F1 91,25%; R2/R3 riêng không tăng; ngưỡng riêng nên không quy mọi khác biệt cho rule. |
| 11 | RQ3 / timing | 54 lượt không cache, median 517,20 vs 474,67 ms; JPlag batch all-pairs không so trực tiếp với một cặp AST. |
| 12 | Demo | Chọn mẫu R3, xem TED 4→0; thử tắt R3; chọn R1/R2; một ca cú pháp lỗi và log skip; dùng mẫu tin cậy ngoài test. |
| 13 | Giới hạn và kết luận | Corpus synthetic, 6 family test, 4 CPython dương/0 âm, không suy rộng, không kết luận đạo văn. Hướng mở rộng corpus/đo công bằng hơn. |

## Demo trực tiếp (3–4 phút)

1. Trước buổi: PowerShell tại root, chạy ` .\.venv\Scripts\python.exe -m streamlit run app.py `, mở http://127.0.0.1:8501. Kiểm tra màn hình và test UI, không mở kết quả holdout để demo.
2. Chọn R3, bật cả ba rule. Bấm So sánh hai hàm. TED trước 4, sau 0, similarity 0,9604 → 1,0000. Mở expander code/log và AST trước/sau; giải thích kích thước biểu diễn khác số node AST thô.
3. Tắt R3 (còn R1/R2), bấm lại; mẫu R3 không được ghép, điểm giữ nguyên. Bật lại; chọn R1, sau đó R2; hai cặp minh họa có TED trước 6 và 10, sau 0 theo M2. Không khẳng định mọi cặp ngoài mẫu giống vậy.
4. Nhập mẫu lỗi `def f(: pass` ở A: lỗi cú pháp, nút bị vô hiệu. Đổi mẫu khác để khôi phục ô dán, hoặc sửa bằng tay.
5. Ca bỏ qua: nhập hai hàm đồng nhất có try/finally chứa if/return, bật Full; xem log unsupported_scope. Mã nhập không thực thi. Không sử dụng file thật của sinh viên.
6. Phương án dự phòng nếu web không mở: CLI ` .\.venv\Scripts\python.exe -m examples.compare_normalized `; xem bảng M2 trong docs/GIOI_HAN_QUY_TAC.md; ảnh/slide mô tả không thay chứng cứ chạy thật. M5 số liệu trong official_results.json/THAO_LUAN_KET_QUA.md.

## Câu hỏi phản biện và trả lời gợi ý

**1. Tại sao mức hàm?** Là đơn vị có ranh giới rõ, dễ chọn và so khớp; không cần giả định cùng file/project. Giới hạn: không nhận biết clone phân tán qua nhiều hàm.

**2. AST khác token thế nào?** AST có trường và quan hệ phân cấp/thứ tự; token là chuỗi. AST bỏ vị trí nhưng giữ tên/literal trong schema hiện hành; không bảo đảm luôn tốt hơn token.

**3. APTED làm gì?** Tính khoảng cách chỉnh sửa tối thiểu trên cây có nhãn/thứ tự với chèn/xóa/đổi nhãn. Không tự chứng minh tương đương ngữ nghĩa; phần chuẩn hóa là quyết định của đề tài.

**4. Vì sao S=1−d/(n+m−1)?** Unit cost, cây không rỗng, d không vượt n+m−1 theo phương án sửa giữ gốc; d=0 → S=1. Không phải xác suất sao chép.

**5. R1 có luôn an toàn?** Không. Chỉ direct not và hai nhánh đủ guard; không đổi toán tử > thành <= vì NaN, không xử lý mọi biểu thức/elif.

**6. Vì sao R2 giữ hành vi trong miền kiểm tra?** If ngoài false không đánh giá if trong; and short-circuit trái sang phải. Không có else/câu lệnh xen, giữ thứ tự; có test truth count và exception.

**7. R3 có thể chuyển return không liền kề?** Không, có thể bỏ qua tác dụng phụ hoặc đổi luồng; chỉ cùng khối, return liền kề và thân đúng một return.

**8. Hội tụ?** R2 giảm If, R3 thêm else, R1 bỏ Not, không có rule ngược; lặp có giới hạn và lỗi rõ; 8 config idempotence trên fixture.

**9. Nhãn có bị vòng tròn?** Không dùng matcher/normalizer gán nhãn; generator riêng, provenance và quan sát fixture hữu hạn, negative khác family/contract có witness. Tuy nhiên corpus được thiết kế theo R nên thuận lợi cho phương pháp.

**10. Vì sao chia theo family?** Variant chung nguồn phải cùng split; chia cặp ngẫu nhiên có thể làm cùng hàm xuất hiện train/test. 18/6/6 family, 174 test không dùng hiệu chỉnh ngưỡng.

**11. Threshold Full = 1 có quá nghiêm?** Đây là ngưỡng chọn max F1 validation, hòa FPR rồi threshold cao; có nguy cơ bỏ sót ngoài corpus. Không hạ theo test.

**12. R2 độc lập không tăng F1 mà bỏ R2 giảm nhiều, tại sao?** Baseline đã đạt recall nhóm R2=21/21; No_R2 có ngưỡng cao hơn AST. Đo cả cấu hình và ngưỡng. Mẫu P-25b772ea7a640209f16b551d cùng score 0,970845 ở AST/No_R2, dự đoán khác vì threshold; Full=1.

**13. Có chắc tốt hơn JPlag?** Chỉ tốt hơn trên corpus và cấu hình JPlag 4.3.0, min-tokens 3. 174/174 coverage. JPlag có 50 FP và 14 FN; không khẳng định tất cả phiên bản hoặc mã tự nhiên.

**14. Vì sao Full 100% không phải nghiên cứu hoàn hảo?** Chỉ 6 family test, 170/174 cặp synthetic, dương sinh theo R; 4 CPython dương không có âm. Các cặp chia sẻ hàm, không độc lập thống kê. Cần corpus/nhãn thật độc lập.

**15. Full nhanh hơn?** Median mẫu 474,67 vs 517,20 ms, SD lớn; APTED chiếm đa số. 9 cặp/3 lần, cùng máy, không cache. JPlag wall gồm 7021 so khớp và report, không so tốc độ trực tiếp.

**16. Mã người dùng có được chạy?** Không. Parse/compile chỉ kiểm tra syntax, không exec/import/eval. Behavior test chỉ thực thi fixture cứng tin cậy. Loopback; không phải sandbox public.

**17. Đóng góp mới là gì?** Quy trình R1–R3 có guard, biểu diễn nhất quán, kiểm chứng, corpus và thí nghiệm có truy vết. Không phát minh APTED hoặc chứng minh tính mới toàn cầu.

**18. Nếu hội đồng hỏi tái lập?** Kiểm tra lock/manifest/JAR/code và phiên bản, chạy trên clone riêng, dùng verify_reproduction so fingerprint/metrics (không timing). Không ghi đè kết quả chính thức.

## Biên bản tập dượt cần người thật hoàn thành

| Thành viên | Tự chạy web / CLI | Giải thích AST/APTED | Giải thích R1–R3 & guard | Giải thích RQ/threshold/giới hạn | Ngày, xác nhận |
|---|---|---|---|---|---|
| Nguyễn Hoàng Anh Huân | Chưa xác nhận | Chưa | Chưa | Chưa | — |
| Trần Nguyễn Quốc Thông | Chưa xác nhận | Chưa | Chưa | Chưa | — |
| Hồ Công Tín | Chưa xác nhận | Chưa | Chưa | Chưa | — |

Mỗi người tự thao tác, trả lời 4 nhóm câu hỏi; ghi lỗi và hướng sửa trước khi ký. AI có thể hỗ trợ luyện tập, không thay xác nhận. Kết quả M5 và báo cáo là căn cứ, không phải đã tập dượt.
