// Thống kê điểm mạnh / yếu từ attempts + answer_items. Hàm thuần, không gọi mạng.
const DAY = 864e5;
const pct = (a, b) => (b ? a / b : null);

export function skillName(id, defs) {
  if (defs && defs[id]) return defs[id].name;
  if (id.startsWith('sec:')) return id.slice(4);
  return id;
}

// Kỹ năng của một câu: ưu tiên trường skills trong đề, nếu chưa gắn thì dùng tên phần.
export const skillsOfItem = it => (it.skills && it.skills.length ? it.skills : ['sec:' + (it.section_title || 'Phần ' + it.section_id)]);

// Bài nộp mà mọi câu đều bỏ trống: nộp chỉ để xem đáp án, cách làm. Không tính vào thống kê.
const isBlank = v => v == null || String(v).trim() === '';
export function blankAttemptIds(items) {
  const has = new Map();
  for (const it of items) has.set(it.attempt_id, (has.get(it.attempt_id) || false) || !isBlank(it.given));
  return new Set([...has].filter(([, any]) => !any).map(([id]) => id));
}

export function subjectStats(attempts, items, defs, now = Date.now()) {
  const blank = blankAttemptIds(items);
  const nBlank = attempts.filter(a => blank.has(a.id) && a.status === 'submitted').length;
  attempts = attempts.filter(a => !blank.has(a.id));
  items = items.filter(it => !blank.has(it.attempt_id));
  const done = attempts.filter(a => a.status === 'submitted' && a.max_score > 0);
  const exams = done.filter(a => a.kind !== 'practice');
  const inRange = (a, from, to) => { const t = Date.parse(a.submitted_at); return t >= now - from * DAY && t < now - to * DAY; };
  const avg = arr => arr.length ? arr.reduce((s, a) => s + a.score / a.max_score, 0) / arr.length : null;
  const avg30 = avg(exams.filter(a => inRange(a, 30, 0)));
  const prev30 = avg(exams.filter(a => inRange(a, 60, 30)));
  const allAvg = avg(exams);
  const timeline = exams.slice().sort((a, b) => a.submitted_at.localeCompare(b.submitted_at))
    .map(a => ({ t: Date.parse(a.submitted_at), p: a.score / a.max_score, title: a.exam_title || a.exam_id }));

  // Theo kỹ năng
  const sorted = items.slice().sort((a, b) => (a.created_at || '').localeCompare(b.created_at || '') || a.id - b.id);
  const bySkill = new Map();
  for (const it of sorted) {
    for (const s of skillsOfItem(it)) {
      if (!bySkill.has(s)) bySkill.set(s, []);
      bySkill.get(s).push(it);
    }
  }
  const skills = [...bySkill.entries()].map(([id, arr]) => {
    const sum = (xs) => [xs.reduce((a, x) => a + +x.points, 0), xs.reduce((a, x) => a + +x.max_points, 0)];
    const [p, m] = sum(arr);
    // Mức hiện tại = 3 lần làm gần nhất có kỹ năng này; xu hướng = lần mới nhất so với các lần trước đó.
    const runs = []; for (const x of arr) { const last = runs[runs.length - 1]; if (last && last.id === x.attempt_id) last.xs.push(x); else runs.push({ id: x.attempt_id, xs: [x] }); }
    const recent = runs.slice(-3).flatMap(r => r.xs);
    const [rp, rm] = sum(recent);
    const now_ = pct(rp, rm);
    let trend = 0;
    if (runs.length >= 2) {
      const [lp, lm] = sum(runs[runs.length - 1].xs), [ep, em] = sum(runs.slice(-4, -1).flatMap(r => r.xs));
      const d = pct(lp, lm) - pct(ep, em); trend = d > 0.08 ? 1 : d < -0.08 ? -1 : 0;
    }
    // Từng câu (không lặp): kết quả mới nhất, số lần làm, số lần sai. Câu sai đứng trước.
    const qm = new Map();
    for (const x of arr) {
      const k = `${x.exam_id}#${x.section_id}#${x.item_idx}`;
      const q = qm.get(k) || { key: k, tries: 0, wrong: 0 };
      q.tries++; if (!x.correct) q.wrong++; q.last = x; qm.set(k, q);
    }
    const qs = [...qm.values()].sort((a, b) => (a.last.correct - b.last.correct) || (b.wrong - a.wrong) || (b.last.created_at || '').localeCompare(a.last.created_at || ''));
    return {
      id, name: skillName(id, defs), def: defs?.[id], n: qs.length, qs, overall: pct(p, m), level: now_, runs: runs.length,
      trend,
      lastWrong: arr.filter(x => !x.correct).slice(-3).reverse(),
    };
  }).sort((a, b) => a.level - b.level);

  // Câu sai: lấy kết quả mới nhất của từng câu
  const latest = new Map(), wrongCount = new Map();
  for (const it of sorted) {
    const k = `${it.exam_id}#${it.section_id}#${it.item_idx}`;
    latest.set(k, it);
    if (!it.correct) wrongCount.set(k, (wrongCount.get(k) || 0) + 1);
  }
  const wrongNow = [...latest.entries()].filter(([, it]) => !it.correct && it.max_points > 0)
    .map(([k, it]) => ({ ...it, key: k, times: wrongCount.get(k) || 1 }))
    .sort((a, b) => (b.created_at || '').localeCompare(a.created_at || ''));
  const fixed = [...latest.entries()].filter(([k, it]) => it.correct && wrongCount.get(k)).length;

  return { nBlank, avg30, prev30, allAvg, nAttempts: exams.length, nItems: items.length, timeline, skills, wrongNow, fixed };
}

export function streak(attempts, now = Date.now()) {
  const days = new Set(attempts.filter(a => a.submitted_at || a.updated_at).map(a => new Date(a.submitted_at || a.updated_at).toDateString()));
  let n = 0, d = new Date(now);
  if (!days.has(d.toDateString())) d = new Date(now - DAY);
  while (days.has(d.toDateString())) { n++; d = new Date(d.getTime() - DAY); }
  return n;
}

export const level = p => p == null ? 'none' : p >= 0.8 ? 'good' : p >= 0.6 ? 'mid' : 'weak';

// Đường điểm theo thời gian, SVG thuần (không cần thư viện).
export function lineChart(points, w = 640, h = 180) {
  if (points.length < 2) return '';
  const pad = 28, x0 = pad, x1 = w - 10, y0 = h - 22, y1 = 10;
  const X = i => x0 + (x1 - x0) * (points.length === 1 ? 0.5 : i / (points.length - 1));
  const Y = p => y0 - (y0 - y1) * p;
  const grid = [0.6, 0.8, 1].map(g => `<line x1="${x0}" x2="${x1}" y1="${Y(g)}" y2="${Y(g)}" class="cg"/><text x="${x0 - 6}" y="${Y(g) + 4}" class="cl" text-anchor="end">${g * 100}</text>`).join('');
  const path = points.map((p, i) => `${i ? 'L' : 'M'}${X(i).toFixed(1)},${Y(p.p).toFixed(1)}`).join('');
  const dots = points.map((p, i) => `<circle cx="${X(i)}" cy="${Y(p.p)}" r="4" class="cd"><title>${new Date(p.t).toLocaleDateString('vi-VN')} · ${p.title}: ${Math.round(p.p * 100)}%</title></circle>`).join('');
  return `<svg viewBox="0 0 ${w} ${h}" class="chart" role="img" aria-label="Điểm các lần làm đề theo thời gian">${grid}<path d="${path}" class="cp"/>${dots}</svg>`;
}
