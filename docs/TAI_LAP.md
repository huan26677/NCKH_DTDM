# Tái lập thực nghiệm và khôi phục sản phẩm — Nhóm 10

## Điều kiện

Windows x64, Python 3.14.7, Git, Java Temurin 17.0.20.1+1 (đúng chuỗi java -version ghi trong khóa). APTED 1.0.3, Streamlit 1.67.0; môi trường Python riêng, danh sách phụ thuộc đầy đủ requirements-lock.txt dùng Windows/Python 3.14.7. Không cài toàn máy. Không gửi source lên dịch vụ. Môi trường khác có thể cần wheel khác, cần kiểm chứng lại, không tự đổi thư viện đã khóa. Không sử dụng bộ test làm dữ liệu demo.

Đọc DATASET_SCHEMA.md, NEGATIVE_PAIRS.md, RA_SOAT_NHAN_M3.md và giấy phép data/licenses/PSF-Python-3.14.7.txt. Bộ dữ liệu chủ yếu là AI-assisted synthetic, không phải bài nộp sinh viên. Mã CPython có nguồn/phiên bản/notice, 8 excerpt, dùng nội bộ nghiên cứu. Không phát hành công khai dữ liệu hoặc mã dự án nếu chưa có quyền.

## 1. Bản sao riêng, không ghi đè kết quả chính thức

Từ root repo, dùng thư mục mới chưa tồn tại ngoài dự án. Ví dụ PowerShell:

```powershell
$src = (Get-Location).Path
$copy = 'D:\NCKH_DTDM_REPRO_NEW'
if(Test-Path $copy){throw 'Chọn đường dẫn mới'}
git clone --no-local $src $copy
if($LASTEXITCODE -ne 0){throw 'Clone thất bại'}
Set-Location $copy
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip check
```

Lấy JPlag đúng bản từ release chính thức https://github.com/jplag/JPlag/releases/tag/v4.3.0 hoặc sao chép JAR đã có trong máy (không commit JAR). Kiểm tra SHA256 85925b179d6626f1e2d5ff1ce269e636f33a392a8b66e51cc8cf90a383021049 và phiên bản Java.

```powershell
New-Item -ItemType Directory -Force .local-tools | Out-Null
Copy-Item "$src\.local-tools\jplag-4.3.0-jar-with-dependencies.jar" .local-tools
Get-FileHash .local-tools\jplag-4.3.0-jar-with-dependencies.jar -Algorithm SHA256
java -version
.\.venv\Scripts\python.exe -c "from experiments.run_official import verify; verify(); print('Frozen lock OK')"
```

Nếu chưa có JAR tải từ URL release: https://github.com/jplag/JPlag/releases/download/v4.3.0/jplag-4.3.0-jar-with-dependencies.jar . Không gửi source để chạy công cụ.

## 2. Kiểm thử, demo và dataset

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -q
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m examples.compare_normalized
.\.venv\Scripts\python.exe -m experiments.validate_dataset
.\.venv\Scripts\python.exe -m experiments.split_dataset --output "$env:TEMP\nckh_manifest_rebuilt_m6.json"
.\.venv\Scripts\python.exe -m experiments.validate_dataset --manifest "$env:TEMP\nckh_manifest_rebuilt_m6.json"
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Demo: http://127.0.0.1:8501 (loopback); chọn mẫu R1/R2/R3, xem điểm, code, cây cú pháp và rule log; dừng bằng Ctrl+C. Mã nhập chỉ parse/compile, không thực thi. Kiểm thử hành vi chỉ trên fixture tin cậy viết sẵn.

## 3. Tái lập validation, không chọn lại ngưỡng chính thức

```powershell
.\.venv\Scripts\python.exe -m experiments.run_ast_variants --workers 4 --output results/m4/repeat/ast_validation.json
.\.venv\Scripts\python.exe -m experiments.run_jplag --output results/m4/repeat/jplag_validation.json
.\.venv\Scripts\python.exe -m experiments.select_thresholds --input results/m4/repeat --output results/m4/repeat/validation_metrics.json
```

So stable_score_sha256 và thresholds với results/m4/validation_metrics.json; không dùng --lock để ghi đè. M4 đã chạy lại validation hai lượt giống nhau. M5 chỉ chạy test sau kiểm tra lock.

## 4. Tái lập kết quả test (chỉ ở bản sao)

Chỉ thực hiện sau khi kiểm tra đang ở thư mục clone độc lập, không dùng trên repo gốc. Di chuyển kết quả sẵn có trong **clone** để lưu bản tham chiếu, không xóa dữ liệu.

```powershell
New-Item -ItemType Directory -Path repro_reference | Out-Null
Move-Item results/official_results.json repro_reference/official_results.json
.\.venv\Scripts\python.exe -m experiments.run_official
.\.venv\Scripts\python.exe -m scripts.verify_reproduction repro_reference/official_results.json results/official_results.json
```

Nếu lệnh lỗi dừng, không điều chỉnh ngưỡng/nhãn hoặc tự đổi cấu hình. So fingerprint score/label/log (loại timing), đủ 174 cặp, 9 method, threshold/metrics, strata và coverage. Timing, commit của runner hiện hành và timestamp có thể khác; không yêu cầu hash toàn tệp mới giống vì có metadata thời gian. So mã nguồn khóa bằng verify(). Tệp kết quả M5 gốc lưu nguyên.

Nếu cần tái tạo bảng/đồ thị và timing trong clone, chuyển các file cũ (ablation.csv, ablation_contrasts.csv, error_cases.json, timing.csv, timing_summary.csv, timing_metadata.json) sang repro_reference; chạy:

```powershell
.\.venv\Scripts\python.exe -m experiments.analyze_official ablation
.\.venv\Scripts\python.exe -m experiments.analyze_official errors
.\.venv\Scripts\python.exe -m experiments.benchmark_timing
.\.venv\Scripts\python.exe -m experiments.plot_official
```

M5 có 54 lượt timing không cache, thời gian có thể đổi do tải máy. Không so wall JPlag với thời gian một cặp AST.

## 5. Sao lưu / khôi phục

Tạo bundle đầy đủ sau khi commit, giữ nơi khác thư mục dự án, không push.

```powershell
git bundle create D:\NCKH_DTDM_backup.bundle --all
git bundle verify D:\NCKH_DTDM_backup.bundle
git clone D:\NCKH_DTDM_backup.bundle D:\NCKH_DTDM_restore
```

Bundle gồm code và các dữ liệu/giấy phép/kết quả đã track. Giữ riêng JAR đúng hash, đề cương gốc (chưa track), lock môi trường và ghi checksum; .venv được dựng lại, không cần sao chép. Ổ D là vị trí ngoài repo E, chưa xác minh có phải ổ vật lý khác; nhóm cần thêm bản lưu trên thiết bị độc lập được phép. Không tự upload đám mây. Xác nhận git log và chạy các bước kiểm tra trên bản khôi phục.

## 6. Trạng thái kiểm chứng M6

Số liệu kiểm chứng môi trường sạch được ghi riêng tại docs/KET_QUA_TAI_LAP_M6.md sau khi chạy thật. Không coi tài liệu hướng dẫn là bằng chứng đã tái lập thành công. M6-04/M6-05 cần từng thành viên chạy và xác nhận; không đánh dấu hộ.
