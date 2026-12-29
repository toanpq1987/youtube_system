# -*- coding: utf-8 -*-
"""Kho dạng câu FMO khối 4: mỗi hàm g_... nhận bộ số, trả về một câu hỏi tiếng Anh kèm nghĩa tiếng Việt,
đáp án (tính hoặc đếm thử bằng code), các đáp án nhiễu và lời giải từng bước cho bé lớp 4.

Câu hỏi viết mới theo dạng của đề FMO, không chép đề gốc. Dùng bởi make_de_fmo4.py.
"""
import datetime as dt
import itertools
import random

INK, SHADE, RED = "currentColor", "#f59e0b", "#e11d48"
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
VD = dict(zip(DAYS, ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ nhật"]))


# ================================================================== câu hỏi
def Q(code, en, vi, ans, wrong, sol, pic=None, unit="", none=False, fig=False):
    """ans: số hoặc chữ; wrong: đáp án nhiễu; none: ô E là None of the above; fig: đáp án là chữ A..E trên hình."""
    return {"code": code, "en": en, "vi": vi, "ans": ans, "wrong": list(wrong), "sol": list(sol), "pic": pic, "unit": unit, "none": none, "fig": fig}


def show(v, unit):
    return f"{v} {unit}".strip() if isinstance(v, int) else str(v)


def options(q):
    """5 lựa chọn A..E, thứ tự xáo cố định theo nội dung câu. Trả về (danh sách, đáp án đúng)."""
    if q["fig"]:
        return list("ABCDE"), q["ans"]
    a, out = q["ans"], []
    for w in q["wrong"]:
        if w != a and w not in out and not (isinstance(w, int) and w < 0):
            out.append(w)
    if isinstance(a, int):
        for k in (1, -1, 2, -2, 10, -10, 5, 3, 4, 6):
            if len(out) >= 5:
                break
            if a + k > 0 and a + k not in out:
                out.append(a + k)
    n = 4 if q["none"] else 5
    missing = q["none"] == "true"  # đáp án đúng KHÔNG có trong A..D
    pick = out[:n] if missing else [a] + out[:n - 1]
    assert len(pick) == n, (q["en"], pick)
    random.Random(q["en"] + str(a) + (q.get("seed_pic") or q["pic"] or "")).shuffle(pick)
    if q["none"]:
        pick.append("None of the above")
    good = "None of the above" if missing else a
    lab = [f"{c}) {show(v, q['unit'])}" for c, v in zip("ABCDE", pick)]
    return lab, lab[pick.index(good)]


# ================================================================== hình vẽ
def svg(w, h, body, mw=None):
    st = f' style="max-width:{mw}px"' if mw else ""
    return f'<svg viewBox="0 0 {w} {h}"{st} xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="16">{body}</svg>'


def T(x, y, s, size=16, anchor="middle", bold=False, fill=INK):
    b = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}"{b}>{s}</text>'


def L(x1, y1, x2, y2, w=2, c=INK, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def R(x, y, w, h, fill="none", op=1, sw=2, c=INK):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{sw}"/>'


def P(pts, fill=SHADE, op=.45, sw=2):
    return f'<polygon points="{" ".join(f"{x:g},{y:g}" for x, y in pts)}" fill="{fill}" fill-opacity="{op}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


RING = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0)]  # 8 ô viền của lưới 3 x 3, đi theo chiều kim đồng hồ


def frame(ox, oy, p, q, s=22):
    """Khung 3 x 3: ô tô màu ở vị trí p, chấm tròn ở vị trí q (số thứ tự trên RING)."""
    b = ""
    for r in range(3):
        for c in range(3):
            b += R(ox + c * s, oy + r * s, s, s, SHADE if RING[p] == (r, c) else "none", .8, 1.5)
    r, c = RING[q]
    return b + f'<circle cx="{ox + c * s + s / 2:g}" cy="{oy + r * s + s / 2:g}" r="6" fill="{INK}"/>'


