# -*- coding: utf-8 -*-
"""Dựng bộ đề IOE lớp 4 cấp Xã/Phường 2025-2026 cho web hoctap: 8 đề chữ/tranh + 1 đề nghe.

    python baitap/make_de_ioe4.py   -> baitap/de_ioe4_1.json ... de_ioe4_8.json, de_ioe4_nghe.json, hoctap/skills/ioe4.json

Câu hỏi: ioe4_cauhoi.py (mỗi câu gốc của PDF xuất hiện đúng một lần trong cả 8 đề). Câu nghe: ioe4_nghe.py.
"""
import json
import pathlib
import random

from ioe4_cauhoi import Q
from ioe4_nghe import L, items

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
N = 8
DEFS = {
    "ioe.vocab": "Từ vựng và chính tả", "ioe.picture": "Nhìn tranh chọn đáp án", "ioe.order": "Sắp xếp từ thành câu",
    "ioe.grammar": "Ngữ pháp chung: can, want to, there is/are, -ing, đại từ", "ioe.present": "Hiện tại đơn: do/does, động từ thêm -s/-es",
    "ioe.past": "Quá khứ: was/were, động từ thêm -ed", "ioe.prep": "Giới từ: in, on, at, from, next to",
    "ioe.article": "Mạo từ: a, an, the", "ioe.conj": "Từ nối: and, but, so, because", "ioe.question": "Câu hỏi và câu trả lời",
    "ioe.know": "Toán và hiểu biết chung bằng tiếng Anh", "ioe.time": "Xem đồng hồ, nói giờ", "ioe.phonics": "Phát âm và âm tiết",
    "ioe.read": "Đọc hiểu", "ioe.listen": "Nghe hiểu",
}
SECS = [
    ("dien", "Điền chữ còn thiếu", "Mỗi dấu _ là một chữ cái. Con gõ các chữ còn thiếu, hoặc gõ cả từ, đều được tính đúng.", "Fill in the missing letters.", 7),
    ("chon", "Chọn đáp án đúng", "Đọc hết các lựa chọn rồi bấm vào ô đúng.", "Choose the correct answer.", 7),
    ("tranh", "Nhìn tranh", "Nhìn kỹ tranh rồi bấm vào ô đúng.", "Look at the picture and choose.", 4),
    ("sapxep", "Sắp xếp thành câu", "Kéo thẻ vào ô trống theo đúng thứ tự. Thẻ có dấu chấm hoặc dấu hỏi thường đứng ở cuối câu.", "Make a correct sentence.", 5),
    ("loi", "Tìm lỗi sai, chọn câu đúng", "Đọc kỹ đề: CORRECT là câu đúng, INCORRECT là câu sai.", "Find the mistake or the correct sentence.", 3),
    ("phatam", "Phát âm", "Đọc to từng từ lên để nghe âm.", "Choose the correct answer.", 1),
    ("doc", "Đọc hiểu", "Đọc câu hỏi trước, rồi tìm câu trả lời trong bài đọc.", "Read and answer.", 3),
]


def tips():
    return {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Các câu hỏi lấy từ đề IOE lớp 4 cấp Xã/Phường năm học 2025-2026. Tám đề không trùng câu nào, làm hết tám đề là con đã gặp đủ các câu.</div>",
        "<div class='rule'><b>Câu điền chữ:</b> mỗi dấu _ là một chữ cái. Con đếm số dấu _ để biết từ có bao nhiêu chữ.</div>",
        "<div class='rule'><b>Nhớ:</b> trước giờ dùng at, trước thứ trong tuần dùng on, trước tháng dùng in. "
        "He, she, it thì động từ thêm -s hoặc -es; sau does, can, let's thì động từ giữ nguyên mẫu.</div>"]}


def exam(eid, title, sub, sections, tip):
    d = {"pageTitle": f"{title} - An Chi", "heading": f"{title} · An Chi", "subtitle": sub, "key": f"anchi_{eid}_v1",
         "minutes": 30, "mode": "oneByOne", "grade": 4, "tips": tip, "sections": sections}
    (HERE / f"de_{eid}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def sec(i, title, hint, en, time, its):
    return {"id": i, "title": title, "vi": f"{len(its)} câu", "time": time, "type": "fill", "pts": 10, "en": en, "viHint": hint, "wide": True, "items": its}


# Chia đều: trong mỗi phần, xếp theo kỹ năng rồi phát lần lượt cho 8 đề, để đề nào cũng đủ dạng.
sets = [[] for _ in range(N)]
rng = random.Random(2026)
k = 0
for s, *_ in SECS:
    qs = [x for x in Q if x["sec"] == s]
    rng.shuffle(qs)
    qs.sort(key=lambda x: x["sk"])
    for x in qs:
        sets[k % N].append(x)
        k += 1

mp = {}
for n, qs in enumerate(sets, 1):
    out, m = [], {}
    for s, title, hint, en, time in SECS:
        part = [x for x in qs if x["sec"] == s]
        if not part:
            continue
        rng.shuffle(part)
        i = len(out) + 1
        out.append(sec(i, title, hint, en, time, [x["it"] for x in part]))
        m[str(i)] = {"default": [part[0]["sk"]], "items": {str(j): [x["sk"]] for j, x in enumerate(part)}}
    exam(f"ioe4_{n}", f"IOE lớp 4 cấp Xã/Phường · Đề {n}", f"Câu hỏi năm học 2025-2026 · {len(qs)} câu", out, tips())
    mp[f"ioe4_{n}"] = m
    print(n, len(qs), [(s["title"], len(s["items"])) for s in out])

its = items()
h = (len(its) + 1) // 2
hint = "Bấm nút ▶ để nghe, được nghe lại nhiều lần. Đọc câu hỏi và các lựa chọn trước khi nghe."
exam("ioe4_nghe", "IOE lớp 4 cấp Xã/Phường · Luyện nghe", f"Câu hỏi năm học 2025-2026, bài nghe tự soạn · {len(its)} câu",
     [sec(1, "Nghe, phần 1", hint, "Listen and answer.", 15, its[:h]), sec(2, "Nghe, phần 2", hint, "Listen and answer.", 15, its[h:])],
     {"title": "Lưu ý về đề này", "collapsed": False, "html": [
         "<div class='rule'>Câu hỏi và tranh lấy từ đề IOE cấp Xã/Phường, nhưng file gốc không còn âm thanh. "
         "Bài nghe ở đây được soạn lại và đọc bằng giọng máy để con luyện tập, nên <b>không giống bài nghe thật</b>: đáp án khi thi có thể khác.</div>"]})
mp["ioe4_nghe"] = {"1": ["ioe.listen"], "2": ["ioe.listen"]}
(ROOT / "hoctap" / "skills" / "ioe4.json").write_text(json.dumps({"defs": {a: {"name": b} for a, b in DEFS.items()}, "map": mp}, ensure_ascii=False, indent=1), encoding="utf-8")

# Ảnh và âm thanh phải có đủ
import re  # noqa: E402
txt = "".join(p.read_text(encoding="utf-8") for p in HERE.glob("de_ioe4_*.json"))
need = set(re.findall(r'content/ioe4/[\w/]+\.(?:jpg|mp3)', txt))
miss = [f for f in need if not (ROOT / "hoctap" / f).exists()]
assert not miss, miss
assert sum(map(len, sets)) == len(Q)
print("OK", len(Q), "câu +", len(L), "câu nghe,", len(need), "file ảnh/âm thanh")
