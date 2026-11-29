// Lớp dữ liệu: cùng một giao diện cho 2 chế độ
//  - SupabaseDb: dữ liệu trên máy chủ, dùng chung giữa máy chính và iPad.
//  - LocalDb: chế độ thử, lưu localStorage của trình duyệt đang dùng.
// Mọi lần ghi bài đang làm đều lưu một bản trong localStorage trước, nên mất mạng cũng không mất bài.
import { SUPABASE_URL, SUPABASE_ANON_KEY } from '../config.js';

export const uuid = () => (crypto.randomUUID ? crypto.randomUUID() :
  'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, c => { const r = Math.random() * 16 | 0; return (c === 'x' ? r : (r & 3 | 8)).toString(16); }));

const ls = {
  get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { } },
  del(k) { try { localStorage.removeItem(k); } catch { } },
};
export { ls };

export function deviceName() {
  const u = navigator.userAgent;
  if (/iPad|Macintosh/.test(u) && 'ontouchend' in document) return 'iPad';
  if (/iPhone/.test(u)) return 'iPhone';
  if (/Android/.test(u)) return 'Android';
  return 'Máy tính';
}

/* ---------------- Chế độ thử (localStorage) ---------------- */
class LocalDb {
  constructor() { this.mode = 'local'; }
  _t(name) { return ls.get('hoctap_db_' + name, []); }
  _w(name, rows) { ls.set('hoctap_db_' + name, rows); }
  async session() { return { user: { email: 'Chế độ thử (máy này)' } }; }
  async signIn() { return null; }
  async signOut() { }
  async listProfiles() { return this._t('profiles'); }
  async saveProfile(p) {
    const rows = this._t('profiles'); const i = rows.findIndex(r => r.id === p.id);
    const row = { created_at: new Date().toISOString(), ...rows[i], ...p, id: p.id || uuid() };
    if (i >= 0) rows[i] = row; else rows.push(row); this._w('profiles', rows); return row;
  }
  async deleteProfile(id) { this._w('profiles', this._t('profiles').filter(r => r.id !== id)); }
  async getSettings() { return ls.get('hoctap_db_settings', {}); }
  async saveSettings(s) { ls.set('hoctap_db_settings', { ...(await this.getSettings()), ...s }); }
  async listAttempts(profileId, subject) {
    return this._t('attempts').filter(a => a.profile_id === profileId && (!subject || a.subject === subject))
      .sort((a, b) => (b.updated_at || '').localeCompare(a.updated_at || ''));
  }
  async getAttempt(id) { return this._t('attempts').find(a => a.id === id) || null; }
  async upsertAttempt(a) {
    const rows = this._t('attempts'); const i = rows.findIndex(r => r.id === a.id);
    if (i >= 0) rows[i] = { ...rows[i], ...a }; else rows.push(a); this._w('attempts', rows); return true;
  }
  async deleteAttempt(id) {
    this._w('attempts', this._t('attempts').filter(r => r.id !== id));
    this._w('answer_items', this._t('answer_items').filter(r => r.attempt_id !== id));
  }
  async insertItems(items) {
    const rows = this._t('answer_items').filter(r => !items.some(n => n.attempt_id === r.attempt_id));
    let id = rows.reduce((m, r) => Math.max(m, r.id || 0), 0);
    items.forEach(it => rows.push({ id: ++id, created_at: new Date().toISOString(), ...it }));
    this._w('answer_items', rows); return true;
  }
  async listItems(profileId, subject) {
    return this._t('answer_items').filter(r => r.profile_id === profileId && (!subject || r.subject === subject));
  }
  async listNotes(profileId, subject) {
    return this._t('notes').filter(n => n.profile_id === profileId && (subject === undefined || n.subject === subject || n.subject == null))
      .sort((a, b) => b.created_at.localeCompare(a.created_at));
  }
  async addNote(n) { const rows = this._t('notes'); rows.push({ id: uuid(), created_at: new Date().toISOString(), author: 'phụ huynh', ...n }); this._w('notes', rows); }
  async exportAll() {
    return { profiles: this._t('profiles'), attempts: this._t('attempts'), answer_items: this._t('answer_items'), notes: this._t('notes') };
  }
  async flush() { return 0; }
}

