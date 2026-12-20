// Engine làm đề: tách từ .claude/skills/tao-de-on-tap-html/assets/template.html.
// Giữ nguyên giao diện và cách chấm; thêm: trả về kết quả từng câu, chế độ xem lại, lưu trạng thái ra ngoài.
//
// mountExam(root, exam, {state, readOnly, parentMode, onChange(state), onSubmit(result), onRegrade(result)})
//   -> { state(), submit(), setSaveStatus(text), destroy() }

import { stepsHtml } from './content-view.js';
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const norm = s => (s || '').normalize('NFC').toLowerCase().replace(/[’‘`]/g, "'").replace(/[−–]/g, '-').replace(/\s*\/\s*/g, '/').replace(/\s+/g, ' ').trim();
const normSent = s => norm(s).replace(/[.!?]+$/, '').trim();
export const maxOf = sec => sec.type === 'writing' ? sec.ideas.length + 6 : (sec.type === 'para' ? sec.answers.length : sec.items.length) * sec.pts;
const countWords = t => (t.trim() ? t.trim().split(/\s+/).length : 0);

export function mountExam(root, exam, opts = {}) {
  const SECTIONS = exam.sections;
  const MAX = SECTIONS.reduce((a, s) => a + maxOf(s), 0);
  const $ = s => root.querySelector(s);
  const $$ = s => [...root.querySelectorAll(s)];
  const hasTimer = exam.minutes > 0;
  let left = hasTimer ? exam.minutes * 60 : 0, elapsed = 0;
  let submitted = false, graded = false, timerId = null;
  const MATCH = {}, MDRAW = [];
  const OBO = exam.mode === 'oneByOne';

  root.innerHTML = `
  <div class="exam">
    <header class="ex-top"><div class="ex-top-in">
      <h1>${esc(exam.heading || exam.title)}</h1>
      <span class="ex-save" id="exSave"></span>
      <div class="timer" id="timer">${hasTimer ? fmt(left) : '00:00'}</div>
      <button id="submitTop">Nộp bài</button>
      <div class="progress"><i id="bar"></i></div>
    </div></header>
    <div class="ex-wrap">
      <p class="intro">${esc(exam.subtitle || '')}<br>${hasTimer ? `Làm trong khoảng ${exam.minutes} phút, không xem sách vở. ` : ''}${OBO ? 'Mỗi lần làm một câu như thi Violympic: chọn hoặc gõ đáp án rồi bấm <b>Xác nhận</b> để biết đúng hay sai ngay. Không quay lại câu trước được. Làm hết câu hoặc hết giờ thì máy tự nộp bài và hiện cách giải.' : 'Bấm <b>Nộp bài</b> khi xong, máy sẽ chấm và cho biết đáp án đúng.'} Bài làm được tự lưu, mở ở máy khác vẫn làm tiếp được.</p>
      ${tipsHtml(exam.tips)}
      <div id="sections"></div>
      <div class="result" id="result" aria-live="polite">
        <div>Tổng điểm</div><div class="big" id="total">0 / ${MAX}</div><div id="msg"></div>
        <table id="breakdown"></table><div class="review" id="review"></div>
      </div>
      <div class="actions" id="exActions"><button id="submitBtn">Nộp bài và chấm điểm</button></div>
    </div>
  </div>`;
  const wrap = $('#sections');

  function inputHtml(id, wide) { return `<input type="text" id="${id}" autocomplete="off" autocapitalize="off" spellcheck="false" ${wide ? 'style="width:12em"' : ''}>`; }

  SECTIONS.forEach((sec, si) => {
    const no = si + 1;
    let body = `<p class="en">${esc(sec.en)}</p><p class="vi">${esc(sec.viHint)}</p>`;
    // sec.media: hình/âm thanh dùng chung cho cả phần (VD một bài nghe có 5 câu hỏi), hiện một lần ở đầu phần.
    if (sec.media) body += `<div class="qpic smedia">${sec.media}</div>`;
    if (sec.passage) body += `<div class="passage">${sec.passage.map(l => `<p>${esc(l)}</p>`).join('')}</div>`;
    if (sec.ex) body += `<div class="example">${sec.ex.map(l => `<div class="ln">${l}</div>`).join('')}</div>`;
    if (sec.pics) body += `<div class="pics${sec.picsSmall ? ' small' : ''}">${sec.pics.map(p => `<figure${p.wide ? ' class="wide"' : ''}>${p.svg ? p.svg : `<div class="pe">${p.emoji}</div>`}<figcaption>${p.cap || ''}</figcaption></figure>`).join('')}</div>`;
    if (sec.bank) body += `<div class="bank">${sec.bank.map(w => `<span>${esc(w)}</span>`).join('')}</div>`;
    if (sec.type === 'match') {
      body += `<div class="match" id="m${sec.id}"><svg class="mlines"></svg>
      <div class="mcol">${sec.items.map((it, i) => `<div class="mrow ml" data-side="L" data-i="${i}"><span>${i + 1}. ${esc(it[0])}</span><i class="dot"></i></div>`).join('')}</div>
      <div class="mcol">${sec.options.map((o, j) => `<div class="mrow mr" data-side="R" data-i="${j}"><i class="dot"></i><span>${esc(o)}</span></div>`).join('')}</div></div>
      <div class="fb-list" id="fbm${sec.id}"></div>`;
    } else if (sec.type === 'fill') {
      sec.items.forEach((it, i) => {
        // Phần tử thứ 4 (nếu có) là các lựa chọn: hiện ô bấm, giá trị chọn được ghi vào ô ẩn và chấm như câu điền.
        const opt = Array.isArray(it[3]) && it[3].length;
        const inp = opt ? `<input type="text" class="obo-hidden" id="a${sec.id}_${i}" tabindex="-1" aria-hidden="true">` : inputHtml(`a${sec.id}_${i}`, sec.wide);
        // Phần tử thứ 6 = 'multi': chọn nhiều ô; đáp án là các ô đúng nối bằng ' | ' theo thứ tự trong danh sách.
        // Phần tử thứ 6 = 'drag': kéo thả như Violympic. Đề có các ô [[1]], [[2]]...; phần tử thứ 4 là các thẻ chữ;
        // đáp án là thẻ đúng của từng ô theo thứ tự ô, nối bằng ' | '.
        const multi = it[5] === 'multi', drag = it[5] === 'drag';
        const btns = !opt ? '' : drag
          ? `<div class="dhint">Kéo thẻ vào ô trống, hoặc chạm vào thẻ rồi chạm vào ô. Chạm vào thẻ đã đặt để lấy ra.</div><div class="dbank">${it[3].map((o, k) => `<button type="button" class="dtile" data-i="${k}" data-v="${esc(o)}">${esc(o)}</button>`).join('')}</div>`
          : `<div class="obtns">${it[3].map(o => `<button type="button" class="obtn" data-v="${esc(o)}">${esc(o)}</button>`).join('')}</div>`;
        // Phần tử thứ 5 (nếu có) là hình vẽ SVG của câu (nội dung do mình soạn, không phải người dùng nhập).
        const pic = typeof it[4] === 'string' && it[4] ? `<div class="qpic">${it[4]}</div>` : '';
        let txt = esc(it[0]).replace(/\n/g, '<br>').replace('{}', inp);
        if (drag) txt = txt.replace(/\[\[(\d+)\]\]/g, (_, k) => `<span class="dslot" data-k="${k - 1}"><i>[${k}]</i></span>`);
        body += `<div class="q" id="q${sec.id}_${i}"${multi ? ' data-multi="1"' : ''}${drag ? ' data-drag="1"' : ''}><span class="n">${i + 1}.</span>${txt}${multi ? '<div class="obo-multi">Chọn tất cả đáp án đúng (có thể chọn nhiều ô).</div>' : ''}${pic}${btns}<div class="fb"></div></div>`;
      });
    } else if (sec.type === 'choice') {
      sec.items.forEach((it, i) => {
        const o = `<span class="opts">${it[1].map(x => `<label><input type="radio" name="a${sec.id}_${i}" value="${esc(x)}"><span>${esc(x)}</span></label>`).join('')}</span>`;
        body += `<div class="q" id="q${sec.id}_${i}"><span class="n">${i + 1}.</span>${esc(it[0]).replace('{}', o)}<div class="fb"></div></div>`;
      });
    } else if (sec.type === 'rewrite') {
      sec.items.forEach((it, i) => {
        body += `<div class="q" id="q${sec.id}_${i}"><span class="n">${i + 1}.</span>${esc(it[0])}
        <input type="text" class="wide" id="a${sec.id}_${i}" autocomplete="off" spellcheck="false" placeholder="Viết lại câu đúng..." style="margin-top:6px"><div class="fb"></div></div>`;
      });
    } else if (sec.type === 'para') {
      let k = 0;
      const t = esc(sec.text).replace(/\{\}/g, () => { const n = k++; return `<b>(${n + 1})</b> ${inputHtml(`a${sec.id}_${n}`)}`; });
      body += `<div class="email${sec.lines ? ' lines' : ''}"><b>${esc(sec.head || '')}</b><br>${t}<br><i style="display:block;text-align:right">${esc(sec.tail || '')}</i></div><div class="fb-list" id="fbp${sec.id}"></div>`;
    } else if (sec.type === 'writing') {
      const I = sec.ideas, fmtI = x => `<b>${esc(x[0])}:</b> ${esc(x[1])}`;
      body += `<div class="pair"><div>${I.slice(0, Math.ceil(I.length / 2)).map(fmtI).join('<br>')}</div><div>${I.slice(Math.ceil(I.length / 2)).map(fmtI).join('<br>')}</div></div>
      <p class="vi">${esc(sec.hint || '')}</p>
      <textarea id="w_text" placeholder="Write here..."></textarea>
      <div class="counter" id="w_count">0 words</div>
      <div class="aibox"><b>Nhờ AI chấm bài viết</b><br><span class="vi">Bấm nút để sao chép bài viết kèm yêu cầu chấm, rồi dán vào Claude. AI sẽ cho điểm, chỉ lỗi và viết lại bài đúng.</span><br>
        <button type="button" id="aiBtn">Chấm bằng AI</button><div class="aimsg" id="aiMsg"></div>
        <textarea id="aiPrompt" readonly style="display:none"></textarea></div>
      <p><b>Tự kiểm tra:</b> con đã viết đủ ${I.length} ý chưa? (mỗi ý đúng được 1 điểm)</p>
      ${I.map((x, n) => `<label class="chk"><input type="checkbox" id="w_c${n + 1}"> ${esc(x[0])} (${esc(x[2] || '')})</label>`).join('')}
      <p style="margin-top:10px"><b>Phụ huynh chấm ngữ pháp</b> (${esc(sec.grammarNote || 'ngữ pháp đúng')}): <select id="w_g" class="parent-only"><option value="0">0 điểm</option><option value="1">1 điểm</option><option value="2">2 điểm</option></select>
      <span class="vi" id="w_gnote"></span></p>
      <div class="fb-list" id="fbw"></div>
      <div class="sample"><b>Ví dụ tham khảo:</b> ${esc(sec.sample || '')}</div>`;
    }
    // sec.star: câu "Ngôi sao hi vọng" như đề FMO. Con được chọn hoặc bỏ. Đã chọn thì đúng được cộng điểm,
    // sai hoặc bỏ trống bị trừ đúng số điểm đó; không chọn thì không cộng, không trừ. Chỉ chọn rồi mới thấy đề.
    if (sec.star) body = `<div class="star-ask"><button type="button" class="star-btn">⭐ Con chọn Ngôi sao hi vọng</button>
      <p class="vi">Đúng: cộng ${sec.pts} điểm. Sai hoặc bỏ trống: trừ ${sec.pts} điểm. Không chọn: không cộng, không trừ. Bấm chọn rồi thì không đổi lại được.</p></div>
      <input type="text" class="obo-hidden" id="star${sec.id}" tabindex="-1" aria-hidden="true"><div class="star-body">${body}</div>`;
    wrap.insertAdjacentHTML('beforeend',
      `<section class="sec${sec.group ? ' grp' : ''}" id="sec${sec.id}"><div class="sec-h"><b>${no}. ${esc(sec.title)}</b><small>${esc(sec.vi)} · ${maxOf(sec)} điểm${sec.time ? ` · ~${sec.time} phút` : ''}</small></div>
    <div class="sec-b">${body}</div><div class="secscore" id="ss${sec.id}"></div></section>`);
  });
  prettyFrac(wrap);

  /* ---------- Nối dây ---------- */
  function mInit(sec) {
    const box = $('#m' + sec.id), svg = box.querySelector('svg'); const conn = MATCH[sec.id] = {}; let drag = null, sel = null;
    const NS = 'http://www.w3.org/2000/svg';
    const rowOf = (side, i) => box.querySelector(`.mrow[data-side="${side}"][data-i="${i}"]`);
    const ans = i => sec.items[i][1].charCodeAt(0) - 65;
    function ctr(el) { const r = el.querySelector('.dot').getBoundingClientRect(), b = box.getBoundingClientRect(); return [r.left + r.width / 2 - b.left, r.top + r.height / 2 - b.top]; }
    function ln(a, b, color, dash) {
      const l = document.createElementNS(NS, 'line'); l.setAttribute('x1', a[0]); l.setAttribute('y1', a[1]); l.setAttribute('x2', b[0]); l.setAttribute('y2', b[1]);
      l.style.stroke = color; if (dash) l.setAttribute('stroke-dasharray', '2 9'); svg.appendChild(l);
    }
    function draw() {
      if (!box.isConnected) return;
      svg.innerHTML = ''; box.querySelectorAll('.mrow').forEach(r => r.classList.remove('linked', 'ok', 'bad'));
      Object.entries(conn).forEach(([i, j]) => {
        const L = rowOf('L', i), R = rowOf('R', j); if (!L || !R) return;
        let color = 'var(--accent)';
        if (graded) {
          const ok = +j === ans(i); color = ok ? 'var(--ok)' : 'var(--bad)'; L.classList.add(ok ? 'ok' : 'bad'); R.classList.add(ok ? 'ok' : 'bad');
          if (!ok) ln(ctr(L), ctr(rowOf('R', ans(i))), 'var(--ok)', true);
        } else { L.classList.add('linked'); R.classList.add('linked'); }
        ln(ctr(L), ctr(R), color);
      });
      if (graded) sec.items.forEach((it, i) => { if (conn[i] === undefined) { const L = rowOf('L', i); L.classList.add('bad'); ln(ctr(L), ctr(rowOf('R', ans(i))), 'var(--ok)', true); } });
      if (drag && drag.pos) ln(ctr(drag.row), drag.pos, 'var(--accent)', true);
      box.querySelectorAll('.mrow').forEach(r => r.classList.toggle('sel', r === sel));
    }
    MDRAW.push(draw); sec._draw = draw; sec._conn = conn;
    function connect(a, b) {
      const L = a.dataset.side === 'L' ? a : b, R = a.dataset.side === 'L' ? b : a; const i = L.dataset.i, j = +R.dataset.i;
      Object.keys(conn).forEach(k => { if (k === i || conn[k] === j) delete conn[k]; }); conn[i] = j; sel = null; draw(); changed();
    }
    box.addEventListener('pointerdown', e => {
      if (submitted) return; const row = e.target.closest('.mrow'); if (!row) return;
      drag = { row, start: [e.clientX, e.clientY], pos: null, moved: false }; box.setPointerCapture(e.pointerId); e.preventDefault();
    });
    box.addEventListener('pointermove', e => {
      if (!drag) return; const b = box.getBoundingClientRect();
      if (Math.hypot(e.clientX - drag.start[0], e.clientY - drag.start[1]) > 6) drag.moved = true;
      if (drag.moved) { drag.pos = [e.clientX - b.left, e.clientY - b.top]; draw(); }
    });
    box.addEventListener('pointerup', e => {
      if (!drag) return; const d = drag; drag = null; const el = document.elementFromPoint(e.clientX, e.clientY); const t = el && el.closest && el.closest('.mrow');
      if (d.moved) { if (t && box.contains(t) && t.dataset.side !== d.row.dataset.side) connect(d.row, t); else draw(); }
      else { if (sel && sel !== d.row && sel.dataset.side !== d.row.dataset.side) connect(sel, d.row); else { sel = (sel === d.row) ? null : d.row; draw(); } }
    });
    box.addEventListener('pointercancel', () => { drag = null; draw(); });
  }
  const starOn = sec => !sec.star || $('#star' + sec.id).value === '1';
  function syncStar() { SECTIONS.filter(s => s.star).forEach(s => $('#sec' + s.id).classList.toggle('star-off', !starOn(s))); }
  root.addEventListener('click', e => {
    const b = e.target.closest('.star-btn'); if (!b || submitted) return;
    b.closest('.sec').querySelector('input[id^=star]').value = '1'; syncStar(); changed();
  });
  SECTIONS.filter(s => s.type === 'match').forEach(mInit);
  const redraw = () => MDRAW.forEach(f => f());
  window.addEventListener('resize', redraw);

  /* ---------- Chấm điểm (+ ghi kết quả từng câu) ---------- */
  function mark(el, ok, msg) { el.classList.remove('ok', 'bad'); el.classList.add(ok ? 'ok' : 'bad'); el.querySelector('.fb').textContent = msg; }
  // Lời giải từng bước (phần tử thứ 3 của câu fill): hiện sau khi nộp, tự mở nếu con làm sai.
  function showSol(el, sol, ok) {
    const old = el.querySelector('.sol'); if (old) old.remove();
    if (!sol) return;
    const d = document.createElement('details'); d.className = 'sol'; if (!ok) d.open = true;
    d.innerHTML = `<summary>Xem cách giải</summary>${stepsHtml(Array.isArray(sol) ? sol : [sol])}`;
    el.appendChild(d);
  }

  // Câu có ô lựa chọn chấm đúng từng chữ (phân biệt chữ hoa, thường: có đề hỏi cách viết hoa); câu gõ thì chấm như cũ.
  const SEP = ' | ';
  const picked = v => (v || '').split(SEP).filter(Boolean);
  function fillOk(it, raw) {
    if (Array.isArray(it[3]) && it[3].length) return it[1].includes((raw || '').trim());
    return it[1].map(norm).includes(norm(raw));
  }
  function shownAns(it) {
    const parts = String(it[1][0]).split(SEP);
    if (it[5] === 'drag' && parts.length > 1) return parts.map((p, k) => `[${k + 1}] ${p}`).join(' · ');
    return parts.join('; ');
  }
  // Câu có ô lựa chọn: tô xanh ô đúng, tô đỏ ô con chọn sai.
  function paintOpts(q, it, raw) {
    if (!Array.isArray(it[3])) return;
    if (it[5] === 'drag') {
      const good = String(it[1][0]).split(SEP);
      q.querySelectorAll('.dslot').forEach(s => {
        const v = s.querySelector('.dtile')?.dataset.v;
        s.classList.toggle('right', v === good[+s.dataset.k]);
        s.classList.toggle('wrong', v !== good[+s.dataset.k]);
      });
      return;
    }
    const multi = it[5] === 'multi';
    const good = multi ? picked(it[1][0]) : it[1], mine = multi ? picked(raw) : [raw];
    q.querySelectorAll('.obtn').forEach(b => {
      b.classList.toggle('right', good.includes(b.dataset.v));
      b.classList.toggle('wrong', mine.includes(b.dataset.v) && !good.includes(b.dataset.v));
    });
  }
  function syncOpts() {
    $$('.q').forEach(q => {
      const inp = q.querySelector('input.obo-hidden'); if (!inp) return;
      const m = q.dataset.multi ? picked(inp.value) : [inp.value];
      q.querySelectorAll('.obtn').forEach(b => b.classList.toggle('sel', m.includes(b.dataset.v)));
      if (q.dataset.drag && inp.value && inp.value !== dragVal(q)) {
        // Khôi phục bài làm đã lưu: đặt lại từng thẻ vào ô của nó.
        q.querySelectorAll('.dslot .dtile').forEach(t => q.querySelector('.dbank').appendChild(t));
        inp.value.split(SEP).forEach((v, k) => {
          const t = [...q.querySelectorAll('.dbank .dtile')].find(x => x.dataset.v === v), s = q.querySelector(`.dslot[data-k="${k}"]`);
          if (t && s) s.appendChild(t);
        });
        dragTidy(q);
      }
    });
  }

  /* ---------- Câu kéo thả ---------- */
  function dragVal(q) {
    const v = [...q.querySelectorAll('.dslot')].map(s => s.querySelector('.dtile')?.dataset.v || '');
    return v.every(Boolean) ? v.join(SEP) : '';
  }
  function dragTidy(q) {
    const bank = q.querySelector('.dbank');
    [...bank.children].sort((a, b) => a.dataset.i - b.dataset.i).forEach(x => bank.appendChild(x));
    q.querySelectorAll('.dslot').forEach(s => s.classList.toggle('full', !!s.querySelector('.dtile')));
  }
  function dragPut(q, tile, slot) {
    const bank = q.querySelector('.dbank');
    if (slot) { const old = slot.querySelector('.dtile'); if (old && old !== tile) bank.appendChild(old); slot.appendChild(tile); }
    else bank.appendChild(tile);
    q.querySelectorAll('.dslot.on').forEach(s => s.classList.remove('on'));
    dragTidy(q);
    q.querySelector('input.obo-hidden').value = dragVal(q); changed(); oboReady();
  }
  const dragLocked = q => submitted || q.querySelector('input.obo-hidden').disabled;
  let dragNoClick = false;
  root.addEventListener('click', e => {
    if (dragNoClick) { dragNoClick = false; return; }
    const t = e.target.closest('.dtile, .dslot'); if (!t) return;
    const q = t.closest('.q'); if (!q || !q.dataset.drag || dragLocked(q)) return;
    if (t.classList.contains('dtile')) {
      if (t.closest('.dslot')) return dragPut(q, t, null);
      const slots = [...q.querySelectorAll('.dslot')];
      const to = q.querySelector('.dslot.on') || slots.find(s => !s.querySelector('.dtile'));
      if (to) dragPut(q, t, to);
    } else {
      const was = t.classList.contains('on');
      q.querySelectorAll('.dslot.on').forEach(s => s.classList.remove('on'));
      if (!was) t.classList.add('on');
    }
  });
  // Kéo bằng chuột hoặc ngón tay (pointer events chạy được cả trên iPad).
  root.addEventListener('pointerdown', e => {
    const tile = e.target.closest('.dtile'); if (!tile || tile.disabled) return;
    const q = tile.closest('.q'); if (!q || dragLocked(q)) return;
    if (e.pointerType === 'mouse') e.preventDefault(); // không bôi đen chữ khi kéo chuột
    const x0 = e.clientX, y0 = e.clientY; let ghost = null;
    const move = ev => {
      if (!ghost) {
        if (Math.hypot(ev.clientX - x0, ev.clientY - y0) < 6) return;
        ghost = tile.cloneNode(true); ghost.classList.add('dghost'); document.body.appendChild(ghost);
        tile.classList.add('dragging');
      }
      ev.preventDefault();
      ghost.style.left = ev.clientX - ghost.offsetWidth / 2 + 'px'; ghost.style.top = ev.clientY - ghost.offsetHeight / 2 + 'px';
    };
    const up = ev => {
      document.removeEventListener('pointermove', move); document.removeEventListener('pointerup', up); document.removeEventListener('pointercancel', up);
      if (!ghost) return;
      ghost.remove(); tile.classList.remove('dragging'); dragNoClick = true; setTimeout(() => { dragNoClick = false; }, 0);
      const el = document.elementFromPoint(ev.clientX, ev.clientY);
      const slot = el && el.closest('.dslot');
      if (slot && q.contains(slot)) dragPut(q, tile, slot);
      else if (el && el.closest('.dbank') && q.contains(el)) dragPut(q, tile, null);
    };
    document.addEventListener('pointermove', move, { passive: false }); document.addEventListener('pointerup', up); document.addEventListener('pointercancel', up);
  });

  root.addEventListener('click', e => {
    const b = e.target.closest('.obtn'); if (!b || b.disabled || submitted) return;
    const q = b.closest('.q'), inp = q.querySelector('input.obo-hidden');
    if (q.dataset.multi) {
      const on = new Set(picked(inp.value));
      if (on.has(b.dataset.v)) on.delete(b.dataset.v); else on.add(b.dataset.v);
      inp.value = [...q.querySelectorAll('.obtn')].map(x => x.dataset.v).filter(v => on.has(v)).join(SEP);
    } else inp.value = b.dataset.v;
    syncOpts(); changed(); oboReady();
  });

  function grade() {
    const per = {}, items = [];
    const rec = (sec, i, o) => {
      const src = sec._src;
      items.push({
        exam_id: src ? src.exam_id : exam.id, section_id: src ? src.section_id : sec.id, item_idx: src ? src.idx[i] : i,
        section_title: sec.title, skills: (sec.itemSkills && sec.itemSkills[src ? src.idx[i] : i]) || sec.skills || [],
        ...o,
      });
    };
    graded = true;
    SECTIONS.forEach(sec => {
      let got = 0;
      if (sec.type === 'match') {
        const bad = [];
        sec.items.forEach((it, i) => {
          const a = it[1].charCodeAt(0) - 65, c = sec._conn[i]; const ok = c === a;
          if (ok) got += sec.pts; else bad.push(`${it[0]} ↔ ${sec.options[a].slice(3)}`);
          rec(sec, i, { correct: ok, points: ok ? sec.pts : 0, max_points: sec.pts, prompt: it[0], given: c === undefined ? '' : sec.options[c], expected: sec.options[a] });
        });
        sec._draw(); $('#fbm' + sec.id).innerHTML = bad.length ? `<p style="color:var(--bad)">Nối đúng là: ${esc(bad.join(' · '))} (nét đứt xanh là đáp án)</p>` : `<p style="color:var(--ok)">Đúng hết rồi!</p>`;
      } else if (sec.type === 'fill') {
        sec.items.forEach((it, i) => {
          const raw = $('#a' + sec.id + '_' + i).value; const ok = fillOk(it, raw);
          if (sec.star && !starOn(sec)) {
            const q = $('#q' + sec.id + '_' + i);
            q.classList.remove('ok', 'bad'); q.querySelector('.fb').textContent = `Con không chọn câu này nên không cộng, không trừ điểm. Đáp án: ${shownAns(it)}`; showSol(q, it[2], false);
            return;
          }
          if (sec.star && !ok) got -= sec.pts; // điểm kỹ năng vẫn ghi 0, chỉ tổng điểm bị trừ
          if (ok) got += sec.pts; mark($('#q' + sec.id + '_' + i), ok, ok ? 'Đúng rồi!' : `Đáp án: ${shownAns(it)}`); showSol($('#q' + sec.id + '_' + i), it[2], ok);
          paintOpts($('#q' + sec.id + '_' + i), it, raw);
          rec(sec, i, { correct: ok, points: ok ? sec.pts : 0, max_points: sec.pts, prompt: it[0], given: raw, expected: it[1][0] });
        });
      } else if (sec.type === 'choice') {
        sec.items.forEach((it, i) => {
          const r = root.querySelector(`input[name="a${sec.id}_${i}"]:checked`); const ok = !!(r && r.value === it[2]);
          if (ok) got += sec.pts; mark($('#q' + sec.id + '_' + i), ok, ok ? 'Đúng rồi!' : `Đáp án: ${it[2]}`);
          rec(sec, i, { correct: ok, points: ok ? sec.pts : 0, max_points: sec.pts, prompt: it[0], given: r ? r.value : '', expected: it[2] });
        });
      } else if (sec.type === 'rewrite') {
        sec.items.forEach((it, i) => {
          const raw = $('#a' + sec.id + '_' + i).value; const exact = normSent(raw) === normSent(it[1]);
          const words = norm(raw).replace(/[.,!?]/g, ' ').split(' ');
          const partial = !exact && words.includes(it[2]);
          const pts = exact ? sec.pts : (partial ? 1 : 0); got += pts;
          mark($('#q' + sec.id + '_' + i), exact, exact ? 'Đúng rồi!' : `${partial ? 'Gần đúng (1 điểm). ' : ''}Đáp án: ${it[1]}`);
          rec(sec, i, { correct: exact, points: pts, max_points: sec.pts, prompt: it[0], given: raw, expected: it[1] });
        });
      } else if (sec.type === 'para') {
        const lines = []; const parts = sec.text.split('{}');
        sec.answers.forEach((a, i) => {
          const inp = $('#a' + sec.id + '_' + i); const ok = a.map(norm).includes(norm(inp.value));
          if (ok) got += sec.pts; inp.style.borderColor = ok ? 'var(--ok)' : 'var(--bad)'; if (!ok) lines.push(`(${i + 1}) ${a[0]}`);
          const ctx = (parts[i].slice(-40) + ' ___ ' + parts[i + 1].slice(0, 30)).replace(/\s+/g, ' ').trim();
          rec(sec, i, { correct: ok, points: ok ? sec.pts : 0, max_points: sec.pts, prompt: `(${i + 1}) …${ctx}…`, given: inp.value, expected: a[0] });
        });
        $('#fbp' + sec.id).innerHTML = lines.length ? `<p style="color:var(--bad)">Đáp án các chỗ sai: ${esc(lines.join(' · '))}</p>` : `<p style="color:var(--ok)">Đúng hết rồi!</p>`;
      } else if (sec.type === 'writing') {
        const txt = $('#w_text').value.trim(); const words = countWords(txt);
        const fb = []; let s = 0;
        const c = sec.ideas.filter((_, n) => $('#w_c' + (n + 1)).checked).length; s += c; fb.push(`Đủ ý: ${c}/${sec.ideas.length} điểm`);
        if (words >= sec.minWords) { s += 2; fb.push(`Số từ: ${words} (đạt, +2 điểm)`); } else fb.push(`Số từ: ${words} (cần từ ${sec.minWords}, +0 điểm)`);
        const sents = txt.split(/(?<=[.!?])\s+/).filter(Boolean);
        const okFmt = txt && /[.!?]$/.test(txt) && sents.every(x => /^[A-Z]/.test(x));
        if (okFmt) { s += 2; fb.push('Viết hoa đầu câu và dấu chấm cuối câu: +2 điểm'); } else fb.push('Chưa đủ: mỗi câu phải viết hoa chữ đầu và kết thúc bằng dấu chấm (+0 điểm)');
        const g = +$('#w_g').value; s += g; fb.push(`Ngữ pháp (phụ huynh chấm): ${g}/2 điểm`);
        got = s; $('#fbw').innerHTML = '<ul>' + fb.map(x => `<li>${esc(x)}</li>`).join('') + '</ul>';
        const mx = maxOf(sec);
        rec(sec, 0, { correct: s >= mx * 0.7, points: s, max_points: mx, prompt: sec.task, given: txt, expected: sec.sample || '' });
      }
      per[sec.id] = got;
      const mx = maxOf(sec); const el = $('#ss' + sec.id); el.textContent = sec.star && !starOn(sec) ? 'Không chọn Ngôi sao: 0 điểm' : `Điểm phần này: ${got} / ${mx}`;
      el.style.color = got === mx ? 'var(--ok)' : (got >= mx * 0.6 ? 'var(--warn)' : 'var(--bad)');
      $('#sec' + sec.id).classList.add('done');
    });
    const total = SECTIONS.reduce((a, s) => a + per[s.id], 0);
    return { per, items, total, max: MAX };
  }

  function showResult(r) {
    const pct = r.max ? r.total / r.max : 0;
    $('#total').textContent = `${r.total} / ${r.max}`;
    $('#msg').textContent = pct >= .9 ? 'Rất tốt! Con làm xuất sắc 🎉' : pct >= .75 ? 'Tốt! Xem lại các câu sai rồi làm lại nhé.' : pct >= .6 ? 'Khá ổn. Cần ôn lại các phần mất điểm bên dưới.' : 'Cần ôn thêm. Học lại các phần mất điểm rồi làm lại nhé.';
    $('#breakdown').innerHTML = SECTIONS.map((s, i) => `<tr><td>${i + 1}. ${esc(s.title)}</td><td><b>${r.per[s.id]} / ${maxOf(s)}</b></td></tr>`).join('');
    const weak = SECTIONS.map((s, i) => [s, i]).filter(([s]) => starOn(s) && r.per[s.id] < maxOf(s) * 0.7).map(([s, i]) => `${i + 1}. ${s.title}`);
    $('#review').textContent = weak.length ? 'Cần ôn lại: ' + weak.join(' · ') : '';
    $('#result').classList.add('show');
  }

  function lockInputs() {
    $$('input,textarea,select,button.obtn,button.dtile,button.star-btn').forEach(e => { if (e.id === 'aiPrompt') return; if (opts.parentMode && e.id === 'w_g') return; e.disabled = true; });
    $('.exam').classList.add('locked');
    $('#submitBtn').style.display = 'none'; $('#submitTop').style.display = 'none';
  }

  function submit() {
    if (submitted) return; submitted = true; clearInterval(timerId);
    if (OBO) { clearTimeout(nextT); ctl.remove(); noEl.remove(); $('.exam').classList.remove('obo-run'); }
    const r = grade(); showResult(r); lockInputs(); redraw();
    $('#result').scrollIntoView({ behavior: 'smooth', block: 'start' });
    opts.onSubmit && opts.onSubmit({ ...r, state: state(), duration: elapsed });
  }

  /* ---------- Trạng thái ---------- */
  function fmt(s) { return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }
  function tick() {
    elapsed++;
    if (hasTimer) { left = Math.max(0, left - 1); $('#timer').textContent = fmt(left); $('#timer').classList.toggle('low', left < 300); }
    else $('#timer').textContent = fmt(elapsed);
    if (OBO && hasTimer && left === 0 && !submitted) { submit(); return; }
    if (elapsed % 20 === 0) changed();
  }
  function state() {
    const o = { left, elapsed, submitted, v: {}, m: MATCH };
    if (OBO) o.obo = { cur, res };
    $$('input[type=text],textarea,select').forEach(e => { if (e.id && e.id !== 'aiPrompt') o.v[e.id] = e.value; });
    $$('input[type=checkbox]').forEach(e => { if (e.id) o.v[e.id] = e.checked; });
    $$('input[type=radio]:checked').forEach(e => { o.v[e.name] = e.value; });
    return o;
  }
  function load(o) {
    if (!o) return;
    if (o.left) left = o.left; if (o.elapsed) elapsed = o.elapsed;
    Object.entries(o.m || {}).forEach(([id, c]) => { if (MATCH[id]) { Object.keys(MATCH[id]).forEach(k => delete MATCH[id][k]); Object.assign(MATCH[id], c); } });
    Object.entries(o.v || {}).forEach(([k, v]) => {
      const e = root.querySelector('#' + CSS.escape(k));
      if (e) { if (e.type === 'checkbox') e.checked = !!v; else e.value = v; }
      else { const r = root.querySelector(`input[name="${k}"][value="${CSS.escape(String(v))}"]`); if (r) r.checked = true; }
    });
  }
  function updateProgress() {
    let done = 0, total = 0;
    SECTIONS.forEach(sec => {
      if (sec.type === 'writing') { total++; if ($('#w_text').value.trim()) done++; return; }
      if (!starOn(sec)) return;
      const n = sec.type === 'para' ? sec.answers.length : sec.items.length;
      if (sec.type === 'match') { total += n; done += Object.keys(MATCH[sec.id] || {}).length; return; }
      for (let i = 0; i < n; i++) {
        total++;
        if (sec.type === 'choice') { if (root.querySelector(`input[name="a${sec.id}_${i}"]:checked`)) done++; }
        else if ($('#a' + sec.id + '_' + i).value.trim()) done++;
      }
    });
    $('#bar').style.width = (total ? 100 * done / total : 0) + '%';
  }
  const wc = () => { if ($('#w_count')) $('#w_count').textContent = countWords($('#w_text').value) + ' words'; };
  function changed() { if (submitted) return; updateProgress(); opts.onChange && opts.onChange(state()); }
  root.addEventListener('input', () => { wc(); changed(); oboReady(); });
  root.addEventListener('change', () => changed());
  const ask = () => { if (confirm('Con đã kiểm tra lại bài chưa? Nộp bài và chấm điểm nhé?')) submit(); };
  $('#submitBtn').onclick = ask; $('#submitTop').onclick = ask;

  if ($('#aiBtn')) $('#aiBtn').onclick = async () => {
    const txt = $('#w_text').value.trim(); if (txt.length < 10) { alert('Con viết bài xong rồi hãy bấm nhé!'); return; }
    const W = SECTIONS.find(s => s.type === 'writing'), n = W.ideas.length, G = exam.grade || 4;
    const prompt = `Bạn là cô giáo tiếng Anh thân thiện, chấm bài viết cho học sinh lớp ${G} người Việt (trình độ Grade ${G}).

Đề bài: "${W.task}"

Bài làm của con:
"""
${txt}
"""

Hãy chấm theo thang ${n + 6} điểm: đủ ${n} ý (${W.ideas.map(x => x[0]).join(', ')}; mỗi ý 1 điểm), từ ${W.minWords} từ trở lên (2 điểm), viết hoa đầu câu và có dấu chấm cuối câu (2 điểm), ngữ pháp đúng${W.grammarNote ? ', nhất là ' + W.grammarNote : ''} (2 điểm).

Trả lời bằng tiếng Việt đơn giản, câu ngắn, giọng khích lệ:
1) Điểm từng mục và tổng điểm /${n + 6}.
2) Liệt kê từng lỗi sai, ghi cách sửa và giải thích ngắn gọn dễ hiểu.
3) Viết lại bài cho đúng (giữ ý của con, dùng từ đơn giản).
4) Một lời khen và một lời khuyên để lần sau viết tốt hơn.`;
    const ta = $('#aiPrompt'); ta.value = prompt; ta.style.display = 'block';
    let ok = false; try { await navigator.clipboard.writeText(prompt); ok = true; } catch (e) { ta.select(); try { ok = document.execCommand('copy'); } catch (_) { } }
    $('#aiMsg').textContent = ok ? 'Đã sao chép! Trang Claude vừa mở, hãy dán rồi gửi nhé.' : 'Chưa tự sao chép được: hãy bôi đen khung bên dưới, copy rồi dán vào Claude.';
    window.open('https://claude.ai/new', '_blank', 'noopener');
  };

  // Phụ huynh chấm lại phần ngữ pháp sau khi con đã nộp
  if ($('#w_g')) {
    if (!opts.parentMode) $('#w_gnote').textContent = '(phụ huynh mở chế độ phụ huynh để chấm sau)';
    $('#w_g').addEventListener('change', () => {
      if (!submitted || !opts.parentMode) return;
      const r = grade(); showResult(r); opts.onRegrade && opts.onRegrade({ ...r, state: state() });
    });
  }

  /* ---------- Chế độ từng câu một (kiểu Violympic): exam.mode === 'oneByOne' ----------
     Mỗi lần hiện một câu, bấm Xác nhận là biết đúng/sai ngay, không quay lại câu trước.
     Hết câu cuối hoặc hết giờ thì tự nộp; lúc đó hiện cả đề kèm lời giải như chế độ thường.
     Phần có sec.group (bài nghe/bài đọc nhiều câu như đề gốc): cả phần hiện chung một trang, một nút Xác nhận.
     cur luôn là chỉ số câu đầu tiên của trang đang làm; res vẫn chấm từng câu. */
  const QS = [], res = {};
  let cur = 0, nextT = null, ctl = null, noEl = null;
  if (OBO) {
    SECTIONS.forEach(sec => { if (sec.type === 'fill') sec.items.forEach((it, i) => QS.push({ sec, i, it, el: $('#q' + sec.id + '_' + i), g: sec.group ? 'g' + sec.id : 'q' + QS.length })); });
    $('.exam').classList.add('obo');
    $('#timer').insertAdjacentHTML('afterend', '<div class="obo-cnt" id="oboCnt"></div>');
    ctl = document.createElement('div'); ctl.className = 'obo-ctl'; ctl.innerHTML = '<button type="button" class="obo-ok">Xác nhận</button>';
    ctl.firstChild.onclick = () => oboConfirm();
    noEl = document.createElement('div'); noEl.className = 'obo-no';
    root.addEventListener('keydown', e => { if (e.key === 'Enter' && !submitted && e.target.matches('.q.cur input')) { e.preventDefault(); oboConfirm(); } });
  }
  function oboAnswer(q) { return q.el.querySelector('input').value.trim(); }
  const grp = k => QS.map((_, j) => j).filter(j => QS[k] && QS[j].g === QS[k].g);
  function oboCount() {
    const v = Object.values(res), ok = v.filter(Boolean).length;
    $('#oboCnt').innerHTML = `${v.length}/${QS.length} <span class="c-ok">✔ ${ok}</span> <span class="c-bad">✘ ${v.length - ok}</span>`;
  }
  function oboBtn() {
    const b = ctl.firstChild, G = grp(cur), done = G.every(j => res[j] !== undefined), last = G[G.length - 1];
    b.textContent = done ? (last + 1 < QS.length ? 'Câu tiếp theo →' : 'Xem kết quả') : 'Xác nhận';
    b.disabled = !done && G.some(j => !oboAnswer(QS[j]));
  }
  function oboReady() { if (OBO && !submitted && QS[cur]) oboBtn(); }
  function oboMark(k) {
    const q = QS[k], ok = res[k];
    q.el.querySelectorAll('input,button.obtn,button.dtile').forEach(e => { e.disabled = true; });
    mark(q.el, ok, ok ? 'Đúng rồi đó! 🎉' : `Chưa đúng. Đáp án đúng: ${shownAns(q.it)}`);
    paintOpts(q.el, q.it, oboAnswer(q));
  }
  function oboShow(k) {
    const G = grp(k); cur = k = G[0]; const q = QS[k], z = QS[G[G.length - 1]];
    QS.forEach((x, j) => x.el.classList.toggle('cur', G.includes(j)));
    $$('.sec').forEach(s => s.classList.toggle('cur', s.contains(q.el)));
    if (G.length > 1) {
      noEl.innerHTML = `Câu ${k + 1} đến ${k + G.length} / ${QS.length}<span>Làm hết ${G.length} câu dưới đây rồi bấm Xác nhận một lần.</span>`;
      q.el.closest('.sec-b').prepend(noEl);
    } else { noEl.textContent = `Câu ${k + 1} / ${QS.length}`; q.el.prepend(noEl); }
    z.el.appendChild(ctl);
    oboBtn();
    if (G.length > 1) { const S = q.el.closest('.sec'), h = $('.ex-top').offsetHeight; window.scrollTo(0, S.getBoundingClientRect().top + window.scrollY - h - 8); }
    const inp = q.el.querySelector('input:not(.obo-hidden)'); if (inp && !inp.disabled && G.length === 1) inp.focus();
  }
  function oboConfirm() {
    if (submitted || !QS[cur]) return;
    const G = grp(cur);
    if (G.every(j => res[j] !== undefined)) return oboNext();
    if (G.some(j => !oboAnswer(QS[j]))) return;
    G.forEach(j => { res[j] = fillOk(QS[j].it, oboAnswer(QS[j])); oboMark(j); });
    oboCount(); oboBtn(); changed();
    // Trang một câu đúng thì tự sang câu sau; trang nhiều câu để con xem lại câu đúng/sai rồi tự bấm.
    const k = cur; if (G.length === 1 && res[k]) nextT = setTimeout(() => { if (cur === k && !submitted) oboNext(); }, 1200);
  }
  function oboNext() { clearTimeout(nextT); const G = grp(cur), n = G[G.length - 1] + 1; if (n < QS.length) oboShow(n); else submit(); }

  load(opts.state);
  syncOpts(); syncStar(); wc(); updateProgress();
  if (opts.state && opts.state.submitted || opts.readOnly) {
    submitted = true; const r = grade(); showResult(r); lockInputs();
    $('#timer').textContent = fmt(opts.state?.elapsed || 0);
    if (OBO) $('#oboCnt').remove();
  } else {
    $('#timer').textContent = hasTimer ? fmt(left) : fmt(elapsed);
    timerId = setInterval(tick, 1000);
    if (OBO) {
      $('.exam').classList.add('obo-run');
      const o = opts.state && opts.state.obo;
      if (o) { Object.assign(res, o.res || {}); Object.keys(res).forEach(k => { if (QS[k]) oboMark(+k); }); }
      oboCount(); oboShow(Math.min(o ? o.cur || 0 : 0, QS.length - 1));
    }
  }
  requestAnimationFrame(redraw); setTimeout(redraw, 120);
  root.__test = { SECTIONS, MATCH, submit, changed }; // dùng cho script tự kiểm tra (điền đáp án rồi nộp)

  return {
    state, submit,
    setSaveStatus(t) { const e = $('#exSave'); if (e) e.textContent = t; },
    destroy() { clearInterval(timerId); window.removeEventListener('resize', redraw); },
  };
}

function tipsHtml(tips) {
  if (!tips) return '';
  const body = tips.html.map(b => `<div class="tp">${b}</div>`).join('');
  return `<details class="tips"${tips.collapsed ? '' : ' open'}><summary>${esc(tips.title)}</summary>${body}</details>`;
}

/* Phân số: "3/4" -> phân số chồng, "1 3/4" -> hỗn số. */
function prettyFrac(root) {
  const fr = (n, d) => `<span class="fr"><span>${n}</span><span>${d}</span></span>`;
  const RE = /(\d+)\s(\d+)\/(\d+)|(\d+)\/(\d+)/g;
  const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: n =>
      (/\d\/\d/.test(n.nodeValue) && !n.parentElement.closest('svg,textarea,script,.vi,.fb,.fb-list')) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT
  });
  const nodes = []; while (tw.nextNode()) nodes.push(tw.currentNode);
  nodes.forEach(n => {
    const s = document.createElement('span');
    s.innerHTML = esc(n.nodeValue).replace(RE, (m, w, a, b, c, d) => w ? `<span class="mx">${w}${fr(a, b)}</span>` : fr(c, d));
    n.replaceWith(...s.childNodes);
  });
}

/* Dựng bài "Luyện lại câu sai" từ các câu đã sai.
   wrong: [{exam (json), section_id, item_idx}] -> exam json mới, mỗi phần nhớ nguồn (_src). */
export function buildPractice(title, wrong, maxItems = 20) {
  const bySec = new Map();
  for (const w of wrong) {
    const sec = w.exam.sections.find(s => s.id === w.section_id); if (!sec || sec.type === 'writing') continue;
    const key = w.exam.id + '#' + sec.id;
    if (!bySec.has(key)) bySec.set(key, { exam: w.exam, sec, idx: new Set() });
    bySec.get(key).idx.add(w.item_idx);
  }
  const sections = []; let n = 0, id = 1;
  for (const { exam, sec, idx } of bySec.values()) {
    if (n >= maxItems) break;
    let pick = [...idx].sort((a, b) => a - b);
    if (sec.type === 'para') {
      sections.push({ ...sec, id: id++, time: 0, _src: { exam_id: exam.id, section_id: sec.id, idx: sec.answers.map((_, i) => i) } });
      n += sec.answers.length; continue;
    }
    pick = pick.filter(i => i < sec.items.length).slice(0, maxItems - n); if (!pick.length) continue;
    sections.push({ ...sec, star: false, id: id++, time: 0, items: pick.map(i => sec.items[i]), _src: { exam_id: exam.id, section_id: sec.id, idx: pick } });
    n += pick.length;
  }
  return { id: 'practice', heading: title, subtitle: `${n} câu con từng làm sai. Làm lại thật cẩn thận nhé!`, minutes: 0, grade: 4, sections };
}
