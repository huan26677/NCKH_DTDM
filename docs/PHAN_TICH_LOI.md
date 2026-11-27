# M5-03 — Phân tích lỗi trên test độc lập

Nguồn: results/official_results.json (SHA256 eaa2247ab099bda10a55d07889b93436c4376834f9eaff2e858b9dc166521209), results/error_cases.json (mọi FP/FN và missing, kèm mã, nhãn, nguồn, score, threshold, witness/log). Không sửa nhãn, ngưỡng hoặc thuật toán sau khi xem test.

| Phương án | FP | FN | Missing |
|---|---:|---:|---:|
| AST | 0 | 9 | 0 |
| R1 | 0 | 1 | 0 |
| R2 | 0 | 9 | 0 |
| R3 | 0 | 9 | 0 |
| Full | 0 | 0 | 0 |
| No_R1 | 0 | 9 | 0 |
| No_R2 | 0 | 14 | 0 |
| No_R3 | 0 | 1 | 0 |
| JPlag | 50 | 14 | 0 |

## 1. AST gốc bỏ sót R1 — P-0b25d1a3ef911109f0e97c3a

Nhãn dương, same original S-clamp_lower-7, biến đổi R1.

```python
def solve(x, y):
    if x+y < -7:
        return -7
    else:
        return x+y
```

```python
def solve(x, y):
    if not x + y < -7:
        return x + y
    else:
        return -7
```

AST gốc TED=29, score 0.8512820512820513 < 0.9196787148594378 nên FN. R1 và Full cùng TED=0, score=1, TP. No_R1 giữ TED=29. Sự đảo nhánh và Not thay đổi vị trí subtree; phép R1 giảm khác biệt trong trường hợp thỏa tiền điều kiện. Không suy diễn điều này cho mọi biểu thức phủ định.

## 2. Ablation R2 — P-25b772ea7a640209f16b551d

Nhãn dương, S-divisibility-6 và biến thể R2; phần còn lại của hàm giữ nguyên (n=x+y, điều kiện n%6 và hai nhánh return).

```python
# Gốc
if x < 0 and y == 0:
    return -x
# Biến thể
if x < 0:
    if y == 0:
        return -x
```

No_R2 TED=10, score=0.9708454810495627, dưới threshold 0.971671388101983 nên FN. AST gốc có cùng TED/score nhưng TP vì threshold thấp hơn; R2 đơn lẻ và Full TED=0, score=1. Vì mỗi cấu hình có ngưỡng riêng được chọn trên validation, chênh lệch phân loại phản ánh cả thay đổi biểu diễn lẫn ngưỡng; không quy mọi chênh lệch cho hiệu ứng riêng của R2. Không hạ threshold No_R2 sau khi xem test.

## 3. JPlag báo nhầm — P-076985eee6756e7e3e0819ea

Nhãn âm, khác family: S-clamp_lower-2 và S-bounded_sum-5-R1.

```python
def solve(x, y):
    if x+y < -2:
        return -2
    else:
        return x+y
```

```python
def solve(x, y):
    total = x + y
    if x < -5 and y > 5:
        return y - x
    if not total > 5:
        return total + 5
    else:
        return total - 5
```

Witness (-12,-12): -2 so với -19, chứng cứ contract khác nhau trên miền fixture. JPlag AVG=0.625 >= 0.5714285714285714, FP. AST score 0.6346863468634687, Full 0.6479400749063671, đều TN theo ngưỡng riêng. Các đoạn if/return và dạng phép toán tương tự có thể dẫn tới token overlap cao; đây là diễn giải từ cấu trúc mã và score, không phải phân tích exact token match (report tạm đã xóa). 31/37 hard negatives và 19/50 âm thường bị JPlag báo nhầm; không kết luận JPlag luôn có FPR cao ở dữ liệu ngoài đề tài.

## 4. JPlag bỏ sót mã thực — P-1cee0cae51e7e1dea7548135

Nhãn dương, CPython 3.14.7 calendar._nextmonth, R3 (nguồn và giấy phép trong manifest).

```python
def _nextmonth(year, month):
    if month == 12:
        return year+1, 1
    else:
        return year, month+1
```

```python
def _nextmonth(year, month):
    if month == 12:
        return (year + 1, 1)
    return (year, month + 1)
```

JPlag AVG=0.42857142857142855 < 0.5714285714285714, FN. AST TED=4, score=0.981042654028436 là TP; Full và R3 TED=0 score=1. Hàm rất ngắn, bỏ else thay đổi cấu trúc token có thể gây giảm tỷ lệ match; không khẳng định cơ chế token cụ thể nếu chưa xem match spans. Cả 4 cặp CPython dương: AST 2/4, Full 4/4, JPlag 0/4. Không có âm CPython trong test nên FPR stratum không xác định, không đánh giá chất lượng phân loại tổng quát trên mã thực.

## 5. Giới hạn và trường hợp chưa quan sát

Full không có FP/FN trên 174 cặp; không được tạo ví dụ lỗi giả. 37 hard negatives được định nghĩa bằng histogram AST và witness, không phải TED. 170/174 cặp test là synthetic, chỉ 6 gia đình nguồn gốc; các cặp có chung hàm không độc lập thống kê. Các dương được tạo theo chính loại biến đổi nghiên cứu; khả năng đạt cây chuẩn giống nhau có thể cao hơn mã tự nhiên. Tên/literal được giữ, có thể bỏ sót biến thể đổi định danh ngoài phạm vi. Scope bị bỏ qua, điều kiện phức tạp, introspection/tracing và các hàm vượt giới hạn vẫn là rủi ro (xem GIOI_HAN_QUY_TAC.md); chưa đo tỷ lệ lỗi các loại đó trên corpus thực tế. JPlag 4.3.0/min-tokens=3 là đối chứng cố định, không đại diện mọi phiên bản/cấu hình. Không khẳng định nhãn âm loại trừ clone từng phần, và kiểm thử hành vi hữu hạn không chứng minh tương đương tổng quát. Nhóm cần kiểm tra nhãn độc lập; chưa có xác nhận riêng từng thành viên.
