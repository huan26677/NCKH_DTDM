# M3-01 — Lược đồ dữ liệu dataset-v1

Nguồn: mục 11.2 đề cương DOCX, rules-v1, ast-fields-v1, kế hoạch M3. Dữ liệu dùng cho nghiên cứu, không phải dữ liệu bài nộp sinh viên. Không dùng điểm APTED, ngưỡng hay output normalizer để quyết định nhãn.

## Định dạng
Một JSON UTF-8 tại data/manifest.json. Schema version, seed, phiên bản Python nguồn/phiên bản generator, trạng thái pool hoặc split, danh sách functions và pairs, thống kê và nhật ký loại mẫu. Source lưu inline; SHA256 UTF-8 và hash AST bỏ vị trí (chỉ để kiểm tra trùng, không phải thuật toán phát hiện clone). ID ổn định.

| Đối tượng | Trường |
|---|---|
| Function | id, original_id, source_family_id, source_kind, origin, license, contract, input_domain, source, source_sha256, ast_sha256, variant_rules, split, verification |
| Origin | recipe_id/parameter (tự xây dựng có AI hỗ trợ) hoặc CPython version/module/line range/URL và notice; không chứa đường dẫn cá nhân |
| Pair | id, left_id, right_id, label (1/0), transformation (R1/R2/R3 hoặc tổ hợp; âm = none), hard_negative, structural_overlap (chỉ để lấy mẫu âm), verification, split |
| Verification | loại kiểm chứng, số ca, trạng thái, căn cứ provenance; âm có witness input và hai kết quả/kiểu khác nhau |
| Metadata | seed, generator version, domain grid, license notices, audit/limitations, statistics |

Original có original_id=id, variant_rules rỗng. Tất cả biến thể của một original giữ original_id, family, provenance và license. Một gia đình có thể chứa nhiều original cùng recipe hoặc cùng module CPython, để không chia tách các mẫu có nguồn chung. Không đếm variant là original. Cặp không có hướng; không lặp đảo thứ tự. Hai đầu thuộc cùng split; positive phải cùng original_id và một đầu là original, một đầu là biến thể được sinh độc lập, đúng mẫu, có khác biệt AST và so hành vi trên tập input đã định nghĩa. Negative phải khác gia đình, có contract độc lập và witness khác kết quả (không chỉ khác source); ưu tiên hard negatives theo cosine histogram loại node AST thô, không dùng TED/normalization, không dùng để gán nhãn. Nhãn là nhãn vận hành cho phạm vi này, không kết luận mọi clone Type-3/4.

## Nguồn và quyền
Mã tự xây dựng bởi trợ lý AI cho dự án theo yêu cầu triển khai; dùng nội bộ nghiên cứu, không nhận là do ba thành viên tự viết. Không tự tuyên bố giấy phép công khai cho phần mã dự án. CPython 3.14.7: chọn đoạn hàm ngắn từ Lib có giấy phép PSF, giữ nguyên excerpt, version/line/URL và thông báo bản quyền, sao lưu LICENSE đi kèm tại data/licenses; biến thể ghi rõ thay đổi. Không sử dụng bài nộp, Git repo riêng hay dữ liệu không phép. Kiểm thử hành vi offline chỉ trên fixture/recipe cố định đã đọc, không đọc rồi chạy source trong manifest hoặc upload. Kiểm tra tệp manifest chỉ parse/compile và so hash/metadata; rebuild độc lập từ nguồn generator tin cậy.

## Chia và kiểm chứng
M3-04 tạo pool ứng viên, M3-05 gán family 60/20/20, sinh lại cặp âm trong từng split rồi đếm sau chia. Seed 20261127. Chia theo nhóm nguồn, không theo cặp hoặc label dự đoán. Phân tầng recipe có/không R2 và CPython để mỗi split có nhóm. Tập test giữ nguyên, không chọn ngưỡng. Kiểm tra chống rò rỉ source/AST hash, original và family. Ghi số lượng/nhóm R, label, source kind, split, hard negatives, lý do loại. Có kiểm tra mẫu bằng đọc mã và witness; chưa phải xác nhận nhãn bởi các thành viên. Không trộn kết quả synthetic/CPython mà không báo phân tầng và giới hạn.

Dữ liệu kiểm soát ưu tiên cùng miền integer 2 tham số cho recipe; có thêm excerpt CPython nguyên tên/chữ ký với domain riêng. Dữ liệu tổng hợp nhiều biến thể từ recipe, số family nhỏ hơn số original. Không suy rộng kết quả sang mã sinh viên hoặc toàn bộ Python. Khi bổ sung nguồn phải ghi version mới, chia lại trước đánh giá và không dùng test để thay lựa chọn phương pháp.
