// Hiển thị tài liệu "Kiến thức chi tiết" từ file noi_dung_<mon>.json (cùng định dạng skill tong-hop-on-tap dùng để xuất Word).
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const bt = x => Array.isArray(x) ? `<b>${esc(x[0])}</b>${esc(x[1])}` : esc(x);

export const slug = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);

// Các dòng lời giải -> "Bước 1:", "Bước 2:"…; dòng "Thử lại…" / "Cách 2…" giữ nhãn riêng, không đánh số.
const SPECIAL = /^(Thử lại|Cách \d+|Kiểm tra|Dễ sai|Nghĩa)\s*:?\s*/;
export function stepsHtml(lines) {
  let n = 0;
  return lines.map(l => {
    let t = Array.isArray(l) ? l.join('') : String(l);
    t = t.replace(/^(Giải|Lời giải|Cách giải)\s*:\s*/, '');
    const m = t.match(SPECIAL);
    if (m) return `<div class="ex-step ex-extra${m[1] === 'Dễ sai' ? ' ex-warn' : ''}"><span class="ex-n">${esc(m[1])}:</span> ${esc(t.slice(m[0].length))}</div>`;
    return `<div class="ex-step"><span class="ex-n">Bước ${++n}:</span> ${esc(t)}</div>`;
  }).join('');
}
// Hộp "Ví dụ" có dòng "Đề:" đầu và "Đáp số:" cuối -> tách rõ Đề / Cách giải / Đáp số cho bé dễ đọc.
function exampleBox(b) {
  const L = b.lines, isLab = (l, w) => Array.isArray(l) && l[0].trim().startsWith(w);
  if (!/^Ví dụ/.test(b.title || '') || !isLab(L[0], 'Đề')) return null;
  const last = L.length > 1 && isLab(L[L.length - 1], 'Đáp số') ? L[L.length - 1] : null;
  const mid = L.slice(1, last ? -1 : undefined);
  return `<div class="kt-box kt-ex"><div class="kt-box-t">${esc(b.title)}</div>
    <div class="ex-de"><span class="ex-lab">Đề:</span> ${esc(L[0][1])}</div>
    ${mid.length ? `<div class="ex-sol"><div class="ex-lab">Cách giải:</div>${stepsHtml(mid)}</div>` : ''}
    ${last ? `<div class="ex-ans"><span class="ex-lab">Đáp số:</span> ${esc(last[1])}</div>` : ''}</div>`;
}

function block(b, base) {
  switch (b.type) {
    case 'heading': return `<h${Math.min(6, (b.level || 2) + 1)} id="${b._id}">${esc(b.text)}</h${Math.min(6, (b.level || 2) + 1)}>`;
    case 'paragraph': return `<p>${b.bold ? `<b>${esc(b.text)}</b>` : b.italic ? `<i>${esc(b.text)}</i>` : esc(b.text)}</p>`;
    case 'bullets':
      // Có "examples" (cùng thứ tự với items): mỗi ý kèm ví dụ, chỉ hiện ở bản "Chi tiết + ví dụ".
      if (b.examples) return `<ul class="f-list">${b.items.map((i, k) => `<li>${bt(i)}${(b.examples[k] || []).map((e, n, arr) =>
        `<div class="f-ex">${exampleBox({ title: arr.length > 1 ? `Ví dụ ${n + 1}` : 'Ví dụ', lines: [['Đề: ', e.de], ...e.steps, ['Đáp số: ', e.ans]] })}</div>`).join('')}</li>`).join('')}</ul>`;
      return `<ul>${b.items.map(i => `<li>${bt(i)}</li>`).join('')}</ul>`;
    case 'rich': return `<p>${b.parts.map(([t, bold]) => bold ? `<b>${esc(t)}</b>` : esc(t)).join('')}</p>`;
    case 'box': return exampleBox(b) || `<div class="kt-box">${b.title ? `<div class="kt-box-t">${esc(b.title)}</div>` : ''}${b.lines.map(l => `<div>${bt(l)}</div>`).join('')}</div>`;
    case 'grid': return `<table class="kt-grid">${b.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>`;
    case 'table': {
      const w = b.widths, sum = w ? w.reduce((a, x) => a + x, 0) : 0;
      const cols = w ? `<colgroup>${w.map(x => `<col style="width:${(100 * x / sum).toFixed(1)}%">`).join('')}</colgroup>` : '';
      return `<div class="kt-tw"><table class="kt-table">${cols}${b.header ? `<thead><tr>${b.header.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>` : ''}<tbody>${b.rows.map(r => `<tr>${r.map(c => `<td>${bt(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
    }
    case 'image': return `<figure class="kt-img"><img src="${base}${esc(b.path)}" alt="" loading="lazy" style="max-width:min(100%,${(b.width_cm || 14) * 38}px)">${b.caption ? `<figcaption>${esc(b.caption)}</figcaption>` : ''}</figure>`;
    case 'audio': return `<div class="kt-audio"><div>${esc(b.label || '')}</div><audio controls preload="none" src="${base}${esc(b.src)}"></audio></div>`;
    default: return '';
  }
}

// doc: JSON; base: thư mục chứa ảnh (vd 'content/science/'). Trả về {html, toc}
export function renderDoc(doc, base) {
  const toc = []; let html = `<h1 class="kt-title">${esc(doc.title || '')}</h1>`;
  if (doc.subtitle) html += `<p class="kt-sub">${esc(doc.subtitle)}</p>`;
  if (doc.note) html += `<p class="kt-note">${esc(doc.note)}</p>`;
  doc.sections.forEach((s, i) => {
    const id = `k${i}-` + slug(s.heading);
    toc.push({ id, text: s.heading, level: 1 });
    const views = s.blocks.some(b => b.examples);
    html += `<section class="kt-sec${views ? ' has-views' : ''}" data-sec="${i}"><h2 id="${id}">${esc(s.heading)}</h2>`;
    if (views) html += `<div class="kt-views" data-sec="${i}"><div class="seg" role="group" aria-label="Chọn bản xem">
      <button type="button" data-view="gon"><i class="ti ti-list"></i> Bản cô đọng</button><button type="button" data-view="vd"><i class="ti ti-bulb"></i> Chi tiết + ví dụ</button></div>
      <button type="button" class="ghost sm" data-print-sec="${i}"><i class="ti ti-printer"></i> In / Tải PDF</button></div>`;
    s.blocks.forEach((b, j) => {
      if (b.type === 'heading') { b._id = id + '--' + slug(b.text); toc.push({ id: b._id, text: b.text, level: 2 }); }
      html += block(b, base);
    });
    html += '</section>';
  });
  return { html, toc };
}
