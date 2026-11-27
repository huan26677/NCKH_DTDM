# M3-04 — Nhật ký rà soát nhãn ứng viên

Đã chạy validator trên pool 152 original, 548 hàm gồm 396 variant, 396 dương và 396 âm (187 hard); 84 phép biến đổi bị loại vì không có vị trí hợp lệ. Validator tái tạo fixture tin cậy, kiểm tra tất cả provenance, hash, nhãn/witness và cú pháp; không dùng TED hoặc normalizer làm oracle. 8/8 trích đoạn CPython đã đối chiếu nguyên văn với thư viện chuẩn 3.14.7. Không ghi nhận nhãn do sinh viên thật cung cấp.

Rà soát trực tiếp bởi AI dựa trên đoạn mã thực tế đọc từ manifest pool:

| Pair ID | Kiểu | Kiểm tra bằng đọc mã và căn cứ |
|---|---|---|
| P-0330d608afc05eb90d1c6696 | R1 | quadrant_score-4: bỏ not và hoán đổi đúng hai nhánh; guard đầu giữ nguyên; 169 ca. |
| P-08f55a636369de9454f15e0e | R2 | weighted_cost-5: and thành hai if trực tiếp không else, giữ thứ tự; 169 ca. |
| P-006b647681c4207b5518f6c1 | R3 | piecewise_abs-3: bỏ else và giữ return liền kề; 169 ca. |
| P-01fdb171b8e0257613edc579 | R1+R2+R3 | digit_bucket-2: guard and tách lồng, nhánh cuối phủ định/đảo và early return; 169 ca. |
| P-0fd66fb224f18bada5ddbc44 | CPython R3 | tokenize._get_normal_name: return cuối thành else của if ngay trước; 9 ca, không thay điều kiện hoặc giá trị. |
| P-03461ddde19331addbfa31e3 | hard negative | distance_band-2 vs max_adjustment-4-R3: gap tuyệt đối vs max điều chỉnh; x=y=-12 trả 0 và -48; overlap 0.958366. |
| P-02d05d6e602788873819c49f | ordinary negative | scaled_threshold-3 vs max_adjustment-2-R1+R3: tính có trọng số vs max; x=y=-12 trả 24 và -24. |

Không có mismatch trong các ca trên. Nhãn âm có witness không đồng nghĩa không có clone cú pháp từng phần; các cặp không có witness chung không được gán nhãn âm. Nhãn dương dựa trên provenance và phép biến đổi đúng mẫu; hữu hạn test không chứng minh tương đương tổng quát. Cặp âm sẽ được sinh lại sau split, ID có thể đổi; phải kiểm tra lại toàn bộ bằng validator và đọc mẫu âm sau chia. Nhóm cần rà soát độc lập trước công bố. Không ghi thay biên bản xác nhận của thành viên.

## Kiểm tra sau khi chia nhóm

Validator đã chạy lại toàn bộ manifest cuối. 30 gia đình được chia 18/6/6; còn 396 dương, 396 âm (180 hard), không có cặp chéo split; 4 lần đổi variant endpoint vì không có negative tương thích. Đã đọc trực tiếp ba cặp âm khó sau chia và đối chiếu witness (không dùng điểm TED):

| Split | Pair ID | Hàm và chứng cứ |
|---|---|---|
| train | P-005c12ccc088f3bb48e574d6 | min_adjustment-7 vs piecewise_abs-3-R1: min nhân hệ số vs trị tuyệt đối từng miền; (-12,-12) trả -84 và 27; overlap 0.942852. |
| validation | P-003881d089fa748341234339 | weighted_cost-4 vs digit_bucket-4-R1: chi phí có trọng số vs phép modulo; (-12,-12) trả 36 và 0; overlap 0.949020. |
| test | P-0cd86d8f2ab2c428eb6a76a8 | bounded_sum-2 vs divisibility-5-R3: tổng có hiệu chỉnh vs chia hết; (-12,-12) trả -22 và -19; overlap 0.968204. |

Đây là rà soát nhãn và nguồn, **không chạy matcher trên test hoặc chọn ngưỡng**. CPython test có 4 cặp dương, không có cặp âm CPython tương thích; không tính chỉ số phân loại riêng của stratum này khi thiếu nhãn âm. Báo rõ số lượng và nguồn trong M4/M5. Hạn chế synthetic chiếm đa số và cần nhóm đọc mẫu độc lập trước công bố.
