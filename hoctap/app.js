// Học cùng An Chi: vỏ ứng dụng (router + các màn hình).
import { initDb, uuid, ls, deviceName, pendingCount } from './js/db.js';
import { mountExam, buildPractice } from './js/exam-engine.js';
import { renderDoc, slug, stepsHtml } from './js/content-view.js';
import { subjectStats, streak, level, lineChart, skillsOfItem, skillName } from './js/stats.js';

const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const P = x => x == null ? '–' : Math.round(x * 100) + '%';
const fold = s => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
const ago = iso => {
  if (!iso) return ''; const m = Math.round((Date.now() - Date.parse(iso)) / 60000);
  if (m < 1) return 'vừa xong'; if (m < 60) return m + ' phút trước'; const h = Math.round(m / 60); if (h < 24) return h + ' giờ trước';
  const d = Math.round(h / 24); return d === 1 ? 'hôm qua' : d + ' ngày trước';
};
const dateVi = iso => new Date(iso).toLocaleDateString('vi-VN', { day: '2-digit', month: '2-digit' });
const TABS = [['phieu', 'Phiếu cô đọng', 'ti-file-text'], ['kien-thuc', 'Kiến thức chi tiết', 'ti-book'], ['de', 'Đề ôn tập', 'ti-pencil'], ['tien-bo', 'Điểm mạnh và yếu', 'ti-chart-bar']];
const COLORS = ['pink', 'blue', 'teal', 'amber', 'purple', 'green'];

const S = { db: null, catalog: null, profile: null, settings: {}, exam: null, cache: new Map() };
const app = $('#app');

/* ---------------- Tải nội dung ---------------- */
async function getJson(url) {
  if (S.cache.has(url)) return S.cache.get(url);
  const v = S.catalog?.version || Date.now();
  const r = await fetch(url + (url.includes('?') ? '&' : '?') + 'v=' + v, { cache: 'no-cache' });
  if (!r.ok) throw new Error('Không tải được ' + url);
  const j = await r.json(); S.cache.set(url, j); return j;
}
const subj = id => S.catalog.subjects.find(s => s.id === id);
async function loadExam(sub, examId) {
  const meta = sub.exams.find(e => e.id === examId); if (!meta) throw new Error('Không có đề ' + examId);
  const ex = structuredClone(await getJson(meta.file)); ex.id = meta.id; ex.title = meta.title; return ex;
}
async function skillDefs(sub) { if (!sub.skills) return {}; try { return await getJson(sub.skills); } catch { return {}; } }

/* ---------------- Khung trang ---------------- */
function parentOn() { return (ls.get('hoctap_parent_until', 0) || 0) > Date.now(); }
function shell(inner, { back, title, wide } = {}) {
  const p = S.profile; const pend = pendingCount();
  app.innerHTML = `
  <header class="bar"><div class="bar-in">
    ${back ? `<a class="icon-btn" href="${back}" aria-label="Quay lại"><i class="ti ti-arrow-left"></i></a>` : ''}
    <a class="brand" href="#/">${title ? esc(title) : `Học cùng ${esc(p?.name || 'An Chi')}`}</a>
    <span class="grow"></span>
    ${pend ? `<span class="chip warn" title="Mất mạng: có ${pend} mục chờ gửi lên máy chủ"><i class="ti ti-cloud-off"></i> ${pend}</span>` : ''}
    ${S.db.mode === 'local' ? `<span class="chip" title="Chưa kết nối Supabase: dữ liệu chỉ lưu trên máy này">Chế độ thử</span>` : ''}
    <a class="icon-btn ${parentOn() ? 'on' : ''}" href="#/phu-huynh" aria-label="Chế độ phụ huynh"><i class="ti ti-${parentOn() ? 'lock-open' : 'lock'}"></i></a>
    ${p ? `<a class="avatar sm c-${esc(p.color)}" href="#/ho-so" title="Đổi hồ sơ">${esc(initials(p.name))}</a>` : ''}
  </div></header>
  <main class="page${wide ? ' wide' : ''}">${inner}</main>`;
}
const initials = n => String(n || '?').trim().split(/\s+/).map(w => w[0]).slice(-2).join('').toUpperCase();
function loading() { app.innerHTML = '<div class="center muted">Đang tải…</div>'; }
function fail(e) { console.error(e); shell(`<div class="card"><h2>Có lỗi</h2><p>${esc(e.message || e)}</p><p><a href="#/">Về trang chủ</a></p></div>`); }

