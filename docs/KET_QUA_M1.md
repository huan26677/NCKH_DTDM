# M1 — Biên bản kiểm chứng kỹ thuật baseline AST/APTED

## Môi trường thực tế

- Windows, Python 3.14.7 64-bit, môi trường riêng `.venv`.
- APTED 1.0.3, ghim trong `requirements.txt`; `pip check` báo không có phụ thuộc bị lỗi.
- Schema ast-fields-v1; chi phí unit cost; công thức `1-d/(n+m-1)`; R1–R3 đều tắt.
- Căn cứ thiết kế: `BIEU_DIEN_AST.md`, `DIEM_TUONG_DONG.md`. Không thực thi mã đầu vào, chỉ parse/compile kiểm tra cú pháp.

## Kết quả chạy thực tế (không phải kết quả thực nghiệm M5)

Lệnh PowerShell tại thư mục dự án:

```powershell
.\.venv\Scripts\python.exe -m examples.compare_baseline
.\.venv\Scripts\python.exe -m examples.compare_baseline --json
```

| Cặp trong demo | Số nút biểu diễn A/B | TED | Similarity (6 chữ số thập phân) |
|---|---:|---:|---:|
| A/A giống nhau | 61/61 | 0 | 1.000000 |
| A/B return sớm và if/else | 61/61 | 4 | 0.966942 |
| A/C khác cấu trúc, giá trị trả về khác kiểu | 61/45 | 18 | 0.828571 |

Mã các cặp mẫu nằm trong `examples/compare_baseline.py`. Cả hai lượt CLI (văn bản, JSON) đều thành công; cùng kết quả số. Không đặt ngưỡng, không dùng kết quả demo để khẳng định khả năng phân loại clone hay đạo văn.

## Kiểm thử

- `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`: **45/45 PASS** (5 parser, 11 tracker, 9 tree, 8 TED, 4 similarity, 8 baseline/CLI).
- Các ca được kiểm tra: cấu trúc nhãn/trường và thứ tự; bỏ vị trí, giữ hằng và kiểu; giới hạn cây; chi phí chèn/xóa/đổi nhãn, cây giống nhau, đối xứng, nhãn lặp; giá trị biên công thức; lựa chọn hàm, lỗi cú pháp kể cả break ngoài loop, encoding tệp, JSON, giới hạn nguồn, không thực thi mã.
- `pip check`, `progress check`, `git diff --check`: đạt.

## Cổng nghiệm thu kỹ thuật

1. Đặc tả cây, thứ tự, thuộc tính giữ/bỏ và edit cost: đủ.
2. APTED thật trả TED=0 với AST giống nhau; các ca khác nhau, đầu vào sai và công thức đều qua test.
3. Đã ghi phiên bản, lệnh cài/chạy và demo chạy lại thành công trên máy dự án; README có lệnh so hai tệp và chọn hàm.

Biên bản xác nhận **kiểm chứng kỹ thuật nội bộ trên máy dự án**, không ghi thay rằng từng thành viên đã tự chạy/giải thích. Nhóm cần chạy lại theo README và đọc thiết kế trước khi bảo vệ. Chưa triển khai R1–R3, dataset, JPlag, web hoặc thực nghiệm chính thức. Giới hạn 256 KiB nguồn, 1500 nút biểu diễn và độ sâu 80 được đặt bảo thủ; phải theo dõi độ bao phủ và chi phí trước khi chạy dataset lớn. Phiên bản Python, schema và ngưỡng kỹ thuật phải được giữ nhất quán ở các cấu hình tiếp theo.
