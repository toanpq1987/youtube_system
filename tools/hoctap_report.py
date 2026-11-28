# -*- coding: utf-8 -*-
"""Báo cáo kết quả học trên web hoctap cho Claude đọc (điểm mạnh/yếu theo kỹ năng, câu sai gần đây).

    python tools/hoctap_report.py                       # đọc Supabase (cần .env)
    python tools/hoctap_report.py --file backup.json    # đọc file sao lưu tải từ trang Phụ huynh
    python tools/hoctap_report.py --profile "An Chi" --subject english --days 30 --json

.env ở thư mục gốc repo (KHÔNG commit), gồm:
    SUPABASE_URL=https://xxxx.supabase.co
    SUPABASE_SERVICE_KEY=<khóa service_role>   # chỉ để ở máy này, bỏ qua RLS để đọc được dữ liệu
"""
import argparse
import datetime as dt
import json
import pathlib
import sys
import urllib.parse
import urllib.request
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent


def env():
    e = {}
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                e[k.strip()] = v.strip().strip('"')
    return e


def rest(table, params=None):
    e = env()
    url, key = e.get("SUPABASE_URL"), e.get("SUPABASE_SERVICE_KEY")
    if not url or not key:
        sys.exit("Thiếu SUPABASE_URL / SUPABASE_SERVICE_KEY trong .env (hoặc dùng --file).")
    out, start = [], 0
    while True:
        q = urllib.parse.urlencode({"select": "*", **(params or {})})
        req = urllib.request.Request(f"{url}/rest/v1/{table}?{q}", headers={
            "apikey": key, "Authorization": f"Bearer {key}", "Range-Unit": "items", "Range": f"{start}-{start + 999}"})
        rows = json.loads(urllib.request.urlopen(req, timeout=30).read())
        out += rows
        if len(rows) < 1000:
            return out
        start += 1000


def load(args):
    if args.file:
        d = json.loads(pathlib.Path(args.file).read_text(encoding="utf-8"))
        return d["profiles"], d["attempts"], d["answer_items"], d.get("notes", [])
    return rest("profiles"), rest("attempts", {"status": "eq.submitted"}), rest("answer_items", {"order": "id"}), rest("notes")


def skill_defs(subject):
    p = ROOT / "hoctap" / "skills" / f"{subject}.json"
    return json.loads(p.read_text(encoding="utf-8")).get("defs", {}) if p.exists() else {}


def skills_of(it):
    return it.get("skills") or ["sec:" + (it.get("section_title") or f"Phần {it['section_id']}")]


def pct(a, b):
    return round(100 * a / b) if b else None


def analyse(atts, items, defs):
    items = sorted(items, key=lambda x: (x.get("created_at") or "", x.get("id") or 0))
    by = defaultdict(list)
    for it in items:
        for s in skills_of(it):
            by[s].append(it)
    skills = []
    for sid, arr in by.items():
        runs = []
        for x in arr:
            if runs and runs[-1][0] == x["attempt_id"]:
                runs[-1][1].append(x)
            else:
                runs.append((x["attempt_id"], [x]))
        rec = [x for _, xs in runs[-3:] for x in xs]
        lvl = pct(sum(float(x["points"]) for x in rec), sum(float(x["max_points"]) for x in rec))
        allp = pct(sum(float(x["points"]) for x in arr), sum(float(x["max_points"]) for x in arr))
        first = pct(sum(float(x["points"]) for x in runs[0][1]), sum(float(x["max_points"]) for x in runs[0][1]))
        d = defs.get(sid, {})
        skills.append({"id": sid, "name": d.get("name", sid.replace("sec:", "")), "loi": d.get("loi", []), "level": lvl, "overall": allp,
                       "first_attempt": first, "attempts": len(runs), "n": len(arr)})
    skills.sort(key=lambda s: (s["level"] if s["level"] is not None else 999))
    latest, wrong_times = {}, defaultdict(int)
    for it in items:
        k = (it["exam_id"], it["section_id"], it["item_idx"])
        latest[k] = it
        if not it.get("correct"):
            wrong_times[k] += 1
    wrong = [dict(it, times=wrong_times[k]) for k, it in latest.items() if not it.get("correct") and float(it["max_points"]) > 0]
    wrong.sort(key=lambda x: x.get("created_at") or "", reverse=True)
    fixed = sum(1 for k, it in latest.items() if it.get("correct") and wrong_times[k])
    exams = sorted([a for a in atts if a.get("kind") != "practice" and a.get("max_score")], key=lambda a: a.get("submitted_at") or "")
    return skills, wrong, fixed, exams


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file")
    ap.add_argument("--profile")
    ap.add_argument("--subject")
    ap.add_argument("--days", type=int, default=0, help="chỉ tính dữ liệu N ngày gần đây (0 = tất cả)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    profiles, atts, items, notes = load(args)
    if args.days:
        since = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days)).isoformat()
        atts = [a for a in atts if (a.get("submitted_at") or "") >= since]
        items = [i for i in items if (i.get("created_at") or "") >= since]
    result = []
    for p in profiles:
        if args.profile and args.profile.lower() not in p["name"].lower():
            continue
        pa = [a for a in atts if a["profile_id"] == p["id"] and a.get("status") == "submitted"]
        pi = [i for i in items if i["profile_id"] == p["id"]]
        subjects = sorted({a["subject"] for a in pa} | {i["subject"] for i in pi})
        for s in subjects:
            if args.subject and s != args.subject:
                continue
            skills, wrong, fixed, exams = analyse([a for a in pa if a["subject"] == s], [i for i in pi if i["subject"] == s], skill_defs(s))
            result.append({"profile": p["name"], "profile_id": p["id"], "subject": s, "skills": skills, "wrong": wrong, "fixed": fixed,
                           "exams": [{"exam": a.get("exam_title") or a["exam_id"], "date": (a.get("submitted_at") or "")[:10],
                                      "score": a["score"], "max": a["max_score"], "minutes": round((a.get("duration_sec") or 0) / 60),
                                      "device": a.get("device")} for a in exams]})
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1, default=str))
        return
    for r in result:
        print(f"\n# {r['profile']} · {r['subject']}  (profile_id {r['profile_id']})")
        print("\n## Các lần làm đề")
        for e in r["exams"]:
            print(f"- {e['date']} {e['exam']}: {e['score']}/{e['max']} ({e['minutes']} phút, {e['device']})")
        print("\n## Kỹ năng (mức = 3 lần gần nhất | toàn bộ | lần đầu)")
        for k in r["skills"]:
            loi = f" [nhóm lỗi {', '.join(map(str, k['loi']))}]" if k["loi"] else ""
            print(f"- {k['level']}% | {k['overall']}% | {k['first_attempt']}%  {k['name']} ({k['n']} câu, {k['attempts']} lần){loi}")
        print(f"\n## Câu còn sai ({len(r['wrong'])}), đã sửa được {r['fixed']}")
        for w in r["wrong"][:40]:
            print(f"- [{w['exam_id']} P{w['section_id']}.{w['item_idx'] + 1}] {str(w.get('prompt') or '')[:120]!s}"
                  f"\n    con: {str(w.get('given') or '(trống)')[:120]} | đúng: {str(w.get('expected') or '')[:120]} | sai {w['times']} lần")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