/* ---------------- Router ---------------- */
let current = null; // màn hình đang mở (để dọn dẹp)
async function route() {
  if (current?.leave) await current.leave(); current = null;
  const [path, qs] = location.hash.replace(/^#/, '').split('?');
  const q = new URLSearchParams(qs || ''); const seg = (path || '/').split('/').filter(Boolean);
  window.scrollTo(0, 0);
  try {
    if (S.db.mode === 'cloud' && !(await S.db.session())) return viewLogin();
    if (seg[0] === 'phu-huynh') return viewParent();
    if (seg[0] === 'ho-so' || !S.profile) return viewProfiles();
    if (seg[0] === 'm' && seg[1]) {
      const sub = subj(seg[1]); if (!sub) return fail(new Error('Không có môn ' + seg[1]));
      if (seg[2] === 'lam') return viewExam(sub, seg[3], q);
      if (seg[2] === 'xem') return viewReview(sub, seg[3]);
      if (seg[2] === 'luyen') return viewPractice(sub, q);
      if (seg[2] === 'ky-nang') return viewSkill(sub, decodeURIComponent(seg[3] || ''));
      return viewSubject(sub, seg[2] || 'de', q);
    }
    return viewHome();
  } catch (e) { fail(e); }
}

/* ---------------- Đăng nhập ---------------- */
function viewLogin() {
  app.innerHTML = `<main class="page narrow"><div class="card login">
    <h1>Học cùng An Chi</h1><p class="muted">Đăng nhập tài khoản gia đình. Mỗi máy chỉ cần đăng nhập một lần.</p>
    <form id="f"><label>Email<input type="email" name="email" autocomplete="username" required></label>
    <label>Mật khẩu<input type="password" name="pw" autocomplete="current-password" required></label>
    <p class="err" id="err"></p><button class="primary" type="submit">Đăng nhập</button></form></div></main>`;
  $('#f').onsubmit = async e => {
    e.preventDefault(); const f = e.target; $('#err').textContent = '';
    try { await S.db.signIn(f.email.value.trim(), f.pw.value); await checkProfile(); location.hash = '#/ho-so'; route(); }
    catch (er) { $('#err').textContent = 'Email hoặc mật khẩu chưa đúng. Thử lại nhé.'; }
  };
}

/* ---------------- Hồ sơ ---------------- */
async function viewProfiles() {
  const list = await S.db.listProfiles();
  const form = (p = {}) => `<form id="pf" class="card pform">
      <h2>${p.id ? 'Sửa hồ sơ' : 'Thêm bé'}</h2>
      <label>Tên<input name="name" value="${esc(p.name || '')}" required placeholder="An Chi"></label>
      <label>Lớp<input name="grade" type="number" min="1" max="12" value="${esc(p.grade || 4)}"></label>
      <div class="colors">${COLORS.map(c => `<label><input type="radio" name="color" value="${c}" ${(p.color || 'pink') === c ? 'checked' : ''}><span class="avatar sm c-${c}">A</span></label>`).join('')}</div>
      <input type="hidden" name="id" value="${esc(p.id || '')}">
      <div class="row"><button class="primary" type="submit">Lưu</button>${list.length ? '<button type="button" class="ghost" id="pfCancel">Huỷ</button>' : ''}</div></form>`;
  if (!list.length) {
    shell(`<div class="narrow">${form()}<p class="muted center">Tạo hồ sơ đầu tiên để bắt đầu.</p></div>`);
  } else {
    shell(`<div class="who"><h1>Ai đang học hôm nay?</h1>
      <div class="who-list">${list.map(p => `<button class="who-item" data-id="${p.id}"><span class="avatar lg c-${esc(p.color)}">${esc(initials(p.name))}</span><span>${esc(p.name)}${p.grade ? ` · lớp ${esc(p.grade)}` : ''}</span></button>`).join('')}
      <button class="who-item" id="addP"><span class="avatar lg add"><i class="ti ti-plus"></i></span><span>Thêm bé</span></button></div>
      <div id="pfSlot"></div></div>`);
    app.querySelectorAll('.who-item[data-id]').forEach(b => b.onclick = () => {
      S.profile = list.find(p => p.id === b.dataset.id); ls.set('hoctap_profile', S.profile); location.hash = '#/';
    });
    $('#addP').onclick = () => { if (!needParent()) return; $('#pfSlot').innerHTML = form(); bindForm(); };
  }
  bindForm();
  function bindForm() {
    const f = $('#pf'); if (!f) return;
    if ($('#pfCancel')) $('#pfCancel').onclick = () => $('#pfSlot').innerHTML = '';
    f.onsubmit = async e => {
      e.preventDefault();
      const row = { name: f.name.value.trim(), grade: +f.grade.value || null, color: f.color.value };
      if (f.id.value) row.id = f.id.value;
      const saved = await S.db.saveProfile(row);
      if (!S.profile || S.profile.id === saved.id) { S.profile = saved; ls.set('hoctap_profile', saved); }
      location.hash = '#/'; route();
    };
  }
}

/* ---------------- Chế độ phụ huynh ---------------- */
function needParent() {
  if (parentOn()) return true;
  location.hash = '#/phu-huynh?next=' + encodeURIComponent(location.hash); return false;
}
async function viewParent() {
  S.settings = await S.db.getSettings();
  const next = new URLSearchParams(location.hash.split('?')[1] || '').get('next');
  if (!parentOn()) {
    const hasPin = !!S.settings.parent_pin;
    shell(`<div class="narrow card"><h2><i class="ti ti-lock"></i> Chế độ phụ huynh</h2>
      <p class="muted">${hasPin ? 'Nhập mã PIN phụ huynh.' : 'Đặt mã PIN 4 số cho phụ huynh (dùng để chấm bài viết, quản lý hồ sơ).'}</p>
      <form id="pin"><input name="pin" inputmode="numeric" pattern="[0-9]{4,8}" maxlength="8" autocomplete="off" required class="pin">
      <p class="err" id="err"></p><button class="primary">${hasPin ? 'Mở khoá' : 'Đặt PIN'}</button></form></div>`, { back: '#/' });
    $('#pin').onsubmit = async e => {
      e.preventDefault(); const v = e.target.pin.value;
      if (!hasPin) await S.db.saveSettings({ parent_pin: await hashPin(v) });
      else if (await hashPin(v) !== S.settings.parent_pin) { $('#err').textContent = 'Mã PIN chưa đúng.'; return; }
      ls.set('hoctap_parent_until', Date.now() + 20 * 60000);
      location.hash = next || '#/phu-huynh'; route();
    };
    return;
  }
  const list = await S.db.listProfiles(); const sess = await S.db.session();
  shell(`<div class="narrow">
    <div class="card"><div class="row between"><h2><i class="ti ti-lock-open"></i> Chế độ phụ huynh</h2><button class="ghost" id="lock">Khoá lại</button></div>
      <p class="muted">Đang mở trong 20 phút. Khi mở: chấm phần ngữ pháp bài viết (vào bài đã nộp → đổi điểm), thêm nhận xét, quản lý hồ sơ.</p>
      <p>Chế độ dữ liệu: <b>${S.db.mode === 'cloud' ? 'Supabase (dùng chung mọi máy)' : 'Chế độ thử (chỉ máy này)'}</b>${sess?.user?.email && S.db.mode === 'cloud' ? ` · ${esc(sess.user.email)}` : ''}</p></div>
    <div class="card"><h3>Hồ sơ học sinh</h3>
      ${list.map(p => `<div class="row lrow"><span class="avatar sm c-${esc(p.color)}">${esc(initials(p.name))}</span><span class="grow">${esc(p.name)} · lớp ${esc(p.grade || '?')}</span>
        <button class="ghost sm" data-edit="${p.id}">Sửa</button><button class="ghost sm danger" data-del="${p.id}">Xoá</button></div>`).join('')}
      <div id="pfSlot"></div></div>
    <div class="card"><h3>Dữ liệu</h3><div class="row wrap">
      <button class="ghost" id="exp"><i class="ti ti-download"></i> Tải bản sao lưu (JSON)</button>
      <button class="ghost" id="flush"><i class="ti ti-refresh"></i> Gửi lại dữ liệu chờ (${pendingCount()})</button>
      <button class="ghost" id="pinc">Đổi PIN</button>
      ${S.db.mode === 'cloud' ? '<button class="ghost danger" id="out">Đăng xuất máy này</button>' : ''}</div></div></div>`, { back: '#/' });
  $('#lock').onclick = () => { ls.set('hoctap_parent_until', 0); location.hash = '#/'; };
  $('#exp').onclick = async () => {
    const data = await S.db.exportAll(); const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(data, null, 1)], { type: 'application/json' }));
    a.download = `hoctap_backup_${new Date().toISOString().slice(0, 10)}.json`; a.click();
  };
  $('#flush').onclick = async () => { const n = await S.db.flush(); alert(n ? `Còn ${n} mục chưa gửi được. Kiểm tra mạng.` : 'Đã gửi hết.'); route(); };
  $('#pinc').onclick = async () => { const v = prompt('Mã PIN mới (4-8 số):'); if (v && /^\d{4,8}$/.test(v)) { await S.db.saveSettings({ parent_pin: await hashPin(v) }); alert('Đã đổi PIN.'); } };
  if ($('#out')) $('#out').onclick = async () => { await S.db.signOut(); ls.del('hoctap_profile'); S.profile = null; location.hash = '#/'; route(); };
  app.querySelectorAll('[data-del]').forEach(b => b.onclick = async () => {
    const p = list.find(x => x.id === b.dataset.del);
    if (!confirm(`Xoá hồ sơ ${p.name} và TOÀN BỘ kết quả làm bài? Không khôi phục được.`)) return;
    await S.db.deleteProfile(p.id); if (S.profile?.id === p.id) { S.profile = null; ls.del('hoctap_profile'); } route();
  });
  app.querySelectorAll('[data-edit]').forEach(b => b.onclick = () => editProfile(list.find(x => x.id === b.dataset.edit)));
}
function editProfile(p) {
  const slot = $('#pfSlot'); if (!slot) return;
  slot.innerHTML = `<form id="pf" class="card pform"><h2>Sửa hồ sơ</h2>
    <label>Tên<input name="name" value="${esc(p.name)}" required></label><label>Lớp<input name="grade" type="number" value="${esc(p.grade || '')}"></label>
    <div class="colors">${COLORS.map(c => `<label><input type="radio" name="color" value="${c}" ${p.color === c ? 'checked' : ''}><span class="avatar sm c-${c}">A</span></label>`).join('')}</div>
    <div class="row"><button class="primary">Lưu</button></div></form>`;
  $('#pf').onsubmit = async e => {
    e.preventDefault(); const f = e.target;
    const saved = await S.db.saveProfile({ id: p.id, name: f.name.value.trim(), grade: +f.grade.value || null, color: f.color.value });
    if (S.profile?.id === saved.id) { S.profile = saved; ls.set('hoctap_profile', saved); } route();
  };
}
async function hashPin(v) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('hoctap:' + v));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}

