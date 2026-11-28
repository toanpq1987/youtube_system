// Cấu hình kết nối Supabase.
// Lấy ở Supabase Dashboard → Project Settings → API: "Project URL" và khóa "anon public".
// Khóa anon được phép công khai (Row Level Security bảo vệ dữ liệu). KHÔNG dán khóa service_role vào đây.
// Để trống cả hai thì web chạy ở "chế độ thử": lưu trên trình duyệt của máy đang dùng.
export const SUPABASE_URL = '';
export const SUPABASE_ANON_KEY = '';
