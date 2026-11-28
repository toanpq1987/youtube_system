// Hiển thị tài liệu "Kiến thức chi tiết" từ file noi_dung_<mon>.json (cùng định dạng skill tong-hop-on-tap dùng để xuất Word).
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const bt = x => Array.isArray(x) ? `<b>${esc(x[0])}</b>${esc(x[1])}` : esc(x);

export const slug = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd')
  .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);

function block(b, base) {
  switch (b.type) {
    case 'heading': return `<h${Math.min(6, (b.level || 2) + 1)} id="${b._id}">${esc(b.text)}</h${Math.min(6, (b.level || 2) + 1)}>`;
    case 'paragraph': return `<p>${b.bold ? `<b>${esc(b.text)}</b>` : b.italic ? `<i>${esc(b.text)}</i>` : esc(b.text)}</p>`;
    case 'bullets': return `<ul>${b.items.map(i => `<li>${bt(i)}</li>`).join('')}</ul>`;
    case 'rich': return `<p>${b.parts.map(([t, bold]) => bold ? `<b>${esc(t)}</b>` : esc(t)).join('')}</p>`;
    case 'box': return `<div class="kt-box">${b.title ? `<div class="kt-box-t">${esc(b.title)}</div>` : ''}${b.lines.map(l => `<div>${bt(l)}</div>`).join('')}</div>`;
    case 'grid': return `<table class="kt-grid">${b.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table>`;
    case 'table': {
      const w = b.widths, sum = w ? w.reduce((a, x) => a + x, 0) : 0;
      const cols = w ? `<colgroup>${w.map(x => `<col style="width:${(100 * x / sum).toFixed(1)}%">`).join('')}</colgroup>` : '';
      return `<div class="kt-tw"><table class="kt-table">${cols}${b.header ? `<thead><tr>${b.header.map(h => `<th>${esc(h)}</th>`).join('')}</tr></thead>` : ''}<tbody>${b.rows.map(r => `<tr>${r.map(c => `<td>${bt(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
    }
    case 'image': return `<figure class="kt-img"><img src="${base}${esc(b.path)}" alt="" loading="lazy" style="max-width:min(100%,${(b.width_cm || 14) * 38}px)">${b.caption ? `<figcaption>${esc(b.caption)}</figcaption>` : ''}</figure>`;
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
    html += `<section class="kt-sec" data-sec="${i}"><h2 id="${id}">${esc(s.heading)}</h2>`;
    s.blocks.forEach((b, j) => {
      if (b.type === 'heading') { b._id = id + '--' + slug(b.text); toc.push({ id: b._id, text: b.text, level: 2 }); }
      html += block(b, base);
    });
    html += '</section>';
  });
  return { html, toc };
}