/* ---------------- Trang chủ ---------------- */
async function viewHome() {
  loading();
  const [atts, items] = await Promise.all([S.db.listAttempts(S.profile.id), S.db.listItems(S.profile.id)]);
  const st = streak(atts);
  const cards = await Promise.all(S.catalog.subjects.map(async sub => {
    const a = atts.filter(x => x.subject === sub.id), it = items.filter(x => x.subject === sub.id);
    const s = subjectStats(a, it, await skillDefs(sub));
    return { sub, s, weak: s.skills.find(k => k.n >= 4 && k.level < 0.7) };
  }));
  const weakest = cards.filter(c => c.weak).sort((a, b) => a.weak.level - b.weak.level)[0];
  const doing = atts.filter(a => a.status === 'in_progress').slice(0, 3);
  const recent = atts.filter(a => a.status === 'submitted').slice(0, 5);
  shell(`
    <div class="row between hello"><h1>Chào ${esc(S.profile.name)}</h1>${st ? `<span class="chip amber"><i class="ti ti-flame"></i> ${st} ngày liên tiếp</span>` : ''}</div>
    ${weakest ? `<a class="suggest" href="#/m/${weakest.sub.id}/luyen"><i class="ti ti-target"></i><span><b>Gợi ý hôm nay:</b> luyện lại phần <b>${esc(weakest.weak.name)}</b> (${esc(weakest.sub.name)}, đang đúng ${P(weakest.weak.level)}).</span><i class="ti ti-chevron-right"></i></a>` : ''}
    ${doing.map(a => `<a class="resume" href="#/m/${a.subject}/lam/${a.exam_id}${a.kind === 'practice' ? '' : ''}"><i class="ti ti-player-play"></i><span>Làm tiếp <b>${esc(a.exam_title || a.exam_id)}</b> · ${esc(a.device || '')} · ${ago(a.updated_at)}</span></a>`.replace(`/lam/practice`, '/luyen')).join('')}
    <div class="subjects">${cards.map(({ sub, s }) => `
      <a class="subject c-${esc(sub.color)}" href="#/m/${sub.id}/de">
        <span class="s-ico"><i class="ti ti-${esc(sub.icon)}"></i></span>
        <span class="s-name">${esc(sub.name)}</span>
        <span class="s-meta">${sub.exams.length ? `${sub.exams.length} đề · ${s.nAttempts ? 'TB ' + P(s.allAvg) : 'chưa làm'}` : 'Chưa có đề'}</span>
        <span class="meter"><i style="width:${Math.round((s.allAvg || 0) * 100)}%"></i></span>
      </a>`).join('')}</div>
    ${recent.length ? `<h2 class="h2">Mới làm gần đây</h2><div class="list">${recent.map(a => `
      <a class="lrow" href="#/m/${a.subject}/xem/${a.id}"><span class="grow">${esc(a.exam_title || a.exam_id)} <span class="muted">· ${esc(subj(a.subject)?.name || a.subject)}</span></span>
      <span class="muted">${ago(a.submitted_at)}</span>${scorePill(a)}</a>`).join('')}</div>` : ''}`);
}
const scorePill = a => { const p = a.max_score ? a.score / a.max_score : null; return `<span class="pill ${level(p)}">${Math.round(a.score)}/${Math.round(a.max_score)}</span>`; };

/* ---------------- Trang môn ---------------- */
async function viewSubject(sub, tab, q) {
  const tabs = `<nav class="tabs">${TABS.map(([id, name, ico]) => `<a href="#/m/${sub.id}/${id}" class="${id === tab ? 'on' : ''}"><i class="ti ${ico}"></i><span>${name}</span></a>`).join('')}</nav>`;
  shell(`<div class="subj-h c-${esc(sub.color)}"><i class="ti ti-${esc(sub.icon)}"></i><h1>${esc(sub.name)}</h1></div>${tabs}<div id="tab"><div class="center muted">Đang tải…</div></div>`, { back: '#/', wide: tab === 'kien-thuc' || tab === 'phieu' });
  const el = $('#tab');
  if (tab === 'phieu') return tabPhieu(sub, el);
  if (tab === 'kien-thuc') return tabKienThuc(sub, el, q);
  if (tab === 'tien-bo') return tabTienBo(sub, el);
  return tabDe(sub, el);
}

