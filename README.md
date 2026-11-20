# Nhóm 10 — Phát hiện mã trùng lặp ở mức hàm bằng AST

Nguyên mẫu khởi động cho đề tài NCKH năm học 2026–2027.

## Xem tiến độ trước khi lập trình

**Nguồn duy nhất để biết việc nào đã xong: [TIEN_DO.md](TIEN_DO.md).** Mọi việc được đánh ID, nêu điều kiện nghiệm thu và bằng chứng.

```powershell
python scripts/progress.py status
python scripts/progress.py next
python scripts/progress.py gate
python scripts/progress.py show M0-05
```

Chỉ sửa trạng thái qua `scripts/progress.py`, không đánh dấu `TIEN_DO.md` bằng tay. **Mốc chỉ được coi là nghiệm thu sau khi mọi task hoàn thành và dùng lệnh `seal`**. Xem quy tắc trong `docs/QUY_TRINH_BAN_GIAO.md`, kiểm toán `docs/KIEM_TOAN_KE_HOACH.md` và kế hoạch chi tiết trong `tracking/roadmap.json`.

**Đề cương đang chờ duyệt:** phạm vi và thuật toán chính thức có thể được điều chỉnh theo ý kiến giảng viên hướng dẫn.

## Phạm vi nghiên cứu

- Ngôn ngữ: Python 3.
- Đơn vị so sánh: hàm Python.
- Hướng tiếp cận: chuẩn hóa có điều kiện cấu trúc điều khiển R1/R2/R3, sau đó đo Tree Edit Distance bằng APTED.
- Đối chứng: AST gốc và JPlag; đánh giá Precision, Recall, F1, FPR, thời gian chạy.
- Không nghiên cứu Winnowing, k-gram hay truy vết Git như Nhóm 23.

## Khởi động trên máy

Mở terminal tại thư mục này, chạy:

```powershell
python -m examples.demo_ast
python -m unittest discover -s tests -v
```

Hai lệnh trên **không cần cài thư viện bên ngoài**. Chúng chỉ phân tích cú pháp, không thực thi mã nguồn cần phân tích.

## Cấu trúc ban đầu

```text
ast_clone/          Mô đun phân tích Python
examples/           Ví dụ chạy thử trên các hàm tin cậy do nhóm viết
tests/              Kiểm thử tự động
docs/               Kế hoạch và ghi chú nghiên cứu
```

Hiện có: phân tích AST và trích xuất hàm ở cấp tệp. Chưa có: R1–R3, APTED, dữ liệu nghiên cứu và Streamlit. Không sử dụng số lượng nút AST như điểm tương đồng hay kết luận sao chép.
