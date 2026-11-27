# M6-02 — Bằng chứng tái lập trên môi trường sạch

Thực hiện ngày 28/11/2026 trên cùng máy Windows 10 x64, Python 3.14.7 và Java Temurin 17.0.20.1+1. Clone độc lập từ checkpoint M5 5ba5b76 vào D:\NCKH_DTDM_M6_REPRO_20261128 bằng git clone --no-local; sao chép app.py/tests/test_app.py đã cập nhật M6-01, JAR đã khóa, và requirements-lock.txt. Tạo .venv mới, cài đúng các gói của môi trường gốc; bổ sung pytest 9.2.0 và các dependency ghim lại trong requirements-lock.txt. Không cài toàn máy. Đây là môi trường Python sạch trên cùng máy, không phải kiểm chứng trên máy khác.

## Kết quả thực chạy

| Kiểm tra | Kết quả |
|---|---|
| pip install requirements-lock + pytest | thành công |
| pip check | No broken requirements found |
| pytest -q | 127 passed, 110 subtests passed in 15.56s |
| experiments.validate_dataset | PASS nguồn/AST hash/nhãn/witness/split |
| experiments.split_dataset --output repro_manifest.json | PASS, JSON tái tạo bằng manifest gốc |
| experiments.run_official | PASS, đủ 174/174 cặp cho cả 9 phương án |
| scripts.verify_reproduction | exit 0, score/label/log fingerprint, threshold, coverage và metrics/strata trùng chính xác |

Tập dữ liệu tái tạo 152 original, 396 positive, 396 negative, 30 family, 180 hard; train/validation/test 18/6/6 family. Không tái chọn ngưỡng. Trước khi chạy test, runner verify() kiểm tra lock SHA, 11 module, manifest, JAR, Python/APTED/Java, Git ancestry. Di chuyển official_results.json chỉ trong clone sang repro_reference/official_results.json rồi chạy runner. Repo gốc giữ nguyên. Chạy lại M5 cho xác minh, không dùng kết quả lần hai để điều chỉnh thiết kế.

| Kết quả | SHA256 / fingerprint |
|---|---|
| Official file gốc | eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209 |
| Official file lần tái lập (có timing/timestamp khác) | 5e29dadb20d45cdfb28ccff4bcf30efe36e9f2377ac284cd92848832bbd13428 |
| Score/label/log fingerprint cả hai | 028b0aa34e5883404046ac5a12faaf503f63d06b41f37977cb8a25e70735d4b2 |
| Lock SHA | 8f40833b7b010c02e3f340ad650242b1f78a1e5ac2b0bdbfe179ef4f49e41e71 |

So sánh toàn bộ 1566 hàng (8 AST × 174 + JPlag × 174), không chỉ các giá trị F1 làm tròn. AST TP78/FP0/FN9/TN87; Full TP87/FP0/FN0/TN87; JPlag TP73/FP50/FN14/TN37. Kết quả báo cáo M5 giữ nguyên. Không chạy lại benchmark 54 lượt hoặc validation toàn bộ ở clone này (M4 đã có 2 lượt validation tái lập); timing có biến thiên tự nhiên. Bản clone này là bằng chứng thực hành, không thay backup Git đầy đủ cuối gói.

## Lưu trữ

Bản sao độc lập trên ổ D; chưa xác minh là thiết bị vật lý khác. Đã tạo và verify bundle `D:\NCKH_DTDM_BACKUP_20261128\m6-technical-initial.bundle` (complete history, HEAD 88af3f6), clone khôi phục vào restore-check thành công. Official results khớp SHA byte; manifest khác SHA byte do CRLF ở repo gốc và LF ở bản clone, nhưng JSON và canonical SHA khớp tuyệt đối. Đã giữ bản sao JAR, lock phụ thuộc và đề cương DOCX chưa track trong thư mục backup. Không gửi dữ liệu lên mạng. Sau commit hồ sơ M6 tạo bundle bổ sung để lưu toàn bộ tài liệu. Thành viên cần tự tái lập và xác nhận trước nghiệm thu hội đồng.