function tabPhieu(sub, el) {
  if (!sub.phieu?.length) { el.innerHTML = empty('Môn này chưa có phiếu cô đọng.'); return; }
  el.innerHTML = sub.phieu.map((p, i) => `<div class="card phieu">
    <div class="row between wrap"><h3>${esc(p.title)}</h3><div class="row">
      <button class="primary" data-print="${i}"><i class="ti ti-printer"></i> In phiếu</button>
      ${p.pdf ? `<a class="btn ghost" href="${esc(p.pdf)}" target="_blank" rel="noopener"><i class="ti ti-file-type-pdf"></i> PDF</a>` : ''}</div></div>
    <p class="muted">In khổ A4, chọn in 2 mặt. Trên iPad: bấm In phiếu rồi chọn máy in AirPrint.</p>
    <div class="paper"><iframe src="${esc(p.html)}?v=${S.catalog.version}" title="${esc(p.title)}" data-i="${i}" loading="lazy"></iframe></div></div>`).join('');
  const fit = () => el.querySelectorAll('.paper').forEach(box => {
    const f = box.querySelector('iframe'); const w = box.clientWidth, A4 = 794; const k = Math.min(1, w / A4);
    f.style.transform = `scale(${k})`; f.style.width = A4 + 'px';
    try { const h = f.contentDocument.documentElement.scrollHeight; f.style.height = h + 'px'; box.style.height = h * k + 'px'; } catch { }
  });
  el.querySelectorAll('iframe').forEach(f => f.addEventListener('load', fit)); window.addEventListener('resize', fit);
  current = { leave() { window.removeEventListener('resize', fit); } };
  el.querySelectorAll('[data-print]').forEach(b => b.onclick = () => { const f = el.querySelector(`iframe[data-i="${b.dataset.print}"]`); f.contentWindow.focus(); f.contentWindow.print(); });
}

async function tabKienThuc(sub, el, q) {
  if (!sub.chiTiet) { el.innerHTML = empty('Môn này chưa có tài liệu kiến thức chi tiết.'); return; }
  const doc = await getJson(sub.chiTiet); const base = sub.chiTiet.replace(/[^/]+$/, '');
  const { html, toc } = renderDoc(doc, base);
  el.innerHTML = `<div class="kt"><aside class="kt-toc"><input type="search" id="ktq" placeholder="Tìm trong tài liệu…">
    <details open id="tocBox"><summary>Mục lục</summary><nav>${toc.map(t => `<a href="#${t.id}" data-to="${t.id}" class="l${t.level}">${esc(t.text)}</a>`).join('')}</nav></details></aside>
    <article class="kt-doc card">${html}</article></div>`;
  if (innerWidth < 900) $('#tocBox').open = false;
  // Bấm mục lục: nếu mục đó đang bị ô tìm kiếm ẩn đi thì xoá ô tìm kiếm, hiện lại toàn bộ tài liệu rồi mới nhảy tới.
  el.querySelectorAll('[data-to]').forEach(a => a.onclick = e => {
    e.preventDefault(); const t = document.getElementById(a.dataset.to); if (!t) return;
    if (t.closest('.kt-sec')?.hidden) { $('#ktq').value = ''; filter(); }
    t.scrollIntoView({ behavior: 'smooth' }); if (innerWidth < 900) $('#tocBox').open = false;
  });
  const filter = () => {
    const v = fold($('#ktq').value.trim());
    el.querySelectorAll('.kt-sec').forEach(s => s.hidden = !!v && !fold(s.textContent).includes(v));
    el.querySelectorAll('.kt-doc mark.hl').forEach(m => m.replaceWith(m.textContent));
  };
  $('#ktq').addEventListener('input', filter);
  // Phần có hai bản (cô đọng / chi tiết + ví dụ): nhớ lựa chọn trên máy, in đúng bản đang xem.
  const setView = (box, v) => {
    box.closest('.kt-sec').dataset.view = v; ls.set('hoctap_kt_view', v);
    box.querySelectorAll('[data-view]').forEach(b => b.classList.toggle('on', b.dataset.view === v));
  };
  el.querySelectorAll('.kt-views').forEach(box => {
    setView(box, ls.get('hoctap_kt_view', 'gon'));
    box.querySelectorAll('[data-view]').forEach(b => b.onclick = () => setView(box, b.dataset.view));
  });
  el.querySelectorAll('[data-print-sec]').forEach(b => b.onclick = () => printSection(b.closest('.kt-sec'), doc.title));
  // Đến từ link kỹ năng (?q=tên mục): chỉ cuộn tới đúng mục, không ẩn các phần khác để mục lục vẫn bấm được hết.
  if (q.get('q')) {
    const v = fold(q.get('q')); const hd = [...el.querySelectorAll('.kt-doc h2,.kt-doc h3,.kt-doc h4')].find(h => fold(h.textContent).includes(v));
    (hd || el.querySelector('.kt-sec:not([hidden])'))?.scrollIntoView({ block: 'start' });
  }
}

// In một phần của tài liệu kiến thức (đúng bản đang xem). Trong hộp thoại in có thể chọn "Lưu thành PDF" để tải về.
function printSection(sec, docTitle) {
  const v = sec.dataset.view === 'vd' ? 'vd' : 'gon';
  const body = sec.cloneNode(true); body.querySelector('.kt-views')?.remove();
  if (v === 'gon') body.querySelectorAll('.f-ex').forEach(x => x.remove());
  const title = `${sec.querySelector('h2').textContent} (${v === 'vd' ? 'chi tiết và ví dụ' : 'bản cô đọng'})`;
  // In bằng khung ẩn trong trang (như tab Phiếu cô đọng), không mở cửa sổ mới nên iPad không chặn.
  document.getElementById('printFrame')?.remove();
  const f = document.createElement('iframe'); f.id = 'printFrame'; f.setAttribute('aria-hidden', 'true');
  f.style.cssText = 'position:fixed;right:0;bottom:0;width:0;height:0;border:0;visibility:hidden';
  document.body.appendChild(f); const w = f.contentWindow;
  w.document.write(`<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>${esc(title)}</title>
    <link rel="stylesheet" href="${new URL('styles.css', location.href).href}">
    <style>@page{size:A4;margin:14mm 14mm 16mm}body{background:#fff;padding:0;margin:0;color:#111}.kt-doc{max-width:none;box-shadow:none;border:0;padding:0}
    .kt-sec .f-ex{display:block!important}.kt-box{break-inside:avoid}.f-list>li{break-inside:avoid-page}.p-head{font-size:13px;color:#555;margin-bottom:6px}
    *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
    @media (prefers-color-scheme:dark){:root{--bg:#fff;--card:#fff;--ink:#1d2733;--muted:#6b7785;--navy:#1f3a5f;--line:#dde3ec;--soft:#eef2f8;--ok:#1b8a4b;--okbg:#e3f6ea;--bad:#c0392b;--accent:#2f6fd6}}</style></head>
    <body><article class="kt-doc"><div class="p-head">${esc(docTitle || '')}</div>${body.innerHTML}</article></body></html>`);
  w.document.close();
  let printed = false; const go = () => { if (printed) return; printed = true; w.focus(); w.print(); };
  const css = w.document.querySelector('link'); if (css.sheet) setTimeout(go, 200); else { css.onload = () => setTimeout(go, 200); setTimeout(go, 2500); }
}

