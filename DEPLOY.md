# Hướng dẫn deploy & bật đồng bộ nhiều máy

Hai việc độc lập nhau:
- **A. Đưa web lên Vercel** → mở được từ mọi máy.
- **B. Tạo Firebase Firestore** → dữ liệu tracker dùng chung (hai người cùng sửa, thấy nhau realtime).

Làm cả hai (~15 phút). Các bước dưới đây bạn phải tự làm vì cần đăng nhập tài khoản của bạn.

---

## A. Đưa web lên Vercel (~5 phút)

Cách dễ nhất — qua GitHub, tự deploy lại mỗi lần push:

1. Tạo repo trên GitHub (ví dụ `youtube-system`, để **Private**).
2. Trong thư mục này chạy:
   ```
   git remote add origin https://github.com/<username>/youtube-system.git
   git push -u origin main
   ```
3. Vào [vercel.com](https://vercel.com) → đăng nhập bằng GitHub → **Add New → Project** → chọn repo `youtube-system` → **Deploy** (không cần chỉnh gì, đây là site tĩnh).
4. Xong — bạn có URL dạng `https://youtube-system-xxx.vercel.app`. Trang chủ liệt kê 3 tool.

Từ nay `git push` là web tự cập nhật.

> Lưu ý: Asset Library dùng thư mục local nên trên web vẫn chạy nhưng mỗi máy trỏ vào ổ đĩa của máy đó — đúng thiết kế (kho asset nên đồng bộ bằng Google Drive/OneDrive nếu muốn dùng chung).

## B. Tạo Firebase Firestore cho tracker (~10 phút)

1. Vào [console.firebase.google.com](https://console.firebase.google.com) → **Add project** → đặt tên (ví dụ `kss-tracker`) → tắt Google Analytics cho gọn → Create.
2. Menu trái **Build → Firestore Database** → **Create database** → chọn location `asia-southeast1` (Singapore) → bắt đầu ở **production mode**.
3. Tab **Rules**, thay toàn bộ bằng:
   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /trackers/{room} {
         allow read, write: if true;
       }
     }
   }
   ```
   → **Publish**.
   > Mô hình bảo mật: ai có *mã phòng* thì đọc/ghi được. Mã phòng dài và ngẫu nhiên chính là mật khẩu — chỉ chia sẻ trong nhà. Đủ an toàn cho tool 2 người; không đựng dữ liệu nhạy cảm trong tracker.
4. Về **Project Overview** → biểu tượng **</>** (Web) → đặt tên app → **Register** → copy đoạn `const firebaseConfig = {...}`.

## C. Kết nối tracker (~2 phút)

1. Mở `production-tracker.html` (bản trên Vercel) → bấm **☁ Đồng bộ**.
2. Dán nguyên đoạn `firebaseConfig` vào ô 1 (dán cả dòng `const ... = ` cũng được, app tự nhận).
3. Bấm **🎲 Tạo mã mới** → **🔌 Kết nối**. Thấy trạng thái `☁ ✓ đã đồng bộ` là xong.
4. Bấm **🔗 Copy link cài đặt cho máy khác** → gửi link đó cho vợ (qua kênh riêng tư) → vợ mở link là tự kết nối, không phải dán gì cả.

Từ đó: hai người mở cùng URL, tick công đoạn ở máy nào máy kia thấy sau ~1 giây.

## Ghi chú kỹ thuật

- Đồng bộ theo kiểu last-write-wins toàn bộ bảng, debounce 400ms — đủ cho 2 người; đừng cả hai cùng sửa một ô ghi chú đúng một lúc.
- Chưa cấu hình Firebase thì tracker vẫn chạy local như cũ (localStorage).
- Export JSON vẫn hoạt động và vẫn nên làm định kỳ — đó là backup độc lập với cả localStorage lẫn Firestore.
- Free tier Firestore: 50k reads/20k writes mỗi ngày — mức dùng của 2 người không bao giờ chạm 1%.
