-- Học cùng An Chi: schema Supabase.
-- Chạy toàn bộ file này một lần trong Supabase Dashboard → SQL Editor → New query → Run.
-- Chạy lại cũng an toàn (dùng IF NOT EXISTS / OR REPLACE).
--
-- Mô hình: một tài khoản gia đình (Supabase Auth) sở hữu nhiều hồ sơ học sinh.
-- Mọi bảng có cột owner = auth.uid(); Row Level Security chỉ cho chủ tài khoản đọc/ghi dữ liệu của mình.

create extension if not exists pgcrypto;

-- Hồ sơ học sinh
create table if not exists public.profiles (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  name text not null,
  grade int,
  color text default 'pink',
  created_at timestamptz not null default now()
);

-- Cài đặt gia đình (PIN phụ huynh)
create table if not exists public.settings (
  owner uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  parent_pin text,
  updated_at timestamptz not null default now()
);

-- Mỗi lần làm đề
create table if not exists public.attempts (
  id uuid primary key,
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  profile_id uuid not null references public.profiles(id) on delete cascade,
  subject text not null,
  exam_id text not null,
  exam_title text,
  exam_version text,
  kind text not null default 'exam',            -- exam | practice
  status text not null default 'in_progress',   -- in_progress | submitted
  answers jsonb not null default '{}'::jsonb,   -- trạng thái bài làm (để làm tiếp ở máy khác)
  started_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  submitted_at timestamptz,
  duration_sec int,
  score numeric,
  max_score numeric,
  section_scores jsonb,
  device text
);
create index if not exists attempts_profile_idx on public.attempts(profile_id, subject, status);

-- Kết quả từng câu (nền của thống kê điểm mạnh / yếu)
create table if not exists public.answer_items (
  id bigserial primary key,
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  attempt_id uuid not null references public.attempts(id) on delete cascade,
  profile_id uuid not null references public.profiles(id) on delete cascade,
  subject text not null,
  exam_id text not null,
  section_id int not null,
  item_idx int not null,
  section_title text,
  skills text[] not null default '{}',
  correct boolean,
  points numeric not null default 0,
  max_points numeric not null default 0,
  given text,
  expected text,
  prompt text,
  created_at timestamptz not null default now()
);
create index if not exists answer_items_profile_idx on public.answer_items(profile_id, subject, created_at);
create index if not exists answer_items_attempt_idx on public.answer_items(attempt_id);

-- Nhận xét / đề xuất (Claude hoặc phụ huynh viết)
create table if not exists public.notes (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null default auth.uid() references auth.users(id) on delete cascade,
  profile_id uuid not null references public.profiles(id) on delete cascade,
  subject text,                                  -- null = nhận xét chung
  author text not null default 'claude',
  body_md text not null,
  actions jsonb,                                 -- [{label, href}]
  created_at timestamptz not null default now()
);
create index if not exists notes_profile_idx on public.notes(profile_id, subject, created_at desc);

-- Row Level Security
alter table public.profiles enable row level security;
alter table public.settings enable row level security;
alter table public.attempts enable row level security;
alter table public.answer_items enable row level security;
alter table public.notes enable row level security;

do $$
declare t text;
begin
  foreach t in array array['profiles','settings','attempts','answer_items','notes'] loop
    execute format('drop policy if exists own_rows on public.%I', t);
    execute format('create policy own_rows on public.%I for all to authenticated using (owner = auth.uid()) with check (owner = auth.uid())', t);
  end loop;
end $$;

-- Hàm nhẹ cho Vercel Cron gọi mỗi ngày để project free không bị tạm dừng.
create or replace function public.keepalive() returns text language sql security definer set search_path = public as $$
  select case when exists (select 1 from public.profiles) then 'ok' else 'ok' end;
$$;
grant execute on function public.keepalive() to anon;

-- Project Supabase mới không tự cấp quyền bảng cho API: cấp rõ cho tài khoản đăng nhập (RLS vẫn lọc theo owner)
-- và service_role (script của Claude trên máy nhà). anon KHÔNG được đọc bảng.
grant usage on schema public to authenticated, service_role;
grant select, insert, update, delete on public.profiles, public.settings, public.attempts, public.answer_items, public.notes
  to authenticated, service_role;
grant usage, select on all sequences in schema public to authenticated, service_role;
