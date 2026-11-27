# M3-03 — Cặp âm và hard negatives

Nhãn âm ở đây là **không thuộc quan hệ clone đã định nghĩa trong dataset-v1**: hai đầu thuộc hai gia đình nguồn gốc khác nhau, contract độc lập, và có ít nhất một input chung đã kiểm thử cho kết quả/kiểu kết quả khác nhau. Không gán âm chỉ do ID khác, AST khác hoặc similarity thấp. Không sử dụng APTED/normalizer/threshold để gán nhãn. Đây không phải chứng minh hai hàm không có mọi dạng clone cú pháp hoặc clone một phần.

`experiments/negative_pairs.py` chọn cặp một original và một variant của gia đình khác, ưu tiên cùng source_kind và dùng variant endpoint của cặp dương tương ứng. So kết quả đã quan sát từ các fixture tin cậy, không thực thi nội dung đọc từ manifest; witness lưu input có kiểu, hai kết quả có kiểu. Nếu không có input chung hoặc không có khác biệt quan sát được thì loại khỏi tập ứng viên. Không tạo cặp chéo split. Không lặp đảo thứ tự.

Hard negative: cosine histogram **loại node AST thô** (không dùng tên, literal hoặc khoảng cách APTED) >= 0.94. Đây chỉ là heuristic lấy mẫu hình dạng gần nhau, không phải nhãn, không phải ngưỡng phân loại chính thức, không khẳng định TED cao. Luân phiên ưu tiên hard/ordinary; nếu không có ứng viên đúng loại, dùng loại còn lại và báo số thực tế. Cùng seed và thứ tự ID cố định để tái lập.

Nếu một excerpt CPython không có negative tương thích trong split (ít nguồn và domain khác), chuyển sang một variant cùng cấu hình khác để giữ số lượng; thống kê số fallback và cặp theo source_kind. Hạn chế: corpus chủ yếu là synthetic, một số nguồn thực ít/không có cặp âm tương thích; không dùng kết quả gộp để kết luận riêng về CPython hoặc mã sinh viên. Cần báo kết quả phân tầng, số lượng và các trường hợp bỏ qua khi đánh giá. Nhóm cần rà soát mẫu nhãn trước khi khóa dataset; không coi kiểm thử hữu hạn là bằng chứng tương đương tổng quát.

M3-04 tạo pool ứng viên, M3-05 sinh lại trong từng split, kiểm đếm và ghi audit. Không dùng nhãn test để lựa chọn ngưỡng.
