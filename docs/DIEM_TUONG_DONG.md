# M1-04 — Điểm tương đồng từ khoảng cách APTED

Schema ast-fields-v1; unit cost (chèn/xóa/đổi nhãn khác = 1, cùng nhãn = 0).

Với hai cây không rỗng, n và m là số nút **biểu diễn** (gồm AST node, field, scalar), d là khoảng cách APTED thực. Định nghĩa:

`similarity = 1 - d / (n + m - 1)`

Chọn mẫu số n+m-1 vì có một chuỗi sửa hợp lệ: xóa tất cả n-1 nút không phải gốc, đổi nhãn gốc nếu cần (tối đa 1), chèn m-1 nút để dựng cây đích. Do đó 0 <= d <= n+m-1. Không dùng max(n,m) vì cây có cấu trúc khác nhau có thể cần nhiều thao tác hơn max(n,m). Không làm tròn điểm nội bộ hoặc cắt/clamp điểm để giấu lỗi.

- Cây giống hệt: d=0, similarity=1.
- Hai cây một nút nhãn khác: d=1, n=m=1, similarity=0.
- Ví dụ số học: n=10, m=12, d=4 thì similarity=1-4/21 ≈ 0.809524. Đây là ví dụ công thức, không phải phép đo trên dữ liệu.
- Nếu n,m không là số nguyên dương hoặc d không là số nguyên trong khoảng hợp lệ (kể cả d < |n-m|), báo lỗi. Không có cây rỗng trong hợp đồng M1.
- Kích thước chỉ làm mẫu số; d mới là số thao tác cấu trúc tối thiểu. Cây cùng kích thước vẫn có thể khác nhãn/thứ tự và d>0.
- Điểm đối xứng, thuộc [0,1]; không phải xác suất sao chép, không chứng minh tương đương hành vi. Node field làm tăng số nút, ảnh hưởng thang điểm; nhiều nhãn chung có thể dẫn đến điểm cao ngay cả cặp âm. M4 chọn ngưỡng riêng trên validation; M5 báo FPR/FP/FN và độ nhạy, không điều chỉnh theo test.
- Giữ cùng công thức, schema và unit cost cho cả 8 cấu hình AST. Không dùng công thức này để ép thang JPlag giống AST.

API: `tree_distance(left,right)` trả d; `similarity_from_distance(d,n,m)` tính điểm; `compare_trees(left,right)` trả kích thước, TED, similarity. Không đặt ngưỡng tại M1.
