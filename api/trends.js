// Vercel serverless function: gom tin bóng đá từ nhiều RSS ở phía server
// (trình duyệt không fetch RSS trực tiếp được vì CORS). Zero-config: chạy trên
// Node 18+ runtime của Vercel với global fetch, không cần dependency.

const FEEDS = [
  { name: "24h",       url: "https://cdn.24h.com.vn/upload/rss/bongda.rss",     lang: "vi" },
  { name: "Tuổi Trẻ",  url: "https://tuoitre.vn/rss/the-thao.rss",              lang: "vi" },
  { name: "BBC Sport", url: "https://feeds.bbci.co.uk/sport/football/rss.xml",  lang: "en" },
  { name: "Guardian",  url: "https://www.theguardian.com/football/rss",         lang: "en" },
  { name: "ESPN",      url: "https://www.espn.com/espn/rss/soccer/news",        lang: "en" },
];

async function fetchText(url) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), 8000);
  try {
    const r = await fetch(url, {
      headers: { "User-Agent": "Mozilla/5.0 (compatible; KSSTrendWatcher/1.0)" },
      signal: ctrl.signal,
    });
    if (!r.ok) throw new Error("HTTP " + r.status);
    return await r.text();
  } finally { clearTimeout(t); }
}

function stripCdata(s) { return s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1"); }
function decodeEntities(s) {
  return s
    .replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"')
    .replace(/&#0?39;|&apos;/g, "'")
    .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n))
    .replace(/&amp;/g, "&");
}
function stripHtml(s) { return s.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim(); }
function tag(block, name) {
  const m = block.match(new RegExp("<" + name + "[^>]*>([\\s\\S]*?)<\\/" + name + ">", "i"));
  return m ? decodeEntities(stripCdata(m[1])).trim() : "";
}
function parseFeed(xml, source, lang) {
  const out = [];
  const blocks = xml.match(/<item[\s\S]*?<\/item>/gi) || [];
  for (const b of blocks) {
    const title = tag(b, "title");
    if (!title) continue;
    let link = tag(b, "link");
    if (!link) { const hm = b.match(/href=['"]([^'"]+)['"]/); if (hm) link = hm[1]; }
    const pub = tag(b, "pubDate") || tag(b, "dc:date");
    const desc = stripHtml(tag(b, "description")).slice(0, 220);
    out.push({ title, link, source, lang, desc, ts: pub ? Date.parse(pub) : Date.now() });
  }
  return out;
}

module.exports = async (req, res) => {
  const results = await Promise.allSettled(FEEDS.map(async f => parseFeed(await fetchText(f.url), f.name, f.lang)));
  let items = [];
  const sources = {};
  results.forEach((r, i) => {
    sources[FEEDS[i].name] = r.status === "fulfilled" ? r.value.length : "lỗi";
    if (r.status === "fulfilled") items.push(...r.value);
  });
  // Bỏ trùng theo tiêu đề, bỏ mục không có mốc thời gian hợp lệ, xếp mới nhất trước
  const seen = new Set();
  items = items.filter(it => {
    if (isNaN(it.ts)) return false;
    const k = it.title.toLowerCase().slice(0, 60);
    if (seen.has(k)) return false;
    seen.add(k); return true;
  }).sort((a, b) => b.ts - a.ts).slice(0, 80);

  res.setHeader("Content-Type", "application/json; charset=utf-8");
  // Cache 30 phút ở edge để không gọi RSS mỗi lần mở trang
  res.setHeader("Cache-Control", "s-maxage=1800, stale-while-revalidate=3600");
  res.status(200).json({ items, sources, fetchedAt: Date.now() });
};

// Cho phép test cục bộ bằng Node
module.exports._internals = { parseFeed, decodeEntities, stripHtml, stripCdata };