async function tabDe(sub, el) {
  if (!sub.exams.length) { el.innerHTML = empty('Môn này chưa có đề ôn tập. Khi có đề mới, Claude sẽ đưa lên đây.'); return; }
  const atts = await S.db.listAttempts(S.profile.id, sub.id);
  const groups = [...new Set(sub.exams.map(e => e.group || 'Đề ôn tập'))];
  const practice = atts.find(a => a.kind === 'practice' && a.status === 'in_progress');
  el.innerHTML = `${practice ? `<a class="resume" href="#/m/${sub.id}/luyen"><i class="ti ti-player-play"></i><span>Làm tiếp bài <b>Luyện lại câu sai</b> · ${ago(practice.updated_at)}</span></a>` : ''}
  ${groups.map(g => `<h2 class="h2">${esc(g)}</h2><div class="list">${sub.exams.filter(e => (e.group || 'Đề ôn tập') === g).map(e => {
    const mine = atts.filter(a => a.exam_id === e.id);
    const doing = mine.find(a => a.status === 'in_progress'); const done = mine.filter(a => a.status === 'submitted');
    const best = done.reduce((m, a) => (!m || a.score / a.max_score > m.score / m.max_score) ? a : m, null);
    const status = doing ? `<span class="pill mid">Đang làm dở${doing.device ? ' · ' + esc(doing.device) : ''}</span>`
      : best ? `<span class="pill ${level(best.score / best.max_score)}">Cao nhất ${Math.round(best.score)}/${Math.round(best.max_score)} · ${done.length} lần</span>`
        : `<span class="pill none">Chưa làm</span>`;
    return `<div class="exam-row"><div class="grow"><div class="e-title">${esc(e.title)}</div><div class="muted small">${esc(e.subtitle || '')}${e.minutes ? ` · ${e.minutes} phút` : ''}</div>
      ${done.length ? `<details class="hist"><summary>Lịch sử ${done.length} lần</summary>${done.map(a => `<a href="#/m/${sub.id}/xem/${a.id}">${dateVi(a.submitted_at)} · ${Math.round(a.score)}/${Math.round(a.max_score)} · ${esc(a.device || '')}</a>`).join('')}</details>` : ''}</div>
      <div class="e-act">${status}<a class="btn ${doing || !done.length ? 'primary' : 'ghost'}" href="#/m/${sub.id}/lam/${e.id}${!doing && done.length ? '?moi=1' : ''}">${doing ? 'Làm tiếp' : done.length ? 'Làm lại' : 'Bắt đầu'}</a></div></div>`;
  }).join('')}</div>`).join('')}`;
}

