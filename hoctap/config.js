// Cấu hình kết nối Supabase.
// Lấy ở Supabase Dashboard → Project Settings → API: "Project URL" và khóa "anon public".
// Khóa anon được phép công khai (Row Level Security bảo vệ dữ liệu). KHÔNG dán khóa service_role vào đây.
// Để trống cả hai thì web chạy ở "chế độ thử": lưu trên trình duyệt của máy đang dùng.
export const SUPABASE_URL = 'https://sqcpdjtuvqxanfwrtrtd.supabase.co';
export const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNxY3BkanR1dnF4YW5md3J0cnRkIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTU5MjkzMzMsImV4cCI6MjExMTUwNTMzM30.QMs5hdEWhJ40zNbO_KPmsHBQVcL3hyALAOpeJBasTz0';
