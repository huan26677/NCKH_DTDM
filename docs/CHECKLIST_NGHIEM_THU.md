# CHECKLIST NGHIEM THU CUOI — NHÓM 10

**Bản kiểm tra kỹ thuật và biên bản chờ nhóm xác nhận. Không phải biên bản đã ký.** Trạng thái chính thức theo TIEN_DO.md/tracking/state.json; không đánh dấu bằng tay. M6 chưa seal khi còn xác nhận thực tế của thành viên hoặc hồ sơ phê duyệt thiếu.

## 1. Hồ sơ kỹ thuật và bằng chứng đã có

| Hạng mục | Kiểm tra / bằng chứng | Trạng thái kỹ thuật |
|---|---|---|
| M0 | Đề cương, đặc tả RQ, khảo sát 7 nguồn, báo cáo người dùng GVHD nói “ok” ngày 27/11/2026 | Có; không suy diễn phê duyệt hành chính |
| M1 | ast-fields-v1, unit cost, APTED, công thức similarity, CLI | Có và test đạt |
| M2 | rules-v1 R1–R3, 8 cấu hình, log/guard, behavior fixture | Có và test đạt |
| M3 | Manifest 152 original, 792 cặp, 30 family, 18/6/6, nguồn/PSF license | Validator và tái tạo PASS; nhãn cần nhóm đọc độc lập |
| M4 | 9 phương án, 156 validation, khóa threshold/seed/commit/versions/hash | Hai lượt validation trùng fingerprint |
| M5 | 174 test, 9 phương án đủ 174, bảng P/R/F1/FPR, ablation, lỗi, timing | Kết quả thật; 3 hình SVG; M6 tái lập 1566 điểm khớp |
| M6-01 | Web, README, 127 unittest, browser R3 4→0/0.9604→1 | Đạt kỹ thuật; file picker chưa thử thủ công |
| M6-02 | requirements-lock, TAI_LAP, clone D + venv sạch, pytest 127 + 110 subtests, exact dataset/test | Đạt kỹ thuật; bundle verify và restore kiểm chứng |
| M6-03 | reports/BAO_CAO_TONG_KET.md, 4 chương đúng mục 12.1, bảng/biểu đồ, references, hạn chế | Bản nội dung kỹ thuật; nhóm đọc/chốt thể thức nộp |
| M6-04 | reports/DE_CUONG_SLIDE.md, SLIDE_BAO_VE.html (13 slide), demo, 18 câu hỏi | Đã chuẩn bị; chưa có 3 lượt tự trình bày |
| M6-05 | Checklist này, backup, kiểm tra tracker | Chờ xác nhận thật; không seal |

## 2. Những việc phải thực hiện bởi con người

- [ ] Cả nhóm đối chiếu báo cáo với đề cương gốc (bao gồm tên đề tài chính thức, mẫu bìa, thể thức, thông tin thành viên/GVHD, trích dẫn, giấy phép).
- [ ] Rà soát độc lập mẫu nhãn dương/âm/hard negative, ghi ID cặp, người rà soát, ngày, nhận xét; xử lý bất đồng công khai, không sửa test/threshold để cải thiện kết quả.
- [ ] Mỗi thành viên tự chạy demo web/CLI, thao tác tệp .py tin cậy và cú pháp sai, giải thích AST/APTED, R1–R3, threshold, RQ1–RQ3 và hạn chế. Ghi kết quả tại DE_CUONG_SLIDE.md hoặc biên bản riêng.
- [ ] Thành viên tự tái lập theo TAI_LAP.md; ghi máy, môi trường, lệnh, kết quả và vấn đề. Không chạy lại trên repo gốc.
- [ ] Kiểm tra quyền sử dụng/công bố corpus, quyền chia sẻ mã, hồ sơ phản hồi/phê duyệt chính thức; nếu có kinh phí, đối chiếu đúng dự toán và phê duyệt (đề cương dự toán 4.990.000 đồng, chưa có chứng từ hay xác nhận thực chi). Không giả lập chứng từ hoặc chữ ký.
- [ ] Giữ bản sao trên thiết bị độc lập được phép (D ngoài thư mục E nhưng chưa xác minh là ổ vật lý khác), kiểm tra restore. Không upload nếu chưa được phép.
- [ ] Sau xác nhận thật: cập nhật tracker bằng lệnh hợp lệ; kiểm tra status/gate, chỉ seal M6 khi đủ 5 task.

## 3. Kết quả, bằng chứng và vấn đề mở

| Kiểm tra | Giá trị |
|---|---|
| Manifest canonical SHA | b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a |
| Official result SHA | eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209 |
| Fingerprint score/label/log | 028b0aa34e5883404046ac5a12faaf503f63d06b41f37977cb8a25e70735d4b2 |
| Clone sạch | D:\NCKH_DTDM_M6_REPRO_20261128 |
| Backup | D:\NCKH_DTDM_BACKUP_20261128 (bundle, JAR, lock, bản DOCX gốc) |
| Nghiệm thu cuối | Chưa có bằng chứng xác nhận của từng người |

Giới hạn phải nói khi bảo vệ: 170/174 cặp test là synthetic, 6 family; 4 dương CPython/0 âm; F1 100% trong corpus không là bảo đảm tổng quát; ablation khác ngưỡng; timing JPlag và AST không đồng phạm vi; chưa thử trên máy khác. Không ghi thay GVHD hoặc thành viên. Bản DOCX đề cương gốc chưa track được giữ nguyên và sao lưu riêng, không tự commit/push.

## 4. Biên bản xác nhận (để trống cho người thực hiện)

| Người xác nhận | Ngày | Mã/phiên bản chạy | Demo | Hiểu phương pháp/kết quả | Nhận xét và xác nhận thật |
|---|---|---|---|---|---|
| Nguyễn Hoàng Anh Huân | — | — | Chưa | Chưa | — |
| Trần Nguyễn Quốc Thông | — | — | Chưa | Chưa | — |
| Hồ Công Tín | — | — | Chưa | Chưa | — |

GVHD / xác nhận hành chính (nếu cần): chưa có văn bản nghiệm thu cuối. Các mục trống phải do người có thẩm quyền điền.

## 5. Lệnh khi hoàn tất xác nhận

```powershell
python scripts/progress.py check
python scripts/progress.py status
python scripts/progress.py gate
python scripts/progress.py next
```

M6-03 chờ rà soát thật của nhóm theo kế hoạch chi tiết; sau xác nhận, resume M6-03 và done kèm bằng chứng, rồi start M6-04. Nếu M6-04 blocked, chỉ resume khi có biên bản tập dượt thật. Khi đủ điều kiện, done M6-04 kèm bằng chứng; start/done M6-05 sau rà soát và lưu xác nhận; seal M6 sau gate. Không chạy các lệnh done/seal chỉ vì đã có checklist.
