# Đưa web "Học cùng An Chi" lên mạng (~20 phút, làm một lần)

Web gồm 2 phần: **Vercel** chứa trang web (nội dung, đề), **Supabase** chứa kết quả làm bài. Các bước dưới đây cần đăng nhập tài khoản của bạn nên bạn tự làm; xong thì báo Claude để kiểm tra.

> Trước khi xong bước B, web vẫn chạy được ở **chế độ thử**: dữ liệu chỉ lưu trên trình duyệt của máy đang mở.

## A. Tạo Supabase (~10 phút)

1. Vào https://supabase.com → **Start your project** → đăng nhập (GitHub cũng được).
2. **New project**: tên `hoctap`, đặt *Database password* (lưu vào trình quản lý mật khẩu), Region **Southeast Asia (Singapore)** → Create.
3. Menu trái **SQL Editor** → **New query** → dán toàn bộ nội dung file `hoctap/supabase/schema.sql` → **Run**. Thấy "Success" là xong.
4. Tắt đăng ký tự do: **Authentication → Sign In / Providers → Email**: tắt *Allow new users to sign up* (giữ bật Email provider).
5. Tạo tài khoản gia đình: **Authentication → Users → Add user → Create new user**: nhập email + mật khẩu, tick *Auto Confirm User*. Đây là tài khoản đăng nhập trên máy chính và iPad.
6. **Project Settings → API** (hoặc *Data API*), ghi lại:
   - `Project URL` (dạng `https://abcd.supabase.co`)
   - khóa `anon` `public`
   - khóa `service_role` (**bí mật**, chỉ dùng trên máy này)

## B. Nối web với Supabase (~2 phút)

1. Mở `hoctap/config.js`, điền `SUPABASE_URL` và `SUPABASE_ANON_KEY` (khóa anon, KHÔNG phải service_role).
2. Tạo file `.env` ở thư mục gốc repo (đã nằm trong .gitignore) để Claude đọc kết quả:
   ```
   SUPABASE_URL=https://abcd.supabase.co
   SUPABASE_SERVICE_KEY=<khóa service_role>
   ```
   (Hoặc nhờ Claude tạo giúp, bạn tự dán khóa vào.)

## C. Đưa lên Vercel (~5 phút)

1. Repo này cần có trên GitHub (xem `DEPLOY.md` ở thư mục gốc nếu chưa push lần nào).
2. https://vercel.com → **Add New → Project** → chọn repo → ở **Root Directory** bấm *Edit* chọn `hoctap` → **Deploy**.
   Đây là project Vercel thứ hai, độc lập với site YouTube tools.
3. Trong project vừa tạo: **Settings → Environment Variables**, thêm `SUPABASE_URL` và `SUPABASE_ANON_KEY` (cho cron giữ Supabase không ngủ). Vào **Deployments → Redeploy** một lần.
4. Mở URL Vercel (dạng `https://hoctap-xxx.vercel.app`) trên máy chính và iPad → đăng nhập tài khoản gia đình → tạo hồ sơ An Chi.
   Trên iPad: Safari → nút Chia sẻ → **Thêm vào Màn hình chính** để mở như một ứng dụng.

## Từ nay

- Claude tạo đề / phiếu / tài liệu mới → chạy `python tools/hoctap_publish.py` → commit → push → web tự cập nhật sau ~1 phút.
- Muốn xem phân tích: nói với Claude "phân tích kết quả học của An Chi". Claude đọc Supabase, viết nhận xét lên tab "Điểm mạnh và yếu", cập nhật sổ lỗi.
- Sao lưu: trang Phụ huynh (biểu tượng ổ khóa) → **Tải bản sao lưu (JSON)**.

## Ghi chú kỹ thuật

- Bảo mật: mọi bảng bật Row Level Security, chỉ tài khoản gia đình đọc/ghi được dữ liệu của mình. Khóa anon nằm trong `config.js` là bình thường.
- Mã PIN phụ huynh chỉ khóa giao diện (chấm bài viết, xóa, quản lý hồ sơ), không phải lớp bảo mật dữ liệu.
- Mất mạng khi đang làm: bài vẫn lưu trên máy, có mạng sẽ tự gửi (biểu tượng đám mây gạch chéo trên thanh trên cùng cho biết số mục đang chờ).
- Supabase gói free tạm dừng project nếu 7 ngày không có truy cập; cron `api/keepalive` của Vercel chạy mỗi ngày để tránh việc này.
