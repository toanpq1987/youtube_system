# -*- coding: utf-8 -*-
"""Đề BBB khối 4 (Olympic Toán học Big Bay Bei, Vòng Quốc gia 20/12/2026) cho An Chi.

Khuôn đề Vòng Quốc gia BBB khối 4 (Sổ tay BBB khối 4 của CodeMath và đề mẫu 2022):
25 câu điền đáp án, 75 phút, 125 điểm. Phần A câu 1-10 (4 điểm/câu), Phần B câu 11-20 (5 điểm/câu),
Phần C câu 21-25 (7 điểm/câu). Các dạng trộn lẫn trong cả ba phần, phần sau khó hơn phần trước.

Sinh ra:
  de_bbb4_vqg_1..5.json  thi thử Vòng Quốc gia (giống đề thật)
  de_bbb4_luyen_1..2.json đề luyện theo 5 mảng, nặng các dạng An Chi hay sai ở TIMO
  hoctap/skills/bbb4.json  bảng kỹ năng (mã b01..b23 = các dạng trong noi_dung_bbb4.json)

Câu hỏi viết mới (không chép đề gốc), mỗi câu có lời giải từng bước viết cho bé lớp 4.
Đáp án tính bằng code nếu được; các số trong lời giải được kiểm bằng assert ở cuối file.

    python baitap/make_de_bbb4.py
"""
import datetime as dt
import itertools
import json
import math
import pathlib

BT = pathlib.Path(__file__).resolve().parent
INK, SHADE = "currentColor", "#f59e0b"


# ------------------------------------------------------------------ hình SVG
def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="16">{body}</svg>'


def T(x, y, s, size=16, anchor="middle", bold=False):
    return f'<text x="{x}" y="{y}" fill="{INK}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>'


def grid(rows, cols, cell=46, marks=(), mark="•"):
    """Lưới rows × cols ô vuông; marks = các ô (hàng, cột) có dấu (đếm từ 0, từ trên xuống, từ trái sang)."""
    ox, oy, b = 20, 20, ""
    for i in range(rows + 1):
        b += f'<line x1="{ox}" y1="{oy + i * cell}" x2="{ox + cols * cell}" y2="{oy + i * cell}" stroke="{INK}" stroke-width="2"/>'
    for j in range(cols + 1):
        b += f'<line x1="{ox + j * cell}" y1="{oy}" x2="{ox + j * cell}" y2="{oy + rows * cell}" stroke="{INK}" stroke-width="2"/>'
    for r, c in marks:
        cx, cy = ox + c * cell + cell / 2, oy + r * cell + cell / 2
        if mark == "•":
            b += f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>'
        else:
            b += T(cx, cy + 9, mark, 26)
    return svg(cols * cell + 40, rows * cell + 40, b)


def fan(n_base, cross=False):
    """Tam giác đỉnh O, đáy có n_base điểm, nối O với từng điểm; cross = thêm một đường cắt ngang song song với đáy."""
    ox, oy, y0, x0, step = 170, 24, 200, 30, 280 / (n_base - 1)
    b = f'<line x1="{x0}" y1="{y0}" x2="{x0 + 280}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/>'
    for i in range(n_base):
        x = x0 + i * step
        b += f'<line x1="{ox}" y1="{oy}" x2="{x}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/>'
    if cross:
        yc = 120
        t = (yc - oy) / (y0 - oy)
        b += f'<line x1="{ox + (x0 - ox) * t}" y1="{yc}" x2="{ox + (x0 + 280 - ox) * t}" y2="{yc}" stroke="{INK}" stroke-width="2.5"/>'
    return svg(340, 225, b)


def poly(points, labels, scale=20, ox=50, oy=25):
    """Đa giác theo đơn vị (gốc trên trái), labels = [(x, y, chữ)]."""
    pts = " ".join(f"{ox + x * scale},{oy + y * scale}" for x, y in points)
    b = f'<polygon points="{pts}" fill="{SHADE}" fill-opacity="0.3" stroke="{INK}" stroke-width="2.5"/>'
    for x, y, s in labels:
        b += T(ox + x * scale, oy + y * scale, s, 15)
    mx, my = max(p[0] for p in points), max(p[1] for p in points)
    return svg(ox + mx * scale + 60, oy + my * scale + 40, b)


def rects(*items, w=None, h=None, scale=14, labels=()):
    """Các hình chữ nhật (x, y, rộng, cao) theo đơn vị; labels = [(x, y, chữ)]."""
    ox, oy, b = 25, 20, ""
    for x, y, a, c in items:
        b += f'<rect x="{ox + x * scale}" y="{oy + y * scale}" width="{a * scale}" height="{c * scale}" fill="{SHADE}" fill-opacity="0.25" stroke="{INK}" stroke-width="2.5"/>'
    for x, y, s in labels:
        b += T(ox + x * scale, oy + y * scale, s, 15)
    W = w or max(x + a for x, y, a, c in items)
    H = h or max(y + c for x, y, a, c in items)
    return svg(W * scale + 50, H * scale + 40, b)


def path_grid(cols, rows, missing, cell=55):
    """Lưới đường đi từ A (dưới trái) đến B (trên phải); missing = các đoạn bị thiếu ((x1, y1), (x2, y2)), y tính từ dưới lên."""
    ox, oy = 30, 20
    P = lambda x, y: (ox + x * cell, oy + (rows - y) * cell)
    miss = {tuple(sorted(m)) for m in missing}
    b = ""
    for x in range(cols + 1):
        for y in range(rows + 1):
            for nx, ny in ((x + 1, y), (x, y + 1)):
                if nx > cols or ny > rows or tuple(sorted(((x, y), (nx, ny)))) in miss:
                    continue
                (x1, y1), (x2, y2) = P(x, y), P(nx, ny)
                b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2.5"/>'
    (ax, ay), (bx, by) = P(0, 0), P(cols, rows)
    b += f'<circle cx="{ax}" cy="{ay}" r="5" fill="{INK}"/>' + T(ax - 16, ay + 18, "A", bold=True)
    b += f'<circle cx="{bx}" cy="{by}" r="5" fill="{INK}"/>' + T(bx + 14, by + 4, "B", bold=True)
    return svg(cols * cell + 60, rows * cell + 45, b)


# ------------------------------------------------------------------ hàm đếm để kiểm đáp án
def count_paths(cols, rows, missing=()):
    miss = {tuple(sorted(m)) for m in missing}
    f = {(0, 0): 1}
    for s in range(1, cols + rows + 1):
        for x in range(cols + 1):
            y = s - x
            if not 0 <= y <= rows:
                continue
            v = 0
            if x > 0 and tuple(sorted(((x - 1, y), (x, y)))) not in miss:
                v += f.get((x - 1, y), 0)
            if y > 0 and tuple(sorted(((x, y - 1), (x, y)))) not in miss:
                v += f.get((x, y - 1), 0)
            f[(x, y)] = v
    return f[(cols, rows)]


def rects_containing(rows, cols, cells=()):
    n = 0
    for r1 in range(rows):
        for r2 in range(r1 + 1, rows + 1):
            for c1 in range(cols):
                for c2 in range(c1 + 1, cols + 1):
                    if all(r1 <= r < r2 and c1 <= c < c2 for r, c in cells):
                        n += 1
    return n


def squares(rows, cols):
    return sum((rows - k + 1) * (cols - k + 1) for k in range(1, min(rows, cols) + 1))


