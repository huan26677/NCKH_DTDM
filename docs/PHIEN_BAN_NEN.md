# Phiên bản nền và khôi phục dự án (M0-07)

**Tình trạng khi lập kế hoạch:** repository Git đã được khởi tạo tại thư mục dự án, **nhưng chưa có commit đầu tiên**. Không đánh dấu M0-07 hoàn thành chỉ vì đã tạo tài liệu này.

## Tiêu chí đóng M0-07

1. `python -m unittest discover -s tests -v` chạy đạt.
2. `python scripts/progress.py check` chạy đạt.
3. Xem `git status --short` và chắc chắn chỉ có những tệp dự án được phép lưu (không có secret/dữ liệu riêng tư).
4. Tạo một **commit cục bộ** với thông điệp phù hợp; không push lên GitHub.
5. Ghi hash commit thật và cách phục hồi vào mục dưới đây.

## Biên bản checkpoint

- Ngày: **chưa chốt**
- Commit: **chưa có**
- Lệnh kiểm thử và kết quả: **chưa có checkpoint**
- Nơi dự phòng ngoài thư mục dự án: **chưa thiết lập**, sẽ quyết định cùng nhóm nếu cần.

## Phục hồi an toàn (chỉ tham khảo)

- Xem phiên bản: `git log --oneline`
- Xem khác biệt hiện tại: `git status --short`, `git diff`
- Xem nội dung của file ở commit: `git show <commit>:<path>`
- **Không** mặc định chạy `git reset --hard`, `git clean -fd` hoặc xóa thư mục, vì có thể làm mất công việc chưa lưu.
