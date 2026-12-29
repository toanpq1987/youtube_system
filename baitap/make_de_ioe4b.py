# -*- coding: utf-8 -*-
"""Dựng 8 đề IOE lớp 4 theo tài liệu phụ huynh sưu tầm: 3 đề phát âm, 2 đề bẫy, 1 đề kiến thức mở rộng, 2 đề tổng hợp.

    python baitap/make_de_ioe4b.py                        -> baitap/de_ioe4_{pa1..3,bay1,bay2,kt,th1,th2}.json, bổ sung hoctap/skills/ioe4.json
    <python có edge-tts> baitap/make_de_ioe4b.py --audio  -> tạo mp3 còn thiếu (thêm --lai để tạo lại), cần ffmpeg

make_de_ioe4.py ghi đè hoctap/skills/ioe4.json, nên chạy lại file này SAU file đó.
"""
import asyncio
import json
import pathlib
import re
import subprocess
import sys
import tempfile

import ioe4_cauhoi
OLD = list(ioe4_cauhoi.Q)
from ioe4b_cauhoi import AUDIO, EX  # noqa: E402
from ioe4_nghe import VOICE  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
AU = ROOT / "hoctap" / "content" / "ioe4" / "audio"
SK = ROOT / "hoctap" / "skills" / "ioe4.json"
DEFS = {"ioe.ending": "Phát âm đuôi -s/-es và -ed", "ioe.stress": "Trọng âm", "ioe.this": "This, that, these, those",
        "ioe.number": "Số ít, số nhiều, much/many", "ioe.homo": "Từ đọc giống, viết khác"}
INFO = {
    "ioe4_pa1": ("Phát âm 1: nguyên âm, đuôi -s và -ed", "Có nghe từng từ"),
    "ioe4_pa2": ("Phát âm 2: phụ âm, chữ câm, trọng âm", "Có nghe từng từ"),
    "ioe4_pa3": ("Phát âm 3: làm như lúc thi", "Phát âm không nghe, thêm phần nghe từ dễ lẫn"),
    "ioe4_bay1": ("Bẫy hay sai 1", "This/that, bẫy nửa câu sau, số nhiều, is/does, quá khứ"),
    "ioe4_bay2": ("Bẫy hay sai 2", "Từ đọc giống nhau, a/an, thêm -ing, giới từ, tìm câu sai"),
    "ioe4_kt": ("Kiến thức mở rộng", "Địa lí, lịch sử, văn hoá, thể thao, đời sống"),
    "ioe4_th1": ("Tổng hợp 1", "Đủ dạng bài, câu mới"),
    "ioe4_th2": ("Tổng hợp 2", "Đủ dạng bài, câu mới"),
}
LESSON = "<div class='rule'>Trước khi làm, con đọc bài học ở mục <b>Kiến thức chi tiết</b> của môn IOE lớp 4.</div>"
TIP = {
    "pa": LESSON + "<div class='rule'>Chữ viết giống nhau chưa chắc đọc giống nhau. Con <b>đọc to</b> cả bốn từ rồi mới chọn.</div>",
    "bay": LESSON + "<div class='rule'><b>Đọc đến hết câu</b> rồi mới chọn. Tìm các từ báo hiệu: but, today, yesterday, last, ago, NOT, How many.</div>",
    "kt": LESSON + "<div class='rule'>Nếu không biết từ trong câu hỏi, con đọc lời giải sau khi làm và ghi từ đó vào vở.</div>",
    "th": "<div class='rule'>Câu hỏi được soạn mới theo các dạng bài IOE, không phải đề thi thật. Câu nào lâu quá thì chọn rồi đi tiếp, để dành giờ cho phần sau.</div>",
}