def factors(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def max_no_pair(lo, hi, s):
    """Số số nhiều nhất lấy từ lo..hi mà không có hai số khác nhau nào có tổng s (tình huống xấu nhất)."""
    nums = list(range(lo, hi + 1))
    paired = {a for a in nums if a != s - a and lo <= s - a <= hi}
    return (len(nums) - len(paired)) + len(paired) // 2


def overlaps(h1, m1, h2, m2):
    """Số lần kim giờ và kim phút trùng nhau từ h1:m1 đến h2:m2 (giờ 0-24) trong cùng một ngày."""
    a, b = h1 * 60 + m1, h2 * 60 + m2
    return sum(1 for k in range(23) if a <= k * 720 / 11 <= b)


def three_digit(digits, cond, distinct=True):
    n = 0
    for p in itertools.product(digits, repeat=3):
        if p[0] == 0 or (distinct and len(set(p)) < 3):
            continue
        if cond(p):
            n += 1
    return n


def num(n):
    s = str(n)
    out = [s]
    if abs(n) >= 1000:
        g = f"{n:,}"
        out += [g, g.replace(",", "."), g.replace(",", " ")]
    return out


wd = lambda d: d.strftime("%A")
VN_DAY = {"Monday": "thứ Hai", "Tuesday": "thứ Ba", "Wednesday": "thứ Tư", "Thursday": "thứ Năm", "Friday": "thứ Sáu", "Saturday": "thứ Bảy", "Sunday": "Chủ nhật"}


# ------------------------------------------------------------------ dựng đề
def Q(code, text, ans, sol, pic=None):
    """code = mã dạng (b01..b23), text = đề tiếng Anh (kèm từ khóa tiếng Việt), ans = đáp án, sol = các dòng lời giải."""
    a = num(ans) if isinstance(ans, int) else ([ans] if isinstance(ans, str) else list(ans))
    if "{}" not in text:
        text += " Answer: {}"
    return (code, text, a, sol, pic)


def item(no, q):
    code, text, a, sol, pic = q
    it = [f"Q{no}. {text}", a, sol]
    if pic:
        it += [None, pic]
    return it


TIPS = {
    "title": "Trước khi làm: chiến thuật 75 phút của đề BBB",
    "collapsed": True,
    "html": [
        "<div class='rule'><b>Đề BBB Vòng Quốc gia:</b> 25 câu, 75 phút, 125 điểm. Phần A (câu 1 đến 10) mỗi câu 4 điểm, Phần B (câu 11 đến 20) mỗi câu 5 điểm, Phần C (câu 21 đến 25) mỗi câu <b>7 điểm</b>. <mark>Sai hay bỏ trống đều không bị trừ điểm, nên câu nào cũng phải ghi một đáp án.</mark></div>",
        "<div class='rule'><b>Chia thời gian:</b> Phần A khoảng 20 phút (2 phút mỗi câu), Phần B khoảng 30 phút (3 phút mỗi câu), Phần C khoảng 20 phút (4 phút mỗi câu), 5 phút cuối soát lại đủ 25 ô. Câu nào làm quá 4 phút mà chưa ra thì ghi tạm một đáp án, đánh dấu, làm câu sau rồi quay lại.</div>",
        "<table><tr><th>Cụm từ trong đề</th><th>Nghĩa đúng</th></tr>"
        "<tr><td>highest common factor</td><td>ước chung lớn nhất: số lớn nhất mà cả hai số đều chia hết</td></tr>"
        "<tr><td>lowest (least) common multiple</td><td>bội chung nhỏ nhất: số nhỏ nhất (khác 0) chia hết cho cả hai số</td></tr>"
        "<tr><td>remainder</td><td>số dư</td></tr>"
        "<tr><td>divisible by either 2 or 3</td><td>chia hết cho 2 hoặc cho 3 (đếm hai nhóm rồi trừ phần đếm trùng)</td></tr>"
        "<tr><td>A is 7 times of B</td><td>A gấp 7 lần B</td></tr>"
        "<tr><td>at least how many ... to ensure</td><td>nghĩ trường hợp xui nhất, rồi cộng thêm 1</td></tr>"
        "<tr><td>pairs of socks</td><td>đôi tất: 1 đôi là 2 chiếc</td></tr>"
        "<tr><td>overlap (hour hand, minute hand)</td><td>kim giờ và kim phút trùng nhau</td></tr></table>",
        "<div class='rule'><b>Ghi đáp án:</b> chỉ ghi số, không ghi đơn vị. Thứ trong tuần ghi bằng <b>tiếng Anh</b> (Monday, Tuesday...).</div>",
    ],
}

VQG_SECS = [
    ("Section A", "Phần A · câu 1 đến 10 · mỗi câu 4 điểm", 4, 20, "Câu dễ nhưng dễ mất điểm vì vội: đọc kỹ đề hỏi số nào, làm xong thử lại."),
    ("Section B", "Phần B · câu 11 đến 20 · mỗi câu 5 điểm", 5, 30, "Mỗi câu khoảng 3 phút. Viết các bước ra nháp, vẽ hình nếu có hình."),
    ("Section C", "Phần C · câu 21 đến 25 · mỗi câu 7 điểm", 7, 20, "Câu khó, nhiều điểm. Chưa ra sau 4 phút thì ghi tạm đáp án và làm câu sau."),
]
AREA_SECS = [
    ("Logical thinking", "Tư duy logic", "Tóm tắt đề bằng sơ đồ. Gà – thỏ, tiền xu: giả sử tất cả là một loại. Tính ngược: đi từ cuối lên."),
    ("Arithmetic", "Số học", "Tìm cách tính nhanh trước: thừa số chung, ghép cặp. Dãy cách đều: số các số = (số cuối − số đầu) : khoảng cách + 1."),
    ("Number theory", "Lý thuyết số", "Tổng – tỉ, hiệu – tỉ: vẽ sơ đồ đoạn thẳng. Chia hết cho số lớn: tách thành hai số nhỏ (36 = 4 × 9)."),
    ("Geometry", "Hình học", "Vẽ lại hình ra nháp, ghi số đo lên hình. Đếm hình chữ nhật: chọn 2 đường ngang và 2 đường dọc."),
    ("Combinatorics", "Tổ hợp", "Lập số: chữ số 0 không đứng đầu. \"Ensure\": nghĩ trường hợp xui nhất, rồi cộng thêm 1."),
]


def write_exam(eid, heading, subtitle, minutes, sections_def, groups, note):
    sections, smap, no = [], {}, 1
    for sid, ((title, vi, pts, tmin, hint), qs) in enumerate(zip(sections_def, groups), start=1):
        items = []
        for q in qs:
            items.append(item(no, q))
            no += 1
        sections.append({"id": sid, "title": title, "vi": vi, "time": tmin, "type": "fill", "pts": pts,
                         "en": "Write the answer only (a number or one English word).", "viHint": hint, "wide": True, "items": items})
        smap[str(sid)] = {"default": sorted({q[0] for q in qs}), "items": {str(i): [q[0]] for i, q in enumerate(qs)}}
    tips = dict(TIPS)
    tips["html"] = [f"<div class='rule'>{note}</div>"] + TIPS["html"]
    exam = {"pageTitle": f"BBB 4 {eid} - An Chi", "heading": f"{heading} · An Chi", "subtitle": subtitle,
            "key": f"anchi_{eid}_v1", "minutes": minutes, "grade": 4, "tips": tips, "sections": sections}
    (BT / f"de_{eid}.json").write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
    return smap


def vqg(no, qs):
    assert len(qs) == 25
    return write_exam(f"bbb4_vqg_{no}", f"BBB 4 · Thi thử Vòng Quốc gia số {no}",
                      "Giống đề thật: 25 câu · 75 phút · 125 điểm · Phần A 4 điểm, Phần B 5 điểm, Phần C 7 điểm mỗi câu", 75,
                      [(t, vi, p, m, h) for t, vi, p, m, h in VQG_SECS], [qs[:10], qs[10:20], qs[20:]],
                      "<b>Đây là đề THI THỬ Vòng Quốc gia BBB</b>, giống khuôn đề thật: 25 câu, 75 phút. Làm một mạch như đi thi thật, không xem sách, không dùng máy tính, có giấy nháp. Xong mới bấm Nộp bài để xem điểm và cách giải.")


def luyen(no, qs, sub="nhiều câu thuộc dạng An Chi hay sai ở TIMO"):
    assert len(qs) == 25
    return write_exam(f"bbb4_luyen_{no}", f"BBB 4 · Đề luyện theo dạng số {no}",
                      f"25 câu chia theo 5 mảng · 75 phút · mỗi câu 5 điểm · {sub}", 75,
                      [(t, f"{vi} (câu {i * 5 + 1} đến {i * 5 + 5})", 5, 15, h) for i, (t, vi, h) in enumerate(AREA_SECS)],
                      [qs[i * 5:(i + 1) * 5] for i in range(5)],
                      "<b>Đề luyện theo dạng:</b> 5 câu mỗi mảng, giống đề TIMO con đã làm. Làm xong mỗi câu thì thử lại. Câu sai thì mở \"Xem cách giải\" và làm lại theo từng bước.")


# ================================================================== THI THỬ VQG SỐ 1
D1_dot = {(1, 1)}
P1_miss = [((1, 2), (2, 2)), ((2, 0), (2, 1))]
STAIR1 = [(0, 0), (4, 0), (4, 3), (8, 3), (8, 6), (14, 6), (14, 9), (0, 9)]
cry1 = [(a, b) for a in range(10) for b in range(10) if a != b and a > 0 and b > 0 and (10 * a + b) + (10 * b + a) == 132 and a - b == 2]
d1 = dt.date(2026, 12, 20)
a1_20 = max(x for x in range(100, 1000) if x % 6 == 4 and x % 9 == 4)
ab1 = max(a * b for a in range(10) for b in range(10) if int(f"2026{a}453{b}") % 36 == 0)

t1 = vqg(1, [
    # ---- Phần A
    Q("b12", "A 3-digit number is divided by 6 and by 9 to get a remainder of 4 each time. Find the maximum value of this 3-digit number. (số có 3 chữ số; chia cho 6 và cho 9 đều dư 4; giá trị lớn nhất)", a1_20,
      ["Bớt số dư 4 đi thì số đó chia hết cho cả 6 và 9.", "Số nhỏ nhất (khác 0) chia hết cho cả 6 và 9 là 18. Vậy số đó bớt 4 phải là một số chia hết cho 18.",
       "Số có 3 chữ số lớn nhất là 999. Ta có 999 : 18 = 55 dư 9, nên số lớn nhất chia hết cho 18 mà không quá 999 − 4 = 995 là 18 × 55 = 990.", f"Số cần tìm là 990 + 4 = {a1_20}. Thử lại: 994 : 6 = 165 dư 4; 994 : 9 = 110 dư 4. Đúng."]),
    Q("b06", "Find the average of the following numbers: 26, 41, 19, 37, 52, 35. (trung bình cộng)", (26 + 41 + 19 + 37 + 52 + 35) // 6,
      ["Cộng 6 số: 26 + 41 + 19 + 37 + 52 + 35 = 210.", "Trung bình cộng = tổng : số các số = 210 : 6 = 35."]),
    Q("b07", "Find the value of 6 × 17 + 12 × 24 + 18 × 13. (tính nhanh, thừa số chung)", 6 * 17 + 12 * 24 + 18 * 13,
      ["Tách để cả ba tích có chung thừa số 6: 12 × 24 = 6 × 2 × 24 = 6 × 48; 18 × 13 = 6 × 3 × 13 = 6 × 39.", "6 × 17 + 6 × 48 + 6 × 39 = 6 × (17 + 48 + 39) = 6 × 104 = 624."]),
    Q("b11", "The sum of A and B is 336. A is 13 times of B. Find the value of B. (tổng; A gấp 13 lần B)", 336 // 14,
      ["Coi B là 1 phần thì A là 13 phần. Tổng số phần: 13 + 1 = 14 phần.", "B = 336 : 14 = 24. Thử lại: A = 24 × 13 = 312; 312 + 24 = 336. Đúng."]),
    Q("b12", "Find the difference between the lowest common multiple and the highest common factor of 18 and 30. (hiệu của bội chung nhỏ nhất và ước chung lớn nhất)", 90 - 6,
      ["Phân tích: 18 = 2 × 3 × 3; 30 = 2 × 3 × 5.", "Ước chung lớn nhất (số lớn nhất mà cả 18 và 30 đều chia hết) lấy phần chung 2 × 3 = 6.",
       "Bội chung nhỏ nhất (số nhỏ nhất chia hết cho cả 18 và 30) lấy đủ các thừa số: 2 × 3 × 3 × 5 = 90.", "Hiệu: 90 − 6 = 84."]),
    Q("b10", "While doing division, Kim wrongly writes the dividend 457 as 475. The quotient is 27 and the remainder is 16. What is the correct quotient? (viết nhầm số bị chia; thương đúng)", 457 // 17,
      ["Phép chia sai: 475 chia cho số chia được 27, dư 16. Số chia không bị viết nhầm.", "Số chia = (475 − 16) : 27 = 459 : 27 = 17.", "Chia lại số bị chia đúng: 457 : 17 = 26 dư 15. Thương đúng là 26."]),
    Q("b04", "Box A weighs 3 kg and box B weighs 5 kg. There are 20 boxes weighing 76 kg in total. How many boxes A are there? (giả thiết tạm)", next(a for a in range(21) if 3 * a + 5 * (20 - a) == 76),
      ["Đề hỏi số hộp A, nên giả sử cả 20 hộp đều là hộp B: 20 × 5 = 100 kg.", "Thừa so với thực tế: 100 − 76 = 24 kg. Mỗi hộp A nhẹ hơn hộp B: 5 − 3 = 2 kg.", "Số hộp A: 24 : 2 = 12. Thử lại: 12 × 3 + 8 × 5 = 36 + 40 = 76. Đúng."]),
    Q("b13", "How many integers from 1 to 80 are divisible by either 3 or 5? (chia hết cho 3 hoặc cho 5)", sum(1 for x in range(1, 81) if x % 3 == 0 or x % 5 == 0),
      ["Chia hết cho 3: 80 : 3 = 26 dư 2, có 26 số. Chia hết cho 5: 80 : 5 = 16, có 16 số.", "Chia hết cho cả 3 và 5 là chia hết cho 15: 80 : 15 = 5 dư 5, có 5 số. Những số này bị đếm hai lần.", "Kết quả: 26 + 16 − 5 = 37."]),
    Q("b02", "The day before yesterday was Friday. Which day of the week will it be 150 days later? Write the answer in English. (hôm kia; 150 ngày sau)", ["Wednesday"],
      ["Hôm kia là thứ Sáu nên hôm qua là thứ Bảy, hôm nay là Chủ nhật.", "150 = 7 × 21 + 3: qua 21 tuần tròn vẫn là Chủ nhật, đếm tiếp 3 ngày: thứ Hai, thứ Ba, thứ Tư.", "Đáp án Wednesday."]),
    Q("b16", "Look at the picture. How many triangles are there? (đếm tam giác)", math.comb(5, 2),
      ["Mọi tam giác đều có đỉnh ở trên cùng, cạnh đáy nằm trên đường đáy. Mỗi tam giác ứng với một cách chọn 2 điểm trên đáy.", "Đáy có 5 điểm. Chọn 2 điểm: 4 + 3 + 2 + 1 = 10 cách.", "Có 10 tam giác."], fan(5)),
    # ---- Phần B
    Q("b17", "Look at the picture. All corners are right angles. The figure is 14 cm wide and 9 cm high. Find its perimeter in cm. (chu vi hình bậc thang)", (14 + 9) * 2,
      ["Đẩy các cạnh nằm ngang của bậc thang lên trên và các cạnh đứng sang phải, chúng ghép đúng vào hình chữ nhật bao quanh.", "Vậy chu vi bằng chu vi hình chữ nhật rộng 14 cm, cao 9 cm: (14 + 9) × 2 = 46 cm."],
      poly(STAIR1, [(7, 10.1, "14 cm"), (-1.6, 4.7, "9 cm")], scale=16)),
    Q("b09", "If 3 ⊙ 4 = 3 + 5 + 7 + 9 and 5 ⊙ 3 = 5 + 7 + 9, find the value of 6 ⊙ 5. (phép toán mới cho bằng ví dụ)", 6 + 8 + 10 + 12 + 14,
      ["Nhìn ví dụ: số thứ nhất là số bắt đầu, số thứ hai là số các số được cộng, các số tăng thêm 2.", "6 ⊙ 5 là cộng 5 số bắt đầu từ 6, mỗi lần thêm 2: 6 + 8 + 10 + 12 + 14.", "Kết quả: 50."]),
    Q("b10", "Each letter is a different digit: AB + BA = 132 and A − B = 2. Find the 2-digit number AB. (chữ thay chữ số)", 10 * cry1[0][0] + cry1[0][1],
      ["AB + BA = (10 × A + B) + (10 × B + A) = 11 × A + 11 × B = 11 × (A + B).", "Vậy 11 × (A + B) = 132, nên A + B = 132 : 11 = 12.", "Tổng 12, hiệu 2: A = (12 + 2) : 2 = 7; B = 12 − 7 = 5.", "AB = 75. Thử lại: 75 + 57 = 132. Đúng."]),
    Q("b16", "Look at the picture (3 rows, 5 columns). How many rectangles contain the black dot? (hình chữ nhật chứa dấu chấm)", rects_containing(3, 5, D1_dot),
      ["Dấu chấm ở hàng 2, cột 2. Hình chữ nhật chứa dấu chấm được tạo bởi cạnh trái, cạnh phải, cạnh trên, cạnh dưới.",
       "Cạnh trái: đường dọc bên trái chấm, có 2 cách. Cạnh phải: đường dọc bên phải chấm, có 4 cách.", "Cạnh trên: 2 cách. Cạnh dưới: 2 cách.", "Số hình: 2 × 4 × 2 × 2 = 32."], grid(3, 5, marks=D1_dot)),
    Q("b07", "Find the value of 9 × 16 + 27 × 12 − 3 × 48. (tính nhanh)", 9 * 16 + 27 * 12 - 3 * 48,
      ["Tách cho có chung thừa số 9: 27 × 12 = 9 × 3 × 12 = 9 × 36; 3 × 48 = 3 × 3 × 16 = 9 × 16.", "9 × 16 + 9 × 36 − 9 × 16 = 9 × 36 = 324."]),
    Q("b20", "Numbers are drawn from the 60 integers 4 to 63. At least how many numbers must be drawn to ensure that there are two numbers whose sum is 40? (chắc chắn có hai số có tổng 40)", max_no_pair(4, 63, 40) + 1,
      ["Các cặp hai số khác nhau có tổng 40: 4 + 36, 5 + 35, ..., 19 + 21. Số đầu đi từ 4 đến 19 nên có 16 cặp.",
       "Số không có bạn cặp: số 20 (chỉ ghép được với chính nó) và các số từ 37 đến 63 (bạn cặp nhỏ hơn 4, không có trong dãy): 1 + 27 = 28 số.",
       "Xui nhất: lấy hết 28 số không có cặp và mỗi cặp 1 số: 28 + 16 = 44 số mà chưa có hai số nào tổng 40.", "Lấy thêm 1 số nữa là chắc chắn có: 44 + 1 = 45."]),
    Q("b08", "Find the value of 8 + 15 + 22 + ... + 113 + 120. (tổng dãy cách đều)", sum(range(8, 121, 7)),
      ["Các số cách nhau 7. Số các số: (120 − 8) : 7 + 1 = 16 + 1 = 17.", "Tổng = (số đầu + số cuối) × số các số : 2 = (8 + 120) × 17 : 2 = 64 × 17 = 1088."]),
    Q("b15", "Find the unit digit of 2 × 2 × 2 × ... × 2 (30 twos). (chữ số hàng đơn vị)", pow(2, 30, 10),
      ["Nhân dần các số 2 và chỉ giữ chữ số cuối: 2, 4, 8, 6, rồi lại 2, 4, 8, 6... Cứ 4 số 2 thì lặp lại.", "30 : 4 = 7 dư 2, nên lấy chữ số thứ 2 của nhóm 2, 4, 8, 6.", "Chữ số hàng đơn vị là 4."]),
    Q("b06", "In a Mathematics test, the average mark of 24 students is 80. If we do not count the 4 students who got 0 marks, what is the average mark? (không tính 4 bạn 0 điểm)", 24 * 80 // 20,
      ["Đổi trung bình ra tổng: tổng điểm cả lớp là 24 × 80 = 1920.", "4 bạn được 0 điểm không làm tổng thay đổi, chỉ bớt số bạn: còn 24 − 4 = 20 bạn.", "Trung bình mới: 1920 : 20 = 96."]),
    Q("b13", "A 9-digit number 2026A453B is divisible by 36. Find the greatest value of A × B. (chia hết cho 36 = chia hết cho 4 và 9)", ab1,
      ["36 = 4 × 9, nên số đó chia hết cho 4 và cho 9.", "Chia hết cho 4: số 3B (hai chữ số cuối) chia hết cho 4, nên B = 2 hoặc B = 6.",
       "Chia hết cho 9: tổng các chữ số 2 + 0 + 2 + 6 + A + 4 + 5 + 3 + B = 22 + A + B chia hết cho 9.", "B = 2: 24 + A chia hết cho 9, A = 3, tích 3 × 2 = 6. B = 6: 28 + A chia hết cho 9, A = 8, tích 8 × 6 = 48.", "Tích lớn nhất là 48."]),
    # ---- Phần C
    Q("b19", "A bag has 15 red, 24 blue and 31 yellow socks. At least how many socks must be drawn to ensure 3 pairs of EVERY colour? (3 đôi của mỗi màu)", 5 + 24 + 31 + 1,
      ["3 đôi là 6 chiếc. Cần mỗi màu có ít nhất 6 chiếc.", "Xui nhất: lấy hết 24 chiếc xanh và 31 chiếc vàng, còn màu đỏ (màu ít nhất) mới có 5 chiếc: 24 + 31 + 5 = 60 chiếc mà vẫn chưa đủ.", "Lấy thêm 1 chiếc nữa (chỉ còn tất đỏ) là đủ: 60 + 1 = 61."]),
    Q("b22", "Between 7:00 am and 9:00 pm on the same day, how many times do the hour hand and the minute hand overlap? (kim giờ và kim phút trùng nhau)", overlaps(7, 0, 21, 0),
      ["Hai kim trùng nhau khoảng một lần mỗi giờ, nhưng trong 12 giờ chỉ trùng 11 lần (không có lần nào giữa 11 giờ và 1 giờ, trừ lúc đúng 12 giờ).",
       "Các lúc trùng nhau: khoảng 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44, 9:49, 10:55.",
       "Từ 7 giờ sáng đến 9 giờ tối: 7:38, 8:44, 9:49, 10:55 (buổi sáng), 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44 (buổi chiều tối).", "Đếm được 13 lần."]),
    Q("b17", "Look at the picture. A big square is made of 4 equal rectangles around a small square. The big square has area 100 cm² and the small square has area 16 cm². Find the perimeter of one rectangle in cm. (hình vuông ghép từ 4 hình chữ nhật)", 2 * (7 + 3),
      ["Cạnh hình vuông lớn: 10 cm (vì 10 × 10 = 100). Cạnh hình vuông nhỏ: 4 cm (vì 4 × 4 = 16).",
       "Nhìn một cạnh của hình vuông lớn: chiều dài + chiều rộng của hình chữ nhật = 10 cm.", "Nhìn hình vuông nhỏ: chiều dài − chiều rộng = 4 cm.",
       "Chiều dài = (10 + 4) : 2 = 7 cm; chiều rộng = 10 − 7 = 3 cm. Chu vi một hình chữ nhật: (7 + 3) × 2 = 20 cm."],
      rects((0, 0, 7, 3), (7, 0, 3, 7), (3, 7, 7, 3), (0, 3, 3, 7), scale=18)),
    Q("b14", "A and B are prime numbers and A + B = 39. Find the value of A × B. (số nguyên tố)", 2 * 37,
      ["Số nguyên tố là số lớn hơn 1 chỉ chia hết cho 1 và chính nó (2, 3, 5, 7, 11, ...). Chỉ có số 2 là số nguyên tố chẵn.",
       "39 là số lẻ. Hai số lẻ cộng lại thành số chẵn, nên phải có một số chẵn, đó là số 2.", "Số kia: 39 − 2 = 37, đúng là số nguyên tố.", "A × B = 2 × 37 = 74."]),
    Q("b18", "Look at the picture. Moving only right or up along the lines, how many ways are there from A to B? (đường đi, có đoạn bị thiếu)", count_paths(3, 3, P1_miss),
      ["Ghi số cách đi đến mỗi giao điểm: các điểm ở cạnh dưới và cạnh trái ghi 1.", "Mỗi điểm = số ở điểm bên trái + số ở điểm bên dưới; chỗ thiếu đoạn nối thì chỉ cộng phía có đoạn nối.",
       "Ghi từng hàng từ dưới lên: 1, 1, 1, 1 / 1, 2, 2, 3 / 1, 3, 2, 5 / 1, 4, 6, 11.", "Chỗ thiếu đoạn: ở hàng thứ hai, điểm thứ ba chỉ nhận 2 từ bên trái; ở hàng thứ ba, điểm thứ ba chỉ nhận 2 từ bên dưới.", "Điểm B có số 11."], path_grid(3, 3, P1_miss)),
])

# ================================================================== THI THỬ VQG SỐ 2
D2_dots = {(0, 1), (2, 2)}
P2_miss = [((2, 1), (2, 2)), ((0, 2), (1, 2)), ((3, 0), (3, 1))]
cry2 = [10 * a + b for a in range(1, 10) for b in range(10) if a != b and (10 * a + b) * 9 == 100 * a + b]
q23 = sum(1 for c in itertools.combinations(range(1, 13), 3) if sum(c) == 12)

t2 = vqg(2, [
    Q("b12", "A 3-digit number is divided by 4, by 6 and by 9, and the remainder is always 1. Find the minimum value of this 3-digit number. (chia cho 4, 6, 9 đều dư 1; nhỏ nhất)", min(x for x in range(100, 1000) if x % 36 == 1),
      ["Bớt số dư 1 thì số đó chia hết cho cả 4, 6 và 9.", "Số nhỏ nhất (khác 0) chia hết cho cả 4, 6 và 9 là 36 (36 : 4 = 9; 36 : 6 = 6; 36 : 9 = 4).",
       "Các số chia hết cho 36: 36, 72, 108, ... Số có 3 chữ số nhỏ nhất là 108.", "Số cần tìm: 108 + 1 = 109."]),
    Q("b06", "Find the average of these 7 numbers: 13, 28, 34, 19, 45, 22, 35. (trung bình cộng)", (13 + 28 + 34 + 19 + 45 + 22 + 35) // 7,
      ["Cộng 7 số: 13 + 28 + 34 + 19 + 45 + 22 + 35 = 196.", "Trung bình cộng: 196 : 7 = 28."]),
    Q("b07", "Find the value of 25 × 44 + 75 × 52. (tính nhanh)", 25 * 44 + 75 * 52,
      ["Tách 75 = 25 × 3, nên 75 × 52 = 25 × 3 × 52 = 25 × 156.", "25 × 44 + 25 × 156 = 25 × (44 + 156) = 25 × 200 = 5000."]),
    Q("b11", "The difference between A and B is 468. A is 10 times of B. Find the value of B. (hiệu; A gấp 10 lần B)", 468 // 9,
      ["Coi B là 1 phần thì A là 10 phần. A hơn B: 10 − 1 = 9 phần.", "B = 468 : 9 = 52. Thử lại: A = 520; 520 − 52 = 468. Đúng."]),
    Q("b12", "Find the sum of the highest common factor and the lowest common multiple of 28 and 42. (tổng ước chung lớn nhất và bội chung nhỏ nhất)", math.gcd(28, 42) + 28 * 42 // math.gcd(28, 42),
      ["28 = 2 × 2 × 7; 42 = 2 × 3 × 7.", "Ước chung lớn nhất lấy phần chung: 2 × 7 = 14.", "Bội chung nhỏ nhất lấy đủ: 2 × 2 × 3 × 7 = 84.", "Tổng: 14 + 84 = 98."]),
    Q("b10", "While doing multiplication, Hoa wrongly writes the multiplier 36 as 63. The new result is 405 more than the correct one. What is the correct product? (viết nhầm thừa số)", 15 * 36,
      ["Viết nhầm 36 thành 63, thừa số đó tăng 63 − 36 = 27.", "Thừa số kia nhân thêm 27 lần, nên tích tăng 27 × (thừa số kia) = 405. Thừa số kia: 405 : 27 = 15.", "Tích đúng: 15 × 36 = 540."]),
    Q("b04", "Ron has 18 coins of $2 and $5, worth $57 in total. How many $5 coins does he have? (tiền xu, giả thiết tạm)", next(f for f in range(19) if 5 * f + 2 * (18 - f) == 57),
      ["Đề hỏi số xu 5 đô-la, nên giả sử cả 18 xu đều là xu 2 đô-la: 18 × 2 = 36 đô-la.", "Còn thiếu: 57 − 36 = 21 đô-la. Mỗi xu 5 đô-la hơn xu 2 đô-la: 5 − 2 = 3 đô-la.", "Số xu 5 đô-la: 21 : 3 = 7. Thử lại: 7 × 5 + 11 × 2 = 35 + 22 = 57. Đúng."]),
    Q("b13", "How many 2-digit numbers are divisible by both 3 and 4? (chia hết cho cả 3 và 4)", sum(1 for x in range(10, 100) if x % 12 == 0),
      ["Chia hết cho cả 3 và 4 là chia hết cho 12.", "Các số có 2 chữ số chia hết cho 12: 12, 24, 36, ..., 96.", "Số các số: (96 − 12) : 12 + 1 = 7 + 1 = 8."]),
    Q("b02", "Today is Thursday. Which day of the week was it 200 days ago? Write the answer in English. (200 ngày trước)", ["Sunday"],
      ["200 = 7 × 28 + 4: lùi 28 tuần tròn vẫn là thứ Năm.", "\"Ago\" là đếm LÙI thêm 4 ngày: thứ Tư, thứ Ba, thứ Hai, Chủ nhật.", "Đáp án Sunday."]),
    Q("b16", "Look at the picture (2 rows, 4 columns). How many rectangles are there? Squares are also rectangles. (đếm hình chữ nhật)", rects_containing(2, 4),
      ["Hình chữ nhật được tạo bởi 2 đường ngang và 2 đường dọc.", "Có 3 đường ngang, chọn 2 đường: 2 + 1 = 3 cách. Có 5 đường dọc, chọn 2 đường: 4 + 3 + 2 + 1 = 10 cách.", "Số hình: 3 × 10 = 30."], grid(2, 4)),
    # ---- B
    Q("b16", "Look at the picture (3 rows, 5 columns). How many squares are there? (đếm hình vuông mọi cỡ)", squares(3, 5),
      ["Đếm theo cỡ. Hình vuông 1 ô: 3 × 5 = 15.", "Hình vuông 2 × 2 ô: (3 − 1) × (5 − 1) = 2 × 4 = 8.", "Hình vuông 3 × 3 ô: 1 × 3 = 3.", "Tổng: 15 + 8 + 3 = 26."], grid(3, 5)),
    Q("b09", "Define a ★ b = a × b − a − b. Find the value of (4 ★ 5) ★ 3. (phép toán mới)", (lambda f: f(f(4, 5), 3))(lambda a, b: a * b - a - b),
      ["Tính trong ngoặc trước: 4 ★ 5 = 4 × 5 − 4 − 5 = 20 − 9 = 11.", "Rồi 11 ★ 3 = 11 × 3 − 11 − 3 = 33 − 14 = 19."]),
    Q("b10", "Each letter is a different digit and AB × 9 = A0B (a 3-digit number). Find the 2-digit number AB. (chữ thay chữ số)", cry2[0],
      ["AB × 9 = (10 × A + B) × 9 = 90 × A + 9 × B. Số A0B = 100 × A + B.", "Hai bên bằng nhau: 90 × A + 9 × B = 100 × A + B, nên 8 × B = 10 × A, tức là 4 × B = 5 × A.", "A, B là chữ số nên A = 4, B = 5.", "AB = 45. Thử lại: 45 × 9 = 405. Đúng."]),
    Q("b16", "Look at the picture (4 rows, 4 columns). How many rectangles contain BOTH black dots? (chứa cả hai dấu chấm)", rects_containing(4, 4, D2_dots),
      ["Hai chấm ở hàng 1 cột 2 và hàng 3 cột 3. Hình phải chứa cả hai.", "Cạnh trái: đường dọc bên trái cột 2, có 2 cách. Cạnh phải: đường dọc bên phải cột 3, có 2 cách.",
       "Cạnh trên: phải ở trên hàng 1, chỉ có 1 cách. Cạnh dưới: phải ở dưới hàng 3, có 2 cách.", "Số hình: 2 × 2 × 1 × 2 = 8."], grid(4, 4, marks=D2_dots)),
    Q("b07", "Find the value of 33 : 4 + 27 : 8 − 21 : 4 + 13 : 8. (đưa về cùng số chia)", (66 + 27 - 42 + 13) // 8,
      ["Đưa về cùng chia cho 8: nhân cả số bị chia và số chia với 2: 33 : 4 = 66 : 8; 21 : 4 = 42 : 8.", "Biểu thức = (66 + 27 − 42 + 13) : 8 = 64 : 8 = 8."]),
    Q("b20", "Numbers are drawn from the 60 integers 10 to 69. At least how many numbers must be drawn to ensure that there are two numbers whose sum is 70? (chắc chắn có hai số tổng 70)", max_no_pair(10, 69, 70) + 1,
      ["Cặp hai số khác nhau tổng 70: 10 + 60, 11 + 59, ..., 34 + 36. Số đầu từ 10 đến 34: 25 cặp.",
       "Số không có bạn cặp: số 35 (chỉ ghép với chính nó) và các số 61 đến 69 (bạn cặp nhỏ hơn 10): 1 + 9 = 10 số.", "Xui nhất: 10 số không cặp + mỗi cặp 1 số = 10 + 25 = 35 số mà chưa có.", "Cần lấy: 35 + 1 = 36."]),
    Q("b08", "Find the value of 100 − 98 + 96 − 94 + ... + 4 − 2. (cộng trừ xen kẽ)", sum(range(100, 0, -4)) - sum(range(98, 0, -4)),
      ["Dãy 100, 98, ..., 2 là các số chẵn, có (100 − 2) : 2 + 1 = 50 số, ghép được 25 cặp.", "Mỗi cặp (100 − 98), (96 − 94), ... đều bằng 2.", "Kết quả: 25 × 2 = 50."]),
    Q("b15", "Find the unit digit of 3 × 3 × 3 × ... × 3 (2026 threes). (chữ số hàng đơn vị)", pow(3, 2026, 10),
      ["Nhân dần các số 3, chữ số cuối là 3, 9, 7, 1 rồi lặp lại; nhóm dài 4.", "2026 : 4 = 506 dư 2, nên lấy chữ số thứ 2 của nhóm 3, 9, 7, 1.", "Chữ số hàng đơn vị là 9."]),
    Q("b06", "In a test, the average mark of 20 boys is 84 and the average mark of 10 girls is 78. What is the average mark of all 30 students? (trung bình chung)", (20 * 84 + 10 * 78) // 30,
      ["Không lấy trung bình của hai trung bình! Đổi ra tổng điểm: nam 20 × 84 = 1680; nữ 10 × 78 = 780.", "Tổng cả lớp: 1680 + 780 = 2460, chia cho 30 bạn: 2460 : 30 = 82."]),
    Q("b13", "How many integers from 1 to 200 are divisible by neither 2 nor 5? (không chia hết cho 2, không chia hết cho 5)", sum(1 for x in range(1, 201) if x % 2 and x % 5),
      ["Đếm các số chia hết cho 2 hoặc 5 rồi lấy 200 trừ đi.", "Chia hết cho 2: 100 số. Chia hết cho 5: 40 số. Chia hết cho cả 2 và 5 (cho 10): 20 số.", "Chia hết cho 2 hoặc 5: 100 + 40 − 20 = 120 số.", "Không chia hết cho 2 và không chia hết cho 5: 200 − 120 = 80."]),
    # ---- C
    Q("b19", "A bag has 10 red, 20 blue and 30 green balls. At least how many balls must be drawn to ensure at least 5 balls of each of two different colours? (mỗi màu trong 2 màu có ít nhất 5 quả)", 30 + 4 + 4 + 1,
      ["Xui nhất: lấy hết 30 quả xanh lá (màu nhiều nhất), hai màu còn lại mỗi màu 4 quả: 30 + 4 + 4 = 38 quả, mới có 1 màu đủ 5.", "Lấy thêm 1 quả, quả đó thuộc màu đỏ hoặc xanh dương, màu đó thành 5 quả: 38 + 1 = 39."]),
    Q("b22", "From 9:00 am to 9:00 pm on the same day, how many times do the hour hand and the minute hand overlap? (kim giờ và kim phút trùng nhau)", overlaps(9, 0, 21, 0),
      ["Trong 12 giờ, hai kim trùng nhau 11 lần, vào khoảng 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44, 9:49, 10:55.",
       "Lúc 9:00 sáng hai kim KHÔNG trùng nhau (kim giờ ở số 9, kim phút ở số 12).", "Từ 9 giờ sáng đến 9 giờ tối: 9:49, 10:55, 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44.", "Đếm được 11 lần."]),
    Q("b23", "In how many ways can 12 be written as the sum of 3 different whole numbers greater than 0? (1 + 2 + 9 and 9 + 2 + 1 count as the same way) (tách 12 thành tổng 3 số khác nhau)", q23,
      ["Viết số bé nhất trước, các số tăng dần để không đếm trùng.", "Số bé nhất là 1: 1 + 2 + 9, 1 + 3 + 8, 1 + 4 + 7, 1 + 5 + 6 (4 cách).", "Số bé nhất là 2: 2 + 3 + 7, 2 + 4 + 6 (2 cách). Số bé nhất là 3: 3 + 4 + 5 (1 cách).", "Tổng: 4 + 2 + 1 = 7 cách."]),
    Q("b17", "Look at the picture. A rectangle is made of 1 big square and 2 equal small squares. The perimeter of the rectangle is 60 cm. Find the area of the big square in cm². (hình chữ nhật ghép từ hình vuông)", (60 // 10 * 2) ** 2,
      ["Gọi cạnh hình vuông nhỏ là 1 đoạn. Hai hình vuông nhỏ chồng lên nhau cao bằng cạnh hình vuông lớn, nên cạnh hình vuông lớn là 2 đoạn.",
       "Hình chữ nhật dài 2 + 1 = 3 đoạn, rộng 2 đoạn. Chu vi = (3 + 2) × 2 = 10 đoạn.", "1 đoạn = 60 : 10 = 6 cm, nên cạnh hình vuông lớn = 12 cm.", "Diện tích hình vuông lớn: 12 × 12 = 144 cm²."],
      rects((0, 0, 12, 12), (12, 0, 6, 6), (12, 6, 6, 6), scale=10)),
    Q("b18", "In how many ways can the letters in the word \"APPLE\" be arranged so that the two P's are together? (xếp chữ cái, hai chữ P cạnh nhau)", len({p for p in itertools.permutations("APPLE") if "PP" in "".join(p)}),
      ["Buộc hai chữ P thành một khối \"PP\". Hai chữ P giống nhau nên đổi chỗ trong khối không tạo cách mới.", "Còn lại 4 \"thứ\" để xếp: A, PP, L, E, đều khác nhau.", "Số cách xếp 4 thứ khác nhau: 4 × 3 × 2 × 1 = 24."]),
])

# ================================================================== THI THỬ VQG SỐ 3
P3_miss = [((1, 3), (2, 3)), ((1, 1), (1, 2)), ((3, 2), (4, 2))]
d3a, d3b = dt.date(2027, 3, 1), dt.date(2027, 6, 1)
w3 = [1, 2, 4, 6]


def measurable(ws):
    return {sum(c) for k in range(1, len(ws) + 1) for c in itertools.combinations(ws, k)}


lost3 = [w for w in w3 if not {7, 9} & measurable([x for x in w3 if x != w])]
n3_8 = sum(1 for a in range(10) for b in range(10) if int(f"7{a}2{b}") % 45 == 0)

t3 = vqg(3, [
    Q("b12", "A 3-digit number is divided by 5 and by 7 to get a remainder of 3 each time. Find the minimum value of this 3-digit number. (chia cho 5 và 7 đều dư 3)", min(x for x in range(100, 1000) if x % 35 == 3),
      ["Bớt 3 thì số đó chia hết cho cả 5 và 7, tức là chia hết cho 35.", "Các số chia hết cho 35: 35, 70, 105, ... Số đó bớt 3 phải không nhỏ hơn 100 − 3 = 97, nhỏ nhất là 105.", "Số cần tìm: 105 + 3 = 108."]),
    Q("b06", "The average of 5 numbers is 46. Four of them are 38, 51, 44 and 49. Find the fifth number. (trung bình cộng, tìm số còn lại)", 5 * 46 - 38 - 51 - 44 - 49,
      ["Tổng 5 số: 5 × 46 = 230.", "Bốn số đã biết: 38 + 51 + 44 + 49 = 182.", "Số thứ năm: 230 − 182 = 48."]),
    Q("b07", "Find the value of 37 × 99 + 37. (tính nhanh)", 37 * 100,
      ["Viết 37 = 37 × 1: 37 × 99 + 37 × 1 = 37 × (99 + 1) = 37 × 100 = 3700."]),
    Q("b05", "The sum of father's and mother's ages is 70 this year. Father's age 4 years ago is equal to mother's age 2 years later. How old is father this year? (tuổi)", (70 + 6) // 2,
      ["Tuổi bố 4 năm trước bằng tuổi mẹ 2 năm sau, nên bố hơn mẹ 4 + 2 = 6 tuổi.", "Tổng 70, hiệu 6: tuổi bố = (70 + 6) : 2 = 38.", "Thử lại: mẹ 32 tuổi; 38 − 4 = 34 và 32 + 2 = 34. Đúng."]),
    Q("b12", "Find the lowest common multiple of 12, 15 and 20. (bội chung nhỏ nhất)", 60,
      ["Bội chung nhỏ nhất là số nhỏ nhất (khác 0) chia hết cho cả 12, 15 và 20.", "Thử các số chia hết cho 20: 20 (không chia hết cho 12), 40 (không), 60: 60 : 12 = 5; 60 : 15 = 4; 60 : 20 = 3.", "Đáp án 60."]),
    Q("b03", "Students stand in a rectangle formation. Tom has 5 students on his left and 7 on his right, 4 in front of him and 6 behind him. How many students are there? (đội hình chữ nhật)", (5 + 7 + 1) * (4 + 6 + 1),
      ["Một hàng ngang có: 5 + 7 + 1 = 13 bạn (nhớ cộng cả Tom).", "Số hàng: 4 + 6 + 1 = 11 hàng.", "Số học sinh: 13 × 11 = 143."]),
    Q("b04", "There are chickens and rabbits: 50 heads and 136 legs in total. How many rabbits are there? (gà, thỏ)", next(r for r in range(51) if 4 * r + 2 * (50 - r) == 136),
      ["Đề hỏi số thỏ, nên giả sử cả 50 con đều là gà: 50 × 2 = 100 chân.", "Thiếu: 136 − 100 = 36 chân. Mỗi con thỏ hơn gà 2 chân.", "Số thỏ: 36 : 2 = 18."]),
    Q("b13", "How many 4-digit numbers of the form 7A2B are divisible by 45? (dạng 7A2B chia hết cho 45)", n3_8,
      ["45 = 5 × 9. Chia hết cho 5 nên B = 0 hoặc B = 5.", "Chia hết cho 9: 7 + A + 2 + B chia hết cho 9.", "B = 0: 9 + A chia hết cho 9, A = 0 hoặc A = 9 (số 7020, 7920). B = 5: 14 + A chia hết cho 9, A = 4 (số 7425).", "Có 3 số."]),
    Q("b02", f"1 March 2027 is a {wd(d3a)}. Which day of the week is 1 June 2027? Write the answer in English. (thứ trong tuần)", [wd(d3b)],
      ["Đếm ngày từ 1 tháng 3 đến 1 tháng 6: tháng 3 có 31 ngày, tháng 4 có 30 ngày, tháng 5 có 31 ngày: 31 + 30 + 31 = 92 ngày.", "92 = 7 × 13 + 1: qua 13 tuần vẫn là thứ Hai, đếm tiếp 1 ngày là thứ Ba.", f"Đáp án {wd(d3b)}."]),
    Q("b16", "There are 12 points and no three of them are on the same straight line. How many line segments can be formed by joining 2 points? (đoạn thẳng nối 2 điểm)", math.comb(12, 2),
      ["Mỗi điểm nối được với 11 điểm còn lại: 12 × 11 = 132.", "Nhưng mỗi đoạn thẳng được đếm 2 lần (đoạn AB và đoạn BA là một), nên chia 2: 132 : 2 = 66."]),
    # ---- B
    Q("b17", "A rectangle has an area of 60 cm². Its length and width are whole numbers. Find the smallest possible perimeter in cm. (chu vi nhỏ nhất)", min(2 * (a + 60 // a) for a in range(1, 61) if 60 % a == 0),
      ["Viết 60 thành tích hai số: 1 × 60, 2 × 30, 3 × 20, 4 × 15, 5 × 12, 6 × 10.", "Hai cạnh càng gần nhau thì chu vi càng nhỏ: chọn 6 và 10.", "Chu vi: (6 + 10) × 2 = 32 cm."]),
    Q("b09", "If 2 ▲ 3 = 2 × 3 × 4 and 3 ▲ 2 = 3 × 4, find the value of 4 ▲ 3. (phép toán mới cho bằng ví dụ)", 4 * 5 * 6,
      ["Nhìn ví dụ: số thứ nhất là số bắt đầu, số thứ hai là số các thừa số, mỗi thừa số tăng thêm 1.", "4 ▲ 3 là nhân 3 số liền nhau bắt đầu từ 4: 4 × 5 × 6 = 120."]),
    Q("b10", "Minh divided a number by 7 and got a quotient of 36 and a remainder of 5. He should have divided it by 9. What is the correct quotient? (chia nhầm số chia)", (7 * 36 + 5) // 9,
      ["Tìm lại số ban đầu: số bị chia = số chia × thương + số dư = 7 × 36 + 5 = 257.", "Chia đúng: 257 : 9 = 28 dư 5.", "Thương đúng là 28."]),
    Q("b16", "Look at the picture. How many triangles are there? (đếm tam giác, có đường cắt ngang)", 2 * math.comb(4, 2),
      ["Từ đỉnh trên cùng có 4 đường xuống đáy. Mỗi tam giác có đỉnh ở trên cùng và cạnh đáy nằm trên đường ngang ở giữa hoặc trên đường đáy.",
       "Trên mỗi đường ngang có 4 điểm, chọn 2 điểm: 3 + 2 + 1 = 6 cách, nên mỗi đường ngang cho 6 tam giác.", "Có 2 đường ngang: 6 × 2 = 12 tam giác."], fan(4, cross=True)),
    Q("b01", "1 = 1 × 1, 1 + 3 = 2 × 2, 1 + 3 + 5 = 3 × 3. Find the value of 1 + 3 + 5 + ... + 37 + 39. (tổng các số lẻ liên tiếp từ 1)", sum(range(1, 40, 2)),
      ["Từ 1 đến 39 có (39 − 1) : 2 + 1 = 20 số lẻ.", "Theo quy luật, tổng của 20 số lẻ đầu tiên là 20 × 20 = 400."]),
    Q("b08", "Using the method S = 2 × S − S, find the value of 2 + 4 + 8 + 16 + ... + 256 + 512. (dãy gấp đôi)", sum(2 ** k for k in range(1, 10)),
      ["Gọi tổng là S. Nhân đôi: 2 × S = 4 + 8 + ... + 512 + 1024.", "Lấy 2 × S trừ S, các số ở giữa mất đi: S = 1024 − 2 = 1022."]),
    Q("b15", "Find the unit digit of 17 × 27 × 37 × 47 × 57 × 67 × 77 × 87 × 97. (chữ số hàng đơn vị)", (17 * 27 * 37 * 47 * 57 * 67 * 77 * 87 * 97) % 10,
      ["Chỉ cần nhân các chữ số cuối: có 9 thừa số đều tận cùng là 7.", "Nhân dần các số 7, chữ số cuối là 7, 9, 3, 1 rồi lặp lại; nhóm dài 4.", "9 : 4 = 2 dư 1, lấy chữ số thứ 1 của nhóm: 7."]),
    Q("b17", "A cube has a volume of 64 cm³. It is cut into small cubes with side 2 cm. Find the total surface area of all the small cubes in cm². (diện tích toàn phần)", (4 // 2) ** 3 * 6 * 2 * 2,
      ["64 = 4 × 4 × 4, nên cạnh hình lập phương lớn là 4 cm.", "Mỗi cạnh chia được 4 : 2 = 2 khối nhỏ, nên có 2 × 2 × 2 = 8 khối nhỏ.", "Một khối nhỏ có 6 mặt, mỗi mặt 2 × 2 = 4 cm², diện tích toàn phần 24 cm².", "Tổng: 24 × 8 = 192 cm²."]),
    Q("b13", "How many 3-digit numbers are divisible by either 6 or 9? (chia hết cho 6 hoặc 9)", sum(1 for x in range(100, 1000) if x % 6 == 0 or x % 9 == 0),
      ["Chia hết cho 6: từ 102 đến 996, có (996 − 102) : 6 + 1 = 150 số.", "Chia hết cho 9: từ 108 đến 999, có (999 − 108) : 9 + 1 = 100 số.",
       "Chia hết cho cả 6 và 9 (tức là cho 18): từ 108 đến 990, có (990 − 108) : 18 + 1 = 50 số, bị đếm hai lần.", "Kết quả: 150 + 100 − 50 = 200."]),
    Q("b21", "We have 4 masses: 1 g, 2 g, 4 g and 6 g. After we give up one of them, we cannot measure 7 g and 9 g anymore. What is the mass given up (in g)? Masses can only be placed on the same side. (quả cân)", lost3[0],
      ["Quả cân đặt cùng một bên nên khối lượng cân được là tổng của một vài quả.", "Các cách được 7 g: 1 + 6; 1 + 2 + 4. Các cách được 9 g: 1 + 2 + 6.", "Quả 1 g có mặt trong MỌI cách. Bỏ quả 1 g thì không cân được 7 g và 9 g nữa.", "Đáp án 1."]),
    # ---- C
    Q("b19", "A drawer has 8 white, 12 black and 20 grey socks. At least how many socks must be taken out to ensure 2 pairs of black socks? (chắc chắn có 2 đôi tất đen)", 8 + 20 + 3 + 1,
      ["2 đôi tất đen là 4 chiếc đen.", "Xui nhất: lấy hết 8 chiếc trắng và 20 chiếc xám, và 3 chiếc đen: 8 + 20 + 3 = 31 chiếc mà chưa đủ.", "Lấy thêm 1 chiếc (chỉ còn tất đen): 31 + 1 = 32."]),
    Q("b22", "From 1:30 pm to 11:30 pm on the same day, how many times do the hour hand and the minute hand overlap? (kim giờ và kim phút trùng nhau)", overlaps(13, 30, 23, 30),
      ["Hai kim trùng nhau vào khoảng 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44, 9:49, 10:55.", "Lúc 1:05 đã qua trước 1:30. Từ 1:30 chiều đến 11:30 tối: 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44, 9:49, 10:55.", "Đếm được 9 lần."]),
    Q("b06", "There are 4 numbers. Choosing 3 of them each time, the averages are 30, 33, 36 and 41. Find the average of all 4 numbers. (trung bình của 3 số)", 3 * (30 + 33 + 36 + 41) // 3 // 4,
      ["Đổi ra tổng: tổng của các bộ 3 số là 90, 99, 108, 123.", "Cộng 4 tổng lại: 90 + 99 + 108 + 123 = 420. Mỗi số có mặt trong 3 bộ, nên 420 bằng 3 lần tổng 4 số.",
       "Tổng 4 số: 420 : 3 = 140. Trung bình 4 số: 140 : 4 = 35."]),
    Q("b18", "Choose 3 different digits from 0, 1, 3, 4, 6 to form 3-digit numbers. How many even numbers are there? (số chẵn, chữ số khác nhau)", three_digit([0, 1, 3, 4, 6], lambda p: p[2] % 2 == 0),
      ["Số chẵn thì chữ số cuối là 0, 4 hoặc 6. Chia trường hợp vì chữ số 0 không đứng đầu.", "Chữ số cuối là 0: hàng trăm 4 cách, hàng chục 3 cách: 12 số.",
       "Chữ số cuối là 4: hàng trăm 3 cách (không được 0 và 4), hàng chục 3 cách: 9 số. Chữ số cuối là 6: cũng 9 số.", "Tổng: 12 + 9 + 9 = 30."]),
    Q("b18", "Look at the picture. Moving only right or up along the lines, how many ways are there from A to B? (đường đi, có đoạn bị thiếu)", count_paths(4, 3, P3_miss),
      ["Ghi số cách đi đến mỗi giao điểm: cạnh dưới và cạnh trái ghi 1; mỗi điểm = trái + dưới, thiếu đoạn nối thì chỉ cộng phía có đoạn nối.",
       "Ghi từng hàng từ dưới lên: 1, 1, 1, 1, 1 / 1, 2, 3, 4, 5 / 1, 1, 4, 8, 5 / 1, 2, 4, 12, 17.", "Chỗ thiếu đoạn: điểm thứ hai của hàng thứ ba chỉ nhận 1 từ bên trái; điểm cuối hàng thứ ba chỉ nhận 5 từ bên dưới; điểm thứ ba hàng trên cùng chỉ nhận 4 từ bên dưới.", "Điểm B có số 17."], path_grid(4, 3, P3_miss)),
])

# ================================================================== ĐỀ LUYỆN 1
STAIR2 = [(0, 0), (4, 0), (4, 2), (8, 2), (8, 5), (12, 5), (12, 8), (0, 8)]
d4a = dt.date(2026, 12, 20)
d4b = dt.date(2027, 2, 20)
dig5 = sum(1 for x in range(100, 1000) if sum(map(int, str(x))) == 5)

l1 = luyen(1, [
    Q("b01", "What is the number \"?\" in the sequence 3, 4, 7, 12, 19, ?, 39? (quy luật dãy số)", 28,
      ["Tính khoảng cách giữa hai số liền nhau: 4 − 3 = 1, 7 − 4 = 3, 12 − 7 = 5, 19 − 12 = 7.", "Khoảng cách là các số lẻ tăng dần 1, 3, 5, 7, nên tiếp theo là 9 và 11.", "? = 19 + 9 = 28. Thử lại: 28 + 11 = 39. Đúng."]),
    Q("b04", "Nick has 25 coins of $2 and $5, worth $80 in total. How many $5 coins does he have? (tiền xu)", next(f for f in range(26) if 5 * f + 2 * (25 - f) == 80),
      ["Đề hỏi số xu 5 đô-la, nên giả sử cả 25 xu đều là xu 2 đô-la: 25 × 2 = 50 đô-la.", "Còn thiếu: 80 − 50 = 30 đô-la. Mỗi xu 5 đô-la hơn xu 2 đô-la 3 đô-la.", "Số xu 5 đô-la: 30 : 3 = 10. Thử lại: 10 × 5 + 15 × 2 = 50 + 30 = 80. Đúng."]),
    Q("b02", f"20 December 2026 is a {wd(d4a)}. Which day of the week is 20 February 2027? Write the answer in English. (ngày tháng)", [wd(d4b)],
      ["Từ 20 tháng 12 đến 20 tháng 1 là 31 ngày (tháng 12 có 31 ngày). Từ 20 tháng 1 đến 20 tháng 2 là 31 ngày (tháng 1 có 31 ngày).", "Tổng: 31 + 31 = 62 ngày. 62 = 7 × 8 + 6.", "Từ Chủ nhật đếm tiếp 6 ngày: thứ Hai, Ba, Tư, Năm, Sáu, Bảy.", f"Đáp án {wd(d4b)}."]),
    Q("b03", "On day 1, Yan ate 4 more than one half of his candies. On day 2, he ate 3 less than one half of the remaining candies. Finally, 20 candies were left. How many candies did he have at first? (tính ngược từ cuối)", 76,
      ["Ngày 2 ăn một nửa bớt 3 viên, nên phần còn lại 20 viên là một nửa THÊM 3 viên. Một nửa số kẹo trước ngày 2: 20 − 3 = 17, số kẹo trước ngày 2: 17 × 2 = 34.",
       "Ngày 1 ăn một nửa thêm 4 viên, nên 34 viên còn lại là một nửa BỚT 4 viên. Một nửa số kẹo ban đầu: 34 + 4 = 38.", "Số kẹo ban đầu: 38 × 2 = 76.", "Thử lại: ngày 1 ăn 38 + 4 = 42, còn 34; ngày 2 ăn 17 − 3 = 14, còn 20. Đúng."]),
    Q("b06", "In a test, the average mark of 30 students is 60. The lowest mark is 20. At most how many students can get 100 marks? (nhiều nhất bao nhiêu bạn được 100 điểm)", (30 * 60 - 30 * 20) // 80,
      ["Tổng điểm: 30 × 60 = 1800. Giả sử cả 30 bạn đều được điểm thấp nhất 20: tổng 600.", "Còn thiếu: 1800 − 600 = 1200 điểm. Mỗi bạn đổi từ 20 lên 100 điểm thì tổng tăng 80 điểm.", "1200 : 80 = 15. Nhiều nhất 15 bạn được 100 điểm."]),
    Q("b08", "Find the value of 7 + 12 + 17 + ... + 92 + 97. (tổng dãy cách đều)", sum(range(7, 98, 5)),
      ["Các số cách nhau 5. Số các số: (97 − 7) : 5 + 1 = 18 + 1 = 19.", "Tổng = (7 + 97) × 19 : 2 = 104 × 19 : 2 = 52 × 19 = 988."]),
    Q("b08", "Using the method S = 3 × S − S, find the value of 1 + 3 + 9 + 27 + 81 + 243 + 729. (dãy gấp ba)", sum(3 ** k for k in range(7)),
      ["Gọi tổng là S. Nhân 3: 3 × S = 3 + 9 + 27 + 81 + 243 + 729 + 2187.", "3 × S − S = 2 × S = 2187 − 1 = 2186 (các số ở giữa mất đi).", "S = 2186 : 2 = 1093."]),
    Q("b08", "The sum of 7 consecutive numbers is 196. Find the largest number. (7 số liên tiếp)", 196 // 7 + 3,
      ["7 số liên tiếp là số lẻ các số, nên số ở giữa = tổng : 7 = 196 : 7 = 28.", "Số ở giữa là số thứ 4; số lớn nhất là số thứ 7, hơn số giữa 3 đơn vị: 28 + 3 = 31.", "Thử lại: 25 + 26 + 27 + 28 + 29 + 30 + 31 = 196. Đúng."]),
    Q("b10", "When adding two numbers, Bin wrote the units digit 6 of one number as 9 and its tens digit 3 as 8. His wrong sum was 245. What is the correct sum? (viết nhầm chữ số)", 245 - 3 - 50,
      ["Viết nhầm chữ số hàng đơn vị 6 thành 9: số đó tăng 9 − 6 = 3.", "Viết nhầm chữ số hàng chục 3 thành 8: tăng 8 − 3 = 5 chục, tức là 50.", "Tổng sai lớn hơn tổng đúng 3 + 50 = 53. Tổng đúng: 245 − 53 = 192."]),
    Q("b07", "Find the value of 125 × 48. (tính nhanh)", 125 * 48,
      ["Tách 48 = 8 × 6, vì 125 × 8 = 1000 là số tròn.", "125 × 48 = 125 × 8 × 6 = 1000 × 6 = 6000."]),
    Q("b11", "A is 7 times of B. The product of A and B is 1008. Find the value of A. (tích; gấp 7 lần)", 84,
      ["A = 7 × B, nên A × B = 7 × B × B = 1008.", "B × B = 1008 : 7 = 144 = 12 × 12, nên B = 12.", "A = 12 × 7 = 84."]),
    Q("b13", "How many integers from 1 to 150 are divisible by either 4 or 6? (chia hết cho 4 hoặc 6)", sum(1 for x in range(1, 151) if x % 4 == 0 or x % 6 == 0),
      ["Chia hết cho 4: 150 : 4 = 37 dư 2, có 37 số. Chia hết cho 6: 150 : 6 = 25 số.", "Chia hết cho cả 4 và 6 là chia hết cho 12 (không phải 24!): 150 : 12 = 12 dư 6, có 12 số.", "Kết quả: 37 + 25 − 12 = 50."]),
    Q("b13", "How many 3-digit numbers are divisible by both 6 and 8? (chia hết cho cả 6 và 8)", sum(1 for x in range(100, 1000) if x % 24 == 0),
      ["Chia hết cho cả 6 và 8 là chia hết cho 24 (số nhỏ nhất chia hết cho cả 6 và 8; không phải 48).", "Số có 3 chữ số nhỏ nhất chia hết cho 24 là 120, lớn nhất là 984.", "Số các số: (984 − 120) : 24 + 1 = 36 + 1 = 37."]),
    Q("b14", "How many factors does 180 have? (số ước)", factors(180),
      ["180 = 2 × 2 × 3 × 3 × 5. Số 2 có 2 lần, số 3 có 2 lần, số 5 có 1 lần.", "Số ước = (2 + 1) × (2 + 1) × (1 + 1) = 3 × 3 × 2 = 18."]),
    Q("b13", "A 6-digit number 32A45B is divisible by 72. Find A + B. (chia hết cho 72 = chia hết cho 8 và 9)", sum(next((a, b) for a in range(10) for b in range(10) if int(f"32{a}45{b}") % 72 == 0)),
      ["72 = 8 × 9. Chia hết cho 8: số tạo bởi 3 chữ số cuối 45B chia hết cho 8. Thử: 456 : 8 = 57, nên B = 6.", "Chia hết cho 9: 3 + 2 + A + 4 + 5 + 6 = 20 + A chia hết cho 9, nên A = 7.", "A + B = 7 + 6 = 13."]),
    Q("b16", "Look at the picture (3 rows, 3 columns). How many rectangles are there? Squares are also rectangles. (đếm hình chữ nhật)", rects_containing(3, 3),
      ["Có 4 đường ngang, chọn 2 đường: 3 + 2 + 1 = 6 cách. Có 4 đường dọc, chọn 2: 6 cách.", "Số hình chữ nhật: 6 × 6 = 36."], grid(3, 3)),
    Q("b16", "How many squares of all sizes are there in a 4 × 4 grid of small squares? (đếm hình vuông)", squares(4, 4),
      ["Cỡ 1 ô: 4 × 4 = 16. Cỡ 2 × 2: 3 × 3 = 9. Cỡ 3 × 3: 2 × 2 = 4. Cỡ 4 × 4: 1.", "Tổng: 16 + 9 + 4 + 1 = 30."]),
    Q("b17", "A rectangle has an area of 72 cm² and whole-number sides. Find the smallest possible perimeter in cm. (chu vi nhỏ nhất)", min(2 * (a + 72 // a) for a in range(1, 73) if 72 % a == 0),
      ["Viết 72 thành tích: 1 × 72, 2 × 36, 3 × 24, 4 × 18, 6 × 12, 8 × 9.", "Hai cạnh gần nhau nhất là 8 và 9, chu vi nhỏ nhất: (8 + 9) × 2 = 34 cm."]),
    Q("b17", "Look at the picture. All corners are right angles. The figure is 12 cm wide and 8 cm high. Find its perimeter in cm. (chu vi hình bậc thang)", (12 + 8) * 2,
      ["Đẩy các cạnh bậc thang ra ngoài, chúng ghép đúng thành hình chữ nhật bao quanh rộng 12 cm, cao 8 cm.", "Chu vi: (12 + 8) × 2 = 40 cm."],
      poly(STAIR2, [(6, 9.2, "12 cm"), (-1.6, 4.3, "8 cm")], scale=18)),
    Q("b17", "A 3 × 3 × 3 cube is painted on all faces and then cut into 27 small cubes. How many small cubes have exactly 2 painted faces? (khối lập phương sơn mặt ngoài)", 12,
      ["Khối nhỏ có đúng 2 mặt sơn nằm ở giữa mỗi cạnh của khối lớn (không phải ở góc).", "Mỗi cạnh của khối lớn có 3 khối nhỏ: 2 khối ở góc (3 mặt sơn) và 1 khối ở giữa (2 mặt sơn).", "Hình lập phương có 12 cạnh, nên có 12 khối nhỏ có đúng 2 mặt sơn."]),
    Q("b18", "In how many ways can 5 friends stand in a row so that Anna always stands at one end of the row? (xếp hàng, Anna đứng đầu hoặc cuối)", 2 * 24,
      ["Anna có 2 chỗ: đầu hàng hoặc cuối hàng.", "4 bạn còn lại xếp vào 4 chỗ: 4 × 3 × 2 × 1 = 24 cách.", "Tổng: 2 × 24 = 48 cách."]),
    Q("b20", "At least how many numbers must be drawn from 1, 2, 3, ..., 30 to ensure that two of them have a sum of 31? (chắc chắn có hai số tổng 31)", max_no_pair(1, 30, 31) + 1,
      ["Cặp tổng 31: 1 + 30, 2 + 29, ..., 15 + 16, có 15 cặp; số nào cũng có bạn cặp.", "Xui nhất: mỗi cặp lấy 1 số, 15 số mà chưa có.", "Cần lấy: 15 + 1 = 16."]),
    Q("b18", "How many 3-digit numbers have a digit sum of 5? (tổng các chữ số bằng 5)", dig5,
      ["Liệt kê theo chữ số hàng trăm (khác 0).", "Hàng trăm 1: hai chữ số sau có tổng 4: 04, 13, 22, 31, 40 (5 số). Hàng trăm 2: tổng 3: 4 số. Hàng trăm 3: tổng 2: 3 số. Hàng trăm 4: tổng 1: 2 số. Hàng trăm 5: 500: 1 số.", "Tổng: 5 + 4 + 3 + 2 + 1 = 15."]),
    Q("b18", "Look at the picture. Moving only right or up along the lines, how many ways are there from A to B? (đường đi trên lưới)", count_paths(3, 3),
      ["Ghi 1 ở cạnh dưới và cạnh trái; mỗi điểm = số bên trái + số bên dưới.", "Từng hàng từ dưới lên: 1, 1, 1, 1 / 1, 2, 3, 4 / 1, 3, 6, 10 / 1, 4, 10, 20.", "Điểm B có số 20."], path_grid(3, 3, [])),
    Q("b18", "How many different arrangements are there of the letters in the word \"BOOK\"? (xếp các chữ cái, có hai chữ O giống nhau)", len(set(itertools.permutations("BOOK"))),
      ["Nếu 4 chữ khác nhau thì có 4 × 3 × 2 × 1 = 24 cách.", "Hai chữ O giống nhau, đổi chỗ hai chữ O cho nhau vẫn là cùng một cách, nên mỗi cách bị đếm 2 lần.", "Số cách: 24 : 2 = 12."]),
])

# ================================================================== ĐỀ LUYỆN 2
STAR5 = {(1, 1)}
odd12 = sum(1 for x in range(100, 1000) if x % 2 and math.prod(map(int, str(x))) == 12)
lt2 = sum(1 for x in range(10, 100) if x % 3 and x % 4)

l2 = luyen(2, [
    Q("b01", "What is the number \"?\" in the sequence 2, 6, 12, 20, 30, ?, 56? (quy luật dãy số)", 42,
      ["Khoảng cách giữa hai số liền nhau: 4, 6, 8, 10, tăng thêm 2 mỗi lần.", "Tiếp theo là 12: ? = 30 + 12 = 42. Thử lại: 42 + 14 = 56. Đúng.", "(Cách khác: 1 × 2, 2 × 3, 3 × 4, 4 × 5, 5 × 6, 6 × 7 = 42.)"]),
    Q("b04", "A parking lot has 30 motorbikes and cars with 92 wheels in total. How many cars are there? (xe máy 2 bánh, ô tô 4 bánh)", (92 - 60) // 2,
      ["Đề hỏi số ô tô, nên giả sử cả 30 xe đều là xe máy: 30 × 2 = 60 bánh.", "Thiếu: 92 − 60 = 32 bánh. Mỗi ô tô hơn xe máy 2 bánh.", "Số ô tô: 32 : 2 = 16."]),
    Q("b02", "Today is Saturday. Which day of the week will it be 1000 days later? Write the answer in English. (1000 ngày sau)", ["Friday"],
      ["1000 = 7 × 142 + 6: qua 142 tuần tròn vẫn là thứ Bảy.", "Đếm tiếp 6 ngày: Chủ nhật, thứ Hai, Ba, Tư, Năm, Sáu.", "Đáp án Friday."]),
    Q("b03", "Michael chose a number, multiplied it by 5, added 15, divided by 4, then subtracted 2. The result was 13. What number did he choose? (tính ngược)", ((13 + 2) * 4 - 15) // 5,
      ["Đi ngược từ kết quả, đổi phép tính ngược lại.", "Trước khi trừ 2: 13 + 2 = 15. Trước khi chia 4: 15 × 4 = 60. Trước khi cộng 15: 60 − 15 = 45. Trước khi nhân 5: 45 : 5 = 9.", "Số Michael chọn là 9."]),
    Q("b03", "It takes 25 seconds to cut a ribbon into 6 pieces. At the same speed, how many seconds does it take to cut the same ribbon into 11 pieces? (cắt ruy băng)", 25 // 5 * 10,
      ["6 đoạn thì cắt 6 − 1 = 5 lần, mỗi lần mất 25 : 5 = 5 giây.", "11 đoạn thì cắt 11 − 1 = 10 lần: 10 × 5 = 50 giây."]),
    Q("b08", "Find the value of 100 − 97 + 94 − 91 + ... + 4 − 1. (cộng trừ xen kẽ)", sum(range(100, 0, -6)) - sum(range(97, 0, -6)),
      ["Dãy 100, 97, ..., 1 cách nhau 3, có (100 − 1) : 3 + 1 = 34 số, ghép được 17 cặp.", "Mỗi cặp (100 − 97), (94 − 91), ... bằng 3.", "Kết quả: 17 × 3 = 51."]),
    Q("b08", "Find the value of 4 + 8 + 12 + ... + 196 + 200. (tổng dãy cách đều)", sum(range(4, 201, 4)),
      ["Số các số: (200 − 4) : 4 + 1 = 50.", "Tổng = (4 + 200) × 50 : 2 = 204 × 25 = 5100."]),
    Q("b08", "The sum of 6 consecutive even numbers is 186. Find the smallest number. (6 số chẵn liên tiếp)", 186 // 6 - 5,
      ["Trung bình 6 số: 186 : 6 = 31. 6 số chẵn liên tiếp đối xứng quanh 31: hai số giữa là 30 và 32.", "6 số là 26, 28, 30, 32, 34, 36. Số nhỏ nhất là 26.", "Thử lại: 26 + 28 + 30 + 32 + 34 + 36 = 186. Đúng."]),
    Q("b10", "While doing division, Lok wrongly writes the dividend 568 as 586. The quotient is 32 and the remainder is 10. What is the correct quotient? (viết nhầm số bị chia)", 568 // 18,
      ["Số chia = (586 − 10) : 32 = 576 : 32 = 18.", "Chia lại số đúng: 568 : 18 = 31 dư 10.", "Thương đúng là 31."]),
    Q("b07", "Find the value of 999 × 37 + 999 × 63. (tính nhanh)", 999 * 100,
      ["Cả hai tích có chung 999: 999 × (37 + 63) = 999 × 100 = 99900."]),
    Q("b11", "The difference between A and B is 96. A is 9 times of B. Find the value of A. (hiệu – tỉ)", 96 // 8 * 9,
      ["B là 1 phần, A là 9 phần, A hơn B 8 phần.", "1 phần (B) = 96 : 8 = 12. A = 12 × 9 = 108.", "Đề hỏi A, đừng dừng ở 12."]),
    Q("b12", "Find the smallest number greater than 100 which leaves a remainder of 2 when divided by 3, by 4 and by 5. (chia cho 3, 4, 5 đều dư 2)", min(x for x in range(101, 1000) if x % 60 == 2),
      ["Bớt 2 thì số đó chia hết cho 3, 4 và 5, tức là chia hết cho 60 (số nhỏ nhất chia hết cho cả 3, 4, 5).", "Các số chia hết cho 60: 60, 120, ... Thêm 2: 62, 122, ... Số đầu tiên lớn hơn 100 là 122."]),
    Q("b13", "How many 2-digit numbers are divisible by neither 3 nor 4? (không chia hết cho 3, không chia hết cho 4)", lt2,
      ["Có 90 số có 2 chữ số. Chia hết cho 3: từ 12 đến 99, có 30 số. Chia hết cho 4: từ 12 đến 96, có 22 số.", "Chia hết cho cả 3 và 4 (cho 12): từ 12 đến 96, có 8 số.", "Chia hết cho 3 hoặc 4: 30 + 22 − 8 = 44. Không chia hết cho cả hai: 90 − 44 = 46."]),
    Q("b15", "Find the unit digit of 4 × 4 × 4 × ... × 4 (35 fours). (chữ số hàng đơn vị)", pow(4, 35, 10),
      ["Nhân dần các số 4, chữ số cuối là 4, 6, 4, 6, ... Số lẻ lần số 4 thì tận cùng 4, số chẵn lần thì tận cùng 6.", "35 là số lẻ, nên chữ số hàng đơn vị là 4."]),
    Q("b14", "A and B are prime numbers and A × B = 91. Find A + B. (số nguyên tố)", 7 + 13,
      ["Thử chia 91 cho các số nguyên tố 2, 3, 5, 7: 91 : 7 = 13.", "91 = 7 × 13, cả 7 và 13 đều là số nguyên tố.", "A + B = 7 + 13 = 20."]),
    Q("b16", "There are 10 points and no three of them are on the same straight line. How many line segments can be formed? (đoạn thẳng)", math.comb(10, 2),
      ["Mỗi điểm nối với 9 điểm còn lại: 10 × 9 = 90; mỗi đoạn được đếm 2 lần.", "Số đoạn thẳng: 90 : 2 = 45."]),
    Q("b16", "Look at the picture. How many triangles are there? (đếm tam giác)", math.comb(6, 2),
      ["Mọi tam giác có đỉnh trên cùng, đáy trên đường đáy có 6 điểm.", "Chọn 2 điểm trên đáy: 5 + 4 + 3 + 2 + 1 = 15 cách.", "Có 15 tam giác."], fan(6)),
    Q("b17", "A rectangle has a perimeter of 30 cm. Its length is 3 cm more than its width. Find its area in cm². (chu vi, diện tích)", 9 * 6,
      ["Nửa chu vi: 30 : 2 = 15 cm = dài + rộng.", "Tổng 15, hiệu 3: dài = (15 + 3) : 2 = 9 cm; rộng = 15 − 9 = 6 cm.", "Diện tích: 9 × 6 = 54 cm²."]),
    Q("b17", "Look at the picture. A square with side 8 cm and a square with side 5 cm are placed side by side on the same line. Find the perimeter of the new figure in cm. (ghép hình vuông)", (8 + 5 + 8) * 2,
      ["Hình mới có mọi góc vuông. Đẩy các cạnh ra ngoài được hình chữ nhật dài 8 + 5 = 13 cm, cao 8 cm.", "Chu vi: (13 + 8) × 2 = 42 cm."],
      rects((0, 0, 8, 8), (8, 3, 5, 5), scale=14, labels=[(4, 9.3, "8 cm"), (10.5, 9.3, "5 cm")])),
    Q("b16", "Look at the picture (4 rows, 4 columns). How many rectangles contain the star? (hình chữ nhật chứa ngôi sao)", rects_containing(4, 4, STAR5),
      ["Ngôi sao ở hàng 2, cột 2.", "Cạnh trái: 2 cách. Cạnh phải: 3 cách. Cạnh trên: 2 cách. Cạnh dưới: 3 cách.", "Số hình: 2 × 3 × 2 × 3 = 36."], grid(4, 4, marks=STAR5, mark="★")),
    Q("b18", "How many 2-digit numbers contain the digit 3 and have no repeated digits? (chứa chữ số 3, không lặp)", sum(1 for x in range(10, 100) if "3" in str(x) and len(set(str(x))) == 2),
      ["Chữ số 3 ở hàng chục: 30 đến 39 có 10 số, bỏ số 33 vì lặp chữ số: còn 9 số.", "Chữ số 3 ở hàng đơn vị (hàng chục khác 0 và khác 3): 13, 23, 43, 53, 63, 73, 83, 93: 8 số.", "Tổng: 9 + 8 = 17."]),
    Q("b18", "How many 3-digit odd numbers have a product of digits equal to 12? (số lẻ, tích các chữ số bằng 12)", odd12,
      ["Số lẻ nên chữ số cuối là 1 hoặc 3 (5, 7, 9 không là ước của 12).", "Cuối là 1: hai chữ số đầu có tích 12: 26, 62, 34, 43 (4 số: 261, 621, 341, 431).", "Cuối là 3: hai chữ số đầu có tích 4: 14, 41, 22 (3 số: 143, 413, 223).", "Tổng: 4 + 3 = 7."]),
    Q("b19", "A bag has 6 red, 8 blue and 10 yellow balls. At least how many balls must be drawn to ensure 3 balls of the same colour? (chắc chắn có 3 quả cùng màu)", 2 * 3 + 1,
      ["Xui nhất: mỗi màu lấy 2 quả, 2 × 3 = 6 quả mà chưa có màu nào đủ 3.", "Lấy thêm 1 quả: 6 + 1 = 7."]),
    Q("b18", "A staircase has 8 steps. Each time you can climb 1 step or 2 steps. In how many ways can you reach the top? (bậc thang đi 1 hoặc 2 bậc)", 34,
      ["Số cách lên bậc 1 là 1, bậc 2 là 2. Mỗi bậc sau = số cách của 2 bậc ngay trước cộng lại (bước cuối là 1 bậc hoặc 2 bậc).", "Bậc 3: 3; bậc 4: 5; bậc 5: 8; bậc 6: 13; bậc 7: 21; bậc 8: 34."]),
    Q("b18", "5 children stand in a row. Lan and Mai must stand next to each other. How many ways can they stand? (hai bạn đứng cạnh nhau)", sum(1 for p in itertools.permutations(range(5)) if abs(p.index(0) - p.index(1)) == 1),
      ["Buộc Lan và Mai thành 1 khối, xếp 4 \"người\": 4 × 3 × 2 × 1 = 24 cách.", "Trong khối, Lan – Mai hoặc Mai – Lan: 2 cách.", "Tổng: 24 × 2 = 48."]),
])

# ================================================================== ĐỀ LUYỆN 3 (các dạng có trong bộ đề TIMO của khóa mà đề 1, 2 chưa có)
def clue(g, n):
    pos = sum(a == b for a, b in zip(g, n))
    return pos, len(set(g) & set(n)) - pos


CLUES = [("135", (0, 0)), ("279", (0, 0)), ("640", (0, 2)), ("480", (1, 1))]
guess = [str(x) for x in range(100, 1000) if len(set(str(x))) == 3 and all(clue(g, str(x)) == r for g, r in CLUES)]
mindiff = min(int("".join(p[:3])) - int("".join(p[3:])) for p in itertools.permutations("123456") if p[:3] > p[3:])
SQ_DIAG = svg(240, 240, f'<rect x="20" y="20" width="200" height="200" fill="{SHADE}" fill-opacity="0.25" stroke="{INK}" stroke-width="2.5"/>'
              f'<line x1="20" y1="20" x2="220" y2="220" stroke="{INK}" stroke-width="2.5"/><line x1="220" y1="20" x2="20" y2="220" stroke="{INK}" stroke-width="2.5"/>')


def max_no_prod(lo, hi, prod):
    nums = list(range(lo, hi + 1))
    paired = {a for a in nums if prod % a == 0 and a != prod // a and lo <= prod // a <= hi}
    return (len(nums) - len(paired)) + len(paired) // 2


l3 = luyen(3, [
    Q("b01", "Look at the pattern: ▲ ▲ ● ■ ■ ▲ ▲ ● ■ ■ ▲ ▲ ● ■ ■ ... How many triangles (▲) are there among the first 300 symbols? (dãy hình lặp lại)", 300 // 5 * 2,
      ["Nhóm lặp lại là ▲ ▲ ● ■ ■, mỗi nhóm có 5 hình, trong đó có 2 tam giác.", "300 : 5 = 60, không dư, nên 300 hình đầu gồm đúng 60 nhóm.", "Số tam giác: 60 × 2 = 120."]),
    Q("b04", "A teacher gives pencils to her students. If each student gets 7 pencils, 4 pencils are left. If each student gets 9 pencils, 6 pencils are short. How many pencils does she have? (chia đồ, thừa – thiếu)", 5 * 7 + 4,
      ["Mỗi bạn nhận thêm 9 − 7 = 2 cái thì từ thừa 4 cái chuyển thành thiếu 6 cái: cần thêm 4 + 6 = 10 cái.", "Số học sinh: 10 : 2 = 5 bạn.", "Số bút chì: 5 × 7 + 4 = 39. Thử lại: 5 × 9 = 45 = 39 + 6. Đúng."]),
    Q("b04", "A test has 20 questions. A correct answer gets 5 marks; a wrong or empty answer loses 2 marks. Amy got 72 marks. How many questions did she answer correctly? (bị trừ điểm khi sai)", next(c for c in range(21) if 5 * c - 2 * (20 - c) == 72),
      ["Giả sử Amy đúng cả 20 câu: 20 × 5 = 100 điểm. Thực tế chỉ 72, thiếu 100 − 72 = 28 điểm.", "Mỗi câu sai thì không được 5 điểm mà còn bị trừ 2, tức là mất 5 + 2 = 7 điểm so với câu đúng.", "Số câu sai: 28 : 7 = 4. Số câu đúng: 20 − 4 = 16.", "Thử lại: 16 × 5 − 4 × 2 = 80 − 8 = 72. Đúng."]),
    Q("b03", "John wrote a 3-digit number with different digits. Peter guessed and John answered: 135: no digit is correct. 279: no digit is correct. 640: two digits are correct, but both are in the wrong places. 480: two digits are correct; one is in the right place, the other is in the wrong place. What is John's number? (đoán số)", int(guess[0]),
      ["Bỏ các chữ số 1, 3, 5, 2, 7, 9. Số chỉ dùng 3 trong 4 chữ số 0, 4, 6, 8.", "640 có đúng 2 chữ số đúng, nên trong 6, 4, 0 thiếu đúng một chữ số. Vậy số phải có chữ số 8.",
       "480 có đúng 2 chữ số đúng, đã có 8, nên trong 4 và 0 chỉ có một chữ số. Theo 640, chữ số 6 không đứng đầu, 4 không đứng thứ hai, 0 không đứng cuối.",
       "Nếu số gồm 0, 6, 8: đầu không được là 0 hay 6 nên đầu là 8, rồi 0 đứng giữa, 6 đứng cuối: 806. Thử với 480: 8 và 0 đều sai chỗ, không khớp. Loại.",
       "Vậy số gồm 4, 6, 8. Với 480: nếu 8 đúng chỗ (đứng giữa) thì 4 phải đứng cuối và 6 đứng đầu, nhưng 6 không được đứng đầu. Nên 4 đúng chỗ (đứng đầu), 8 đứng cuối, 6 đứng giữa: 468."]),
    Q("b03", "6 workers need 10 days to finish a job. Working at the same speed, how many days do 15 workers need? (năng suất)", 6 * 10 // 15,
      ["Đổi ra \"công\": 6 người làm 10 ngày là 6 × 10 = 60 ngày công (một người làm 60 ngày).", "15 người chia nhau 60 ngày công: 60 : 15 = 4 ngày.", "Nhiều người hơn thì làm nhanh hơn, nên số ngày phải ít đi. Đúng."]),
    Q("b08", "Find the value of 1 + 2 + 3 + ... + 29 + 30 + 29 + ... + 3 + 2 + 1. (dãy lên rồi xuống)", 30 * 30,
      ["Ghép 1 + 29 = 30, 2 + 28 = 30, ..., 29 + 1 = 30 (số ở nửa đầu với số ở nửa sau): có 29 cặp, mỗi cặp 30.", "Còn lại số 30 ở giữa. Tổng: 29 × 30 + 30 = 30 × 30 = 900.", "Nhớ: 1 + 2 + ... + n + ... + 2 + 1 = n × n."]),
    Q("b07", "Find the value of 125 × 19 + 125 × 3 − 125 × 6. (thừa số chung)", 125 * 16,
      ["Cả ba tích có chung 125: 125 × (19 + 3 − 6) = 125 × 16.", "125 × 16 = 125 × 8 × 2 = 1000 × 2 = 2000."]),
    Q("b08", "Find the value of 10 × 10 − 9 × 9 + 8 × 8 − 7 × 7 + ... + 2 × 2 − 1 × 1. (hiệu hai số nhân chính nó)", sum(k * k * (1 if k % 2 == 0 else -1) for k in range(1, 11)),
      ["Mẹo: hai số liền nhau thì 10 × 10 − 9 × 9 = 10 + 9 (vì 100 − 81 = 19). Tương tự 8 × 8 − 7 × 7 = 8 + 7.", "Vậy biểu thức = (10 + 9) + (8 + 7) + ... + (2 + 1) = 1 + 2 + ... + 10.", "Tổng: (1 + 10) × 10 : 2 = 55."]),
    Q("b01", "11 × 11 = 121 and 111 × 111 = 12321. Find the value of 1111 × 1111. (quy luật phép nhân)", 1111 * 1111,
      ["Nhìn quy luật: 11 × 11 = 121 (lên tới 2 rồi xuống); 111 × 111 = 12321 (lên tới 3 rồi xuống).", "Số 1111 có 4 chữ số 1, nên kết quả lên tới 4 rồi xuống: 1234321.", "Kiểm tra: 1111 × 1111 = 1111 × 1000 + 1111 × 111 = 1111000 + 123321 = 1234321."]),
    Q("b08", "Using the method S = 2 × S − S, find the value of 5 + 10 + 20 + 40 + ... + 320 + 640. (dãy gấp đôi)", sum(5 * 2 ** k for k in range(8)),
      ["Gọi tổng là S. Nhân đôi: 2 × S = 10 + 20 + ... + 640 + 1280.", "Lấy 2 × S trừ S, các số ở giữa mất đi: S = 1280 − 5 = 1275."]),
    Q("b12", "What is the smallest 4-digit number that is divisible by both 4 and 6? (chia hết cho cả 4 và 6)", min(x for x in range(1000, 10000) if x % 12 == 0),
      ["Chia hết cho cả 4 và 6 là chia hết cho 12 (bội chung nhỏ nhất của 4 và 6).", "1000 : 12 = 83 dư 4. Số chia hết cho 12 tiếp theo là 12 × 84 = 1008.", "Đáp án 1008."]),
    Q("b11", "The product of A and B is 392. A is 2 times of B. Find the value of A. (tích; gấp 2 lần)", 28,
      ["A = 2 × B, nên A × B = 2 × B × B = 392, tức là B × B = 392 : 2 = 196.", "196 = 14 × 14, nên B = 14.", "A = 14 × 2 = 28."]),
    Q("b13", "A 9-digit number 20261014A is divisible by 18. Find the value of A. (chia hết cho 18 = chia hết cho 2 và 9)", next(a for a in range(10) if int(f"20261014{a}") % 18 == 0),
      ["18 = 2 × 9. Chia hết cho 2: A là chữ số chẵn.", "Chia hết cho 9: 2 + 0 + 2 + 6 + 1 + 0 + 1 + 4 + A = 16 + A chia hết cho 9, nên A = 2 (16 + 2 = 18).", "A = 2 là số chẵn. Đáp án 2."]),
    Q("b14", "How many factors does 1000 have? (số ước)", factors(1000),
      ["1000 = 2 × 2 × 2 × 5 × 5 × 5: số 2 xuất hiện 3 lần, số 5 xuất hiện 3 lần.", "Số ước = (3 + 1) × (3 + 1) = 16."]),
    Q("b15", "Find the unit digit of 5 × 5 × ... × 5 (2027 fives) × 6 × 6 × ... × 6 (2027 sixes). (chữ số hàng đơn vị)", 0,
      ["Nhân toàn số 5 thì tận cùng luôn là 5; nhân toàn số 6 thì tận cùng luôn là 6.", "Tích hai phần có tận cùng bằng tận cùng của 5 × 6 = 30, tức là 0.", "Nhớ: có 5 và có số chẵn thì tích tận cùng là 0."]),
    Q("b16", "Look at the picture: a square with its two diagonals. How many right-angled triangles are there? (đếm tam giác vuông)", 8,
      ["Hai đường chéo của hình vuông cắt nhau thành góc vuông ở giữa.", "4 tam giác nhỏ: mỗi tam giác có góc vuông ở điểm giữa.", "4 tam giác lớn: mỗi đường chéo chia hình vuông thành 2 tam giác, góc vuông ở góc hình vuông; 2 đường chéo cho 4 tam giác.", "Tổng: 4 + 4 = 8."], SQ_DIAG),
    Q("b17", "A right-angled triangle has two shorter sides of 6 cm and 8 cm. Find the length of the longest side in cm. (tam giác vuông)", 10,
      ["Tam giác vuông có cạnh 3, 4, 5 (cạnh dài nhất là 5). Nhân cả ba cạnh lên bao nhiêu lần vẫn là tam giác vuông.", "6 = 3 × 2 và 8 = 4 × 2, nên cạnh dài nhất là 5 × 2 = 10 cm.", "Nhớ thêm bộ 5, 12, 13."]),
    Q("b17", "Each small square has a perimeter of 20 cm. Amy puts 9 such squares together to form a rectangle. Find the maximum possible perimeter of the rectangle in cm. (ghép hình vuông, chu vi lớn nhất)", (9 * 5 + 5) * 2,
      ["Cạnh mỗi hình vuông: 20 : 4 = 5 cm.", "9 hình vuông xếp thành hình chữ nhật: 1 hàng 9 hình, hoặc 3 hàng 3 hình. Xếp thành 1 hàng thì dài nhất, chu vi lớn nhất.", "Hình chữ nhật dài 9 × 5 = 45 cm, rộng 5 cm. Chu vi: (45 + 5) × 2 = 100 cm."]),
    Q("b17", "A rectangle has an area of 80 cm² and whole-number sides. How many different perimeters are possible? (bao nhiêu chu vi khác nhau)", len({2 * (a + 80 // a) for a in range(1, 81) if 80 % a == 0}),
      ["Viết 80 thành tích hai số: 1 × 80, 2 × 40, 4 × 20, 5 × 16, 8 × 10.", "Mỗi cặp cho một chu vi khác nhau: 162, 84, 48, 42, 36.", "Có 5 chu vi khác nhau."]),
    Q("b17", "A big square is made of 25 small squares, each with side 7 cm. Find the perimeter of the big square in cm. (ghép hình vuông)", 5 * 7 * 4,
      ["25 = 5 × 5, nên hình vuông lớn có mỗi cạnh gồm 5 hình vuông nhỏ.", "Cạnh hình vuông lớn: 5 × 7 = 35 cm. Chu vi: 35 × 4 = 140 cm."]),
    Q("b19", "69 students are put into classes 4A, 4B, 4C and 4D. No class has more students than class 4A. At least how many students are in class 4A? (chia vào nhóm, ít nhất)", -(-69 // 4),
      ["Muốn 4A ít nhất thì các lớp phải chia đều nhau nhất có thể, và 4A không ít hơn lớp nào.", "69 : 4 = 17 dư 1. Nếu 4A chỉ có 17 bạn thì mỗi lớp cũng không quá 17, cả 4 lớp nhiều nhất 68 bạn, chưa đủ 69.", "Vậy 4A có ít nhất 17 + 1 = 18 bạn (ví dụ 18, 17, 17, 17)."]),
    Q("b18", "Use the 6 digits 1, 2, 3, 4, 5, 6, each exactly once, to form two 3-digit numbers. What is the smallest possible difference between them? (hiệu nhỏ nhất)", mindiff,
      ["Hiệu nhỏ nhất khi chữ số hàng trăm của hai số hơn kém nhau 1. Rồi số lớn lấy hai chữ số sau NHỎ nhất, số bé lấy hai chữ số sau LỚN nhất.",
       "Hàng trăm 2 và 1: 234 − 165 = 69. Hàng trăm 3 và 2: 314 − 265 = 49. Hàng trăm 4 và 3: 412 − 365 = 47.", "Hàng trăm 5 và 4: 512 − 463 = 49. Hàng trăm 6 và 5: 612 − 543 = 69.", "Nhỏ nhất là 47."]),
    Q("b18", "Two boys and two girls sit in a row. A boy cannot sit next to a boy and a girl cannot sit next to a girl. How many ways can they sit? (nam nữ ngồi xen kẽ)", 2 * 2 * 2,
      ["Chỉ có hai kiểu: Nam – Nữ – Nam – Nữ hoặc Nữ – Nam – Nữ – Nam.", "Mỗi kiểu: 2 bạn nam đổi chỗ cho nhau được 2 cách, 2 bạn nữ đổi chỗ được 2 cách: 2 × 2 = 4 cách.", "Tổng: 2 × 4 = 8 cách."]),
    Q("b20", "Numbers are drawn from 1 to 20. At least how many numbers must be drawn to ensure that there are two numbers whose product is 24? (chắc chắn có hai số có tích 24)", max_no_prod(1, 20, 24) + 1,
      ["Các cặp hai số khác nhau có tích 24 và đều không quá 20: 2 × 12, 3 × 8, 4 × 6 (1 × 24 không được vì 24 lớn hơn 20). Có 3 cặp.", "Các số không có bạn cặp: 20 − 6 = 14 số.", "Xui nhất: lấy hết 14 số không có cặp và mỗi cặp 1 số: 14 + 3 = 17 số mà chưa có.", "Cần lấy: 17 + 1 = 18."]),
    Q("b18", "How many 3-digit numbers with different digits do not contain the digits 0, 1 or 2? (không chứa 0, 1, 2; chữ số khác nhau)", three_digit(range(3, 10), lambda p: True),
      ["Chỉ được dùng 7 chữ số: 3, 4, 5, 6, 7, 8, 9.", "Hàng trăm: 7 cách. Hàng chục: còn 6 cách. Hàng đơn vị: còn 5 cách.", "Số các số: 7 × 6 × 5 = 210."]),
], sub="các dạng có trong bộ đề TIMO của khóa mà đề 1, 2 chưa có: đoán số, thừa – thiếu, tam giác vuông, hiệu nhỏ nhất...")
assert guess == ["468"] and mindiff == 47 and max_no_prod(1, 20, 24) + 1 == 18 and factors(1000) == 16

# ------------------------------------------------------------------ đề 4, 5: cùng khuôn đề thi thử VQG 2026-2027 của CodeMath, số và hình viết mới
def chia_chung(a, b):
    """Các số chia chung liên tiếp của a, b và hai số còn lại (cách chia cột dùng trên tờ ôn)."""
    ds = []
    d = 2
    while d <= min(a, b):
        if a % d == 0 and b % d == 0:
            ds.append(d)
            a, b = a // d, b // d
        else:
            d += 1
    return ds, a, b


def path_rows(cols, rows, missing):
    """Số cách đi đến từng giao điểm, từng hàng từ dưới lên."""
    miss = {tuple(sorted(m)) for m in missing}
    f = {}
    for y in range(rows + 1):
        for x in range(cols + 1):
            f[x, y] = 1 if (x, y) == (0, 0) else (
                (f[x - 1, y] if x and ((x - 1, y), (x, y)) not in miss else 0) + (f[x, y - 1] if y and ((x, y - 1), (x, y)) not in miss else 0))
    return [[f[x, y] for x in range(cols + 1)] for y in range(rows + 1)]


def count_truth(says):
    """Các cách gán thật/dối hợp lý -> tập số người nói thật."""
    names = list(says)
    res = set()
    for v in itertools.product([True, False], repeat=len(names)):
        w = dict(zip(names, v))
        if all(w[n] == says[n][1](w) for n in names):
            res.add(sum(v))
    return res


def de_kieu_codemath(p):
    qs = []
    add = lambda *a: qs.append(Q(*a))
    plus = lambda xs: " + ".join(map(str, xs))
    # 1
    a, b, c, d = p[1]
    x = (d * c + b) // a
    assert (x * a - b) == d * c
    add("b03", f"Find the missing number: ( ? × {a} − {b} ) : {c} = {d}. (tìm số còn thiếu)", x,
        ["Đi ngược từ kết quả về đầu, mỗi phép tính đổi thành phép ngược lại.", f"Trước khi chia cho {c}: {d} × {c} = {d * c}.",
         f"Trước khi bớt {b}: {d * c} + {b} = {d * c + b}.", f"Trước khi nhân với {a}: {d * c + b} : {a} = {x}. Số cần tìm là {x}."])
    # 2
    days = list(VN_DAY)
    y, n = p[2]
    t = days[(days.index(y) + 1) % 7]
    r = n % 7
    an = days[(days.index(t) + r) % 7]
    add("b02", f"Yesterday was {y}. Which day of the week will it be {n} days later? Write the answer in English. (hôm qua; {n} ngày sau)", an,
        [f"Hôm qua là {VN_DAY[y]} nên hôm nay là {VN_DAY[t]}. Phải đếm từ hôm nay.", f"{n} = 7 × {n // 7} + {r}: qua {n // 7} tuần tròn vẫn là {VN_DAY[t]}.",
         f"Đếm tiếp {r} ngày: " + ", ".join(VN_DAY[days[(days.index(t) + i) % 7]] for i in range(1, r + 1)) + ".", f"Đáp án {an}."])
    # 3
    xs = p[3]
    s = sum(xs)
    assert s % len(xs) == 0
    add("b06", f"Find the average of these {len(xs)} numbers: {', '.join(map(str, xs))}. (trung bình cộng)", s // len(xs),
        [f"Cộng {len(xs)} số: {plus(xs)} = {s}. Nên ghép các số có tổng tròn chục trước cho nhanh.", f"Trung bình cộng: {s} : {len(xs)} = {s // len(xs)}."])
    # 4
    a, b, n = p[4]
    assert (a - b) % n == 0
    add("b07", f"Find the value of {a} : {n} − {b} : {n}. (cùng số chia)", (a - b) // n,
        ["Hai phép chia có cùng số chia nên trừ hai số bị chia trước, rồi mới chia.", f"({a} − {b}) : {n} = {a - b} : {n} = {(a - b) // n}."])
    # 5
    k1, pp, k2, m = p[5]
    q = k1 + 2 * k2
    add("b07", f"Find the value of {k1} × {pp} + {k2} × {2 * pp} + {q} × {m}. (tính nhanh, thừa số chung)", q * (pp + m),
        [f"Tách {2 * pp} = 2 × {pp}, nên {k2} × {2 * pp} = {2 * k2} × {pp}.", f"{k1} × {pp} + {2 * k2} × {pp} = ({k1} + {2 * k2}) × {pp} = {q} × {pp}.",
         f"Bây giờ có chung thừa số {q}: {q} × {pp} + {q} × {m} = {q} × ({pp} + {m}) = {q} × {pp + m} = {q * (pp + m)}."])
    # 6
    s, k = p[6]
    assert s % (k + 1) == 0
    u = s // (k + 1)
    add("b11", f"The sum of A and B is {s}. B is {k} times of A. Find the difference between B and A. (tổng; B gấp {k} lần A; tìm hiệu)", u * (k - 1),
        [f"Coi A là 1 phần thì B là {k} phần. Tổng số phần: {k} + 1 = {k + 1} phần.", f"1 phần: {s} : {k + 1} = {u}.",
         f"Đề hỏi HIỆU: B hơn A {k} − 1 = {k - 1} phần, nên hiệu là {u} × {k - 1} = {u * (k - 1)}."])
    # 7
    r = p[7]
    c2 = r * (r - 1) // 2
    add("b16", "Look at the picture. How many triangles are there? (đếm tam giác, có đường cắt ngang)", 2 * c2,
        [f"Từ đỉnh trên cùng có {r} đường đi xuống. Mỗi tam giác được tạo bởi 2 trong {r} đường đó và một đường ngang.",
         f"Chọn 2 trong {r} đường: {plus(range(r - 1, 0, -1))} = {c2} cách.", f"Có 2 đường ngang (đường cắt ở giữa và đáy), nên có {c2} × 2 = {2 * c2} tam giác."], fan(r, cross=True))
    # 8
    a, b, n, w = p[8]
    x = (w - n * b) // (a - b)
    assert x * a + (n - x) * b == w
    add("b04", f"Each red box is {a} kg and each blue box is {b} kg. There are {n} boxes weighing {w} kg in total. How many red boxes are there? (giả thiết tạm)", x,
        [f"Đề hỏi hộp đỏ (red), nên giả sử cả {n} hộp đều là hộp xanh (blue): {n} × {b} = {n * b} kg.", f"Còn thiếu: {w} − {n * b} = {w - n * b} kg. Mỗi hộp đỏ nặng hơn hộp xanh: {a} − {b} = {a - b} kg.",
         f"Số hộp đỏ: {w - n * b} : {a - b} = {x}. Thử lại: {x} × {a} + {n - x} × {b} = {w}. Đúng."])
    # 9
    a, b = p[9]
    ds, ra, rb = chia_chung(a, b)
    g, l = math.gcd(a, b), math.lcm(a, b)
    steps, u, v = [], a, b
    for dd in ds:
        steps.append(f"cùng chia cho {dd}, còn {u // dd} và {v // dd}")
        u, v = u // dd, v // dd
    add("b12", f"Find the difference between the highest common factor and the lowest common multiple of {a} and {b}. (hiệu của ước chung lớn nhất và bội chung nhỏ nhất)", l - g,
        [f"Chia cả {a} và {b} cho số chung đến khi hết chia được: " + "; ".join(steps) + ".", f"Ước chung lớn nhất: nhân các số đã chia, {' × '.join(map(str, ds))} = {g}.",
         f"Bội chung nhỏ nhất: nhân tiếp với hai số còn lại, {g} × {ra} × {rb} = {l}.", f"Hiệu: {l} − {g} = {l - g}."])
    # 10
    a, b, r = p[10]
    l = math.lcm(a, b)
    x = next(i for i in range(999, 99, -1) if i % a == r and i % b == r)
    add("b12", f"A 3-digit number is divided by {a} and by {b}, and the remainder is {r} each time. Find the maximum value of this 3-digit number. (chia cho {a} và cho {b} đều dư {r}; lớn nhất)", x,
        [f"Bớt số dư {r} thì số đó chia hết cho cả {a} và {b}, tức là chia hết cho {l} (số nhỏ nhất chia hết cho cả {a} và {b}).",
         f"Số đó bớt {r} thì nhiều nhất là 999 − {r} = {999 - r}. Ta có {999 - r} : {l} = {(999 - r) // l} dư {(999 - r) % l}, nên lấy {l} × {(999 - r) // l} = {x - r}.",
         f"Số cần tìm: {x - r} + {r} = {x}."])
    # 11
    (s1, n1), (s2, n2), (s3, n3), st = p[11]
    seq = lambda s0, n0: [s0 + st * i for i in range(n0)]
    add("b09", f"Given that {s1} ⊕ {st} ⊗ {n1} = {plus(seq(s1, n1))} and {s2} ⊕ {st} ⊗ {n2} = {plus(seq(s2, n2))}, find the value of {s3} ⊕ {st} ⊗ {n3}. (phép toán mới cho bằng ví dụ)", sum(seq(s3, n3)),
        [f"Nhìn ví dụ: số đầu ({s1}) là số bắt đầu, số giữa ({st}) là phần tăng thêm mỗi lần, số cuối ({n1}) cho biết cộng bao nhiêu số.",
         f"{s3} ⊕ {st} ⊗ {n3}: bắt đầu từ {s3}, mỗi lần thêm {st}, cộng {n3} số.", f"{plus(seq(s3, n3))} = {sum(seq(s3, n3))}."])
    # 12
    good, bad, qt, r = p[12]
    dv = (bad - r) // qt
    assert dv * qt + r == bad and r < dv and good // dv != qt
    add("b10", f"While doing a division, Tim wrongly writes the dividend {good} as {bad}. The quotient is {qt} and the remainder is {r}. What is the correct quotient? (viết nhầm số bị chia; thương đúng)", good // dv,
        [f"Số chia không bị viết nhầm, nên tìm số chia từ phép tính nhầm: ({bad} − {r}) : {qt} = {bad - r} : {qt} = {dv}.", f"Chia lại số đúng: {good} : {dv} = {good // dv} dư {good % dv}.", f"Thương đúng là {good // dv}."])
    # 13
    a, b, c = p[13]
    tot = 2 * a + b - c // 3
    assert c % 3 == 0 and tot % 8 == 0
    add("b07", f"Find the value of {a} : 4 + {b} : 8 − {c} : 24. (đưa về cùng số chia)", tot // 8,
        ["Đưa tất cả về cùng chia cho 8. Nhân (hoặc chia) cả số bị chia và số chia với cùng một số thì kết quả không đổi.", f"{a} : 4 = {2 * a} : 8 (nhân cả hai với 2). {c} : 24 = {c // 3} : 8 (chia cả hai cho 3).",
         f"({2 * a} + {b} − {c // 3}) : 8 = {tot} : 8 = {tot // 8}."])
    # 14
    a, st, n = p[14]
    xs = [a + st * i for i in range(n)]
    add("b08", f"Find the value of {plus(xs[:4])} + ... + {plus(xs[-3:])}. (tổng dãy cách đều)", sum(xs),
        [f"Các số cách nhau {st}. Số các số: ({xs[-1]} − {a}) : {st} + 1 = {n - 1} + 1 = {n}.", f"Tổng = (số đầu + số cuối) × số các số : 2 = ({a} + {xs[-1]}) × {n} : 2 = {a + xs[-1]} × {n} : 2 = {sum(xs)}."])
    # 15
    R, C, dots = p[15]
    rs, cs = [z[0] for z in dots], [z[1] for z in dots]
    le, ri, to, bo = min(cs) + 1, C - max(cs), min(rs) + 1, R - max(rs)
    ans = rects_containing(R, C, dots)
    assert ans == le * ri * to * bo
    add("b16", f"Look at the picture ({R} rows, {C} columns). How many rectangles contain BOTH black dots? (hình chữ nhật chứa cả hai dấu chấm)", ans,
        ["Hình phải chứa cả hai chấm, nên đếm số cách chọn từng cạnh của hình. Lần nào cũng tính cả ô có chấm.",
         f"Cạnh trái: nhìn chấm ở bên trái hơn, có {le} cách. Cạnh phải: nhìn chấm ở bên phải hơn, có {ri} cách.", f"Cạnh trên: nhìn chấm ở cao hơn, có {to} cách. Cạnh dưới: nhìn chấm ở thấp hơn, có {bo} cách.",
         f"Số hình: {le} × {ri} × {to} × {bo} = {ans}."], grid(R, C, marks=dots))
    # 16
    b, n, word = p[16]
    cyc = [pow(b, i, 10) for i in range(1, 5)]
    assert len(set(cyc)) == 4
    add("b15", f"Find the last digit of {b} × {b} × {b} × ... × {b} ({n} {word}). (chữ số tận cùng)", pow(b, n, 10),
        [f"Nhân dần các số {b} và chỉ giữ chữ số cuối: {', '.join(map(str, cyc))}, rồi lặp lại. Mỗi nhóm có 4 số.", f"{n} : 4 = {n // 4} dư {n % 4}, nên lấy chữ số thứ {n % 4} của nhóm.", f"Chữ số tận cùng là {cyc[n % 4 - 1]}."])
    # 17
    pre, mid = p[17]
    f0 = int(f"{pre}0{mid}0")
    ok = [(a, b) for a in range(10) for b in range(10) if int(f"{pre}{a}{mid}{b}") % 21 == 0]
    best = max(a * b for a, b in ok)
    ds = sum(map(int, pre + mid))
    by7 = [(a, b) for a in range(9, -1, -1) for b in range(10) if int(f"{pre}{a}{mid}{b}") % 7 == 0]
    ba, bb = next(z for z in ok if z[0] * z[1] == best)
    assert len(pre + mid) == 7 and [z for z in by7 if (ds + sum(z)) % 3 == 0] == sorted(ok, key=lambda z: (-z[0], z[1]))
    add("b13", f"The 9-digit number {pre}A{mid}B is divisible by 21. Find the maximum value of A × B. (chia hết cho 21 = chia hết cho 3 và 7)", best,
        ["21 = 3 × 7, nên số đó phải chia hết cho cả 3 và 7.", f"Chia hết cho 3: tổng các chữ số {' + '.join(pre)} + A + {' + '.join(mid)} + B = {ds} + A + B phải chia hết cho 3.",
         "Muốn A × B lớn thì thử A lớn trước (A = 9, 8, 7, ...). Với mỗi A, chia số đó cho 7 để tìm B.",
         "Các cặp (A, B) chia hết cho cả 3 và 7: " + ", ".join(f"({a}, {b})" for a, b in sorted(ok, reverse=True)) + ".",
         f"Tích lớn nhất: {ba} × {bb} = {best}. Thử lại: {pre}{ba}{mid}{bb} : 21 = {int(f'{pre}{ba}{mid}{bb}') // 21}. Đúng."])
    # 18
    n = p[18]
    prs = [(a, n // a) for a in range(1, n) if n % a == 0 and a < n // a]
    a, b = prs[-1]
    sq = math.isqrt(n)
    add("b14", f"A × B = {n}, where A and B are whole numbers greater than 0 and B > A. Find the minimum value of B − A. (tích bằng {n}; hiệu nhỏ nhất)", b - a,
        ["Tích không đổi, hai số càng gần nhau thì hiệu càng nhỏ.", f"{sq} × {sq} = {sq * sq} và {sq + 1} × {sq + 1} = {(sq + 1) ** 2}, nên số bé A không quá {sq}. Thử chia {n} cho {sq}, rồi các số nhỏ dần.",
         f"{n} : {a} = {b}, chia hết. Vậy A = {a}, B = {b}.", f"Hiệu nhỏ nhất: {b} − {a} = {b - a}."])
    # 19
    (re, gr, bl), pairs = p[19]
    k = 2 * pairs
    top = sum(sorted((re, gr, bl))[1:])
    worst = max(i + j + m for i in range(re + 1) for j in range(gr + 1) for m in range(bl + 1) if min(i, j, m) < k)
    assert worst == top + k - 1
    add("b19", f"A bag has {re} red, {gr} green and {bl} blue socks. At least how many socks must be drawn to ensure {pairs} pairs of socks of EACH colour? (mỗi màu đều có {pairs} đôi)", worst + 1,
        [f"{pairs} đôi là {k} chiếc, nên mỗi màu cần ít nhất {k} chiếc.", f"Xui nhất: lấy hết hai màu nhiều tất nhất ({' + '.join(map(str, sorted((re, gr, bl))[1:]))} = {top} chiếc) mà màu còn lại mới có {k - 1} chiếc: {top} + {k - 1} = {worst} chiếc.",
         f"Lấy thêm 1 chiếc nữa là chắc chắn đủ: {worst} + 1 = {worst + 1}."])
    # 20
    n, av, m = p[20]
    assert n * av % m == 0 and n * av // m <= 100
    add("b06", f"In a test, the average score of {n} students is {av}. The lowest possible score is 0. Find the maximum possible average score of {m} students among them. (trung bình lớn nhất của {m} bạn)", n * av // m,
        [f"Đổi trung bình ra tổng: {n} × {av} = {n * av} điểm.", f"Muốn {m} bạn có trung bình lớn nhất thì {n - m} bạn còn lại phải được 0 điểm, để {m} bạn có hết {n * av} điểm.", f"Trung bình của {m} bạn: {n * av} : {m} = {n * av // m}."])
    # 21
    says, sol = p[21]
    res = count_truth(says)
    assert len(res) == 1
    words = {4: "Four", 5: "Five"}[len(says)]
    add("b24", f"{words} people make statements. " + " ".join(f"{k}: \"{v[0]}\"" for k, v in says.items()) + " How many people are telling the truth? (lying: nói dối; telling the truth: nói thật)", res.pop(), sol)
    # 22
    C, R, miss = p[22]
    rows = path_rows(C, R, miss)
    assert rows[-1][-1] == count_paths(C, R, miss) and all(min(z) > 0 for z in rows)
    add("b18", "Look at the picture. Moving only right or up along the lines, how many ways are there from A to B? (đường đi, có đoạn bị thiếu)", rows[-1][-1],
        ["Ghi số cách đi đến mỗi giao điểm. Các điểm ở cạnh dưới và cạnh trái ghi 1.", "Mỗi điểm = số ở điểm bên trái + số ở điểm bên dưới. Phía nào thiếu đoạn nối thì không cộng phía đó.",
         "Ghi từng hàng từ dưới lên: " + " / ".join(", ".join(map(str, z)) for z in rows) + ".", f"Điểm B có số {rows[-1][-1]}."], path_grid(C, R, miss))
    # 23
    ago, k, frac, diff = p[23]
    assert diff % (k - 1) == 0
    u = diff // (k - 1)
    add("b05", f"{ago} years ago, Tom's age was {frac} of Dad's age. Dad was {diff} years old when Tom was born. How old is Dad now? (tuổi; {frac} = một phần {k})", u * k + ago,
        [f"Bố luôn hơn Tom {diff} tuổi, dù là năm nào.", f"{ago} năm trước: Tom 1 phần, bố {k} phần, bố hơn {k} − 1 = {k - 1} phần. 1 phần: {diff} : {k - 1} = {u} tuổi.", f"Lúc đó bố {u} × {k} = {u * k} tuổi. Bây giờ bố {u * k} + {ago} = {u * k + ago} tuổi."])
    # 24
    hi, s = p[24]
    np_ = (s - 1) // 2
    alone = hi - 2 * np_
    ans = max_no_pair(1, hi, s) + 1
    assert s % 2 == 1 and ans == np_ + alone + 1
    add("b20", f"Numbers are drawn from the {hi} integers 1 to {hi}. At least how many numbers must be drawn to ensure that there are two numbers whose sum is {s}? (chắc chắn có hai số có tổng {s})", ans,
        [f"Bước 1, đếm cặp: 1 + {s - 1}, 2 + {s - 2}, ..., {np_} + {s - np_}, có {np_} cặp.", f"Bước 2, đếm số không có bạn: các số từ {s} đến {hi}, có {alone} số.",
         f"Bước 3: xui nhất là lấy hết {alone} số không có bạn và mỗi cặp 1 số, được {alone} + {np_} = {ans - 1} số. Thêm 1 số nữa: {ans}."])
    # 25
    a, n = p[25]
    xs = [a - i for i in range(n)]
    val = sum(x * x * (-1) ** i for i, x in enumerate(xs))
    assert n % 2 == 0 and val == sum(xs)
    add("b07", "Find the value of " + " ".join((("− " if i % 2 else "+ ") if i else "") + f"{x} × {x}" for i, x in enumerate(xs)) + ". (hiệu hai số nhân chính nó)", val,
        [f"Mẹo: hai số liền nhau thì {a} × {a} − {a - 1} × {a - 1} = {a} + {a - 1}. Thử với số nhỏ: 5 × 5 − 4 × 4 = 25 − 16 = 9 = 5 + 4.",
         f"Làm vậy với từng cặp, ta được tổng {n} số liên tiếp: {plus(xs)}.", f"Tổng = ({a} + {xs[-1]}) × {n} : 2 = {a + xs[-1]} × {n // 2} = {val}."])
    return qs


CM4 = {
    1: (6, 18, 4, 15), 2: ("Tuesday", 250), 3: [23, 37, 45, 18, 52, 31, 29, 44, 27], 4: (5000, 8, 24), 5: (7, 17, 6, 13), 6: (1190, 13), 7: 5,
    8: (8, 5, 28, 176), 9: (36, 60), 10: (7, 12, 5), 11: ((3, 3), (5, 2), (6, 5), 4), 12: (640, 604, 21, 16), 13: (21, 27, 39), 14: (13, 12, 15),
    15: (6, 7, ((1, 2), (3, 4))), 16: (7, 2027, "sevens"), 17: ("20126", "04"), 18: 667, 19: ((25, 25, 25), 4), 20: (50, 64, 40),
    21: ({"A": ("B is lying.", lambda w: not w["B"]), "B": ("A is lying.", lambda w: not w["A"]), "C": ("A and B are both lying.", lambda w: not w["A"] and not w["B"]),
          "D": ("C is telling the truth.", lambda w: w["C"]), "E": ("D is lying.", lambda w: not w["D"])},
         ["Nhìn A và B trước vì hai bạn nói về nhau. A nói B nói dối. Nếu A nói thật thì B nói dối; nếu A nói dối thì B nói thật. Vậy trong A và B luôn có đúng 1 người nói thật.",
          "C nói A và B đều nói dối: sai, nên C nói dối.", "D nói C nói thật: sai, nên D nói dối.", "E nói D nói dối: đúng, nên E nói thật.", "Số người nói thật: 1 người trong A và B, thêm E, là 2 người."]),
    22: (5, 3, (((1, 1), (2, 1)), ((3, 0), (3, 1)), ((2, 2), (2, 3)), ((3, 2), (4, 2)))), 23: (5, 3, "one third", 28), 24: (80, 63), 25: (151, 8)}
CM5 = {
    1: (8, 12, 6, 14), 2: ("Thursday", 300), 3: [36, 22, 48, 15, 51, 40, 41, 27], 4: (7000, 16, 36), 5: (11, 18, 5, 22), 6: (1134, 8), 7: 6,
    8: (9, 4, 25, 165), 9: (45, 75), 10: (9, 10, 7), 11: ((1, 3), (4, 2), (5, 6), 6), 12: (730, 703, 18, 19), 13: (13, 35, 63), 14: (9, 13, 16),
    15: (5, 7, ((1, 4), (3, 1))), 16: (8, 2026, "eights"), 17: ("41027", "08"), 18: 899, 19: ((20, 30, 40), 2), 20: (36, 70, 28),
    21: ({"A": ("C is lying.", lambda w: not w["C"]), "B": ("A and C are both telling the truth.", lambda w: w["A"] and w["C"]), "C": ("A is lying.", lambda w: not w["A"]),
          "D": ("B is lying.", lambda w: not w["B"]), "E": ("D is telling the truth.", lambda w: w["D"])},
         ["Nhìn A và C trước vì hai bạn nói về nhau. A nói C nói dối. Nếu A nói thật thì C nói dối; nếu A nói dối thì C nói thật. Vậy trong A và C luôn có đúng 1 người nói thật.",
          "B nói A và C đều nói thật: sai, nên B nói dối.", "D nói B nói dối: đúng, nên D nói thật.", "E nói D nói thật: đúng, nên E nói thật.", "Số người nói thật: 1 người trong A và C, thêm D và E, là 3 người."]),
    22: (4, 4, (((0, 1), (1, 1)), ((2, 1), (2, 2)), ((3, 2), (4, 2)), ((1, 2), (1, 3)), ((2, 3), (3, 3)))), 23: (3, 5, "one fifth", 32), 24: (100, 85), 25: (121, 10)}
t4 = vqg(4, de_kieu_codemath(CM4))
t5 = vqg(5, de_kieu_codemath(CM5))

# ------------------------------------------------------------------ kiểm lại các số trong lời giải
assert a1_20 == 994 and cry1 == [(7, 5)] and ab1 == 48 and wd(d1) == "Sunday"
assert rects_containing(3, 5, D1_dot) == 32 and max_no_pair(4, 63, 40) + 1 == 45 and count_paths(3, 3, P1_miss) == 11
assert overlaps(7, 0, 21, 0) == 13 and overlaps(9, 0, 21, 0) == 11 and overlaps(13, 30, 23, 30) == 9
assert cry2 == [45] and q23 == 7 and rects_containing(4, 4, D2_dots) == 8 and max_no_pair(10, 69, 70) + 1 == 36 and squares(3, 5) == 26
assert wd(d3a) == "Monday" and wd(d3b) == "Tuesday" and lost3 == [1] and n3_8 == 3 and count_paths(4, 3, P3_miss) == 17
assert three_digit([0, 1, 3, 4, 6], lambda p: p[2] % 2 == 0) == 30
assert wd(d4a) == "Sunday" and wd(d4b) == "Saturday" and dig5 == 15 and factors(180) == 18 and odd12 == 7 and lt2 == 46
assert sum(next((a, b) for a in range(10) for b in range(10) if int(f"32{a}45{b}") % 72 == 0)) == 13
assert rects_containing(4, 4, STAR5) == 36 and count_paths(3, 3) == 20

# ------------------------------------------------------------------ bảng kỹ năng (mã = các dạng trong noi_dung_bbb4.json)
DANG = {
    "b01": "1. Tìm quy luật dãy số", "b02": "2. Thứ trong tuần, ngày tháng", "b03": "3. Tính ngược từ cuối, xếp hàng, cưa gỗ, năng suất, đoán số",
    "b04": "4. Giả thiết tạm, thừa – thiếu: gà thỏ, tiền xu, chia đồ", "b05": "5. Bài toán về tuổi", "b06": "6. Trung bình cộng",
    "b07": "7. Tính nhanh: thừa số chung, gộp phép chia", "b08": "8. Dãy số cách đều, tổng dãy số", "b09": "9. Phép toán mới",
    "b10": "10. Viết nhầm số, chữ thay chữ số", "b11": "11. Tổng – tỉ, hiệu – tỉ", "b12": "12. Bội chung, ước chung, tìm số theo số dư",
    "b13": "13. Đếm số chia hết, tìm chữ số theo dấu hiệu chia hết", "b14": "14. Ước số, số nguyên tố", "b15": "15. Chữ số tận cùng",
    "b16": "16. Đếm hình", "b17": "17. Chu vi, diện tích, hình khối", "b18": "18. Lập số, xếp hàng, đường đi trên lưới",
    "b19": "19. Trường hợp xấu nhất: bốc bi, lấy tất, chia vào nhóm", "b20": "20. Chọn số bảo đảm có hai số có tổng (tích) cho trước",
    "b21": "21. Quả cân, bài toán về tiền", "b22": "22. Kim đồng hồ trùng nhau", "b23": "23. Tách một số thành tổng",
}
KHONG_MUC = {"b24": "24. Suy luận: ai nói thật, ai nói dối"}  # chưa có mục trong noi_dung_bbb4.json nên không gắn "doc"
defs = {k: {"name": v, "doc": v} for k, v in DANG.items()} | {k: {"name": v} for k, v in KHONG_MUC.items()}
sk = {"defs": defs, "map": {"bbb4_vqg_1": t1, "bbb4_vqg_2": t2, "bbb4_vqg_3": t3, "bbb4_vqg_4": t4, "bbb4_vqg_5": t5, "bbb4_luyen_1": l1, "bbb4_luyen_2": l2, "bbb4_luyen_3": l3}}
used = {s for m in sk["map"].values() for sec in m.values() for v in sec["items"].values() for s in v}
assert used <= defs.keys(), used - defs.keys()
(BT.parent / "hoctap" / "skills" / "bbb4.json").write_text(json.dumps(sk, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"OK {len(sk['map'])} đề BBB:", ", ".join(sk["map"]))
