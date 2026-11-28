// Vercel Cron gọi mỗi ngày: chạm nhẹ vào Supabase để project gói free không bị tạm dừng sau 7 ngày không dùng.
// Cần 2 biến môi trường trên Vercel: SUPABASE_URL, SUPABASE_ANON_KEY.
export default async function handler(req, res) {
  const url = process.env.SUPABASE_URL, key = process.env.SUPABASE_ANON_KEY;
  if (!url || !key) return res.status(200).json({ ok: false, reason: 'chưa đặt SUPABASE_URL / SUPABASE_ANON_KEY' });
  try {
    const r = await fetch(`${url}/rest/v1/rpc/keepalive`, {
      method: 'POST', headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: '{}',
    });
    return res.status(200).json({ ok: r.ok, status: r.status });
  } catch (e) {
    return res.status(200).json({ ok: false, error: String(e) });
  }
}