# ================================================================== 1. quy luật
def g_move(p0, dp, q0, dq):
    pos = [((p0 + dp * i) % 8, (q0 + dq * i) % 8) for i in range(4)]
    ok = pos[3]
    cand = [((ok[0] + a) % 8, (ok[1] + b) % 8) for a, b in ((0, -dq), (-dp, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (2, 0))]
    wr = []
    for c in cand:
        if c != ok and c not in wr and c[0] != c[1]:
            wr.append(c)
    assert all(a != b for a, b in pos), pos
    pick = [ok] + wr[:4]
    random.Random(str(pos)).shuffle(pick)
    b = ""
    for i in range(3):
        b += frame(20 + i * 100, 10, *pos[i])
    b += R(320, 10, 66, 66, sw=1.5) + T(353, 54, "?", 32, bold=True)
    for i, o in enumerate(pick):
        b += T(12 + i * 88, 135, "ABCDE"[i], 16, bold=True) + frame(22 + i * 88, 110, *o, s=18)
    way = lambda d: f"{abs(d)} ô theo chiều kim đồng hồ" if d > 0 else f"{abs(d)} ô ngược chiều kim đồng hồ"
    return Q("f03", "Find the missing figure based on the pattern below.", "Tìm hình còn thiếu theo quy luật dưới đây.", "ABCDE"[pick.index(ok)], [],
             ["Nhìn riêng từng thứ, đừng nhìn cả hình một lúc. Đầu tiên chỉ nhìn ô tô màu, sau đó chỉ nhìn chấm tròn.",
              f"Ô tô màu đi dọc theo các ô ở viền, mỗi lần {way(dp)}.", f"Chấm tròn mỗi lần đi {way(dq)}.",
              f"Từ hình thứ ba, đi thêm một lần nữa như vậy thì được hình {'ABCDE'[pick.index(ok)]}.",
              "Dễ sai: chỉ kiểm tra ô tô màu rồi chọn luôn. Phải kiểm tra cả chấm tròn."], svg(450, 180, b, 460), fig=True)


def g_boards(total, size, painted, left=True):
    full, r = divmod(total, size)
    p = full * len(painted) + sum(1 for x in painted if x <= r)
    assert p == sum(1 for i in range(total) if i % size + 1 in painted)
    ans = total - p if left else p
    b = "".join(R(10 + i * 26, 12, 24, 50, SHADE if i % size + 1 in painted else "none", .8, 1.5) + T(22 + i * 26, 80, i + 1, 11) for i in range(size * 2 + 1))
    b += T(28 + (size * 2 + 1) * 26, 44, "...", 22)
    un = size - len(painted)
    pr, ur = sum(1 for x in painted if x <= r), r - sum(1 for x in painted if x <= r)
    k, kr, kind, en = (un, ur, "không sơn", "NOT painted") if left else (len(painted), pr, "được sơn", "painted")
    return Q("f01", f"A path is made of {total} wooden boards numbered from 1 to {total}. The boards are painted with the repeating pattern below. How many boards are {en}?",
             f"Một lối đi có {total} tấm ván đánh số từ 1 đến {total}, được sơn theo quy luật lặp lại như hình. Hỏi có bao nhiêu tấm {kind}?", ans,
             [p if left else total - p, full * k, full * k + 1 if kr != 1 else full * k + 2, ans + 1],
             [f"Tìm nhóm lặp lại: cứ {size} tấm thì lặp lại một lần. Trong mỗi nhóm có {k} tấm {kind}.",
              f"Chia thành các nhóm: {total} : {size} = {full}" + (f" dư {r}. Có {full} nhóm đủ và thừa {r} tấm." if r else f". Vừa hết, có {full} nhóm."),
              f"Trong {full} nhóm có {full} × {k} = {full * k} tấm {kind}." + (f" {r} tấm thừa giống {r} tấm đầu của nhóm, có thêm {kr} tấm {kind}." if r else ""),
              f"Tất cả: {full * k} + {kr} = {ans} tấm.", f"Dễ sai: đề hỏi số tấm {en}, đọc kỹ chữ này trước khi chọn đáp án."], svg(40 + (size * 2 + 2) * 26, 92, b, 420))


def g_queue(names, n):
    k, r = len(names), n % len(names)
    a = names[r - 1]
    return Q("f01", f"{k} students {', '.join(names)} stand in a line in this order. The student at the front answers one question and then goes to the back of the line. The teacher asks {n} questions in total. Who answers the last question?",
             f"{k} bạn xếp hàng theo thứ tự trên. Bạn đứng đầu trả lời một câu rồi xuống cuối hàng. Cô hỏi tất cả {n} câu. Ai trả lời câu cuối cùng?", a, [x for x in names if x != a],
             [f"Cứ {k} câu hỏi thì cả {k} bạn đều trả lời một lượt, rồi lặp lại từ {names[0]}.", f"{n} : {k} = {n // k}" + (f" dư {r}." if r else " (vừa hết)."),
              f"Số dư là {r}, nên câu cuối do bạn thứ {r} trong hàng trả lời: {a}." if r else f"Chia hết nên câu cuối do bạn cuối hàng trả lời: {a}.",
              "Dễ sai: nếu chia hết (dư 0) thì phải lấy bạn cuối cùng, không phải bạn đầu tiên."])


def g_two_seq(a0, da, b0, db):
    s = []
    for i in range(5):
        s += [a0 + da * i, b0 + db * i]
    x, y = s[6], s[7]
    t = [str(v) for v in s]
    t[6] = t[7] = "?"
    return Q("f01", f"Look at the pattern: {', '.join(t)}. Find the sum of the two missing numbers.", "Tìm tổng của hai số còn thiếu trong dãy có quy luật trên.", x + y,
             [x + y + da, x + y - db, x, y, x + y + 2], ["Nhìn khoảng cách giữa hai số cạnh nhau thấy lộn xộn, nên thử tách thành hai dãy: lấy cách một số.",
              f"Dãy ở vị trí 1, 3, 5...: {s[0]}, {s[2]}, {s[4]}, ?, {s[8]}. Mỗi lần thêm {da}, nên số thiếu là {s[4]} + {da} = {x}.",
              f"Dãy ở vị trí 2, 4, 6...: {s[1]}, {s[3]}, {s[5]}, ?, {s[9]}. Mỗi lần " + (f"thêm {db}" if db > 0 else f"bớt {-db}") + f", nên số thiếu là {y}.",
              f"Tổng hai số: {x} + {y} = {x + y}."])


def g_diff_double(a0, d0, n):
    s, d = [a0], d0
    for _ in range(n):
        s.append(s[-1] + d)
        d *= 2
    gaps = [s[i + 1] - s[i] for i in range(n)]
    return Q("f01", f"Find the next number in the pattern: {', '.join(map(str, s[:-1]))}, ?", "Tìm số tiếp theo của dãy số.", s[-1],
             [s[-2] + gaps[-2], s[-2] + gaps[-2] + 2, s[-2] * 2, s[-1] - 2, s[-1] + 4],
             ["Viết khoảng cách giữa hai số cạnh nhau: " + ", ".join(map(str, gaps[:-1])) + ".", f"Khoảng cách sau gấp đôi khoảng cách trước, nên khoảng cách tiếp theo là {gaps[-2]} × 2 = {gaps[-1]}.",
              f"Số cần tìm: {s[-2]} + {gaps[-1]} = {s[-1]}."])


# ------------------------------------------------------------------ 2. hình thứ mấy
def _matches(kind, n, ox, oy, s=20):
    """Vẽ hình thứ n bằng que diêm; trả về (svg, số que) - số que được đếm thật từ các đoạn đã vẽ."""
    seg = set()
    add = lambda a, b: seg.add(tuple(sorted((a, b))))
    if kind == "grid":
        for i in range(n + 1):
            for j in range(n):
                add((j, i), (j + 1, i)); add((i, j), (i, j + 1))
    elif kind == "stairs":
        for r in range(n):  # hàng r (từ trên) có r + 1 ô
            for c in range(r + 1):
                add((c, r), (c + 1, r)); add((c, r + 1), (c + 1, r + 1)); add((c, r), (c, r + 1)); add((c + 1, r), (c + 1, r + 1))
    elif kind == "rowdiag":
        for c in range(n):
            add((c, 0), (c + 1, 0)); add((c, 1), (c + 1, 1)); add((c, 0), (c, 1)); add((c + 1, 0), (c + 1, 1)); add((c, 0), (c + 1, 1))
    elif kind == "tri":
        for r in range(n):
            for c in range(r + 1):
                t, l, g = (c - r / 2, r), (c - (r + 1) / 2, r + 1), (c + 1 - (r + 1) / 2, r + 1)
                add(t, l); add(t, g); add(l, g)
    b = "".join(L(ox + x1 * s, oy + y1 * s, ox + x2 * s, oy + y2 * s, 3) for (x1, y1), (x2, y2) in sorted(seg))
    return b, len(seg)


MATCH = {
    "grid": ("square grids", "lưới ô vuông", lambda n: 2 * n * (n + 1),
             lambda n: [f"Hình thứ {n} là lưới {n} hàng, {n} cột.", f"Que nằm ngang: có {n + 1} hàng que, mỗi hàng {n} que: {n + 1} × {n} = {n * (n + 1)}.",
                        f"Que đứng cũng có {n * (n + 1)} que.", f"Tất cả: {n * (n + 1)} × 2 = {2 * n * (n + 1)} que."]),
    "stairs": ("stairs", "hình bậc thang", lambda n: n * (n + 3),
               lambda n: ["Đếm que của ba hình đầu: 4, 10, 18. Viết thành tích: 4 = 1 × 4; 10 = 2 × 5; 18 = 3 × 6.", "Số que bằng số thứ tự nhân với số thứ tự cộng 3.",
                          f"Hình thứ {n}: {n} × ({n} + 3) = {n} × {n + 3} = {n * (n + 3)} que."]),
    "rowdiag": ("rows of squares, each square with one diagonal", "dãy ô vuông, mỗi ô có một đường chéo", lambda n: 4 * n + 1,
                lambda n: ["Hình thứ nhất có 5 que. Mỗi lần thêm một ô vuông chỉ cần thêm 4 que, vì hai ô cạnh nhau dùng chung một que.",
                           f"Hình thứ {n} có thêm {n - 1} ô so với hình thứ nhất: 5 + {n - 1} × 4 = {4 * n + 1} que.", "Dễ sai: lấy 5 nhân với số ô. Làm vậy thì que dùng chung bị đếm hai lần."]),
    "tri": ("triangles", "hình tam giác lớn", lambda n: 3 * n * (n + 1) // 2,
            lambda n: ["Hình thứ nhất có 1 hàng, hình thứ hai có 2 hàng, hình thứ ba có 3 hàng.", "Hàng thứ nhất có 1 tam giác đứng (3 que), hàng thứ hai có 2 tam giác đứng (6 que), hàng thứ ba có 3 tam giác đứng (9 que).",
                       f"Hình thứ {n}: 3 × (1 + 2 + ... + {n}) = 3 × {n * (n + 1) // 2} = {3 * n * (n + 1) // 2} que."]),
}


def g_match(kind, n, none=False):
    en, vi, f, sol = MATCH[kind]
    b, ox = "", 20
    for i in (1, 2, 3):
        off = 22 * i / 2 if kind == "tri" else 0
        body, cnt = _matches(kind, i, ox + off, 14, 22)
        assert cnt == f(i), (kind, i, cnt, f(i))
        b += body + T(ox + 11 * i, 104, f"Figure {i}", 13)
        ox += 22 * i + 50
    assert _matches(kind, n, 0, 0)[1] == f(n)
    a = f(n)
    return Q("f02", f"Matchsticks are used to make {en} with the pattern below. How many matchsticks are needed for the {n}th figure?",
             f"Dùng que diêm xếp {vi} theo quy luật dưới đây. Hình thứ {n} cần bao nhiêu que diêm?", a,
             [f(n - 1), f(n + 1), a - n, a + n, a + 10], sol(n), svg(ox, 112, b, 400), none=none)


def g_cross(n):
    """Hình chữ X trong lưới lẻ: số ô tô = 4n + 1."""
    b, ox = "", 15
    for i in (1, 2, 3):
        k = 2 * i + 1
        for r in range(k):
            for c in range(k):
                b += R(ox + c * 13, 12 + r * 13, 13, 13, SHADE if r == c or r + c == k - 1 else "none", .9, 1)
        b += T(ox + k * 6.5, 122, f"Figure {i}", 13)
        ox += k * 13 + 34
    k = 2 * n + 1
    white = k * k - (4 * n + 1)
    return Q("f02", f"Refer to the pattern below. How many WHITE cells are there in the {n}th figure?", f"Theo quy luật dưới đây, hình thứ {n} có bao nhiêu ô TRẮNG?", white,
             [4 * n + 1, k * k, white + 1, white - 4, white + 4],
             ["Mỗi cạnh của hình 1, 2, 3 có 3, 5, 7 ô: lấy số thứ tự nhân 2 rồi cộng 1.", f"Hình thứ {n}: mỗi cạnh {n} × 2 + 1 = {k} ô, cả hình có {k} × {k} = {k * k} ô.",
              f"Ô tô màu nằm trên hai đường chéo, mỗi đường {k} ô, ô ở chính giữa dùng chung: {k} + {k} − 1 = {4 * n + 1} ô.", f"Số ô trắng: {k * k} − {4 * n + 1} = {white}.",
              "Dễ sai: đề hỏi ô TRẮNG, không phải ô tô màu."], svg(ox, 130, b, 380))


# ================================================================== 4, 5. ngày, giờ
def g_rate_day(name, verb, start, per, total, unit, big=None):
    """Mỗi ngày làm per đơn vị, bắt đầu từ thứ start, tới hết hôm nay được total."""
    n = total // per
    assert n * per == total
    r = n % 7
    i = (DAYS.index(start) + n - 1) % 7
    a = DAYS[i]
    tt, tv = (f"{total} {unit}", f"{total} {UV[unit]}") if big is None else (f"{big} hours", f"{big} giờ")
    conv = [f"Đổi ra phút cho cùng đơn vị: {big} giờ = {big} × 60 = {total} phút."] if big else []
    return Q("f04", f"{name} started {verb} on {start}. Every day, {name} does exactly {per} {unit}. At the end of today, the total is {tt}. Which day of the week is it today?",
             f"{name} bắt đầu vào {VD[start]}, mỗi ngày đúng {per} {UV[unit]}. Hết ngày hôm nay được tất cả {tv}. Hỏi hôm nay là thứ mấy?", a,
             [DAYS[(i + 1) % 7], DAYS[(i - 1) % 7], DAYS[(i + 2) % 7], DAYS[(i + 3) % 7]],
             conv + [f"Số ngày đã làm, tính cả hôm nay: {total} : {per} = {n} ngày.", f"{n} : 7 = {n // 7}" + (f" dư {r}. Sau {n // 7} tuần đủ, đếm tiếp {r} ngày và {start} là ngày thứ nhất." if r else ", vừa đủ tuần. Ngày cuối của tuần là ngày đứng ngay trước ngày bắt đầu."),
              f"Hôm nay là {a} ({VD[a]}).", f"Dễ sai: ngày đầu tiên ({start}) là ngày thứ 1, không phải ngày thứ 0. Con hay bị lệch một ngày ở chỗ này."])


UV = {"minutes": "phút", "pages": "trang", "dishes": "món", "exercises": "bài", "models": "mẫu"}


def g_date(y1, m1, d1, y2, m2, d2, event):
    a, b = dt.date(y1, m1, d1), dt.date(y2, m2, d2)
    n, w1, w2 = (b - a).days, a.strftime("%A"), b.strftime("%A")
    M = lambda d: d.strftime("%B")
    parts, cur = [], a
    while (cur.year, cur.month) != (b.year, b.month):
        nx = dt.date(cur.year + cur.month // 12, cur.month % 12 + 1, 1)
        last = (nx - dt.timedelta(days=1)).day
        parts.append(f"từ {cur.day}/{cur.month} đến hết tháng {cur.month}: {last} − {cur.day} = {last - cur.day} ngày" if cur == a else f"tháng {cur.month}: {last} ngày")
        cur = nx
    parts.append(f"sang tháng {b.month}: {b.day} ngày")
    i = DAYS.index(w2)
    return Q("f04", f"Today is {w1}, {d1} {M(a)} {y1}. {event} is on {d2} {M(b)} {y2}. Which day of the week is it?", f"Hôm nay là {VD[w1]}, ngày {d1}/{m1}/{y1}. Hỏi ngày {d2}/{m2}/{y2} là thứ mấy?", w2,
             [DAYS[(i + 1) % 7], DAYS[(i - 1) % 7], DAYS[(i + 3) % 7], DAYS[(i + 2) % 7]],
             ["Đếm số ngày: " + "; ".join(parts) + f". Tất cả {n} ngày.", f"{n} : 7 = {n // 7}" + (f" dư {n % 7}." if n % 7 else ", vừa hết."),
              f"Từ {w1} đếm tiến {n % 7} ngày thì được {w2} ({VD[w2]})." if n % 7 else f"Chia hết nên vẫn là {w2} ({VD[w2]}).", "Dễ sai: quên xem tháng có 30 hay 31 ngày."])


hm = lambda m: f"{m // 60}:{m % 60:02d}"


def g_shift(n, length, brk, end):
    total = n * length + (n - 1) * brk
    s = end - total
    return Q("f05", f"A factory has {n} shifts in a day. Each shift lasts {length} minutes and there is a {brk}-minute break between every two consecutive shifts. The last shift ends at {hm(end)}. What time does the first shift start?",
             f"Một nhà máy có {n} ca làm, mỗi ca {length} phút, giữa hai ca liền nhau nghỉ {brk} phút. Ca cuối kết thúc lúc {hm(end)}. Ca đầu bắt đầu lúc mấy giờ?", hm(s),
             [hm(s - brk), hm(s + brk), hm(s + 60), hm(s - 60), hm(s + 10)],
             [f"Thời gian làm: {n} × {length} = {n * length} phút.", f"{n} ca thì chỉ có {n - 1} lần nghỉ ở giữa: {n - 1} × {brk} = {(n - 1) * brk} phút.",
              f"Tất cả: {n * length} + {(n - 1) * brk} = {total} phút = {total // 60} giờ {total % 60} phút.", f"Đếm lùi từ {hm(end)}: ca đầu bắt đầu lúc {hm(s)}.", f"Dễ sai: tính {n} lần nghỉ. Sau ca cuối không còn nghỉ nữa."])


def g_school(n, length, brk, k, lunch, start):
    total = n * length + (n - 2) * brk + lunch
    e = start + total
    return Q("f05", f"There are {n} lessons in a day, {length} minutes each. There is a {brk}-minute break between every two consecutive lessons, but between lesson {k} and lesson {k + 1} there is a {lunch}-minute lunch break instead. School starts at {hm(start)}. What time does the last lesson end?",
             f"Một ngày có {n} tiết, mỗi tiết {length} phút. Giữa hai tiết nghỉ {brk} phút, riêng giữa tiết {k} và tiết {k + 1} nghỉ trưa {lunch} phút (thay cho giờ nghỉ ngắn). Vào học lúc {hm(start)}. Tiết cuối kết thúc lúc mấy giờ?", hm(e),
             [hm(e + brk), hm(e + 2 * brk), hm(e - brk), hm(e - 60), hm(e + 60)],
             [f"Giờ học: {n} × {length} = {n * length} phút.", f"{n} tiết có {n - 1} khoảng nghỉ: 1 lần nghỉ trưa {lunch} phút và {n - 2} lần nghỉ ngắn {n - 2} × {brk} = {(n - 2) * brk} phút.",
              f"Tất cả: {n * length} + {lunch} + {(n - 2) * brk} = {total} phút = {total // 60} giờ {total % 60} phút.", f"{hm(start)} thêm {total // 60} giờ {total % 60} phút là {hm(e)}."], none=False)


# ================================================================== 6. tính ngược
def g_backward(steps, final, thing, who):
    """steps = [(bớt thêm)], mỗi lần lấy một nửa rồi thêm x cái. Còn final."""
    x, sol = final, []
    for i, e in reversed(list(enumerate(steps, 1))):
        prev = (x + e) * 2
        sol.append(f"Trước khi bạn thứ {i} lấy: {x} cái còn lại chính là một nửa bớt đi {e}. Một nửa là {x} + {e} = {x + e}, nên có {x + e} × 2 = {prev}.")
        x = prev
    chk = x
    for e in steps:
        chk = chk - chk // 2 - e
    assert chk == final
    en = " ".join(f"{['First', 'Then', 'After that'][i]}, {w} takes half of the {thing} in the box and {e} more." for i, (w, e) in enumerate(zip(who, steps)))
    vi = " ".join(f"{w} lấy một nửa số còn trong hộp và thêm {e} cái." for w, e in zip(who, steps))
    return Q("f06", f"There are some {thing} in a box. {en} Now there are {final} {thing} left. How many {thing} were there at first?", f"{vi} Trong hộp còn {final} cái. Hỏi lúc đầu có bao nhiêu cái?", x,
             [(final - steps[-1]) * 2 if final > steps[-1] else x + 6, x // 2, x + 2, x - 4, final * 2 ** len(steps)], ["Đi ngược từ cuối lên đầu."] + sol +
             ["Dễ sai: \"lấy một nửa và thêm\" thì phần còn lại ÍT hơn một nửa, nên khi đi ngược phải cộng thêm."])


# ================================================================== 7. giả thiết tạm
def g_coins(n, total, lo, hi, what, ask, vi_what):
    """ask = 'hi' hay 'lo'. what = (tên loại rẻ, tên loại đắt, tên chung)"""
    h = (total - n * lo) // (hi - lo)
    l = n - h
    assert h * hi + l * lo == total and h > 0 and l > 0
    a, b = (h, l) if ask == "hi" else (l, h)
    if ask == "hi":
        sol = [f"Đề hỏi loại {hi}, nên giả sử tất cả {n} cái đều là loại {lo}: {n} × {lo} = {n * lo}.", f"Thiếu so với thật: {total} − {n * lo} = {total - n * lo}.",
               f"Mỗi lần đổi một cái loại {lo} thành loại {hi} thì tăng {hi} − {lo} = {hi - lo}.", f"Số cái loại {hi}: {total - n * lo} : {hi - lo} = {h}."]
    else:
        sol = [f"Đề hỏi loại {lo}, nên giả sử tất cả {n} cái đều là loại {hi}: {n} × {hi} = {n * hi}.", f"Thừa so với thật: {n * hi} − {total} = {n * hi - total}.",
               f"Mỗi lần đổi một cái loại {hi} thành loại {lo} thì giảm {hi} − {lo} = {hi - lo}.", f"Số cái loại {lo}: {n * hi - total} : {hi - lo} = {l}."]
    sol.append(f"Thử lại: {h} × {hi} + {l} × {lo} = {h * hi} + {l * lo} = {total}. Đúng.")
    return Q("f07", what.format(n=n, total=total, lo=lo, hi=hi), vi_what.format(n=n, total=total, lo=lo, hi=hi), a, [b, a + 2, a - 2, b + 1, a + 5], sol)


def g_score(n, good, bad, score):
    c = (score + n * bad) // (good + bad)
    assert c * good - (n - c) * bad == score and 0 < c < n
    return Q("f07", f"A quiz has {n} questions. Each correct answer gets {good} points and each wrong answer loses {bad} point{"s" if bad > 1 else ""}. Tom answers all the questions and gets {score} points. How many questions does Tom answer correctly?",
             f"Bài đố có {n} câu. Đúng được {good} điểm, sai bị trừ {bad} điểm. Tom trả lời hết và được {score} điểm. Tom đúng mấy câu?", c, [n - c, c + 1, c - 1, c + 2, n - c + 1],
             [f"Giả sử Tom đúng hết: {n} × {good} = {n * good} điểm.", f"Nhiều hơn thật: {n * good} − {score} = {n * good - score} điểm.",
              f"Mỗi câu sai thì mất {good} điểm đáng lẽ được, lại bị trừ {bad} điểm: chênh {good} + {bad} = {good + bad} điểm.", f"Số câu sai: {n * good - score} : {good + bad} = {n - c}. Số câu đúng: {n} − {n - c} = {c}.",
              f"Dễ sai: lấy {good} − {bad} thay vì {good} + {bad}; hoặc chọn số câu SAI ({n - c})."])


# ================================================================== 8. suy luận
def g_seat(names, conds, ask, sol):
    """Bàn tròn. conds = [(en, vi, f(pos))]; pos[x] = số ghế 0..n-1 theo chiều kim đồng hồ."""
    n, res = len(names), set()
    for p in itertools.permutations(range(1, n)):
        pos = dict(zip(names, (0,) + p))
        if all(f(pos) for _, _, f in conds):
            res.add(next(x for x in names if (pos[x] - pos[ask]) % n == n // 2))
    assert len(res) == 1, res
    a = res.pop()
    b = f'<circle cx="110" cy="100" r="48" fill="{SHADE}" fill-opacity="0.3" stroke="{INK}" stroke-width="2"/>'
    for x, y in ((110, 28), (172, 64), (172, 136), (110, 172), (48, 136), (48, 64)):
        b += f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{INK}" stroke-width="2"/>' + T(x, y + 6, "?", 16)
    return Q("f08", f"{n} friends {', '.join(names)} sit around a round table as shown below. " + " ".join(c[0] for c in conds) + f" Who sits opposite {ask}?",
             f"{n} bạn ngồi quanh bàn tròn. " + " ".join(c[1] for c in conds) + f" Ai ngồi đối diện {ask}?", a, [x for x in names if x not in (a, ask)], sol, svg(220, 200, b, 230))


def g_truth(people, sol):
    """people = {tên: (câu nói tiếng Anh, nghĩa, f(w))}; hỏi có bao nhiêu người nói thật. Mọi cách xếp hợp lệ phải cho cùng một số."""
    ns, res = list(people), set()
    for bits in itertools.product((True, False), repeat=len(ns)):
        w = dict(zip(ns, bits))
        if all(people[x][2](w) == w[x] for x in ns):
            res.add(sum(bits))
    assert len(res) == 1, res
    a = res.pop()
    return Q("f08", f"Each of {len(ns)} friends always tells the truth or always tells lies. " + " ".join(f'{x} says: "{people[x][0]}"' for x in ns) + " How many of them tell the truth?",
             "Mỗi bạn hoặc luôn nói thật hoặc luôn nói dối. " + " ".join(f"{x} nói: {people[x][1]}" for x in ns) + " Có bao nhiêu bạn nói thật?", a, [x for x in range(0, 6) if x != a], sol)


def g_totals(vals, lie, says, unit, vi_unit, names):
    """Kiểu Ngôi sao: mỗi người có một trong ba số đồ vật; người có số lie luôn nói dối, hai số kia luôn nói thật."""
    n, sols = len(says), set()
    for c in itertools.product(vals, repeat=n):
        t = sum(c)
        if all((s == t) == (x != lie) for s, x in zip(says, c)):
            sols.add((t, tuple(c)))
    ts = {t for t, _ in sols}
    assert len(ts) == 1 and len(set(says)) == n, sols
    t = ts.pop()
    ok = [v for v in vals if v != lie]
    say = " ".join(f'{a} says: "We have {s} {unit} in total."' for a, s in zip(names, says))
    truth = any(s == t for s in says)
    poss = [(n - 1) * lie + v for v in ok]
    assert truth and t in poss and sum(p in says for p in poss) == 1, (t, poss)
    assert n * lie in says, "nếu tất cả nói dối thì tổng là n*lie, phải trùng một câu nói để loại"
    return Q("f08", f"Each of {n} friends has {vals[0]}, {vals[1]} or {vals[2]} {unit}. A friend with {ok[0]} or {ok[1]} {unit} always tells the truth, but a friend with {lie} {unit} always tells lies. {say} How many {unit} do they have in total?",
             f"Mỗi bạn có {vals[0]}, {vals[1]} hoặc {vals[2]} {vi_unit}. Bạn có {ok[0]} hoặc {ok[1]} luôn nói thật, bạn có {lie} luôn nói dối. Bốn bạn nói bốn tổng khác nhau: {', '.join(map(str, says))}. Hỏi tổng thật là bao nhiêu?", t, [],
             [f"{n} bạn nói {n} số khác nhau, mà tổng thật chỉ có một số. Vậy nhiều nhất 1 bạn nói thật.",
              f"Nếu cả {n} bạn đều nói dối thì ai cũng có {lie}, tổng là {n} × {lie} = {n * lie}. Nhưng có bạn nói đúng {n * lie}, tức là bạn đó nói thật. Vô lý.",
              f"Vậy có đúng 1 bạn nói thật (có {ok[0]} hoặc {ok[1]}) và {n - 1} bạn nói dối (mỗi bạn {lie}): {n - 1} × {lie} = {(n - 1) * lie}.",
              f"Tổng là {(n - 1) * lie} + {ok[0]} = {poss[0]} hoặc {(n - 1) * lie} + {ok[1]} = {poss[1]}.", f"Trong các số các bạn nói chỉ có {t}. Đáp số {t}."])


def g_hats(red, n, says):
    """n người đội mũ đỏ hoặc xanh; người nhìn thấy các mũ của người khác, không thấy mũ mình."""
    # says: [(tên, màu nhìn thấy, số)]; tìm số mũ đỏ
    res = set()
    for r in range(n + 1):
        for own in itertools.product("rg", repeat=len(says)):
            if own.count("r") <= r and own.count("g") <= n - r and all((r - (o == "r") if c == "red" else (n - r) - (o == "g")) == k for (_, c, k), o in zip(says, own)):
                res.add(r)
    assert res == {red}, res
    return res


# ================================================================== 9. trung bình, tuổi
def g_avg3(a3, a2, x, y, z):
    t = 3 * a3 - 2 * a2
    return Q("f09", f"The average age of {x}, {y} and {z} is {a3}. The average age of {x} and {y} is {a2}. How old is {z}?", f"Trung bình tuổi của {x}, {y} và {z} là {a3}. Trung bình tuổi của {x} và {y} là {a2}. {z} bao nhiêu tuổi?", t,
             [a3 + a3 - a2, 2 * a3 - a2 + 2, t + 3, t - 4, 2 * a2], [f"Đổi trung bình ra tổng. Tổng tuổi ba người: {a3} × 3 = {3 * a3}.", f"Tổng tuổi hai người {x} và {y}: {a2} × 2 = {2 * a2}.", f"Tuổi {z}: {3 * a3} − {2 * a2} = {t}.",
              "Dễ sai: lấy trung bình trừ trung bình. Phải đổi ra TỔNG trước."])


def g_avg_remove(n, a1, a2):
    t = n * a1 - (n - 1) * a2
    return Q("f09", f"The average of {n} numbers is {a1}. When one number is taken away, the average of the remaining numbers is {a2}. Which number is taken away?", f"Trung bình của {n} số là {a1}. Bỏ đi một số thì trung bình các số còn lại là {a2}. Số bị bỏ là số nào?", t,
             [abs(a1 - a2), a1, t + n, t - 2, a1 + a2], [f"Tổng {n} số: {a1} × {n} = {n * a1}.", f"Còn {n - 1} số, tổng là {a2} × {n - 1} = {(n - 1) * a2}.", f"Số bị bỏ: {n * a1} − {(n - 1) * a2} = {t}."])


def g_avg_month(who, total, month, days, vi):
    a = total // days
    assert a * days == total
    return Q("f09", f"{who} took a total of {total} steps during {month}. What was the average number of steps per day in {month}?", f"{who} đi tất cả {total} bước trong {vi}. Trung bình mỗi ngày đi bao nhiêu bước?", a,
             [a + 40, a - 40, a + 100, a - 100], [f"{vi[0].upper() + vi[1:]} có {days} ngày.", f"Trung bình mỗi ngày: {total} : {days} = {a} bước.", f"Thử lại: {a} × {days} = {total}. Đúng.", "Dễ sai: nhớ nhầm số ngày của tháng. Tháng 4, 6, 9, 11 có 30 ngày."])


def g_age(s, p, q, k):
    """A cách đây p năm bằng 1/k tuổi B sau q năm nữa; tổng tuổi hiện nay là s. Hỏi A."""
    part = (s - p + q) // (k + 1)
    a, b = part + p, part * k - q
    assert a + b == s and (a - p) * k == b + q
    w = {2: "half", 3: "one third"}[k]
    wv = {2: "một nửa", 3: "một phần ba"}[k]
    return Q("f09", f"The sum of the ages of Lily and her uncle is {s}. Lily's age {p} years ago is {w} of her uncle's age {q} years from now. How old is Lily now?", f"Tổng tuổi Lily và chú là {s}. Tuổi Lily {p} năm trước bằng {wv} tuổi chú {q} năm sau. Lily bây giờ mấy tuổi?", a,
             [part, b, a + 2, a - 1, a + p], [f"Coi tuổi Lily {p} năm trước là 1 phần thì tuổi chú {q} năm sau là {k} phần.", f"Tổng của hai số tuổi đó: {s} − {p} + {q} = {s - p + q}.",
              f"1 phần: {s - p + q} : ({k} + 1) = {part}.", f"Tuổi Lily bây giờ: {part} + {p} = {a}.", f"Thử lại: chú {b} tuổi; {a} + {b} = {s}. {a - p} gấp lên {k} lần là {b + q}. Đúng.", "Dễ sai: quên cộng lại số năm, chọn luôn 1 phần."])


# ================================================================== 10, 11. phép toán mới, dãy cách đều
def g_op_sum(e1, e2, a, b):
    f = lambda x, y: " + ".join(map(str, range(x, y + 1)))
    n, t = b - a + 1, sum(range(a, b + 1))
    return Q("f10", f"Given that {e1[0]} ◆ {e1[1]} = {f(*e1)} and {e2[0]} ◆ {e2[1]} = {f(*e2)}, find the value of {a} ◆ {b}.", f"Cho quy luật của phép toán mới ◆ như trên. Tính {a} ◆ {b}.", t,
             [t - a, t - b, t + b, (a + b) * n, (a + b) * (n - 1) // 2], ["Nhìn ví dụ: cộng tất cả các số liên tiếp từ số đứng trước đến số đứng sau.", f"{a} ◆ {b} = {a} + {a + 1} + ... + {b}.",
              f"Số các số: {b} − {a} + 1 = {n}.", f"Tổng: ({a} + {b}) × {n} : 2 = {t}.", "Dễ sai: quên cộng 1 khi đếm số các số."])


def g_op(p, q, r, x, y, z):
    """a ★ b = p*a + q*b - r; tính (x ★ y) ★ z."""
    f = lambda a, b: p * a + q * b - r
    u = f(x, y)
    v = f(u, z)
    return Q("f10", f"The operation ★ is defined by a ★ b = {p} × a + {q} × b − {r}. Find the value of ({x} ★ {y}) ★ {z}.", f"Phép toán ★: lấy {p} lần số đứng trước cộng {q} lần số đứng sau rồi trừ {r}. Tính ({x} ★ {y}) ★ {z}.", v,
             [u, f(x, f(y, z)), f(z, u), v + r, f(y, x)], [f"Làm trong ngoặc trước: {x} ★ {y} = {p} × {x} + {q} × {y} − {r} = {u}.", f"Sau đó: {u} ★ {z} = {p} × {u} + {q} × {z} − {r} = {v}.", "Dễ sai: đổi chỗ hai số. Số đứng trước là a, số đứng sau là b."])


def g_arith_sum(a, d, b, alt=False):
    xs = list(range(a, b + 1, d))
    assert xs[-1] == b
    n, t = len(xs), sum(xs)
    return Q("f11", f"Find the value of {xs[0]} + {xs[1]} + {xs[2]} + ... + {xs[-2]} + {xs[-1]}.", "Tính tổng dãy số cách đều.", t, [(a + b) * (n - 1) // 2, (a + b) * n, t + d, t - b, t + a],
             [f"Hai số liền nhau cách nhau {d}.", f"Số các số: ({b} − {a}) : {d} + 1 = {(b - a) // d} + 1 = {n}.", f"Tổng: ({a} + {b}) × {n} : 2 = {a + b} × {n} : 2 = {t}.", "Dễ sai: quên cộng 1 khi đếm số các số."])


def g_alt(n):
    """n - (n-2) + (n-4) - ... + 4 - 2, n chia hết cho 4."""
    assert n % 4 == 0
    t = n // 2
    assert t == sum(x * (1 if i % 2 == 0 else -1) for i, x in enumerate(range(n, 0, -2)))
    return Q("f11", f"Find the value of {n} − {n - 2} + {n - 4} − {n - 6} + ... + 4 − 2.", "Tính giá trị dãy cộng trừ xen kẽ.", t, [n, n // 4, t + 2, t - 2, 2],
             [f"Ghép từng cặp: ({n} − {n - 2}), ({n - 4} − {n - 6}), ..., (4 − 2). Mỗi cặp bằng 2.", f"Các số chẵn từ 2 đến {n} có {n} : 2 = {n // 2} số, ghép thành {n // 2} : 2 = {n // 4} cặp.", f"Kết quả: {n // 4} × 2 = {t}."])


# ================================================================== 12. chữ thay chữ số
def g_crypt(rows, total, ask=None):
    """Cộng cột dọc. rows là các chuỗi có chữ cái; total là số. Tìm tổng các chữ số (chữ khác nhau có thể bằng nhau)."""
    ls = sorted({c for r in rows for c in r if c.isalpha()})
    sols = [dict(zip(ls, v)) for v in itertools.product(range(10), repeat=len(ls))
            if sum(int("".join(str(dict(zip(ls, v)).get(c, c)) for c in r)) for r in rows) == total and not any(r[0] in ls and dict(zip(ls, v))[r[0]] == 0 for r in rows)]
    assert len({sum(s.values()) for s in sols}) == 1 and len(sols) == 1, sols
    s = sols[0]
    a = sum(s.values())
    w = max(len(r) for r in rows + [str(total)])
    b = ""
    for i, r in enumerate(rows + [str(total)]):
        for k, c in enumerate(reversed(r)):
            b += T(40 + (w - 1 - k) * 30 + 20, 30 + i * 32 + (6 if i == len(rows) else 0), c, 26, bold=True, fill=RED if c.isalpha() else INK)
    b += T(22, 30 + (len(rows) - 1) * 32 - 12, "+", 26) + L(20, 30 + (len(rows) - 1) * 32 + 10, 50 + w * 30, 30 + (len(rows) - 1) * 32 + 10, 2.5)
    # lời giải theo cột từ phải sang
    sol, carry = ["Làm từng cột từ phải sang trái, nhớ số nhớ."], 0
    names = ["hàng đơn vị", "hàng chục", "hàng trăm", "hàng nghìn", "hàng chục nghìn"]
    for k in range(w):
        col = [r[-1 - k] for r in rows if k < len(r)]
        val = sum(s.get(c, None) if c.isalpha() else int(c) for c in col) + carry
        td = int(str(total)[-1 - k])
        assert val % 10 == td
        txt = " + ".join(col) + (f" + {carry} (nhớ)" if carry else "")
        let = [c for c in col if c.isalpha()]
        end = f" Tổng cột phải là {val}, nên {let[0]} = {s[let[0]]}." if let else ""
        sol.append(f"Cột {names[k]}: {txt} có chữ số cuối là {td}.{end}" + (f" Viết {td}, nhớ {val // 10}." if val >= 10 else ""))
        carry = val // 10
    sol.append(f"Tổng: {' + '.join(str(s[c]) for c in ls)} = {a}.")
    return Q("f12", f"In the addition below, some digits are replaced by the letters {', '.join(ls)}. Find the value of {' + '.join(ls)}.", f"Trong phép cộng dưới đây, các chữ {', '.join(ls)} thay cho chữ số. Tính {' + '.join(ls)}.", a,
             [a + 1, a - 1, a + 2, a - 2, a + 10], sol, svg(70 + w * 30, 30 + len(rows) * 32 + 20, b, 220))


# ================================================================== 13. tổng - tỉ
def g_sum_ratio(total, used, k, big, small, box, vi_big, vi_small):
    rest = total - used
    s = rest // (k + 1)
    assert s * (k + 1) == rest
    return Q("f13", f"There are {total} {big} and {small} in {box}. After {used} of them are taken away, the number of {big} is {k} times the number of {small}. How many {small} are left?",
             f"Có {total} {vi_big} và {vi_small}. Lấy đi {used} cái thì số {vi_big} gấp {k} lần số {vi_small}. Hỏi còn bao nhiêu {vi_small}?", s, [rest // k, s * k, total // (k + 1), s + 1, s + 2],
             [f"Số còn lại: {total} − {used} = {rest}.", f"Coi số {vi_small} là 1 phần thì số {vi_big} là {k} phần, tất cả {k + 1} phần.", f"1 phần: {rest} : {k + 1} = {s}. Còn {s} {vi_small}.",
              f"Thử lại: {s} × {k} = {s * k}; {s * k} + {s} = {rest}. Đúng.", f"Dễ sai: chia cho {k} thay vì {k + 1}."])


def g_join(total, add, k):
    b = (total + add) // (k + 1)
    assert b * (k + 1) == total + add
    g = total - b
    return Q("f13", f"At first, there were {total} students in a class. After {add} girls joined the class, the number of girls is {k} times the number of boys. How many girls were there at first?",
             f"Lúc đầu lớp có {total} bạn. Thêm {add} bạn nữ vào lớp thì số nữ gấp {k} lần số nam. Lúc đầu có bao nhiêu bạn nữ?", g, [b * k, b, g - add, g + 1, g + 2 * add],
             [f"Lúc sau lớp có {total} + {add} = {total + add} bạn.", f"Số nam là 1 phần, số nữ là {k} phần, tất cả {k + 1} phần. Số nam: {total + add} : {k + 1} = {b}.", f"Số nữ lúc sau: {b} × {k} = {b * k}.",
              f"Số nữ lúc đầu: {b * k} − {add} = {g}.", f"Dễ sai: chọn {b * k}, đó là số nữ LÚC SAU. Đề hỏi lúc đầu (at first)."])


# ================================================================== 14. thay thế
def g_shapes(x, y, z):
    """▲ + ▲ = ●+... : ▲ + ● = 3 ■ ; ● − ▲ = ■ ; ▲ + ● + ■ = S  -> ▲ = ■, ● = 2■"""
    s = x
    S = 4 * s
    return Q("f14", f"Each shape stands for a number: ▲ + ● = ■ + ■ + ■ ; ● − ▲ = ■ ; ▲ + ● + ■ = {S}. Find the value of ●.", "Mỗi hình thay cho một số. Tìm giá trị của hình tròn ●.", 2 * s,
             [s, 3 * s, 4 * s, 2 * s + 2, s + 2], ["Dòng 1: ▲ + ● bằng 3 hình ■. Thay vào dòng 3 thì được 3 hình ■ cộng thêm 1 hình ■, là 4 hình ■.", f"4 hình ■ bằng {S}, nên ■ = {S} : 4 = {s}.",
              f"▲ + ● = {3 * s} và ● − ▲ = {s}. Số lớn ● = ({3 * s} + {s}) : 2 = {2 * s}.", f"Thử lại: ▲ = {s}; {s} + {2 * s} + {s} = {S}. Đúng."])


def g_shapes2(a, b):
    p, q = 2 * a + b, a + 2 * b
    return Q("f14", f"Each shape stands for a number: ▲ + ▲ + ● = {p} ; ▲ + ● + ● = {q}. Find the value of ▲ × ●.", "Mỗi hình thay cho một số. Tìm tích của hình tam giác và hình tròn.", a * b,
             [a + b, a * a, b * b, a * b + 3, a * b - 4], [f"Cộng hai dòng: có 3 hình ▲ và 3 hình ●, bằng {p} + {q} = {p + q}.", f"Vậy ▲ + ● = {p + q} : 3 = {a + b}.", f"Dòng 1 có thêm một ▲ nữa: ▲ = {p} − {a + b} = {a}. Dòng 2 có thêm một ●: ● = {q} − {a + b} = {b}.", f"Tích: {a} × {b} = {a * b}."])


def g_balance(a1, p1, p2, l2, ask):
    """a1 quả táo = p1 quả lê; p2 quả lê = l2 quả mận; ask quả táo = ? quả mận"""
    num = ask * p1 * l2
    assert num % (a1 * p2) == 0
    t = num // (a1 * p2)
    plums = p1 * l2 // p2
    assert p1 * l2 % p2 == 0 and plums % a1 == 0
    ap = plums // a1
    b = ""
    for ox, (l, r) in ((20, (f"{a1} apples", f"{p1} pears")), (220, (f"{p2} pear" + ("s" if p2 > 1 else ""), f"{l2} plums"))):
        b += L(ox, 50, ox + 150, 50, 3) + P([(ox + 75, 50), (ox + 55, 85), (ox + 95, 85)]) + R(ox - 6, 18, 74, 30, SHADE, .25, 1.5) + R(ox + 82, 18, 74, 30, SHADE, .25, 1.5) + T(ox + 31, 39, l, 14) + T(ox + 119, 39, r, 14)
    return Q("f14", f"Look at the two balanced scales. {a1} apples weigh the same as {p1} pears. {p2} pear{'s' if p2 > 1 else ''} weigh{'' if p2 > 1 else 's'} the same as {l2} plums. How many plums weigh the same as {ask} apples?",
             f"{a1} quả táo nặng bằng {p1} quả lê. {p2} quả lê nặng bằng {l2} quả mận. Hỏi {ask} quả táo nặng bằng mấy quả mận?", t, [ask * l2, t + 2, t - 2, p1 * l2, t + 4],
             ["Đổi tất cả ra quả mận.", f"{p1} quả lê nặng bằng {plums} quả mận" + (f" ({p1} × {l2} = {plums})." if p2 == 1 else f" (vì {p2} quả lê bằng {l2} quả mận)."),
              f"Vậy {a1} quả táo nặng bằng {plums} quả mận, 1 quả táo nặng bằng {plums} : {a1} = {ap} quả mận.", f"{ask} quả táo: {ap} × {ask} = {t} quả mận."], svg(390, 95, b, 400))


# ================================================================== 15, 16. chia hết, lập số
def g_count_mult(d, k):
    lo, hi = 10 ** (d - 1), 10 ** d - 1
    n = hi // k - (lo - 1) // k
    f, l = -(-lo // k) * k, hi // k * k
    return Q("f15", f"How many {d}-digit numbers divisible by {k} are there?", f"Có bao nhiêu số có {d} chữ số chia hết cho {k}?", n, [n - 1, n + 1, hi // k, n + 10, n - 10],
             [f"Số nhỏ nhất có {d} chữ số chia hết cho {k} là {f}. Số lớn nhất là {l}.", f"Các số này cách nhau {k}. Số các số: ({l} − {f}) : {k} + 1 = {(l - f) // k} + 1 = {n}.", "Dễ sai: quên cộng 1."])


def g_either(d, a, b):
    lo, hi = 10 ** (d - 1), 10 ** d - 1
    import math
    m = math.lcm(a, b)
    c = lambda k: hi // k - (lo - 1) // k
    n = c(a) + c(b) - c(m)
    assert n == sum(1 for x in range(lo, hi + 1) if x % a == 0 or x % b == 0)
    return Q("f15", f"How many {d}-digit numbers are divisible by {a} or {b}?", f"Có bao nhiêu số có {d} chữ số chia hết cho {a} hoặc cho {b}?", n, [c(a) + c(b), c(m), n + c(m) // 2, n + 2, n - 3],
             [f"Chia hết cho {a}: {hi} : {a} được {hi // a}, bỏ {(lo - 1) // a} số nhỏ hơn {lo}, còn {c(a)} số.", f"Chia hết cho {b}: {hi // b} − {(lo - 1) // b} = {c(b)} số.",
              f"Số chia hết cho cả {a} và {b} thì chia hết cho {m}: {hi // m} − {(lo - 1) // m} = {c(m)} số. Những số này bị đếm hai lần.", f"Kết quả: {c(a)} + {c(b)} − {c(m)} = {n}.", "Dễ sai: quên trừ phần bị đếm hai lần."])


def g_missing_digit(head, tail, k, how):
    s = [x for x in range(10) if int(f"{head}{x}{tail}") % k == 0]
    assert len(s) == 1, s
    return Q("f15", f"The number {head}□{tail} is divisible by {k}. Find the missing digit □.", f"Số {head}□{tail} chia hết cho {k}. Tìm chữ số còn thiếu.", s[0], [x for x in (s[0] + 3, s[0] - 3, s[0] + 1, s[0] - 1, s[0] + 2, s[0] - 2) if 0 <= x <= 9], how(s[0]))


def g_unit_gt(u):
    n = 9 * (9 - u)
    return Q("f16", f"How many 2-digit numbers with the unit digit greater than {u} are there?", f"Có bao nhiêu số có 2 chữ số mà chữ số hàng đơn vị lớn hơn {u}?", n, [n - 1, 10 * (9 - u), 9 * (10 - u), n - 2, n + 2],
             [f"Chữ số hàng đơn vị lớn hơn {u}: {', '.join(map(str, range(u + 1, 10)))}. Có {9 - u} cách chọn.", "Chữ số hàng chục từ 1 đến 9 (không được là 0): 9 cách chọn.", f"Số các số: 9 × {9 - u} = {n}.", f"Dễ sai: \"greater than {u}\" là lớn hơn {u}, không tính {u}."])


def g_digit_diff(d, parity):
    xs = [x for x in range(10, 100) if abs(x // 10 - x % 10) == d and (x % 2 == (parity == "odd"))]
    v = {"odd": "lẻ", "even": "chẵn"}[parity]
    n = len(xs)
    return Q("f16", f"How many 2-digit {parity} numbers whose digits differ by {d} are there?", f"Có bao nhiêu số {v} có 2 chữ số mà hai chữ số hơn kém nhau {d}?", n, [n - 1, n + 1, n + 2, n - 2, n + 4],
             [f"Viết hết theo chữ số hàng đơn vị ({v}). Với mỗi chữ số hàng đơn vị, chữ số hàng chục có thể LỚN hơn hoặc NHỎ hơn nó {d} đơn vị, và phải khác 0.", "Các số đó là: " + ", ".join(map(str, sorted(xs, key=lambda x: (x % 10, x)))) + ".", f"Có {n} số.",
              "Dễ sai: chỉ viết các số có hàng chục lớn hơn hàng đơn vị, quên chiều ngược lại."])


def g_less(limit):
    """Số có 4 chữ số khác nhau, nhỏ hơn limit (limit tròn trăm)."""
    a, b = limit // 1000, limit // 100 % 10
    n = sum(1 for x in range(1000, limit) if len(set(str(x))) == 4)
    full = (a - 1) * 504
    hs = [h for h in range(b) if h != a]
    assert limit % 100 == 0 and n == full + len(hs) * 56
    sol = []
    if a > 1:
        sol.append(f"Hàng nghìn là {' hoặc '.join(map(str, range(1, a)))}: hàng trăm có 9 cách chọn, hàng chục 8 cách, hàng đơn vị 7 cách: 9 × 8 × 7 = 504 số" + (f". Có {a - 1} trường hợp như vậy: {full} số." if a > 2 else "."))
    sol.append(f"Hàng nghìn là {a}: hàng trăm phải nhỏ hơn {b} và khác {a}, nên chọn trong {', '.join(map(str, hs))}: {len(hs)} cách. Hàng chục còn 8 cách, hàng đơn vị còn 7 cách: {len(hs)} × 8 × 7 = {len(hs) * 56} số.")
    sol.append(f"Tất cả: {full} + {len(hs) * 56} = {n} số." if a > 1 else f"Có {n} số.")
    sol.append("Dễ sai: quên rằng các chữ số phải khác nhau, hoặc quên chữ số 0.")
    return Q("f16", f"A number is called \"lucky\" if it is a 4-digit number with different digits and smaller than {limit}. How many \"lucky\" numbers are there?", f"Số \"may mắn\" là số có 4 chữ số khác nhau và nhỏ hơn {limit}. Có bao nhiêu số may mắn?", n, [n + 56, n - 56, n + 8, n - 14, limit - 1000], sol)


def g_special(kind):
    f = {"even": lambda x: x % 2 == 0, "odd": lambda x: x % 2 == 1}[kind]
    n = sum(1 for x in range(100, 1000) if len(set(str(x))) == 3 and f(x))
    if kind == "odd":
        sol = ["Chọn hàng đơn vị trước vì nó bị ràng buộc: 1, 3, 5, 7, 9, có 5 cách.", "Hàng trăm khác 0 và khác hàng đơn vị: 8 cách. Hàng chục khác hai chữ số đã chọn (được là 0): 8 cách.", f"Số các số: 5 × 8 × 8 = {n}."]
        wr = [360, 450, 324, 300]
    else:
        sol = ["Tách hai trường hợp vì chữ số 0 đặc biệt.", "Hàng đơn vị là 0: hàng trăm 9 cách, hàng chục 8 cách: 9 × 8 = 72 số.", "Hàng đơn vị là 2, 4, 6 hoặc 8 (4 cách): hàng trăm khác 0 và khác hàng đơn vị có 8 cách, hàng chục 8 cách: 4 × 8 × 8 = 256 số.", f"Tất cả: 72 + 256 = {n}."]
        wr = [256, 320, 360, 450]
    v = {"even": "chẵn", "odd": "lẻ"}[kind]
    return Q("f16", f"How many 3-digit {kind} numbers with different digits are there?", f"Có bao nhiêu số {v} có 3 chữ số khác nhau?", n, wr, sol + ["Dễ sai: quên hàng trăm không được là 0."])


def g_cards(ds, bound, sol):
    xs = {int("".join(map(str, p))) for p in itertools.permutations(ds) if p[0] != 0}
    n = sum(1 for x in xs if x > bound and x % 2 == 0)
    b = "".join(R(10 + i * 52, 8, 44, 54, SHADE, .25) + T(32 + i * 52, 45, d, 28, bold=True) for i, d in enumerate(ds))
    return Q("f16", f"Ben rearranges the {len(ds)} digit cards below to make a {len(ds)}-digit EVEN number greater than {bound}. How many different numbers can he make?", f"Ben xếp lại {len(ds)} thẻ số thành số CHẴN có {len(ds)} chữ số lớn hơn {bound}. Có thể được bao nhiêu số khác nhau?", n,
             [n + 2, n - 2, n + 4, n * 2, n + 1], sol(n), svg(10 + len(ds) * 52, 70, b, 240))


# ================================================================== 17, 18. chắc chắn
def g_marbles(colors, need):
    """colors {màu: số viên}; need {màu: cần}; chắc chắn có đủ TẤT CẢ các loại cần."""
    tot = sum(colors.values())
    w = {c: tot - colors[c] + need[c] - 1 for c in need}
    c = max(w, key=w.get)
    n = w[c] + 1
    vi = {"red": "đỏ", "blue": "xanh dương", "green": "xanh lá", "white": "trắng", "yellow": "vàng", "black": "đen"}
    d = [x for x in need if x != c][0]
    return Q("f17", "A box has " + ", ".join(f"{v} {k}" for k, v in colors.items()) + " marbles. Lucy picks marbles without looking. At least how many marbles should she pick to make sure that she gets " + " and ".join(f"{v} {k} marbles" for k, v in need.items()) + "?",
             "Hộp có " + ", ".join(f"{v} bi {vi[k]}" for k, v in colors.items()) + ". Lấy bi không nhìn. Phải lấy ít nhất bao nhiêu viên để chắc chắn có đủ " + " và ".join(f"{v} bi {vi[k]}" for k, v in need.items()) + "?", n,
             [sum(need.values()), w[d] + 1, n - 1, n + 1, n - 3], ["Nghĩ trường hợp xui nhất: mãi mà vẫn thiếu một màu.",
              f"Xui kiểu 1, thiếu bi {vi[c]}: lấy hết các màu khác, {tot} − {colors[c]} = {tot - colors[c]} viên, và mới có {need[c] - 1} bi {vi[c]}. Tổng {w[c]} viên.",
              f"Xui kiểu 2, thiếu bi {vi[d]}: {tot} − {colors[d]} + {need[d] - 1} = {w[d]} viên.", f"Xui nhất là {w[c]} viên. Lấy thêm 1 viên nữa thì chắc chắn đủ: {w[c]} + 1 = {n}.", "Dễ sai: quên so sánh hai kiểu xui, hoặc quên cộng 1."], none=True)


def g_same(colors, k):
    vi = {"red": "đỏ", "blue": "xanh", "green": "xanh lá", "white": "trắng", "yellow": "vàng", "black": "đen"}
    parts = {c: min(v, k - 1) for c, v in colors.items()}
    n = sum(parts.values()) + 1
    return Q("f17", "A drawer has " + ", ".join(f"{v} {c}" for c, v in colors.items()) + f" cards. At least how many cards must be taken out without looking to be sure of getting {k} cards of the same colour?",
             "Ngăn kéo có " + ", ".join(f"{v} thẻ {vi[c]}" for c, v in colors.items()) + f". Lấy không nhìn, ít nhất bao nhiêu thẻ để chắc chắn có {k} thẻ CÙNG MÀU?", n, [k * len(colors), n - 1, n + 1, k + 1, (k - 1) * len(colors) + 1 + 2],
             [f"Xui nhất: mỗi màu đều mới có {k - 1} thẻ, chưa màu nào đủ {k}." + (" Màu nào không có đủ " + str(k - 1) + " thẻ thì lấy hết màu đó." if min(colors.values()) < k - 1 else ""),
              "Số thẻ lúc xui nhất: " + " + ".join(map(str, parts.values())) + f" = {n - 1}.", f"Lấy thêm 1 thẻ nữa thì chắc chắn có một màu đủ {k} thẻ: {n - 1} + 1 = {n}."])


def g_pair_diff(N, d):
    m = sum((len(range(r, N + 1, d)) + 1) // 2 for r in range(1, d + 1))
    q, r = divmod(N, 2 * d)
    assert m == q * d + min(r, d)
    n = m + 1
    sol = [f"Tìm cách lấy được nhiều thẻ nhất mà vẫn CHƯA có hai thẻ hơn kém nhau {d}.", f"Chia thành từng đoạn {2 * d} số liền nhau. Trong mỗi đoạn chỉ lấy {d} số đầu, ví dụ 1 đến {d}; bỏ {d} số sau, từ {d + 1} đến {2 * d}. Các số lấy ra không có hai số nào hơn kém nhau {d}.",
           f"{N} : {2 * d} = {q}" + (f" dư {r}. Có {q} đoạn đủ, lấy được {q} × {d} = {q * d} số; {r} số thừa lấy được {min(r, d)} số." if r else f". Lấy được {q} × {d} = {q * d} số."),
           f"Nhiều nhất {m} số mà chưa có cặp nào. Lấy thêm 1 số nữa thì chắc chắn có: {m} + 1 = {n}."]
    return Q("f18", f"A box has {N} cards numbered from 1 to {N}. At least how many cards must be picked randomly to ensure that there are two cards whose numbers differ by {d}?", f"Hộp có {N} thẻ đánh số từ 1 đến {N}. Phải lấy ít nhất bao nhiêu thẻ để chắc chắn có hai thẻ hơn kém nhau {d}?", n,
             [n - 1, d + 1, N // 2 + 1, n + d, n - d], sol, none=True)


def g_pair_sum(N, s):
    pairs = [(a, s - a) for a in range(1, N + 1) if a < s - a <= N]
    free = N - 2 * len(pairs)
    n = len(pairs) + free + 1
    fr = [x for x in range(1, N + 1) if not any(x in p for p in pairs)]
    return Q("f18", f"Numbers are picked from 1 to {N}. At least how many numbers must be picked to ensure that there are two numbers whose sum is {s}?", f"Lấy các số từ 1 đến {N}. Phải lấy ít nhất bao nhiêu số để chắc chắn có hai số có tổng {s}?", n,
             [n - 1, len(pairs) + 1, n + 1, N // 2 + 1, N - len(pairs) + 2], [f"Ghép các cặp có tổng {s}: {pairs[0][0]} + {pairs[0][1]}, {pairs[1][0]} + {pairs[1][1]}, ..., {pairs[-1][0]} + {pairs[-1][1]}. Có {len(pairs)} cặp.",
              f"Các số không ghép được cặp: {fr[0]} (ghép với chính nó thì không được) và các số từ {fr[1]} đến {fr[-1]} (bạn cặp không có trong hộp). Có {N} − {2 * len(pairs)} = {free} số.",
              f"Xui nhất: lấy hết {free} số không có cặp và mỗi cặp 1 số: {free} + {len(pairs)} = {n - 1} số.", f"Lấy thêm 1 số nữa là chắc chắn có: {n - 1} + 1 = {n}.", "Dễ sai: quên các số không ghép được cặp, kể cả số ở chính giữa."])


# ================================================================== 19. đếm hình
def grid_svg(rows, cols, marks=(), s=34):
    b = "".join(R(12 + c * s, 12 + r * s, s, s) for r in range(rows) for c in range(cols))
    for r, c in marks:
        b += f'<circle cx="{12 + c * s + s / 2:g}" cy="{12 + r * s + s / 2:g}" r="6" fill="{INK}"/>'
    return svg(24 + cols * s, 24 + rows * s, b, 24 + cols * s)


def g_rect_dot(rows, cols, r, c):
    k = (c + 1) * (cols - c) * (r + 1) * (rows - r)
    assert k == sum(1 for r1 in range(rows) for r2 in range(r1 + 1, rows + 1) for c1 in range(cols) for c2 in range(c1 + 1, cols + 1) if r1 <= r < r2 and c1 <= c < c2)
    tot = rows * (rows + 1) * cols * (cols + 1) // 4
    return Q("f19", "How many rectangles in the figure contain the black dot? (Squares are also rectangles.)", "Có bao nhiêu hình chữ nhật chứa chấm đen? (Hình vuông cũng là hình chữ nhật.)", k, [tot, tot - k, k + 2, k - 2, k + 4],
             ["Mỗi hình chữ nhật có 4 cạnh. Đếm số cách chọn từng cạnh để chấm nằm bên trong.", f"Cạnh trái: {c + 1} cách. Cạnh phải: {cols - c} cách. Cạnh trên: {r + 1} cách. Cạnh dưới: {rows - r} cách.", f"Số hình: {c + 1} × {cols - c} × {r + 1} × {rows - r} = {k}."], grid_svg(rows, cols, [(r, c)]))


def g_squares(rows, cols):
    parts = [(rows - k + 1) * (cols - k + 1) for k in range(1, min(rows, cols) + 1)]
    n = sum(parts)
    return Q("f19", "How many squares of all sizes are there in the figure?", "Có bao nhiêu hình vuông (mọi cỡ) trong hình?", n, [rows * cols, n - 1, n + 2, n - parts[1], n + 4],
             ["Đếm theo cỡ, từ nhỏ đến lớn."] + [f"Cỡ {k} × {k}: {cols - k + 1} cách theo chiều ngang, {rows - k + 1} cách theo chiều dọc: {p} hình." for k, p in enumerate(parts, 1)] + [f"Tất cả: {' + '.join(map(str, parts))} = {n}.", "Dễ sai: chỉ đếm ô vuông nhỏ."], grid_svg(rows, cols))


def g_fan(n, m):
    """Tam giác đỉnh O, n tia tới đáy, m đường ngang (tính cả đáy)."""
    k = n * (n - 1) // 2 * m
    b, x0, w, y0, oy = "", 20, 260, 170, 15
    for i in range(n):
        b += L(150, oy, x0 + w * i / (n - 1), y0, 2.5)
    for j in range(1, m + 1):
        t = j / m
        b += L(150 + (x0 - 150) * t, oy + (y0 - oy) * t, 150 + (x0 + w - 150) * t, oy + (y0 - oy) * t, 2.5)
    return Q("f19", "How many triangles are there in the figure?", "Có bao nhiêu hình tam giác trong hình?", k, [(n - 1) * m, n * (n - 1) // 2, k + m, k - 1, k - m],
             [f"Mọi tam giác đều có đỉnh trên cùng, cạnh đáy nằm trên một đường ngang.", f"Trên một đường ngang có {n} điểm. Chọn 2 điểm làm đáy: " + " + ".join(str(x) for x in range(n - 1, 0, -1)) + f" = {n * (n - 1) // 2} tam giác.", f"Có {m} đường ngang: {n * (n - 1) // 2} × {m} = {k} tam giác."], svg(300, 185, b, 280))


# ================================================================== 20. gấp giấy
def fold_pieces(cuts, N=160):
    """Tờ giấy [-1,1]^2 gấp đôi 2 lần, tâm giấy là góc (0,0) của miếng gấp. cuts = đoạn thẳng trên miếng gấp [0,1]^2.
    Đếm số mảnh bằng cách tô loang trên lưới điểm."""
    def near(u, v):
        for (x1, y1), (x2, y2) in cuts:
            dx, dy = x2 - x1, y2 - y1
            t = max(0, min(1, ((u - x1) * dx + (v - y1) * dy) / (dx * dx + dy * dy)))
            if (u - x1 - t * dx) ** 2 + (v - y1 - t * dy) ** 2 < (0.012) ** 2:
                return True
        return False
    M = 2 * N
    free = [[not near(abs((i + .5) / N - 1), abs((j + .5) / N - 1)) for j in range(M)] for i in range(M)]
    n = 0
    for i in range(M):
        for j in range(M):
            if free[i][j]:
                st, size = [(i, j)], 0
                free[i][j] = False
                while st:
                    a, b = st.pop()
                    size += 1
                    for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if 0 <= c < M and 0 <= d < M and free[c][d]:
                            free[c][d] = False
                            st.append((c, d))
                n += size > 30
    return n


def g_fold(cuts, sol):
    n = fold_pieces(cuts)
    s = 110
    b = R(10, 20, s, s, "#fde047", .5) + L(10, 20 + s / 2, 10 + s, 20 + s / 2, 2, dash="6 5")
    b += f'<path d="M{10 + s * .72} {20 + s * .25} q 16 {s * .25} 0 {s * .5}" fill="none" stroke="{INK}" stroke-width="2"/>' + P([(10 + s * .72 - 7, 20 + s * .75 - 9), (10 + s * .72 + 7, 20 + s * .75 - 7), (10 + s * .72 - 2, 20 + s * .75 + 4)], INK, 1, 1)
    x2 = 160
    b += R(x2, 20 + s / 2, s, s / 2, "#fde047", .7) + L(x2 + s / 2, 20 + s / 2, x2 + s / 2, 20 + s, 2, dash="6 5")
    b += f'<path d="M{x2 + s * .25} {20 + s * .8} q {s * .25} 16 {s * .5} 0" fill="none" stroke="{INK}" stroke-width="2"/>' + P([(x2 + s * .75 - 9, 20 + s * .8 - 5), (x2 + s * .75 - 5, 20 + s * .8 + 9), (x2 + s * .75 + 5, 20 + s * .8 - 2)], INK, 1, 1)
    x3, z = 320, 110
    b += R(x3, 20, z, z, "#fde047", .9)
    for (a, c), (d, e) in cuts:
        b += L(x3 + a * z, 20 + c * z, x3 + d * z, 20 + e * z, 4, RED)
    b += T(65, 152, "Fold 1", 13) + T(215, 152, "Fold 2", 13) + T(375, 152, "Cut (red lines), bigger view", 13)
    return Q("f20", "Mia folds a square sheet of paper in half twice, then cuts it along the red lines as shown below. How many pieces of paper does she get after unfolding?", "Mia gấp đôi tờ giấy vuông hai lần (lần một gấp nửa trên xuống, lần hai gấp nửa trái sang phải), rồi cắt theo đường màu đỏ. Mở ra được bao nhiêu mảnh giấy?", n,
             [n + 1, n - 1, n + 2, n * 2, 4, 8], ["Sau hai lần gấp, góc trên bên trái của miếng nhỏ là TÂM tờ giấy. Cạnh trên và cạnh trái là chỗ gấp (giấy còn dính nhau). Cạnh phải và cạnh dưới là mép giấy.",
              "Vẽ tờ giấy mở ra thành 4 phần, vẽ đường cắt vào phần dưới bên phải, rồi vẽ đối xứng sang 3 phần còn lại."] + sol(n) + ["Dễ sai: lấy số mảnh của miếng nhỏ nhân 4. Các mảnh dính nhau ở chỗ gấp chỉ là một mảnh."], svg(470, 160, b, 480))


# ================================================================== 21. chu vi, diện tích
def g_letter(name, rows, side):
    """Chữ cái ghép từ ô vuông; rows = chuỗi '#.'; cho chu vi, hỏi diện tích."""
    cells = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    edges = sum((r + a, c + b) not in cells for r, c in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    n, p = len(cells), edges * side
    a = n * side * side
    b = "".join(R(12 + c * 28, 12 + r * 28, 28, 28, SHADE, .35) for r, c in sorted(cells))
    return Q("f21", f"Dan puts identical square papers together to make the letter {name} as shown below. The perimeter of the letter {name} is {p} cm. Find its area.", f"Dan ghép các tờ giấy vuông giống nhau thành chữ {name}. Chu vi chữ {name} là {p} cm. Tính diện tích.", a,
             [n * side, p * 2, a + side * side, a - side * side, edges * side * side], [f"Đếm số cạnh ô vuông nằm ở viền ngoài của hình: {edges} cạnh.", f"Cạnh ô vuông: {p} : {edges} = {side} cm.", f"Hình có {n} ô vuông, mỗi ô có diện tích {side} × {side} = {side * side} cm².", f"Diện tích: {n} × {side * side} = {a} cm².",
              "Dễ sai: đếm số ô thay vì đếm số cạnh ở viền. Lấy bút đánh dấu từng cạnh khi đếm."], svg(24 + 28 * max(map(len, rows)), 24 + 28 * len(rows), b, 170), unit="cm²")


def area2(pts):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1])))


def g_grid_area(w, h, polys, sol, what, vi):
    t = sum(area2(p) for p in polys)
    assert t % 2 == 0
    a, s = t // 2, 26
    b = "".join(L(10 + i * s, 10, 10 + i * s, 10 + h * s, 1) for i in range(w + 1)) + "".join(L(10, 10 + i * s, 10 + w * s, 10 + i * s, 1) for i in range(h + 1))
    b += "".join(P([(10 + x * s, 10 + y * s) for x, y in p], op=.6, sw=2.5) for p in polys)
    return Q("f21", f"Wendy paints {what} on a grid. Each cell is a square of side 1 cm. Find the total painted area.", f"Wendy tô {vi} trên lưới, mỗi ô có cạnh 1 cm. Tính diện tích phần được tô.", a, [a + 1, a - 1, a + 2, a - 2, a + 3],
             sol(a), svg(20 + w * s, 20 + h * s, b, 240), unit="cm²")


def g_five_rects(u, kind, ask):
    """kind (2,3): 2 hình nằm ở trên, 3 hình đứng ở dưới: 2 dài = 3 rộng."""
    t, d = kind
    l, w = d * u, t * u
    W, H = t * l, l + w
    per, a = 2 * (W + H), W * H
    s = 200 / W
    b = "".join(R(15 + i * l * s, 12, l * s, w * s, SHADE, .35) for i in range(t)) + "".join(R(15 + i * w * s, 12 + w * s, w * s, l * s, SHADE, .15) for i in range(d))
    pu, n = per // u, t + d
    return Q("f21", f"{n} identical rectangles are put together to make the big rectangle below. The perimeter of the big rectangle is {per} cm. Find its area.", f"Ghép {n} hình chữ nhật giống nhau thành hình chữ nhật lớn như hình. Chu vi hình lớn là {per} cm. Tính diện tích hình lớn.", a, [l * w, a + l * w, a - l * w, per * 2, a + 10],
             [f"Nhìn cạnh trên và cạnh dưới của hình lớn: {t} chiều dài bằng {d} chiều rộng của hình nhỏ.", f"Coi chiều dài hình nhỏ là {d} đoạn bằng nhau thì chiều rộng là {t} đoạn.",
              f"Hình lớn rộng {t} × {d} = {t * d} đoạn, cao {d} + {t} = {d + t} đoạn. Chu vi: ({t * d} + {d + t}) × 2 = {pu} đoạn.", f"Mỗi đoạn: {per} : {pu} = {u} cm. Hình lớn có hai cạnh {W} cm và {H} cm.", f"Diện tích: {W} × {H} = {a} cm²."], svg(230, 24 + H * s, b, 230), unit="cm²")


def g_split_square(k, w):
    side, p = k * w, 2 * (k * w + w)
    a = side * side
    b = "".join(R(12 + i * 140 / k, 12, 140 / k, 140, SHADE, .25) for i in range(k))
    return Q("f21", f"A square window is made of {k} identical rectangular glass panels as shown below. The perimeter of one panel is {p} cm. Find the area of the whole window.", f"Cửa sổ hình vuông ghép từ {k} tấm kính chữ nhật giống nhau. Chu vi một tấm là {p} cm. Tính diện tích cả cửa sổ.", a, [a // k, p * k, side * 4, a + side, a - side],
             [f"Coi chiều rộng một tấm là 1 đoạn. {k} tấm ghép lại bằng cạnh hình vuông, nên chiều dài là {k} đoạn.", f"Chu vi một tấm: ({k} + 1) × 2 = {2 * k + 2} đoạn. Một đoạn: {p} : {2 * k + 2} = {w} cm.", f"Cạnh hình vuông: {k} × {w} = {side} cm.", f"Diện tích: {side} × {side} = {a} cm².",
              "Dễ sai: lấy diện tích một tấm, hoặc lấy chu vi một tấm nhân với số tấm."], svg(164, 164, b, 170), unit="cm²")


def g_cutout(W, H, s, rw, rh):
    """Hình chữ nhật W x H, cắt hình vuông cạnh s ở góc dưới trái và hình chữ nhật rw x rh ở góc trên phải."""
    a = W * H - s * s - rw * rh
    k = 200 / W
    assert s + rw < W and s < H and rh < H
    pts = [(0, 0), (W - rw, 0), (W - rw, rh), (W, rh), (W, H), (s, H), (s, H - s), (0, H - s)]
    b = P([(45 + x * k, 25 + y * k) for x, y in pts])
    b += R(45, 25, W * k, H * k, sw=1.2) + T(45 + W * k / 2, 25 + H * k + 20, f"{W} cm") + T(40, 25 + H * k / 2 - 10, f"{H} cm", anchor="end", size=14) + T(45 + s * k / 2, 25 + (H - s / 2) * k + 5, f"{s} cm", 13) + T(45 + (W - rw / 2) * k, 19, f"{rw} cm", 13) + T(50 + W * k, 25 + rh * k / 2 + 5, f"{rh} cm", 13, "start")
    return Q("f21", f"A rectangular cloth is {W} cm long and {H} cm wide. A square of side {s} cm and a rectangle {rw} cm by {rh} cm are cut out as shown below. Find the area of the remaining (coloured) part.", f"Tấm vải dài {W} cm, rộng {H} cm. Cắt bỏ một hình vuông cạnh {s} cm và một hình chữ nhật {rw} cm × {rh} cm. Tính diện tích phần còn lại (tô màu).", a,
             [W * H - s * s, W * H, a + 10, a - 10, a + rw * rh], [f"Diện tích cả tấm: {W} × {H} = {W * H} cm².", f"Hình vuông cắt đi: {s} × {s} = {s * s} cm². Hình chữ nhật cắt đi: {rw} × {rh} = {rw * rh} cm².", f"Còn lại: {W * H} − {s * s} − {rw * rh} = {a} cm²."],
             svg(100 + W * k, 55 + H * k, b, 300), unit="cm²")


def g_notch(W, H, d, pos, nw):
    """Hình chữ nhật có khe lõm sâu d, rộng nw ở cạnh trên: chu vi = 2(W+H) + 2d."""
    p = 2 * (W + H) + 2 * d
    k = 200 / W
    pts = [(0, 0), (pos, 0), (pos, d), (pos + nw, d), (pos + nw, 0), (W, 0), (W, H), (0, H)]
    b = P([(45 + x * k, 14 + y * k) for x, y in pts]) + T(45 + W * k / 2, 32 + H * k, f"{W} m") + T(40, 14 + H * k / 2, f"{H} m", 14, "end") + T(45 + (pos + nw) * k + 5, 14 + d * k / 2 + 5, f"{d} m", 13, "start")
    return Q("f21", "The figure shows Mr Pike's land. All corners are right angles. Find the perimeter of the land.", "Hình vẽ mảnh đất, mọi góc đều là góc vuông. Tính chu vi mảnh đất.", p, [2 * (W + H), 2 * (W + H) + d, p + 2 * nw, W * H, p - 4],
             ["Không cần biết chiều rộng của khe lõm: đáy khe lõm đẩy lên trên vừa khít chỗ trống của cạnh trên.", f"Như vậy có một hình chữ nhật đầy đủ: ({W} + {H}) × 2 = {2 * (W + H)} m.", f"Còn thừa hai cạnh bên của khe lõm, mỗi cạnh {d} m: {d} × 2 = {2 * d} m.", f"Chu vi: {2 * (W + H)} + {2 * d} = {p} m.", "Dễ sai: quên hai cạnh bên của khe lõm."],
             svg(90 + W * k, 45 + H * k, b, 290), unit="m")


# ================================================================== 22. khối lập phương, xúc xắc
def cubes_svg(h, s=32, d=14):
    """h[r][c]: r = 0 là hàng sau cùng. Cần h giảm dần về phía trước và sang phải để nhìn thấy hết."""
    R_, C = len(h), len(h[0])
    for r in range(R_):
        for c in range(C):
            assert (r == 0 or h[r - 1][c] >= h[r][c]) and (c == 0 or h[r][c - 1] >= h[r][c]), h
    top = max(map(max, h))
    ox, oy, b = 10, 10 + top * s + R_ * d, ""
    for r in range(R_):
        y = R_ - 1 - r  # độ sâu
        for c in range(C):
            for z in range(h[r][c]):
                x0, y0 = ox + c * s + y * d, oy - z * s - y * d
                f = [(x0, y0), (x0 + s, y0), (x0 + s, y0 - s), (x0, y0 - s)]
                t = [(x0, y0 - s), (x0 + s, y0 - s), (x0 + s + d, y0 - s - d), (x0 + d, y0 - s - d)]
                g = [(x0 + s, y0), (x0 + s + d, y0 - d), (x0 + s + d, y0 - s - d), (x0 + s, y0 - s)]
                b += P(f, "#bfdbfe", 1, 1.5) + P(t, "#eff6ff", 1, 1.5) + P(g, "#60a5fa", 1, 1.5)
    W, H = ox + C * s + R_ * d + 12, oy + 10
    return svg(W, H, b.replace(INK, "#1e293b"), min(260, W * 1.4))


def g_paint(h, side):
    n = sum(map(sum, h))
    front = sum(max(h[r][c] for r in range(len(h))) for c in range(len(h[0])))
    right = sum(max(row) for row in h)
    top = sum(1 for row in h for x in row if x)
    # đếm thật từng mặt
    H = lambda r, c: h[r][c] if 0 <= r < len(h) and 0 <= c < len(h[0]) else 0
    faces = top + sum(max(0, h[r][c] - H(r + a, c + b)) for r in range(len(h)) for c in range(len(h[0])) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    assert faces == 2 * front + 2 * right + top
    sq = side * side
    a = faces * sq
    return Q("f22", f"Leo stacks {n} identical cubes of side {side} cm as shown below and paints all the outside surfaces, except for the bottom. Find the total painted area.", f"Leo xếp {n} khối lập phương cạnh {side} cm như hình rồi sơn tất cả các mặt bên ngoài, trừ mặt đáy. Tính diện tích được sơn.", a,
             [faces, a + top * sq, a - top * sq, a + 2 * sq, n * 6 * sq], ["Đếm số mặt vuông nhỏ nhìn thấy từ 5 phía.", f"Nhìn từ trên xuống: {top} mặt.", f"Nhìn từ phía trước: {front} mặt. Nhìn từ phía sau cũng {front} mặt.", f"Nhìn từ bên phải: {right} mặt. Nhìn từ bên trái cũng {right} mặt.",
              f"Tất cả: {top} + {front} × 2 + {right} × 2 = {faces} mặt.", f"Mỗi mặt: {side} × {side} = {sq} cm². Diện tích: {faces} × {sq} = {a} cm².", "Dễ sai: tính cả mặt đáy, hoặc quên mặt sau và mặt bên trái (không nhìn thấy trong hình)."], cubes_svg(h), unit="cm²")


def g_fill_box(h):
    n, R_, C, t = sum(map(sum, h)), len(h), len(h[0]), max(map(max, h))
    tot = R_ * C * t
    a = tot - n
    return Q("f22", f"Nam stacks identical cubes as shown below (there are no hidden gaps). At least how many more cubes does he need to make a solid box {C} cubes long, {R_} cubes wide and {t} cubes high?", f"Nam xếp các khối lập phương như hình (bên trong không có chỗ trống). Cần thêm ít nhất bao nhiêu khối để được một khối hộp đầy: dài {C}, rộng {R_}, cao {t} khối?", a,
             [n, tot, a + 1, a - 1, a + 2], [f"Khối hộp đầy có {C} × {R_} × {t} = {tot} khối.", "Đếm khối đã có, theo từng hàng từ sau ra trước: " + "; ".join(" + ".join(map(str, r)) + f" = {sum(r)}" for r in h) + f". Tất cả {n} khối.", f"Cần thêm: {tot} − {n} = {a} khối.", "Dễ sai: quên những khối bị che ở bên dưới các khối khác."], cubes_svg(h))


def g_dice(n, top):
    a = 7 * n - top
    dots = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (0, 2), (2, 0), (2, 2)], 5: [(0, 0), (0, 2), (2, 0), (2, 2), (1, 1)], 6: [(0, 0), (1, 0), (2, 0), (0, 2), (1, 2), (2, 2)]}[top]
    s, d, b, oy = 46, 20, "", 30 + n * 46
    for z in range(n):
        y0 = oy - z * s
        b += P([(20, y0), (20 + s, y0), (20 + s, y0 - s), (20, y0 - s)], "#f8fafc", 1) + P([(20 + s, y0), (20 + s + d, y0 - d), (20 + s + d, y0 - s - d), (20 + s, y0 - s)], "#cbd5e1", 1)
    yt = oy - n * s
    b += P([(20, yt), (20 + s, yt), (20 + s + d, yt - d), (20 + d, yt - d)], "#fff", 1)
    for r, c in dots:
        u, v = (c + .8) / 3.6, (2 - r + .8) / 3.6
        b += f'<ellipse cx="{20 + u * s + v * d:g}" cy="{yt - v * d:g}" rx="3.4" ry="2" fill="#1e293b"/>'
    return Q("f22", f"{n} dice are stacked on a table as shown below. On each die, the total number of dots on every two opposite faces is 7. The top face of the stack shows {top} dot{'s' if top > 1 else ''}. Find the total number of dots on the {2 * n - 1} hidden horizontal faces (the faces between the dice and the face on the table).", f"{n} con xúc xắc xếp chồng trên bàn. Hai mặt đối diện của mỗi con có tổng 7 chấm. Mặt trên cùng có {top} chấm. Tính tổng số chấm của {2 * n - 1} mặt nằm ngang bị che (các mặt kẹp giữa hai con và mặt úp xuống bàn).", a,
             [7 * n, 7 * (n - 1), a + 1, a + top, a - 2], ["Mặt trên và mặt dưới của một con xúc xắc là hai mặt đối diện, tổng là 7.", f"{n} con có tổng các mặt trên và mặt dưới là {n} × 7 = {7 * n}.", f"Chỉ có mặt trên cùng ({top} chấm) là nhìn thấy, các mặt ngang còn lại bị che: {7 * n} − {top} = {a}."], svg(110, oy + 10, b.replace(INK, "#1e293b"), 120))


# ================================================================== 23. biểu đồ
def bars_svg(labels, vals, step=None, unknown=None, units=None):
    top = max(vals) if units is None else max(units)
    b, h = "", 24
    if units:  # thanh ngang, vạch không ghi số
        for i in range(top + 2):
            b += L(90 + i * 22, 12, 90 + i * 22, 14 + len(labels) * h, 1)
        for i, (l, u) in enumerate(zip(labels, units)):
            b += T(84, 30 + i * h, l, 14, "end") + R(90, 18 + i * h, u * 22, 15, SHADE, .8, 1.5)
        return svg(110 + (top + 2) * 22, 22 + len(labels) * h, b, 400)
    n = top // step + 1
    for i in range(n + 1):
        y = 20 + (n - i) * 20
        b += L(48, y, 60 + len(labels) * 48, y, .8) + T(42, y + 5, i * step, 12, "end")
    for i, (l, v) in enumerate(zip(labels, vals)):
        x = 62 + i * 48
        if i == unknown:
            b += T(x + 14, 20 + n * 20 - 8, "?", 22, bold=True)
        else:
            b += R(x, 20 + n * 20 - v / step * 20, 28, v / step * 20, SHADE, .8, 1.5)
        b += T(x + 14, 38 + n * 20, l, 13)
    return svg(70 + len(labels) * 48, 48 + n * 20, b, 420)


def g_bar_unit(labels, units, i, j, diff, ask, thing, vi):
    du = units[j] - units[i]
    one = diff // du
    assert one * du == diff
    a = units[ask] * one
    return Q("f23", f"The bar graph shows the number of {thing} collected by {len(labels)} classes. The numbers on the graph are missing. Class {labels[i]} collected {diff} {thing} less than class {labels[j]}. How many {thing} did class {labels[ask]} collect?", f"Biểu đồ cho biết số {vi} của {len(labels)} lớp, nhưng thiếu các con số. Lớp {labels[i]} ít hơn lớp {labels[j]} {diff}. Hỏi lớp {labels[ask]} có bao nhiêu?", a,
             [units[ask], a + one, a - one, units[ask] * diff, a + 2 * one], [f"Đếm số khoảng trên biểu đồ: lớp {labels[i]} dài {units[i]} khoảng, lớp {labels[j]} dài {units[j]} khoảng, chênh nhau {du} khoảng.", f"{du} khoảng là {diff}, nên 1 khoảng là {diff} : {du} = {one}.", f"Lớp {labels[ask]} dài {units[ask]} khoảng: {units[ask]} × {one} = {a}.", "Dễ sai: coi mỗi khoảng là 1."],
             bars_svg(labels, [], units=units))


def g_bar_avg(labels, vals, miss, step, thing, vi):
    n, t = len(vals), sum(vals)
    assert t % n == 0
    avg, a = t // n, vals[miss]
    rest = [v for i, v in enumerate(vals) if i != miss]
    full = {"Mon": "Monday", "Tue": "Tuesday", "Wed": "Wednesday", "Thu": "Thursday", "Fri": "Friday", "Sat": "Saturday", "Sun": "Sunday"}
    return Q("f23", f"The bar graph shows the number of {thing} in {n} days, but the bar of {full[labels[miss]]} is missing. The average is {avg} {thing} per day. Find the number of {thing} on {full[labels[miss]]}.", f"Biểu đồ cho biết số {vi} trong {n} ngày, thiếu cột của {VD[full[labels[miss]]]}. Trung bình mỗi ngày là {avg}. Tìm số {vi} của ngày bị thiếu.", a,
             [avg, a + step, a - step, a + step // 2, sum(rest) // len(rest)], [f"Tổng của {n} ngày: {avg} × {n} = {t}.", f"Đọc các cột đã có: {' + '.join(map(str, rest))} = {sum(rest)}.", f"Ngày bị thiếu: {t} − {sum(rest)} = {a}.", "Dễ sai: cột nằm giữa hai vạch thì lấy số ở giữa hai vạch đó."], bars_svg(labels, vals, step, miss))


# ================================================================== 24. thực tế
def g_cheap(need, a, pa, b, pb, thing, vi):
    best = min((x * pa + y * pb, x, y) for x in range(need // a + 2) for y in range(need // b + 2) if x * a + y * b >= need)
    c, x, y = best
    ob, oa = -(-need // b), -(-need // a)
    sol = [f"So sánh: 1 đô la mua được {a} : {pa} hay {b} : {pb} {vi}? Hộp to {'rẻ hơn' if b * pa > a * pb else 'không rẻ hơn'} tính theo từng cái, nên thử mua nhiều hộp {'to' if b * pa > a * pb else 'nhỏ'} trước."]
    tried, big = [], range(ob, max(-1, ob - 5), -1)
    for k in big:
        m = max(0, -(-(need - k * b) // a))
        tried.append(f"{k} hộp to và {m} hộp nhỏ: {k * b + m * a} {vi}, hết {k * pb + m * pa} đô la")
    sol += ["Thử lần lượt, giảm dần số hộp to: " + "; ".join(tried) + ".", f"Rẻ nhất là {c} đô la ({y} hộp to, {x} hộp nhỏ).", "Dễ sai: chỉ mua toàn hộp to. Có khi thay một hộp to bằng hộp nhỏ lại rẻ hơn."]
    assert any(f"hết {c} đô la" in t for t in tried)
    return Q("f24", f"A shop sells {thing} in two types of boxes. A small box has {a} {thing} and costs ${pa}. A big box has {b} {thing} and costs ${pb}. John needs at least {need} {thing}. What is the cheapest price he has to pay?", f"Hộp nhỏ có {a} {vi}, giá {pa} đô la. Hộp to có {b} {vi}, giá {pb} đô la. John cần ít nhất {need} {vi}. Trả ít tiền nhất là bao nhiêu?", c,
             [ob * pb, oa * pa, c + 1, c - 1, c + 2], sol, unit="dollars")


def g_groups(x, y, a, b):
    g = min(x // a, y // b)
    left = x - g * a + y - g * b
    return Q("f24", f"A class has {x} boys and {y} girls. The students form groups, and each group has exactly {a} boys and {b} girls. At least how many students are left without a group?", f"Lớp có {x} nam và {y} nữ, chia nhóm, mỗi nhóm đúng {a} nam và {b} nữ. Ít nhất còn bao nhiêu bạn không có nhóm?", left, [(x + y) % (a + b), x - g * a, left + 1, left + 3, left - 1],
             [f"Nam đủ cho {x} : {a} = {x // a}" + (f" (dư {x % a})" if x % a else "") + f" nhóm. Nữ đủ cho {y} : {b} = {y // b}" + (f" (dư {y % b})" if y % b else "") + " nhóm.", f"Phải đủ cả nam và nữ, nên nhiều nhất được {g} nhóm.", f"Còn lại: nam {x} − {g} × {a} = {x - g * a}; nữ {y} − {g} × {b} = {y - g * b}. Tổng {left} bạn.", f"Dễ sai: lấy tổng số học sinh chia cho {a + b}."])


def g_rate(e, m, days, done):
    de = done // e
    assert de * e == done
    a = (days - de) * m
    return Q("f24", f"Each day, Anna does either {e} English exercises or {m} Maths exercises. After {days} days, she has finished {done} English exercises. How many Maths exercises has she finished?", f"Mỗi ngày Anna làm {e} bài Tiếng Anh hoặc {m} bài Toán. Sau {days} ngày, bạn làm được {done} bài Tiếng Anh. Hỏi làm được bao nhiêu bài Toán?", a, [days * m, days * m - done, de * m, a + m, a - m],
             [f"Số ngày làm Tiếng Anh: {done} : {e} = {de} ngày.", f"Số ngày làm Toán: {days} − {de} = {days - de} ngày.", f"Số bài Toán: {days - de} × {m} = {a} bài.", "Dễ sai: \"either ... or\" nghĩa là mỗi ngày chỉ làm MỘT môn."])


def g_books(tot, a, b, ra, rb):
    n = (tot - ra - rb) // (a + b)
    assert n * (a + b) + ra + rb == tot
    x = n * a + ra
    return Q("f24", f"A teacher buys {tot} books: Maths books and English books. After giving each student {a} Maths books and {b} English books, she has {ra} Maths books and {rb} English books left. How many Maths books does she buy?", f"Cô mua {tot} quyển gồm sách Toán và sách Tiếng Anh. Tặng mỗi bạn {a} quyển Toán và {b} quyển Tiếng Anh thì còn {ra} quyển Toán, {rb} quyển Tiếng Anh. Cô mua bao nhiêu sách Toán?", x, [n * a, tot - x, x + a, x - 2, n],
             [f"Số sách đã tặng: {tot} − {ra} − {rb} = {tot - ra - rb} quyển.", f"Mỗi bạn nhận {a} + {b} = {a + b} quyển. Số bạn: {tot - ra - rb} : {a + b} = {n} bạn.", f"Sách Toán đã tặng: {n} × {a} = {n * a}. Cộng phần còn lại: {n * a} + {ra} = {x} quyển.", "Dễ sai: quên cộng số sách Toán còn lại."])


def g_trees(d1, n1, d2):
    gap = d1 // (n1 - 1)
    assert gap * (n1 - 1) == d1 and d2 % gap == 0
    a = d2 // gap + 1
    return Q("f24", f"Trees are planted at equal distances along a road, with trees at both ends. On a road of {d1} metres, {n1} trees are planted. How many trees are needed for a road of {d2} metres with the same distance between trees?", f"Trồng cây cách đều dọc một con đường, hai đầu đều có cây. Đường dài {d1} m trồng {n1} cây. Đường dài {d2} m cần bao nhiêu cây?", a, [d2 // d1 * n1, a - 1, a + 1, a - 2, a + 2],
             [f"{n1} cây có {n1 - 1} khoảng cách. Mỗi khoảng: {d1} : {n1 - 1} = {gap} m.", f"Đường {d2} m có {d2} : {gap} = {d2 // gap} khoảng.", f"Trồng cả hai đầu nên số cây bằng số khoảng cộng 1: {d2 // gap} + 1 = {a}.", "Dễ sai: thấy đường dài gấp mấy lần thì lấy số cây nhân lên bấy nhiêu."])