async function tabTienBo(sub, el) {
  const [atts, items, defs, notes] = await Promise.all([S.db.listAttempts(S.profile.id, sub.id), S.db.listItems(S.profile.id, sub.id), skillDefs(sub), S.db.listNotes(S.profile.id, sub.id)]);
  const s = subjectStats(atts, items, defs);
  if (!s.nItems) { el.innerHTML = empty(s.nBlank ? 'Chưa có dữ liệu để tính. Các lần nộp bài để trống hết (để xem đáp án) không được tính.' : 'Chưa có dữ liệu. Làm một đề ở tab Đề ôn tập, kết quả sẽ hiện ở đây.') + notesHtml(notes, sub); bindNote(sub); return; }
  const delta = s.avg30 != null && s.prev30 != null ? Math.round((s.avg30 - s.prev30) * 100) : null;
  const weak = s.skills.filter(k => k.n >= 3 && k.level < 0.6);
  const strong = s.skills.filter(k => k.n >= 4 && k.level >= 0.85).sort((a, b) => b.level - a.level).slice(0, 4);
  const sugg = [];
  weak.slice(0, 3).forEach(k => sugg.push(`Phần <b>${esc(k.name)}</b> đang đúng ${P(k.level)}. ${k.def?.doc ? `Đọc lại mục <a href="#/m/${sub.id}/kien-thuc?q=${encodeURIComponent(k.def.doc)}">${esc(k.def.doc)}</a>, rồi ` : 'Ôn lại phần này, rồi '}bấm <b>Luyện lại câu sai</b>.`));
  if (s.wrongNow.length >= 5) sugg.push(`Còn <b>${s.wrongNow.length}</b> câu sai chưa làm lại đúng. Mỗi ngày luyện 10 câu là vừa.`);
  const untried = sub.exams.filter(e => !atts.some(a => a.exam_id === e.id));
  if (untried.length) sugg.push(`Còn ${untried.length} đề chưa làm, ví dụ <a href="#/m/${sub.id}/lam/${untried[0].id}">${esc(untried[0].title)}</a>.`);
  if (s.fixed) sugg.push(`Con đã sửa được <b>${s.fixed}</b> câu từng sai. Giỏi lắm!`);
  // Link sang mục kiến thức của một kỹ năng; lời giải từng bước của câu sai lấy từ đề gốc (phần tử thứ 3 của câu fill).
  const ktHref = doc => `#/m/${sub.id}/kien-thuc?q=${encodeURIComponent(doc)}`;
  const shown = s.wrongNow.slice(0, 15);
  const exams = {};
  await Promise.all([...new Set(shown.map(w => w.exam_id))].filter(id => sub.exams.some(e => e.id === id))
    .map(async id => { try { exams[id] = await loadExam(sub, id); } catch { /* đề đã gỡ: bỏ qua lời giải */ } }));
  const solHtml = w => {
    const sec = exams[w.exam_id]?.sections.find(x => x.id === w.section_id);
    const sol = sec?.type === 'fill' ? sec.items[w.item_idx]?.[2] : null;
    if (!sol) return '';
    return `<details class="sol"><summary>Xem cách giải đúng</summary>${stepsHtml(Array.isArray(sol) ? sol : [sol])}</details>`;
  };
  const skillLinks = w => {
    let ks = skillsOfItem(w).map(id => defs[id]).filter(d => d?.doc);
    if (ks.length > 1) ks = ks.filter(d => !/^[IVX]+\./.test(d.doc)); // bỏ nhóm lớn (I., II.) khi đã có dạng cụ thể
    return ks.length ? `<div class="small w-kt"><i class="ti ti-book"></i> Ôn lại: ${ks.map(d => `<a href="${ktHref(d.doc)}">${esc(d.name)}</a>`).join(' · ')}</div>` : '';
  };
  el.innerHTML = `
  <div class="metrics">
    <div class="metric"><span>Điểm TB 30 ngày</span><b>${P(s.avg30 ?? s.allAvg)}</b></div>
    <div class="metric"><span>So với 30 ngày trước</span><b class="${delta > 0 ? 'up' : delta < 0 ? 'down' : ''}">${delta == null ? '–' : (delta > 0 ? '+' : '') + delta}</b></div>
    <div class="metric"><span>Đề đã nộp</span><b>${s.nAttempts}</b></div>
    <div class="metric"><span>Câu đã làm</span><b>${s.nItems}</b></div>
  </div>
  ${s.nBlank ? `<p class="muted small"><i class="ti ti-info-circle"></i> Không tính ${s.nBlank} lần nộp bài để trống hết (nộp để xem đáp án và cách làm).</p>` : ''}
  ${s.timeline.length >= 2 ? `<div class="card"><h3>Điểm các lần làm đề</h3>${lineChart(s.timeline)}</div>` : ''}
  <div class="card"><div class="row between wrap"><h3>Theo kỹ năng</h3><a class="btn primary" href="#/m/${sub.id}/luyen"><i class="ti ti-refresh"></i> Luyện lại câu sai (${s.wrongNow.length})</a></div>
    <p class="muted small">Tính trên 3 lần làm gần nhất có kỹ năng đó. Xanh từ 80%, vàng 60-79%, đỏ dưới 60%.</p>
    <div class="skills">${s.skills.map(k => `<div class="skill">
      <span class="sk-name"><a class="sk-link" href="#/m/${sub.id}/ky-nang/${encodeURIComponent(k.id)}" title="Xem các câu của kỹ năng này">${esc(k.name)}<span class="muted small"> · ${k.n} câu</span> <i class="ti ti-list-search"></i></a>${k.def?.doc ? ` <a class="sk-kt" href="${ktHref(k.def.doc)}" title="Mở phần kiến thức dạng này"><i class="ti ti-book"></i></a>` : ''}</span>
      <span class="meter ${level(k.level)}"><i style="width:${Math.round(k.level * 100)}%"></i></span>
      <span class="sk-val">${P(k.level)} <i class="ti ti-${k.trend > 0 ? 'trending-up up' : k.trend < 0 ? 'trending-down down' : 'minus muted'}"></i></span></div>`).join('')}</div></div>
  <div class="two">
    <div class="card"><h3><i class="ti ti-bulb"></i> Đề xuất</h3>${sugg.length ? `<ul class="sugg">${sugg.map(x => `<li>${x}</li>`).join('')}</ul>` : '<p class="muted">Đang làm rất tốt, cứ giữ nhịp nhé.</p>'}
      ${strong.length ? `<p class="small"><b>Điểm mạnh:</b> ${strong.map(k => esc(k.name)).join(', ')}.</p>` : ''}</div>
    ${notesHtml(notes, sub)}
  </div>
  <div class="card"><h3>Câu còn sai (gần nhất trước)</h3>
    ${s.wrongNow.length ? `<div class="wrong">${s.wrongNow.slice(0, 15).map(w => `<div class="w-item">
      <div class="small muted">${esc(sub.exams.find(e => e.id === w.exam_id)?.title || w.exam_id)} · ${esc(w.section_title || '')}${w.times > 1 ? ` · <b class="down">sai ${w.times} lần</b>` : ''}</div>
      <div>${esc(String(w.prompt || '').replace('{}', '___').slice(0, 220))}</div>
      <div class="small"><span class="down">Con trả lời: ${esc(w.given || '(bỏ trống)').slice(0, 160)}</span> · <span class="up">Đúng: ${esc(w.expected).slice(0, 160)}</span></div>
      ${solHtml(w)}${skillLinks(w)}</div>`).join('')}</div>` : '<p class="muted">Không còn câu nào sai. Tuyệt vời!</p>'}</div>`;
  bindNote(sub);
}
function notesHtml(notes, sub) {
  const n = notes[0];
  return `<div class="card note"><div class="row between"><h3><i class="ti ti-message-circle"></i> Nhận xét</h3>${parentOn() ? '<button class="ghost sm" id="addNote">Thêm nhận xét</button>' : ''}</div>
    ${n ? `<div class="note-body">${md(n.body_md)}</div><p class="muted small">${esc(n.author === 'claude' ? 'Claude' : n.author)} · ${dateVi(n.created_at)}</p>
      ${(n.actions || []).map(a => `<a class="btn ghost sm" href="${esc(a.href)}">${esc(a.label)}</a>`).join(' ')}
      ${notes.length > 1 ? `<details><summary class="small">Nhận xét cũ hơn (${notes.length - 1})</summary>${notes.slice(1).map(x => `<div class="note-old"><p class="muted small">${dateVi(x.created_at)} · ${esc(x.author)}</p>${md(x.body_md)}</div>`).join('')}</details>` : ''}`
      : '<p class="muted">Chưa có nhận xét. Phụ huynh có thể nhờ Claude "phân tích kết quả học của An Chi", nhận xét sẽ hiện ở đây.</p>'}</div>`;
}
function bindNote(sub) {
  const b = $('#addNote'); if (!b) return;
  b.onclick = async () => { const t = prompt('Nhận xét cho con (môn ' + sub.name + '):'); if (t) { await S.db.addNote({ profile_id: S.profile.id, subject: sub.id, body_md: t }); route(); } };
}
// Markdown tối giản cho nhận xét: **đậm**, dòng bắt đầu "- " thành danh sách, xuống dòng.
function md(s) {
  const lines = esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').split('\n');
  let out = '', inList = false;
  for (const l of lines) {
    if (/^\s*[-*] /.test(l)) { if (!inList) { out += '<ul>'; inList = true; } out += `<li>${l.replace(/^\s*[-*] /, '')}</li>`; }
    else { if (inList) { out += '</ul>'; inList = false; } if (l.trim()) out += `<p>${l}</p>`; }
  }
  return out + (inList ? '</ul>' : '');
}
const empty = t => `<div class="empty card"><i class="ti ti-mood-smile"></i><p>${t}</p></div>`;