async def make_audio(items):
    import edge_tts
    from edge_tts import communicate
    communicate._SSL_CTX.load_default_certs()  # thêm kho chứng chỉ Windows (Avast quét HTTPS); vẫn kiểm tra chứng chỉ
    AU.mkdir(parents=True, exist_ok=True)
    todo = {k: v for k, v in items.items() if "--lai" in sys.argv or not (AU / f"{k}.mp3").exists()}
    sem = asyncio.Semaphore(6)

    async def one(name, talk, tmp):
        async with sem:
            parts = []
            for k, (v, t) in enumerate(talk):
                f = f"{tmp}/{name}_{k}.mp3"
                for lan in range(4):
                    try:
                        await edge_tts.Communicate(t, VOICE[v], rate="-10%").save(f)
                        break
                    except Exception:  # noqa: BLE001
                        if lan == 3:
                            raise
                        await asyncio.sleep(2 * (lan + 1))
                parts.append(f)
            inp = sum((["-i", p] for p in parts), [])
            n = len(parts)
            flt = "".join(f"[{k}]silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-50dB,apad=pad_dur=0.6[a{k}];" for k in range(n)) + "".join(f"[a{k}]" for k in range(n)) + f"concat=n={n}:v=0:a=1"
            p = await asyncio.create_subprocess_exec("ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", flt, "-ac", "1", "-b:a", "64k", str(AU / f"{name}.mp3"))
            assert await p.wait() == 0, name

    with tempfile.TemporaryDirectory() as tmp:
        await asyncio.gather(*(one(k, v, tmp) for k, v in todo.items()))
    print("OK tạo", len(todo), "mp3")


def build():
    sk = json.loads(SK.read_text(encoding="utf-8"))
    sk["defs"].update({a: {"name": b} for a, b in DEFS.items()})
    seen = {(q["it"][0], tuple(q["it"][1]), tuple(sorted(q["it"][3] or []))) for q in OLD}
    total = 0
    for eid, parts in EX.items():
        name, sub = INFO[eid]
        secs, m = [], {}
        for i, (title, hint, en, time, qs) in enumerate(parts, 1):
            for q in qs:
                key = (q["it"][0], tuple(q["it"][1]), tuple(sorted(q["it"][3] or [])))
                assert key not in seen, ("trùng câu", key)
                seen.add(key)
                assert q["it"][2], key
                assert q["sk"] in sk["defs"], q["sk"]
                if q["it"][3] and len(q["it"]) == 5:
                    assert len(q["it"][3]) == 4 and q["it"][1][0] in q["it"][3], key
            secs.append({"id": i, "title": title, "vi": f"{len(qs)} câu", "time": time, "type": "fill", "pts": 10, "en": en, "viHint": hint, "wide": True, "items": [q["it"] for q in qs]})
            m[str(i)] = {"default": [qs[0]["sk"]], "items": {str(j): [q["sk"]] for j, q in enumerate(qs)}}
        n = sum(len(p[4]) for p in parts)
        total += n
        t = f"IOE lớp 4 · {name}"
        d = {"pageTitle": f"{t} - An Chi", "heading": f"{t} · An Chi", "subtitle": f"{sub} · {n} câu", "key": f"anchi_{eid}_v1", "minutes": sum(p[3] for p in parts), "mode": "oneByOne", "grade": 4,
             "tips": {"title": "Lưu ý về đề này", "collapsed": False, "html": [TIP[re.sub(r"ioe4_|\d", "", eid)]]}, "sections": secs}
        (HERE / f"de_{eid}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        sk["map"][eid] = m
        print(eid, n, "câu", d["minutes"], "phút")
    SK.write_text(json.dumps(sk, ensure_ascii=False, indent=1), encoding="utf-8")
    miss = [k for k in AUDIO if not (AU / f"{k}.mp3").exists()]
    print("Tổng", total, "câu,", len(AUDIO), "file nghe, còn thiếu", len(miss))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--audio" in sys.argv:
        from make_noi_dung_ioe4 import LESSON_AUDIO
        asyncio.run(make_audio({**AUDIO, **LESSON_AUDIO}))
    else:
        build()
