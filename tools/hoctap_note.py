# -*- coding: utf-8 -*-
"""Ghi nhận xét / đề xuất của Claude lên web hoctap (hiện ở tab "Điểm mạnh và yếu" của môn).

    python tools/hoctap_note.py --profile "An Chi" --subject english --file nhan_xet.md \
        [--action "Luyện lại câu sai=#/m/english/luyen" --action "Đọc mục he/she/it=#/m/english/kien-thuc?q=3.1"]

--subject bỏ trống = nhận xét chung (hiện ở mọi môn). Nội dung markdown đơn giản: **đậm**, dòng "- " là gạch đầu dòng.
Cần .env có SUPABASE_URL và SUPABASE_SERVICE_KEY (xem tools/hoctap_report.py).
"""
import argparse
import json
import pathlib
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hoctap_report import env, rest  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", required=True)
    ap.add_argument("--subject")
    ap.add_argument("--file", required=True, help="file .md chứa nhận xét")
    ap.add_argument("--action", action="append", default=[], help='"Nhãn=#/duong/dan"')
    a = ap.parse_args()
    prof = [p for p in rest("profiles") if a.profile.lower() in p["name"].lower()]
    if len(prof) != 1:
        sys.exit(f"Không xác định được hồ sơ '{a.profile}': tìm thấy {[p['name'] for p in prof]}")
    p = prof[0]
    row = {"owner": p["owner"], "profile_id": p["id"], "subject": a.subject, "author": "claude",
           "body_md": pathlib.Path(a.file).read_text(encoding="utf-8").strip(),
           "actions": [{"label": x.split("=", 1)[0], "href": x.split("=", 1)[1]} for x in a.action] or None}
    e = env()
    req = urllib.request.Request(f"{e['SUPABASE_URL']}/rest/v1/notes", data=json.dumps(row).encode(), method="POST", headers={
        "apikey": e["SUPABASE_SERVICE_KEY"], "Authorization": f"Bearer {e['SUPABASE_SERVICE_KEY']}",
        "Content-Type": "application/json", "Prefer": "return=minimal"})
    urllib.request.urlopen(req, timeout=30)
    print(f"Đã ghi nhận xét cho {p['name']} ({a.subject or 'chung'}).")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