/* ---------------- Supabase ---------------- */
class SupabaseDb {
  constructor(sb) { this.sb = sb; this.mode = 'cloud'; this._uid = null; }
  async session() {
    const { data } = await this.sb.auth.getSession();
    this._uid = data.session?.user?.id || null; return data.session;
  }
  async signIn(email, password) {
    const { data, error } = await this.sb.auth.signInWithPassword({ email, password });
    if (error) throw error; this._uid = data.user.id; return data.session;
  }
  async signOut() { await this.sb.auth.signOut(); }
  _ok({ data, error }) { if (error) throw error; return data; }
  async listProfiles() { return this._ok(await this.sb.from('profiles').select('*').order('created_at')); }
  async saveProfile(p) {
    const row = { ...p, id: p.id || uuid() };
    return this._ok(await this.sb.from('profiles').upsert(row).select().single());
  }
  async deleteProfile(id) { this._ok(await this.sb.from('profiles').delete().eq('id', id)); }
  async getSettings() { return (this._ok(await this.sb.from('settings').select('*').maybeSingle())) || {}; }
  async saveSettings(s) { this._ok(await this.sb.from('settings').upsert({ owner: this._uid, ...s, updated_at: new Date().toISOString() })); }
  async listAttempts(profileId, subject) {
    let q = this.sb.from('attempts').select('id,profile_id,subject,exam_id,exam_title,kind,status,started_at,updated_at,submitted_at,duration_sec,score,max_score,section_scores,device')
      .eq('profile_id', profileId).order('updated_at', { ascending: false });
    if (subject) q = q.eq('subject', subject);
    const rows = this._ok(await q);
    // trộn bản đang chờ gửi (mất mạng) để màn hình không bị thiếu
    const pend = pending().filter(x => x.t === 'attempt' && x.row.profile_id === profileId && (!subject || x.row.subject === subject)).map(x => x.row);
    pend.forEach(p => { const i = rows.findIndex(r => r.id === p.id); if (i >= 0) rows[i] = { ...rows[i], ...p }; else rows.unshift(p); });
    return rows;
  }
  async getAttempt(id) {
    const p = pending().filter(x => x.t === 'attempt' && x.row.id === id).pop();
    const row = this._ok(await this.sb.from('attempts').select('*').eq('id', id).maybeSingle());
    return p ? { ...(row || {}), ...p.row } : row;
  }
  async upsertAttempt(a) {
    try { this._ok(await this.sb.from('attempts').upsert(a)); dropPending('attempt', a.id); return true; }
    catch (e) { queue({ t: 'attempt', row: a }); return false; }
  }
  async deleteAttempt(id) { this._ok(await this.sb.from('attempts').delete().eq('id', id)); }
  async insertItems(items) {
    if (!items.length) return true;
    try {
      this._ok(await this.sb.from('answer_items').delete().eq('attempt_id', items[0].attempt_id));
      this._ok(await this.sb.from('answer_items').insert(items)); dropPending('items', items[0].attempt_id); return true;
    } catch (e) { queue({ t: 'items', id: items[0].attempt_id, rows: items }); return false; }
  }
  async listItems(profileId, subject) {
    const out = []; let from = 0; const N = 1000;
    for (; ;) {
      let q = this.sb.from('answer_items').select('*').eq('profile_id', profileId).order('id').range(from, from + N - 1);
      if (subject) q = q.eq('subject', subject);
      const rows = this._ok(await q); out.push(...rows); if (rows.length < N) break; from += N;
    }
    return out;
  }
  async listNotes(profileId, subject) {
    let q = this.sb.from('notes').select('*').eq('profile_id', profileId).order('created_at', { ascending: false }).limit(20);
    if (subject !== undefined) q = q.or(`subject.eq.${subject},subject.is.null`);
    return this._ok(await q);
  }
  async addNote(n) { this._ok(await this.sb.from('notes').insert({ author: 'phụ huynh', ...n })); }
  async exportAll() {
    const t = async n => this._ok(await this.sb.from(n).select('*'));
    return { profiles: await t('profiles'), attempts: await t('attempts'), answer_items: await t('answer_items'), notes: await t('notes') };
  }
  // Bỏ các mục chờ gửi thuộc hồ sơ không còn trên máy chủ (không bao giờ gửi được, chỉ làm kẹt hàng đợi).
  dropOrphans(profileIds) {
    const q = pending();
    const n = q.filter(x => profileIds.includes(x.t === 'attempt' ? x.row.profile_id : x.rows?.[0]?.profile_id));
    if (n.length !== q.length) { ls.set(PKEY, n); window.dispatchEvent(new Event('hoctap-pending')); }
  }
  // Gửi lại những gì bị kẹt khi mất mạng. Trả về số mục còn kẹt.
  async flush() {
    const q = pending(); if (!q.length) return 0;
    for (const x of q) {
      try {
        if (x.t === 'attempt') { this._ok(await this.sb.from('attempts').upsert(x.row)); dropPending('attempt', x.row.id); }
        else if (x.t === 'items') {
          this._ok(await this.sb.from('answer_items').delete().eq('attempt_id', x.id));
          this._ok(await this.sb.from('answer_items').insert(x.rows)); dropPending('items', x.id);
        }
      } catch (e) { break; }
    }
    return pending().length;
  }
}

const PKEY = 'hoctap_pending';
function pending() { return ls.get(PKEY, []); }
function queue(x) {
  const q = pending().filter(y => !(y.t === x.t && (y.t === 'attempt' ? y.row.id === x.row.id : y.id === x.id)));
  q.push(x); ls.set(PKEY, q); window.dispatchEvent(new Event('hoctap-pending'));
}
function dropPending(t, id) {
  const q = pending(); const n = q.filter(y => !(y.t === t && (t === 'attempt' ? y.row.id === id : y.id === id)));
  if (n.length !== q.length) { ls.set(PKEY, n); window.dispatchEvent(new Event('hoctap-pending')); }
}
export const pendingCount = () => pending().length;

export async function initDb() {
  if (!SUPABASE_URL || !SUPABASE_ANON_KEY) return new LocalDb();
  const { createClient } = await import('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/+esm');
  const sb = createClient(SUPABASE_URL, SUPABASE_ANON_KEY, { auth: { persistSession: true, autoRefreshToken: true, storageKey: 'hoctap_auth' } });
  const db = new SupabaseDb(sb);
  window.addEventListener('online', () => db.flush());
  return db;
}