/* ---------------- Làm đề ---------------- */
async function viewExam(sub, examId, q) {
  loading();
  const exam = await loadExam(sub, examId);
  const atts = await S.db.listAttempts(S.profile.id, sub.id);
  let row = q.get('moi') ? null : atts.find(a => a.exam_id === examId && a.status === 'in_progress');
  if (row) row = await S.db.getAttempt(row.id);
  const local = row && ls.get('hoctap_draft_' + row.id);
  let state = row?.answers?.s || null;
  if (local && (!row.updated_at || local.at > row.updated_at)) state = local.s;  // bản trên máy mới hơn (vd vừa mất mạng)
  const meta = row ? { ...row } : {
    id: uuid(), profile_id: S.profile.id, subject: sub.id, exam_id: examId, exam_title: exam.title, exam_version: exam.key || '',
    kind: 'exam', status: 'in_progress', started_at: new Date().toISOString(), device: deviceName(),
  };
  delete meta.answers;
  runExam(sub, exam, meta, state, '#/m/' + sub.id + '/de');
}

function runExam(sub, exam, meta, state, back, extra = {}) {
  shell('<div id="exam"></div>', { back, title: sub.name });
  let timer = null, dirty = false, lastState = null;
  const save = async () => {
    if (!dirty) return; dirty = false;
    const at = new Date().toISOString();
    ls.set('hoctap_draft_' + meta.id, { at, s: lastState });
    eng.setSaveStatus('Đang lưu…');
    const ok = await S.db.upsertAttempt({ ...meta, answers: { s: lastState, ...extra }, updated_at: at, device: deviceName() });
    eng.setSaveStatus(ok ? 'Đã lưu ✓' : 'Mất mạng · đã giữ trên máy');
  };
  const eng = mountExam($('#exam'), exam, {
    state, parentMode: parentOn(),
    onChange(s) { lastState = s; dirty = true; clearTimeout(timer); timer = setTimeout(save, 1500); },
    async onSubmit(r) {
      clearTimeout(timer);
      const at = new Date().toISOString();
      const att = {
        ...meta, status: 'submitted', answers: { s: r.state, ...extra }, updated_at: at, submitted_at: at,
        duration_sec: r.duration, score: r.total, max_score: r.max, section_scores: r.per, device: deviceName(),
      };
      ls.set('hoctap_draft_' + meta.id, { at, s: r.state });
      const ok1 = await S.db.upsertAttempt(att);
      const ok2 = await S.db.insertItems(r.items.map(it => ({ ...it, attempt_id: meta.id, profile_id: S.profile.id, subject: sub.id, created_at: at })));
      ls.del('hoctap_draft_' + meta.id);
      eng.setSaveStatus(ok1 && ok2 ? 'Đã lưu kết quả ✓' : 'Mất mạng · kết quả sẽ tự gửi khi có mạng');
      const act = $('#exActions');
      act.innerHTML = `<a class="btn primary" href="#/m/${sub.id}/tien-bo"><i class="ti ti-chart-bar"></i> Xem điểm mạnh và yếu</a>
        ${meta.kind === 'practice' ? `<a class="btn ghost" href="#/m/${sub.id}/luyen?moi=1">Luyện tiếp</a>` : `<a class="btn ghost" href="#/m/${sub.id}/lam/${meta.exam_id}?moi=1">Làm lại đề này</a>`}
        <a class="btn ghost" href="#/m/${sub.id}/de">Về danh sách đề</a>`;
      done = true;
    },
  });
  let done = false;
  current = { async leave() { clearTimeout(timer); if (!done) await save(); eng.destroy(); } };
  const onHide = () => { if (document.visibilityState === 'hidden') save(); };
  document.addEventListener('visibilitychange', onHide);
  const prevLeave = current.leave; current.leave = async () => { document.removeEventListener('visibilitychange', onHide); await prevLeave(); };
}

async function viewReview(sub, attemptId) {
  loading();
  const att = await S.db.getAttempt(attemptId); if (!att) return fail(new Error('Không tìm thấy bài làm.'));
  const exam = att.kind === 'practice' ? att.answers.px : await loadExam(sub, att.exam_id);
  shell('<div id="exam"></div>', { back: '#/m/' + sub.id + '/de', title: sub.name });
  const eng = mountExam($('#exam'), exam, {
    state: { ...att.answers.s, submitted: true }, readOnly: true, parentMode: parentOn(),
    async onRegrade(r) {
      eng.setSaveStatus('Đang lưu điểm…');
      await S.db.upsertAttempt({ ...att, answers: { ...att.answers, s: { ...r.state, submitted: true } }, score: r.total, max_score: r.max, section_scores: r.per, updated_at: new Date().toISOString() });
      await S.db.insertItems(r.items.map(it => ({ ...it, attempt_id: att.id, profile_id: att.profile_id, subject: sub.id, created_at: att.submitted_at })));
      eng.setSaveStatus('Đã cập nhật điểm ✓');
    },
  });
  eng.setSaveStatus(`Nộp ${dateVi(att.submitted_at)} · ${att.device || ''}`);
  $('#exActions').innerHTML = `${att.kind !== 'practice' ? `<a class="btn primary" href="#/m/${sub.id}/lam/${att.exam_id}?moi=1">Làm lại đề này</a>` : ''}
    <a class="btn ghost" href="#/m/${sub.id}/tien-bo">Xem điểm mạnh và yếu</a>
    ${parentOn() ? '<button class="ghost danger" id="delAtt">Xoá lần làm này</button>' : ''}`;
  if ($('#delAtt')) $('#delAtt').onclick = async () => { if (confirm('Xoá lần làm này khỏi thống kê?')) { await S.db.deleteAttempt(att.id); location.hash = '#/m/' + sub.id + '/de'; } };
  current = { leave() { eng.destroy(); } };
}

