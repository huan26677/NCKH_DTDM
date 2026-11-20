# Phiên bản nền và khôi phục dự án (M0-07)

**Tình trạng:** đã tạo checkpoint Git cục bộ đầu tiên cho mã khởi động AST và kế hoạch nghiên cứu. Không push mã lên mạng. Sau checkpoint này cần kiểm thử lại trước khi đánh dấu M0-07 hoàn thành.

## Tiêu chí đóng M0-07

1. `python -m unittest discover -s tests -v` đã chạy 16/16 test trước checkpoint.
2. `python scripts/progress.py check` đã xác nhận 39 task trong roadmap hợp lệ.
3. `git diff --cached --check` đạt; chỉ commit tài liệu, mã nguồn và công cụ theo dõi trong dự án.
4. Đã tạo **commit cục bộ** với thông điệp `chore: checkpoint research roadmap and AST starter`; không push lên GitHub.
5. Ghi hash commit thật và cách xem/phục hồi an toàn vào mục dưới đây.

## Biên bản checkpoint

- Ngày: **20/11/2026**
- Commit ban đầu: **`7c6b479`** (root commit, nhánh `main`).
- Bộ kiểm thử: **16/16 PASS** (`python -m unittest discover -s tests -v`).
- Kiểm tra tracker: **PASS** (`python scripts/progress.py check`).
- Kiểm tra Git: **PASS** (`git diff --cached --check`; `git status --short` trống ngay sau commit).
- Nơi dự phòng ngoài thư mục dự án: **chưa thiết lập**; Git cục bộ **không** thay thế sao lưu ngoài ổ đĩa.

## Phục hồi an toàn (chỉ tham khảo)

- Xem phiên bản: `git log --oneline`
- Xem khác biệt hiện tại: `git status --short`, `git diff`
- Xem nội dung của file ở commit: `git show <commit>:<path>`
- **Không** mặc định chạy `git reset --hard`, `git clean -fd` hoặc xóa thư mục, vì có thể làm mất công việc chưa lưu.
