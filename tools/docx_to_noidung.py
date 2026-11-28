# -*- coding: utf-8 -*-
"""Chuyển file Word ôn tập (do skill tong-hop-on-tap tạo) ngược lại thành JSON nội dung để web hoctap hiển thị.

    python tools/docx_to_noidung.py On_tap_English_AnChi_HK1.docx baitap/noi_dung_english.json

Chỉ dùng khi không còn file noi_dung_<mon>.json gốc. Quy ước:
Heading 1 -> một phần (section); Heading 2 -> heading cấp 2; List Bullet -> bullets (đoạn in đậm đầu dòng thành tiền tố);
Normal -> paragraph/rich; bảng -> table (dòng đầu là tiêu đề). Ba đoạn Normal đầu tiên là title/subtitle/note.
Phần "Mục lục nhanh" bị bỏ vì web tự có mục lục.
"""
import json
import pathlib
import sys

import docx
from docx.table import Table
from docx.text.paragraph import Paragraph


def runs(p):
    out = []
    for r in p.runs:
        if not r.text:
            continue
        b = bool(r.bold)
        if out and out[-1][1] == b:
            out[-1][0] += r.text
        else:
            out.append([r.text, b])
    return out


def main(src, dst):
    d = docx.Document(src)
    doc = {"title": "", "subtitle": "", "note": "", "sections": []}
    head = []
    sec = None
    bullets = None

    def flush():
        nonlocal bullets
        if bullets and sec is not None:
            sec["blocks"].append({"type": "bullets", "items": bullets})
        bullets = None

    for el in d.element.body.iterchildren():
        tag = el.tag.split("}")[1]
        if tag == "p":
            p = Paragraph(el, d)
            txt = p.text.strip()
            if not txt:
                continue
            st = p.style.name
            if st.startswith("Heading 1"):
                flush()
                sec = {"heading": txt, "level": 1, "blocks": []}
                doc["sections"].append(sec)
                continue
            if sec is None:
                head.append(txt)
                continue
            if st.startswith("Heading"):
                flush()
                sec["blocks"].append({"type": "heading", "text": txt, "level": 2})
            elif "List" in st:
                rr = runs(p)
                item = [rr[0][0], "".join(x[0] for x in rr[1:])] if len(rr) > 1 and rr[0][1] else txt
                bullets = (bullets or []) + [item]
            else:
                flush()
                rr = runs(p)
                if len(rr) > 1:
                    sec["blocks"].append({"type": "rich", "parts": rr})
                else:
                    sec["blocks"].append({"type": "paragraph", "text": txt, "bold": bool(rr and rr[0][1])})
        elif tag == "tbl" and sec is not None:
            flush()
            t = Table(el, d)
            rows = [[c.text.strip() for c in r.cells] for r in t.rows]
            sec["blocks"].append({"type": "table", "header": rows[0], "rows": rows[1:]})
    flush()
    doc["title"], doc["subtitle"], doc["note"] = (head + ["", "", ""])[:3]
    doc["sections"] = [s for s in doc["sections"] if not s["heading"].lower().startswith("mục lục")]
    pathlib.Path(dst).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK {dst}: {len(doc['sections'])} phần, {sum(len(s['blocks']) for s in doc['sections'])} khối")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
