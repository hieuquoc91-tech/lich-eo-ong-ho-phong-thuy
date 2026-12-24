# lich-eo-ong-ho-phong-thuy

Lịch chọn đồng hồ đeo mỗi ngày theo phong thủy, đổi theo can chi từng tháng.

- `index.html`: trang xem lịch, đọc `schedule.json` và ảnh trong `img/`
- `dong-ho.json`: danh sách đồng hồ (tên, hành chính, hành phụ, mô tả)
- `lich.py`: quy tắc xếp lịch, tạo ra `schedule.json`
- `img/`: ảnh từng chiếc, tên file là mã đồng hồ; `img/goc/` là ảnh gốc khung 4:5 (640x800)
- `chia-se.html`: ảnh lịch tháng để đăng mạng xã hội, mở `chia-se.html#2027-01,Tên` rồi chụp trang rộng 1080px

## Thêm hoặc bớt đồng hồ

1. Cắt ảnh vuông 800x800, 12 giờ hướng lên, lưu vào `img/<mã>.jpg`.
2. Thêm mục `<mã>` vào `dong-ho.json`. Để bớt một chiếc, thêm `"nghi": true` vào mục đó, đừng xóa. Hành theo màu: vàng, nâu là Thổ; đỏ, cam là Hỏa; thép, trắng, bạc là Kim; đen, xanh dương là Thủy; xanh lá là Mộc.
   `schedule.json`: `w` là ưu tiên 1, `w2` là ưu tiên 2.
3. Chạy `python3 lich.py`: xếp lại từ ngày mai, giữ nguyên các ngày đã qua. Lệnh này cũng nối lịch đến hết năm sau nữa.
4. Commit, push và cập nhật trang lịch.

Xem trên máy: chạy `python3 -m http.server` rồi mở http://localhost:8000