// Tất cả câu con đã làm thuộc một kỹ năng: đề, câu hỏi (kèm hình, bài đọc), con trả lời, đáp án, lời giải.
async function viewSkill(sub, skillId) {
  loading();
  const back = '#/m/' + sub.id + '/tien-bo';
  const [atts, items, defs] = await Promise.all([S.db.listAttempts(S.profile.id, sub.id), S.db.listItems(S.profile.id, sub.id), skillDefs(sub)]);
  const k = subjectStats(atts, items, defs).skills.find(x => x.id === skillId);
  if (!k) { shell(empty('Chưa có câu nào của kỹ năng này.'), { back, title: sub.name }); return; }
  const exams = {};
  await Promise.all([...new Set(k.qs.map(q => q.last.exam_id))].filter(id => sub.exams.some(e => e.id === id))
    .map(async id => { try { exams[id] = await loadExam(sub, id); } catch { /* đề đã gỡ */ } }));
  const nWrong = k.qs.filter(q => !q.last.correct).length;
  const card = (q, i) => {
    const w = q.last, sec = exams[w.exam_id]?.sections.find(x => x.id === w.section_id);
    const it = sec?.type === 'fill' ? sec.items[w.item_idx] : null;
    const sol = it?.[2];
    const opts = Array.isArray(it?.[3]) && it[5] !== 'drag' ? it[3] : null;
    const prompt = String(w.prompt || '').replace(/\s*\{\}\s*$/, opts || it?.[5] === 'drag' ? '' : ' ___').replace('{}', '___').replace(/\[\[\d+\]\]/g, '___');
    const sep = x => String(x || '').split(' | ');
    const optHtml = opts ? `<div class="sk-opts">${opts.map(o => `<span class="${sep(w.expected).includes(o) ? 'ok' : !w.correct && sep(w.given).includes(o) ? 'bad' : ''}">${esc(o)}</span>`).join('')}</div>` : '';
    return `<div class="w-item ${w.correct ? 'ok' : 'bad'}">
      <div class="small muted"><b>${i + 1}.</b> ${esc(sub.exams.find(e => e.id === w.exam_id)?.title || w.exam_title || w.exam_id)} · ${esc(w.section_title || '')}
        · <b class="${w.correct ? 'up' : 'down'}">${w.correct ? 'Lần gần nhất: đúng' : 'Lần gần nhất: sai'}</b>${q.tries > 1 ? ` · làm ${q.tries} lần, sai ${q.wrong} lần` : ''}</div>
      ${sec?.passage ? `<details class="sol"><summary>Xem bài đọc</summary><div class="passage">${sec.passage.map(p => `<p>${esc(p)}</p>`).join('')}</div></details>` : ''}
      <div class="sk-q">${esc(prompt).replace(/\n/g, '<br>')}</div>
      ${it?.[4] ? `<div class="qpic">${it[4]}</div>` : ''}${optHtml}
      <div class="small">${w.correct ? '' : `<span class="down">Con trả lời: ${esc(w.given || '(bỏ trống)')}</span> · `}<span class="up">Đúng: ${esc(w.expected)}</span></div>
      ${sol ? `<details class="sol"><summary>Xem cách giải</summary>${stepsHtml(Array.isArray(sol) ? sol : [sol])}</details>` : ''}</div>`;
  };
  shell(`<div class="card">
    <div class="row between wrap"><h2>${esc(k.name)}</h2>${k.def?.doc ? `<a class="btn ghost" href="#/m/${sub.id}/kien-thuc?q=${encodeURIComponent(k.def.doc)}"><i class="ti ti-book"></i> Ôn kiến thức</a>` : ''}</div>
    <p class="muted">${k.n} câu con đã làm · đúng ${P(k.level)} (3 lần làm gần nhất)${nWrong ? ` · <b class="down">${nWrong} câu lần gần nhất còn sai</b>, xếp lên đầu` : ' · lần gần nhất đều đúng'}.</p>
    <div class="wrong">${k.qs.map(card).join('')}</div></div>`, { back, title: sub.name });
}

async function viewPractice(sub, q) {
  loading();
  const atts = await S.db.listAttempts(S.profile.id, sub.id);
  let row = q.get('moi') ? null : atts.find(a => a.kind === 'practice' && a.status === 'in_progress');
  if (row) {
    row = await S.db.getAttempt(row.id); const meta = { ...row }; delete meta.answers;
    return runExam(sub, row.answers.px, meta, row.answers.s, '#/m/' + sub.id + '/tien-bo', { px: row.answers.px });
  }
  const items = await S.db.listItems(S.profile.id, sub.id);
  const s = subjectStats(atts, items, await skillDefs(sub));
  // ưu tiên kỹ năng yếu, sau đó câu sai gần đây
  const weakIds = new Set(s.skills.filter(k => k.level < 0.7).map(k => k.id));
  const list = s.wrongNow.slice().sort((a, b) => (skillsOfItem(b).some(x => weakIds.has(x)) - skillsOfItem(a).some(x => weakIds.has(x))));
  if (!list.length) { shell(empty('Không còn câu sai nào để luyện. Làm thêm đề mới nhé!') + `<p class="center"><a class="btn primary" href="#/m/${sub.id}/de">Xem các đề</a></p>`, { back: '#/m/' + sub.id + '/tien-bo', title: sub.name }); return; }
  const exams = {};
  for (const w of list) if (!exams[w.exam_id] && sub.exams.some(e => e.id === w.exam_id)) exams[w.exam_id] = await loadExam(sub, w.exam_id);
  const px = buildPractice(`Luyện lại câu sai · ${sub.name}`, list.filter(w => exams[w.exam_id]).map(w => ({ exam: exams[w.exam_id], section_id: w.section_id, item_idx: w.item_idx })), 20);
  if (!px.sections.length) { shell(empty('Các câu sai thuộc phần bài viết, hãy làm lại đề để luyện.'), { back: '#/m/' + sub.id + '/tien-bo', title: sub.name }); return; }
  const meta = { id: uuid(), profile_id: S.profile.id, subject: sub.id, exam_id: 'practice', exam_title: 'Luyện lại câu sai', kind: 'practice', status: 'in_progress', started_at: new Date().toISOString(), device: deviceName() };
  runExam(sub, px, meta, null, '#/m/' + sub.id + '/tien-bo', { px });
}

/* ---------------- Khởi động ---------------- */
// Hồ sơ đang chọn phải có thật trên máy chủ (máy từng chạy "chế độ thử" còn giữ hồ sơ cũ trong trình duyệt).
async function checkProfile() {
  const list = await S.db.listProfiles().catch(() => null);
  if (!list) return;
  S.profile = S.profile && list.find(p => p.id === S.profile.id) || null;
  if (S.profile) ls.set('hoctap_profile', S.profile); else ls.del('hoctap_profile');
  S.db.dropOrphans?.(list.map(p => p.id));
}

async function boot() {
  try {
    S.db = await initDb();
    const r = await fetch('content/catalog.json', { cache: 'no-cache' }); S.catalog = await r.json();
    S.profile = ls.get('hoctap_profile', null);
    if (S.db.mode === 'cloud' && await S.db.session()) await checkProfile();
    window.addEventListener('hashchange', route);
    window.addEventListener('hoctap-pending', () => { const c = app.querySelector('.chip.warn'); if (c && !pendingCount()) c.remove(); });
    S.db.flush().catch(() => { });
    route();
  } catch (e) { app.innerHTML = `<div class="center"><p>Không khởi động được: ${esc(e.message)}</p></div>`; console.error(e); }
}
boot();
