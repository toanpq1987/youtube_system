# -*- coding: utf-8 -*-
"""Bộ đề FMO khối 4 song song từng câu với 8 bài học và 8 bài về nhà của khóa ôn Fermat.

Câu số n ở đây CÙNG DẠNG, CÙNG THỨ TỰ với câu số n trong phiếu gốc, nhưng số liệu, lời văn và hình đều mới (tài liệu gốc cấm sao chép).
Phần đầu: các dạng mà fmo4_cauhoi.py và fmo4_fermat.py chưa có. Phần cuối: BO = danh sách 16 đề. Dùng bởi make_de_fmo4.py.
"""
import itertools
import math
import re

import fmo4_cauhoi as F
import fmo4_fermat as G
from fmo4_cauhoi import INK, L, P, Q, R, RED, SHADE, T, svg
from fmo4_fermat import BLUE, C, HEX, SHAPES, VC, clock, gio, hm, luc, nth, pick_fig

DARK = "#1e293b"
re_ = lambda q, **k: dict(q, **k)
letters = lambda n: "ABCDE"[n]


# ================================================================== BÀI 1
def g_square_back(x, add, div, sub, mul):
    s1 = x * x + add
    assert s1 % div == 0
    s2 = s1 // div
    end = (s2 - sub) * mul
    assert s2 > sub
    return Q("f06", f"Peter thinks of a whole number. He multiplies it by itself, adds {add}, divides the result by {div}, subtracts {sub} and then multiplies by {mul}. He gets {end}. What number does Peter think of?",
             f"Peter nghĩ một số. Lấy số đó nhân với chính nó, cộng {add}, chia {div}, trừ {sub}, rồi nhân {mul} thì được {end}. Peter nghĩ số nào?", x, [x + 1, x - 1, x * x, x + 2, x * 2],
             ["Đi ngược từ cuối lên đầu, mỗi bước làm phép tính ngược lại.", f"Trước khi nhân {mul}: {end} : {mul} = {s2 - sub}.", f"Trước khi trừ {sub}: {s2 - sub} + {sub} = {s2}.", f"Trước khi chia {div}: {s2} × {div} = {s1}.",
              f"Trước khi cộng {add}: {s1} − {add} = {x * x}.", f"Số nào nhân với chính nó bằng {x * x}? Vì {x} × {x} = {x * x}, nên số đó là {x}.", f"Dễ sai: chọn {x * x} hoặc lấy {x * x} chia 2."])


def g_three_adj(p):
    r = [p[i] + p[i + 1] + p[i + 2] for i in range(4)]
    a, b_ = r[0] + r[1] + r[2], r[1] + r[2] + r[3]
    rows = [(2, ["A", "B"]), (1, [r[0], "", r[2], ""]), (0, [p[0], "", p[2], "", p[4], p[5]])]
    b = "".join(R(10 + (o + j) * 44, 10 + i * 34, 44, 34, SHADE if v in ("A", "B") else "none", .5) + T(32 + (o + j) * 44, 33 + i * 34, v, 17, bold=True) for i, (o, vs) in enumerate(rows) for j, v in enumerate(vs))
    return Q("f06", "In the picture below, each number is the sum of the three numbers under it: the one right below it and the two next to that one. Find the value of A + B.", "Mỗi số bằng tổng ba số ở hàng dưới: ô ngay bên dưới và hai ô hai bên của ô đó. Tính A + B.", a + b_, [a, b_, a + b_ - 10, a + b_ + 5, a + b_ + r[1]],
             [f"Ô trống thứ nhất ở hàng dưới: {r[0]} − {p[0]} − {p[2]} = {p[1]}.", f"Ô trống thứ hai ở hàng dưới: {r[2]} − {p[2]} − {p[4]} = {p[3]}.", f"Hàng giữa, ô thứ hai: {p[1]} + {p[2]} + {p[3]} = {r[1]}. Ô thứ tư: {p[3]} + {p[4]} + {p[5]} = {r[3]}.",
              f"A = {r[0]} + {r[1]} + {r[2]} = {a}. B = {r[1]} + {r[2]} + {r[3]} = {b_}.", f"A + B = {a} + {b_} = {a + b_}."], svg(284, 122, b, 320))


def g_paper3(A, B, D):
    """Tờ A dưới cùng chỉ hở chữ số hàng trăm; B ở giữa hở hai chữ số cuối; D trên cùng. Hỏi B."""
    S, r = A + B + D, A + B
    a, x, y = str(A)[0], A % 100, B // 100
    assert [(i, j) for i in range(100) for j in range(1, 10) if int(a) * 100 + i + j * 100 + B % 100 == r] == [(x, y)]
    b = R(16, 60, 90, 38, "#fecaca", 1) + T(32, 88, a, 26, bold=True) + R(66, 74, 96, 38, "#bbf7d0", 1) + "".join(T(126 + i * 22, 102, d, 26, bold=True) for i, d in enumerate(str(B)[1:]))
    b += '<g transform="rotate(-58 84 76)">' + R(38, 54, 88, 44, "#fde68a", 1) + "".join(T(60 + i * 22, 85, d, 26, bold=True) for i, d in enumerate(str(D))) + "</g>"
    return Q("f12", f"A 3-digit number is written on each of three pieces of paper. Mia puts the papers on the floor one by one as shown below. The sum of the three numbers is {S}. Find the number on the SECOND piece of paper that she puts down.", f"Mỗi tờ giấy ghi một số có 3 chữ số. Mia lần lượt đặt ba tờ xuống sàn. Tổng ba số là {S}. Tìm số trên tờ đặt xuống THỨ HAI.", B, [A, D, B + 10, B - 100, B + 100],
             ["Tờ bị che nhiều nhất nằm dưới cùng, được đặt đầu tiên. Tờ nhìn thấy đủ được đặt cuối cùng. Tờ thứ hai nằm ở giữa, có hai chữ số cuối là " + f"{B % 100:02d}.", f"Tổng hai tờ bị che: {S} − {D} = {r}.",
              f"Đặt tính: {a}?? cộng ?{B % 100:02d} bằng {r}. Hai chữ số cuối: ?? + {B % 100:02d} có hai chữ số cuối là {r % 100:02d}, nên ?? là {x:02d}" + (" (nhớ 1 sang hàng trăm)." if x + B % 100 >= 100 else "."), f"Tờ đầu là {A}. Tờ thứ hai: {r} − {A} = {B}."], svg(190, 160, b.replace(INK, DARK), 230))


def g_op_step2(e1, e2, a, b):
    f = lambda x, y: " + ".join(map(str, range(x, y + 1, 2)))
    n, t = (b - a) // 2 + 1, sum(range(a, b + 1, 2))
    return Q("f10", f"Given that {e1[0]} ♣ {e1[1]} = {f(*e1)} and {e2[0]} ♣ {e2[1]} = {f(*e2)}, find the value of {a} ♣ {b}.", f"Cho quy luật của phép toán mới ♣ như trên. Tính {a} ♣ {b}.", t, [sum(range(a, b + 1)), t - b, t - a, (a + b) * n, t + b],
             ["Nhìn ví dụ: cộng các số từ số đứng trước đến số đứng sau, mỗi lần thêm 2.", f"{a} ♣ {b} = {a} + {a + 2} + {a + 4} + ... + {b}.", f"Số các số: ({b} − {a}) : 2 + 1 = {n}.", f"Tổng: ({a} + {b}) × {n} : 2 = {t}.", "Dễ sai: cộng tất cả các số liền nhau. Ở đây các số cách nhau 2."])


def g_op_count(e1, e2, a, b):
    """a ♠ b: cộng a số liên tiếp, bắt đầu từ b."""
    f = lambda x, y: " + ".join(map(str, range(y, y + x)))
    last, t = b + a - 1, sum(range(b, b + a))
    return Q("f10", f"Given that {e1[0]} ♠ {e1[1]} = {f(*e1)} and {e2[0]} ♠ {e2[1]} = {f(*e2)}, find the value of {a} ♠ {b}.", f"Cho quy luật của phép toán mới ♠ như trên. Tính {a} ♠ {b}.", t, [sum(range(min(a, b), max(a, b) + 1)), t - last, t + last + 1, sum(range(a, a + b)), t - b],
             ["Nhìn ví dụ: số đứng SAU là số bắt đầu. Số đứng TRƯỚC cho biết cộng bao nhiêu số liền nhau.", f"{a} ♠ {b}: có {a} số, bắt đầu từ {b}.", f"Số cuối: {b} + {a} − 1 = {last}.", f"Tổng: ({b} + {last}) × {a} : 2 = {t}.", f"Dễ sai: cộng đến {b + a}. Như vậy là {a + 1} số, thừa một số."])


# ================================================================== BÀI 2
def g_hexrow(n):
    b, ox, s = "", 14, 18
    w = s * math.sqrt(3)
    for k in (1, 2, 3):
        for i in range(k):
            x = ox + i * w
            for p, q in (((x, 40), (x + w / 2, 40 - s / 2)), ((x + w / 2, 40 - s / 2), (x + w, 40)), ((x + w, 40), (x + w, 40 + s)), ((x + w, 40 + s), (x + w / 2, 40 + s * 1.5)), ((x + w / 2, 40 + s * 1.5), (x, 40 + s)), ((x, 40 + s), (x, 40))):
                b += L(*p, *q, 3)
        b += T(ox + k * w / 2, 92, f"Figure {k}", 12)
        ox += k * w + 34
    a = 5 * n + 1
    return Q("f02", f"Matchsticks are used to make the figures below. How many matchsticks are needed for the {nth(n)} figure?", f"Dùng que diêm xếp các hình dưới đây. Hình thứ {n} cần bao nhiêu que diêm?", a, [6 * n, 5 * n, a + 5, a - 5, 5 * n + 6],
             ["Hình 1 có 6 que, hình 2 có 11 que, hình 3 có 16 que. Mỗi lần thêm 5 que vì hai hình sáu cạnh dùng chung một que.", f"Từ hình 1 đến hình {n} có {n - 1} lần thêm: {n - 1} × 5 = {5 * (n - 1)} que.", f"Hình {n}: 6 + {5 * (n - 1)} = {a} que.", f"Dễ sai: lấy {n} lần thêm. Hình 1 là hình đầu tiên nên chỉ có {n - 1} lần thêm."], svg(int(ox) - 10, 100, b, 340))


def g_diamond(n):
    b, ox, s = "", 12, 13
    for k in (1, 2, 3, 4):
        rows = list(range(1, k + 1)) + list(range(k - 1, 0, -1))
        for r, m in enumerate(rows):
            for i in range(m):
                b += C(ox + k * s / 2 + (i - (m - 1) / 2) * s, 56 + (r - k + 1) * s * .9, 4.6, BLUE, w=1)
        b += T(ox + max(k * s / 2, 24), 116, f"Group {k}", 12)
        ox += max(k * s, 48) + 22
    return Q("f02", f"According to the pattern below, how many dots are there in the {nth(n)} group?", f"Theo quy luật dưới đây, nhóm thứ {n} có bao nhiêu chấm tròn?", n * n, [n * 4, (n - 1) ** 2, (n + 1) ** 2, n * n - n, n * n + 1],
             ["Đếm số chấm: nhóm 1 có 1, nhóm 2 có 4, nhóm 3 có 9, nhóm 4 có 16.", "Viết thành tích: 1 × 1, 2 × 2, 3 × 3, 4 × 4. Số chấm bằng số thứ tự nhân với chính nó.", f"Nhóm {n}: {n} × {n} = {n * n} chấm."], svg(ox, 124, b, 340))


def g_shelf(cols, total, ask):
    m, (full, r) = len(cols), divmod(total, len(cols))
    k = sum(cols[i % m] == ask for i in range(total))
    extra = [cols[i] for i in range(r)]
    b = "".join(R(12 + i * 24, 14, 20, 56, HEX[cols[i % m]], .85) for i in range(2 * m + 2)) + L(6, 72, 24 + (2 * m + 3) * 24, 72, 4) + T(22 + (2 * m + 2) * 24, 50, "...", 22)
    return Q("f01", f"Books are placed on a long shelf from left to right with the repeating pattern below ({', '.join(cols)}, and so on). There are {total} books in total. How many {ask} books are there?", f"Sách xếp trên kệ từ trái sang phải theo quy luật lặp lại: {', '.join(VC[c] for c in cols)}... Có tất cả {total} quyển. Có bao nhiêu quyển màu {VC[ask]}?", k, [full, k + 1, k - 1, k + 2, total - k],
             [f"Mỗi nhóm có {m} quyển, trong đó có 1 quyển màu {VC[ask]}.", f"{total} : {m} = {full}" + (f" dư {r}." if r else "."), f"{full} nhóm có {full} quyển màu {VC[ask]}.", f"{r} quyển thừa có màu {', '.join(VC[c] for c in extra)}: " + (f"thêm 1 quyển màu {VC[ask]}." if ask in extra else f"không có màu {VC[ask]}."), f"Tất cả: {k} quyển."], svg(40 + (2 * m + 3) * 24, 82, b, 340))


# ------------------------------------------------------------------ khối lập phương bất kì
def vox_draw(vox, ox, oy, s=26, d=11):
    b = ""
    for x, y, z in sorted(vox, key=lambda v: (-v[1], v[2], v[0])):
        x0, y0 = ox + x * s + y * d, oy - z * s - y * d
        b += P([(x0, y0), (x0 + s, y0), (x0 + s, y0 - s), (x0, y0 - s)], "#bfdbfe", 1, 1.5)
        if (x, y, z + 1) not in vox:
            b += P([(x0, y0 - s), (x0 + s, y0 - s), (x0 + s + d, y0 - s - d), (x0 + d, y0 - s - d)], "#eff6ff", 1, 1.5)
        if (x + 1, y, z) not in vox:
            b += P([(x0 + s, y0), (x0 + s + d, y0 - d), (x0 + s + d, y0 - s - d), (x0 + s, y0 - s)], "#60a5fa", 1, 1.5)
    return b.replace(INK, DARK)


def vox_svg(vox, s=30, d=13):
    X, Y, Z = (max(v[i] for v in vox) + 1 for i in range(3))
    W, H = 20 + X * s + Y * d, 20 + Z * s + Y * d
    return svg(W, H, vox_draw(vox, 10, H - 10, s, d), min(280, int(W * 1.4)))


DIRS = {"trước": (0, -1, 0), "sau": (0, 1, 0), "phải": (1, 0, 0), "trái": (-1, 0, 0), "trên": (0, 0, 1), "dưới": (0, 0, -1)}


def vox_faces(vox):
    f = {k: sum((x + a, y + b, z + c) not in vox for x, y, z in vox) for k, (a, b, c) in DIRS.items()}
    assert f["trước"] == f["sau"] and f["phải"] == f["trái"] and f["trên"] == f["dưới"]
    return f


def heights(h):
    """h[r][c], r = 0 là hàng sau cùng -> tập khối."""
    n = len(h)
    return {(c, n - 1 - r, z) for r, row in enumerate(h) for c, k in enumerate(row) for z in range(k)}


def g_cube_arms(n):
    b, ox = "", 12
    for k in (1, 2, 3):
        v = {(k - 1, 0, i) for i in range(k)} | {(i, 0, 0) for i in range(2 * k - 1)}
        b += vox_draw(v, ox, 88, 20, 8) + T(ox + (2 * k - 1) * 10 + 4, 108, f"Figure {k}", 12)
        ox += (2 * k - 1) * 20 + 36
    a = 3 * n - 2
    return Q("f02", f"Based on the pattern below, how many cubes are there in Figure {n}?", f"Theo quy luật dưới đây, hình {n} có bao nhiêu khối lập phương?", a, [3 * n, a + 3, a - 3, 3 * n + 1, 4 * n - 3],
             ["Hình 1 có 1 khối, hình 2 có 4 khối, hình 3 có 7 khối. Mỗi lần thêm 3 khối: bên trái 1, bên phải 1, trên cùng 1.", f"Từ hình 1 đến hình {n} có {n - 1} lần thêm: {n - 1} × 3 = {3 * (n - 1)}.", f"Hình {n}: 1 + {3 * (n - 1)} = {a} khối.", f"Dễ sai: lấy {n} × 3. Hình 1 chỉ có 1 khối."], svg(ox - 14, 116, b, 360))


def g_startri(n):
    cells = lambda k: {(r, c) for r in range(k) for c in range(k) if c <= r or r + c == k - 1}
    b, ox = "", 10
    for k in (1, 2, 3, 4, 5):
        S = cells(k)
        b += "".join(R(ox + c * 17, 12 + r * 17, 17, 17, "none", 1, 1) + (T(ox + c * 17 + 8.5, 26 + r * 17, "★", 13, fill=SHADE) if (r, c) in S else "") for r in range(k) for c in range(k)) + T(ox + max(k * 8.5, 20), 114, f"Group {k}", 11)
        ox += max(k * 17, 42) + 14
    tri, more = n * (n + 1) // 2, n // 2
    a = len(cells(n))
    assert a == tri + more
    return Q("f02", f"According to the pattern below, how many stars are there in the {nth(n)} group?", f"Theo quy luật dưới đây, nhóm thứ {n} có bao nhiêu ngôi sao?", a, [tri, tri + n, a + 1, a - 1, n * n],
             ["Chia các ngôi sao làm hai phần: phần tam giác ở góc dưới bên trái, và phần chéo đi lên góc trên bên phải.", f"Phần tam giác của nhóm {n}: hàng 1 có 1 sao, hàng 2 có 2 sao, ..., hàng {n} có {n} sao: (1 + {n}) × {n} : 2 = {tri}.",
              "Phần chéo: nhóm 2 và nhóm 3 có 1 sao, nhóm 4 và nhóm 5 có 2 sao. Lấy số thứ tự chia 2, bỏ phần dư.", f"Nhóm {n}: {n} : 2 được {more} sao.", f"Tất cả: {tri} + {more} = {a} ngôi sao."], svg(ox, 122, b, 420))


# ================================================================== BÀI 3
def _poly(ox, oy, z, pts, fill="#fff"):
    return P([(ox + x * z, oy + y * z) for x, y in pts], fill, 1, 1.6)


def g_open(folds, cut, wrong, sol):
    """Miếng gấp là góc dưới phải (tâm giấy là góc trên trái) nếu folds = 2, là nửa phải nếu folds = 1. cut/wrong: đa giác trên miếng gấp, tọa độ từ tâm (-1..1)."""
    sg = ((1, 1), (-1, 1), (1, -1), (-1, -1)) if folds == 2 else ((1, 1), (-1, 1))
    full = lambda p: tuple(tuple((a * x, b * y) for x, y in p) for a, b in sg)
    ok = full(cut)
    pick, let = pick_fig(ok, [w if isinstance(w[0][0], tuple) else full(w) for w in wrong], (folds, cut))
    pap = "#93c5fd"

    def sheet(ox, oy, hs, z):
        c = lambda p: "".join((f"M{ox + z / 2 + p[i][0] * z / 2:.1f} {oy + z / 2 + p[i][1] * z / 2:.1f}" if i == 0 else f"L{ox + z / 2 + p[i][0] * z / 2:.1f} {oy + z / 2 + p[i][1] * z / 2:.1f}") for i in range(len(p))) + "Z"
        return R(ox, oy, z, z, pap, .9) + "".join(f'<path d="{c(p)}" fill="#fff" stroke="#fff" stroke-width="1"/>' for p in hs)
    z = 84
    if folds == 1:
        b = R(40, 12, z, z, pap, .9) + L(40 + z / 2, 12, 40 + z / 2, 12 + z, 2, dash="6 5") + R(220, 12, z / 2, z, pap, .9) + _poly(220, 12 + z / 2, z / 2, cut) + T(82, 114, "Fold", 12) + T(241, 114, "Cut", 12)
        how = ("Lucy folds a square sheet of paper in half (the left half is folded onto the right half) and cuts out the white part at the fold as shown below.", "Lucy gấp đôi tờ giấy vuông (nửa trái gấp lên nửa phải) rồi cắt bỏ phần trắng ở chỗ gấp.")
    else:
        b = R(20, 12, z, z, pap, .9) + L(20, 12 + z / 2, 20 + z, 12 + z / 2, 2, dash="6 5") + R(140, 12 + z / 2, z, z / 2, pap, .9) + L(140 + z / 2, 12 + z / 2, 140 + z / 2, 12 + z, 2, dash="6 5")
        b += R(262, 12, z, z, pap, .9) + _poly(262, 12, z, cut) + T(62, 114, "Fold 1", 12) + T(182, 114, "Fold 2", 12) + T(304, 114, "Cut (bigger view)", 12)
        how = ("Lucy folds a square sheet of paper in half twice (first the top half down, then the left half to the right) and cuts out the white part as shown below.", "Lucy gấp đôi tờ giấy vuông hai lần (nửa trên gấp xuống, rồi nửa trái gấp sang phải), sau đó cắt bỏ phần trắng.")
    for i, hs in enumerate(pick):
        b += T(12 + i * 92, 150, letters(i), 16, bold=True) + sheet(24 + i * 92, 134, hs, 66)
    return Q("f20", how[0] + " What does the paper look like after she unfolds it?", how[1] + " Mở ra thì tờ giấy trông như thế nào?", let, [], sol(let), svg(480, 210, b, 500), fig=True)


def g_fold3():
    k, z = .28, 84
    b = R(14, 14, z, z, "#fde047", .7) + L(14 + z / 2, 14, 14 + z / 2, 14 + z, 2, dash="6 5") + R(122, 14, z / 2, z, "#fde047", .7) + L(122, 14 + z / 2, 122 + z / 2, 14 + z / 2, 2, dash="6 5")
    b += R(190, 14 + z / 2, z / 2, z / 2, "#fde047", .7) + L(190, 14 + z / 2, 190 + z / 2, 14 + z, 2, dash="6 5")
    b += P([(262, 14), (262 + z, 14), (262 + z, 14 + z)], "#fde047", .9) + L(262 + k * z, 14 + k * z, 262 + z, 14 + k * z, 4, RED)
    b += T(56, 116, "Fold 1", 12) + T(143, 116, "Fold 2", 12) + T(211, 116, "Fold 3", 12) + T(304, 116, "Cut (bigger view)", 12)
    return Q("f20", "Nora folds a square sheet of paper three times along the dotted lines, then cuts along the red line as shown below. The top left corner of the last picture is the centre of the paper. She opens the piece that contains the centre. What does it look like?", "Nora gấp tờ giấy vuông ba lần theo đường chấm rồi cắt theo đường đỏ. Góc trên bên trái của hình cuối là TÂM tờ giấy. Bạn mở mảnh có chứa tâm ra. Mảnh đó trông giống hình gì?",
             "a plus sign (+)", ["the letter X", "the letter O", "the letter H", "the letter T"],
             ["Mở ngược lại từng lần gấp, mỗi lần vẽ thêm đường cắt đối xứng qua chỗ gấp.", "Mở lần gấp chéo: được miếng vuông, bị cắt mất một ô vuông ở góc xa tâm. Phần còn lại có hình chữ L, góc của chữ L là tâm giấy.", "Mở tiếp hai lần nữa: tờ giấy bị mất bốn ô vuông ở bốn GÓC.", "Phần còn lại có bốn cánh: lên, xuống, trái, phải. Đó là dấu cộng (+).", "Dễ sai: chọn chữ X. Chữ X thì bốn cánh phải đi về bốn góc, nhưng bốn góc đã bị cắt mất."], svg(360, 126, b, 420))


def pieces(cuts, fold, N=130):
    """Đếm mảnh: fold(x, y) đưa điểm trên tờ giấy về miếng gấp."""
    def near(p):
        u, v = p
        for (x1, y1), (x2, y2) in cuts:
            dx, dy = x2 - x1, y2 - y1
            t = max(0, min(1, ((u - x1) * dx + (v - y1) * dy) / (dx * dx + dy * dy)))
            if (u - x1 - t * dx) ** 2 + (v - y1 - t * dy) ** 2 < .014 ** 2:
                return True
        return False
    M = 2 * N
    free = {(i, j) for i in range(M) for j in range(M) if not near(fold((i + .5) / N - 1, (j + .5) / N - 1))}
    out = []
    while free:
        st, k = [free.pop()], []
        while st:
            a, b = st.pop()
            k.append((a, b))
            for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if q in free:
                    free.remove(q)
                    st.append(q)
        if len(k) > 30:
            out.append(k)
    return out


def g_fold_diag():
    fold = lambda x, y: (max(abs(x), abs(y)), min(abs(x), abs(y)))
    n = len(pieces([((.5, 0), (.5, 1)), ((0, 0), (1, 0))], fold))
    b = R(14, 14, 84, 84, "#fde047", .7) + L(14, 14, 98, 98, 2, dash="6 5") + P([(130, 14), (214, 14), (214, 98)], "#fde047", .7) + L(172, 56, 214, 14, 2, dash="6 5")
    b += P([(250, 56), (300, 6), (300, 106)], "#fde047", .9) + L(275, 31, 275, 81, 4, RED) + L(250, 56, 300, 56, 4, RED) + T(56, 118, "Fold 1", 12) + T(172, 118, "Fold 2", 12) + T(280, 124, "Cut", 12)
    return Q("f20", "Henry folds a square sheet of paper along one diagonal, then folds it in half again as shown below. The sharp corner on the left of the last picture is the centre of the paper. He cuts along the two red lines. How many pieces of paper does he get?", "Henry gấp tờ giấy vuông theo một đường chéo, rồi gấp đôi lần nữa. Góc nhọn bên trái của hình cuối là TÂM tờ giấy. Bạn cắt theo hai đường đỏ. Được bao nhiêu mảnh giấy?", n, [4, 16, n + 4, n - 2, 6],
             ["Mở giấy ra và vẽ lại đường cắt vào cả bốn phần.", "Đường đỏ đứng mở ra thành một hình vuông nhỏ ở giữa tờ giấy.", "Đường đỏ nằm ngang đi từ tâm ra mép, mở ra thành dấu cộng cắt suốt tờ giấy.", "Hình vuông ở giữa bị dấu cộng chia thành 4 mảnh. Phần khung bên ngoài cũng bị chia thành 4 mảnh, mỗi mảnh ở một góc.", f"Tất cả: 4 + 4 = {n} mảnh.", "Dễ sai: miếng gấp chia thành 4 phần, lấy 4 × 4 = 16. Các phần ở hai bên chỗ gấp dính liền nhau."], svg(320, 130, b, 400))


def g_fold_kind(cuts, en, vi, count, wrong, sol):
    fold = lambda x, y: (abs(x), abs(y))
    ps = pieces(cuts, fold)
    a = sum(1 for p in ps if count(p))
    q = F.g_fold(cuts, lambda n: [])
    return re_(q, en=f"Mia folds a square sheet of paper in half twice, then cuts it along the red lines as shown below. How many of the pieces are {en}?", vi=f"Mia gấp đôi tờ giấy vuông hai lần (nửa trên gấp xuống, rồi nửa trái gấp sang phải) và cắt theo đường đỏ. Trong các mảnh nhận được, có bao nhiêu mảnh là {vi}?", ans=a, wrong=wrong + [len(ps)], sol=sol(a, len(ps)))


def is_square(p):
    xs, ys = [a for a, _ in p], [b for _, b in p]
    w, h = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    return abs(w - h) < 6 and len(p) > .93 * w * h


def is_triangle(p):
    xs, ys = [a for a, _ in p], [b for _, b in p]
    w, h = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    return abs(max(w, h) - 2 * min(w, h)) < 12 and abs(len(p) / (w * h) - .5) < .06


# ================================================================== BÀI 4
def scale(ox, l, r, fs=20, w=150):
    return L(ox, 50, ox + w, 50, 3) + P([(ox + w / 2, 50), (ox + w / 2 - 16, 80), (ox + w / 2 + 16, 80)]) + T(ox + w * .23, 42, l, fs) + T(ox + w * .77, 42, r, fs)


def g_scales(rows, ask, vi_ask, a, wrong, sol, unit="kg"):
    b = "".join(scale(12 + i * 172, l, r) for i, (l, r) in enumerate(rows))
    return Q("f14", f"The three scales below are balanced. The same shapes have the same weight. Find the weight of one {ask}.", f"Ba cân đều thăng bằng. Các hình giống nhau thì nặng bằng nhau. Tìm cân nặng của một {vi_ask}.", a, wrong, sol, svg(518, 90, b, 520), unit=unit)


def g_puzzle(lines, ask, vi, a, wrong, sol, env):
    """lines: chuỗi '🚀 + 🚀 = 12' được thử lại bằng env {hình: số}."""
    for ln in lines + [f"{ask} = {a}"]:
        e = ln
        for k, v in env.items():
            e = e.replace(k, str(v))
        l, r = e.replace("−", "-").replace("÷", "/").replace("×", "*").split("=")
        assert eval(l) == eval(r), ln
    return Q("f14", f"Each picture stands for a number: {' ; '.join(lines)}. Find the value of {ask}.", vi, a, wrong, sol)


def g_bar_known(labels, units, i, val, ask, en, vi):
    one = val // units[i]
    assert one * units[i] == val
    a = units[ask] * one
    return Q("f23", f"{en[0]} The numbers on the graph are missing. {val} students chose {labels[i]}. How many students chose {labels[ask]}?", f"{vi} Biểu đồ bị mất các con số. Có {val} bạn chọn {labels[i]}. Có bao nhiêu bạn chọn {labels[ask]}?", a, [units[ask], a + one, a - one, a + val, a + 2 * one],
             [f"Đếm số khoảng: {labels[i]} dài {units[i]} khoảng, {labels[ask]} dài {units[ask]} khoảng.", f"{units[i]} khoảng là {val} bạn, nên 1 khoảng là {val} : {units[i]} = {one} bạn.", f"{labels[ask]}: {units[ask]} × {one} = {a} bạn.", f"Dễ sai: chọn {units[ask]}, đó mới là số khoảng."], F.bars_svg(labels, [], units=units))


def g_picto(rows, per):
    b = ""
    for i, (n, k) in enumerate(rows):
        b += R(10, 8 + i * 30, 70, 30, SHADE, .25, 1.2) + T(45, 28 + i * 30, n, 14, bold=True) + R(80, 8 + i * 30, 230, 30, sw=1.2) + "".join(C(98 + j * 28, 23 + i * 30, 10, "#d6a15c", w=1.5) + C(95 + j * 28, 20 + i * 30, 1.6, DARK, w=0) + C(101 + j * 28, 26 + i * 30, 1.6, DARK, w=0) for j in range(k))
    s = sorted(rows, key=lambda r: -r[1])
    lo = s[-1]
    a = (s[0][1] + s[1][1]) * per
    assert lo[1] < s[-2][1] and s[1][1] > s[2][1]
    return Q("f23", f"The table shows how many boxes of cookies some children sold. For every {per} boxes, a child draws one cookie next to their name. {lo[0]} sold the fewest boxes: only {lo[1] * per}. How many boxes did the TWO best sellers sell altogether?", f"Bảng cho biết số hộp bánh các bạn bán được. Cứ bán {per} hộp thì vẽ một cái bánh cạnh tên. {lo[0]} bán ít nhất, chỉ {lo[1] * per} hộp. Hai bạn bán nhiều nhất bán được tất cả bao nhiêu hộp?", a, [s[0][1] + s[1][1], a + per, a - per, sum(k for _, k in rows) * per, s[0][1] * per],
             [f"Mỗi cái bánh trong bảng là {per} hộp.", f"Hai bạn bán nhiều nhất là {s[0][0]} ({s[0][1]} cái bánh) và {s[1][0]} ({s[1][1]} cái bánh).", f"Tất cả {s[0][1]} + {s[1][1]} = {s[0][1] + s[1][1]} cái bánh trong bảng.", f"Số hộp: {s[0][1] + s[1][1]} × {per} = {a} hộp.", "Dễ sai: đếm số cái bánh rồi quên nhân."], svg(320, 16 + len(rows) * 30, b, 360))


# ================================================================== BÀI 5
def _half(x, y, r, col, pos):
    """Hình tròn tô một nửa. pos 0..7: hướng của nửa được tô (0 trên, 2 phải, 4 dưới, 6 trái, số lẻ là chéo)."""
    t = math.radians(45 * pos)
    ax, ay, bx, by = x - r * math.cos(t), y - r * math.sin(t), x + r * math.cos(t), y + r * math.sin(t)
    return C(x, y, r, "#fff", DARK) + f'<path d="M{ax:.1f} {ay:.1f} A{r} {r} 0 0 1 {bx:.1f} {by:.1f} Z" fill="{HEX[col]}" stroke="{DARK}" stroke-width="2"/>'


VP = {0: "nửa trên", 2: "nửa bên phải", 4: "nửa dưới", 6: "nửa bên trái", 1: "nửa chéo trên bên phải", 7: "nửa chéo trên bên trái"}


def _grid3(cell, last="?"):
    b = ""
    for r in range(3):
        for c in range(3):
            x, y = 120 + c * 62, 38 + r * 62
            b += R(x - 31, y - 31, 62, 62, sw=1.2) + (T(x, y + 10, "?", 30, bold=True) if r == c == 2 else cell(x, y, r, c))
    return b


def _opts(pick, draw, y=232, w=76, x0=14, off=34):
    return "".join(T(x0 + k * w, y + 6, letters(k), 16, bold=True) + draw(x0 + off + k * w, y, p) for k, p in enumerate(pick))


def g_half_latin(cols, poss, cr, pr):
    ok = (cr[2][2], pr[2][2])
    assert all(sorted(r) == [0, 1, 2] for r in cr + pr)
    c, p = ok
    pick, let = pick_fig(ok, [(c, (p + 1) % 3), (c, (p + 2) % 3), ((c + 1) % 3, p), ((c + 2) % 3, p)], (cr, pr))
    b = _grid3(lambda x, y, r, k: _half(x, y, 21, cols[cr[r][k]], poss[pr[r][k]])) + _opts(pick, lambda x, y, q: _half(x, y, 20, cols[q[0]], poss[q[1]]))
    return Q("f25", "What should replace the question mark below?", "Hình nào thay cho dấu hỏi?", let, [], ["Quy luật loại trừ: mỗi hàng có đủ ba màu và đủ ba kiểu tô, không lặp lại.", f"Hàng cuối đã có màu {VC[cols[cr[2][0]]]} và {VC[cols[cr[2][1]]]}, còn thiếu màu {VC[cols[c]]}.",
             f"Hàng cuối đã có {VP[poss[pr[2][0]]]} và {VP[poss[pr[2][1]]]}, còn thiếu {VP[poss[p]]}.", f"Chọn hình {let}: tô màu {VC[cols[c]]} ở {VP[poss[p]]}."], svg(390, 264, b, 400), fig=True)


def _flag(x, y, r, rot, side):
    """Tam giác cân tô một nửa, xoay rot x 90 độ theo chiều kim đồng hồ."""
    pts = [[(0, -r), (0, r * .8), (r * .8 * side, r * .8)], [(0, -r), (r * .8, r * .8), (-r * .8, r * .8)]]
    t = math.radians(90 * rot)
    f = lambda p: [(x + a * math.cos(t) - b * math.sin(t), y + a * math.sin(t) + b * math.cos(t)) for a, b in p]
    return P(f(pts[1]), "#fff", 1, 1.5).replace(INK, DARK) + P(f(pts[0]), DARK, 1, 1.5).replace(INK, DARK)


def g_rot_tri(starts, step, side):
    grid = [[(s + step * k) % 4 for k in range(3)] for s in starts]
    a = grid[2][2]
    pick, let = pick_fig((a, side), [(a, -side), ((a + 1) % 4, side), ((a + 2) % 4, side), ((a + 3) % 4, side)], (starts, step))
    b = _grid3(lambda x, y, r, c: _flag(x, y, 21, grid[r][c], side)) + _opts(pick, lambda x, y, q: _flag(x, y, 20, *q))
    w = "theo" if step == 1 else "ngược"
    return Q("f25", "Look at each row to find the pattern. Which figure should replace the question mark?", "Nhìn từng hàng để tìm quy luật. Hình nào thay cho dấu hỏi?", let, [], [f"Trong mỗi hàng, từ trái sang phải, tam giác xoay một phần tư vòng {w} chiều kim đồng hồ.", "Phần tô đen xoay cùng với tam giác, không bao giờ đổi bên.", f"Lấy hình thứ hai của hàng cuối xoay thêm một phần tư vòng {w} chiều kim đồng hồ thì được hình {let}.", "Dễ sai: chỉ nhìn đầu nhọn chỉ hướng nào mà quên kiểm tra nửa nào được tô đen."], svg(390, 264, b, 400), fig=True)


SEG = {"tren": ((0, 0), (2, 0)), "duoi": ((0, 2), (2, 2)), "trai": ((0, 0), (0, 2)), "phai": ((2, 0), (2, 2)), "ngang": ((0, 1), (2, 1)), "doc": ((1, 0), (1, 2)), "cheo1": ((0, 0), (2, 2)), "cheo2": ((0, 2), (2, 0))}
SV = {"tren": "cạnh trên", "duoi": "cạnh dưới", "trai": "cạnh trái", "phai": "cạnh phải", "ngang": "đường ngang ở giữa", "doc": "đường dọc ở giữa", "cheo1": "đường chéo", "cheo2": "đường chéo"}


def _segs(ox, oy, z, segs, m=8):
    k = (z - 2 * m) / 2
    return R(ox, oy, z, z, "#fef9c3", .5, 1.2) + "".join(L(ox + m + a * k, oy + m + b * k, ox + m + c * k, oy + m + d * k, 3.5) for (a, b), (c, d) in segs)


def g_lines_xor(rows, wrong):
    x3 = lambda r: frozenset(s for s in SEG if sum(s in p for p in r) == 1)
    assert all(sum(s in p for p in r) < 3 for r in rows for s in SEG)
    ok = x3(rows[2])
    pick, let = pick_fig(ok, [frozenset(w) for w in wrong], str([[sorted(p) for p in r] for r in rows]))
    dr = lambda ox, oy, z, s: _segs(ox, oy, z, [SEG[k] for k in sorted(s)], 8 if z > 40 else 6)
    b = ""
    for i, r in enumerate(rows):
        y = 8 + i * 62
        b += "".join(dr(12 + j * 64, y, 52, p) for j, p in enumerate(r)) + L(208, y + 26, 234, y + 26) + P([(234, y + 20), (242, y + 26), (234, y + 32)], INK, 1) + (dr(254, y, 52, x3(r)) if i < 2 else T(280, y + 38, "?", 32, bold=True))
    b += "".join(T(12 + k * 78, 226, letters(k), 16, bold=True) + dr(24 + k * 78, 200, 44, p) for k, p in enumerate(pick))
    two = [SV[s] for s in SEG if sum(s in p for p in rows[2]) == 2]
    return Q("f25", "In each row, the first three figures make the last figure. Find the missing figure.", "Trong mỗi hàng, ba hình đầu ghép lại thành hình cuối. Tìm hình còn thiếu.", let, [], ["Chồng ba hình lên nhau rồi xem từng đường.", "Đường nào xuất hiện HAI lần thì bị xóa. Đường nào chỉ xuất hiện MỘT lần thì được giữ lại. Thử với hàng 1 và hàng 2: đúng.", f"Hàng 3, các đường xuất hiện hai lần nên bị xóa: {', '.join(two)}.", f"Các đường còn lại: {', '.join(SV[s] for s in SEG if s in ok)}. Đó là hình {let}."], svg(400, 254, b, 420), fig=True)


def g_lines_flip(rows):
    nm = lambda s: tuple(sorted(s))
    fx = lambda S: frozenset(nm(((2 - a, b), (2 - c, d))) for (a, b), (c, d) in S)
    fy = lambda S: frozenset(nm(((a, 2 - b), (c, 2 - d))) for (a, b), (c, d) in S)
    rows = [(frozenset(map(nm, a)), frozenset(map(nm, b))) for a, b in rows]
    f = lambda a, b: fx(a | b)
    A, B = rows[2]
    ok = f(A, B)
    pick, let = pick_fig(ok, [A | B, fx(A) | B, A | fx(B), fy(A | B), fy(fx(A | B))], str(sorted(A | B)))
    b = ""
    for i, (p, q) in enumerate(rows):
        y = 8 + i * 62
        b += _segs(30, y, 52, sorted(p), 0) + T(102, y + 34, "+", 24) + _segs(122, y, 52, sorted(q), 0) + L(196, y + 26, 222, y + 26) + P([(222, y + 20), (230, y + 26), (222, y + 32)], INK, 1) + (_segs(246, y, 52, sorted(f(p, q)), 0) if i < 2 else T(272, y + 38, "?", 32, bold=True))
    b += "".join(T(12 + k * 78, 226, letters(k), 16, bold=True) + _segs(24 + k * 78, 200, 44, sorted(p), 0) for k, p in enumerate(pick))
    return Q("f25", "Look at the first two rows to find the rule. Which figure should replace the question mark?", "Nhìn hai hàng đầu để tìm quy luật. Hình nào thay cho dấu hỏi?", let, [], ["Bước 1: chồng hai hình lên nhau, giữ tất cả các đường.", "Bước 2: lật hình vừa ghép từ trái sang phải, như soi gương đặt ở bên cạnh. Thử với hàng 1 và hàng 2: đúng.", f"Hàng 3: ghép hai hình rồi lật trái phải thì được hình {let}.", "Dễ sai: ghép xong rồi chọn luôn mà quên lật."], svg(400, 254, b, 420), fig=True)


def _flagbox(x, y, col, top, w=46, h=36):
    return R(x - w / 2, y - h / 2, w, h, "#fff", 1, 2, DARK) + R(x - w / 2, y - h / 2 + (0 if top else h / 2), w, h / 2, HEX[col], 1, 2, DARK)


def g_flip(cols, tops):
    """Hàng 1: ba lá cờ; hàng 2 là hàng 1 viết ngược thứ tự và lật phần tô. Hỏi lá cuối."""
    c, t = cols[0], not tops[0]
    pick, let = pick_fig((c, t), [(c, not t), (cols[2], t), (cols[2], not t), (cols[1], t)], (cols, tops))
    b = "".join(_flagbox(90 + i * 66, 30, cols[i], tops[i]) for i in range(3)) + "".join(_flagbox(90 + i * 66, 80, cols[2 - i], not tops[2 - i]) for i in range(2)) + T(222, 92, "?", 32, bold=True)
    b += _opts(pick, lambda x, y, q: _flagbox(x + 4, y, *q), y=140)
    ph = lambda v: "trên" if v else "dưới"
    return Q("f25", "Find the missing figure.", "Tìm hình còn thiếu.", let, [], ["So sánh hàng dưới với hàng trên: màu ở hàng dưới viết theo thứ tự NGƯỢC lại từ phải sang trái.", f"Phần tô màu cũng đổi: {VC[cols[2]]} từ nửa {ph(tops[2])} sang nửa {ph(not tops[2])}, {VC[cols[1]]} từ nửa {ph(tops[1])} sang nửa {ph(not tops[1])}.", f"Vậy hình còn thiếu có màu {VC[c]}, phần tô chuyển từ nửa {ph(tops[0])} sang nửa {ph(t)}: hình {let}."], svg(390, 168, b, 400), fig=True)


def g_union(rows):
    S = lambda s: frozenset(i for i, c in enumerate(s) if c == "#")
    rows = [(S(a), S(b)) for a, b in rows]
    assert not any(a & b for a, b in rows)
    A, B = rows[2]
    ok, al = A | B, frozenset(range(9))
    pick, let = pick_fig(ok, [al - ok, A, ok - {min(B)}, ok ^ {max(A), min(al - ok)}, ok | {max(al - ok)}], str(sorted(ok)))
    g = lambda ox, oy, s, z=20: "".join(R(ox + (i % 3) * z, oy + i // 3 * z, z, z, BLUE if i in s else "none", .85, 1.3) for i in range(9))
    b = ""
    for r, (a, c) in enumerate(rows):
        y = 8 + r * 70
        b += g(70, y, a) + g(160, y, c) + (g(250, y, a | c) if r < 2 else T(280, y + 42, "?", 34, bold=True))
    b += "".join(T(12 + k * 80, 250, letters(k), 16, bold=True) + g(24 + k * 80, 228, s, 16) for k, s in enumerate(pick))
    return Q("f25", "Look at each row. Which figure should replace the question mark?", "Nhìn từng hàng. Hình nào thay cho dấu hỏi?", let, [], ["Trong mỗi hàng, chồng hình thứ nhất lên hình thứ hai thì được hình thứ ba: ô nào tô ở một trong hai hình thì cũng tô ở hình thứ ba.", f"Hàng cuối: hình thứ nhất có {len(A)} ô, hình thứ hai có {len(B)} ô, không trùng ô nào, nên hình thứ ba có {len(A)} + {len(B)} = {len(ok)} ô.", f"Đáp án là hình {let}. Kiểm tra lại từng ô trước khi chọn."], svg(410, 286, b, 420), fig=True)


def _dot(x, y, r, a):
    t = math.radians(45 * a)
    return C(x, y, r) + C(x + (r + 4) * math.sin(t), y - (r + 4) * math.cos(t), 4, RED, w=1)


def g_dot_seq(start, step):
    s = [(start + step * i) % 8 for i in range(9)]
    pick, let = pick_fig(s[8], [(s[8] + k) % 8 for k in (4, 1, 7, 2, 6)], (start, step))
    b = _grid3(lambda x, y, r, c: _dot(x, y, 15, s[r * 3 + c])) + _opts(pick, lambda x, y, q: _dot(x, y, 15, q))
    w = f"{abs(step)} nấc {'theo' if step > 0 else 'ngược'} chiều kim đồng hồ"
    return Q("f03", "Read the figures from left to right, row by row. What should replace the question mark?", "Đọc các hình từ trái sang phải, hết hàng này đến hàng khác. Hình nào thay cho dấu hỏi?", let, [], ["Chỉ nhìn chấm đỏ. Chia vòng tròn thành 8 nấc bằng nhau.", f"Mỗi lần sang hình tiếp theo, chấm đỏ đi {w}. Hết một hàng thì đi tiếp ở đầu hàng sau.", f"Từ hình ngay trước dấu hỏi, cho chấm đỏ đi thêm {w} thì được hình {let}."], svg(390, 264, b, 400), fig=True)


def g_dots_rule(rows):
    """Mỗi ô có (đen, trắng). Quy luật: trắng cộng lại, đen lấy hiệu."""
    f = lambda a, b: (a[0] - b[0], a[1] + b[1])
    ok = f(*rows[2])
    a, b_ = rows[2]
    pick, let = pick_fig(ok, [(a[0] + b_[0], ok[1]), (ok[0], abs(a[1] - b_[1])), (ok[1], ok[0]), (ok[0] + 1, ok[1]), (ok[0], ok[1] + 1)], rows)
    pos = [(-13, -13), (13, -13), (0, 0), (-13, 13), (13, 13), (0, -15), (0, 15), (-15, 0), (15, 0)]

    def box(x, y, c, z=52):
        n = c[0] + c[1]
        assert n <= 9
        return R(x - z / 2, y - z / 2, z, z, "#fff", 1, 1.5, DARK) + "".join(C(x + pos[i][0], y + pos[i][1], 4.4, DARK if i < c[0] else "#fff", DARK, 1.6) for i in range(n))
    b = ""
    for r, (p, q) in enumerate(rows):
        y = 36 + r * 62
        b += box(80, y, p) + box(160, y, q) + (box(240, y, f(p, q)) if r < 2 else T(240, y + 12, "?", 32, bold=True))
    b += _opts(pick, lambda x, y, q: box(x + 6, y, q), y=234, w=78)
    return Q("f25", "Count the black dots and the white dots in each row. Find the missing figure.", "Đếm số chấm đen và số chấm trắng trong từng hàng. Tìm hình còn thiếu.", let, [], ["Đếm riêng chấm đen và chấm trắng, đừng đếm gộp."] + [f"Hàng {i + 1}: đen {p[0]}, {q[0]}, {p[0] - q[0]}; trắng {p[1]}, {q[1]}, {p[1] + q[1]}." for i, (p, q) in enumerate(rows[:2])] + ["Quy luật: chấm đen lấy hình 1 TRỪ hình 2, chấm trắng lấy hình 1 CỘNG hình 2.", f"Hàng 3: đen {a[0]} − {b_[0]} = {ok[0]}; trắng {a[1]} + {b_[1]} = {ok[1]}. Đó là hình {let}."], svg(400, 268, b, 420), fig=True)


def g_stack(shapes):
    """Bốn hình xếp dọc; mỗi lần hình dưới cùng chuyển lên trên cùng."""
    n = len(shapes)
    s = [tuple(shapes[(j - i) % n] for j in range(n)) for i in range(4)]
    ok = s[3]
    pick, let = pick_fig(ok, [s[0], s[1], (ok[0], ok[2], ok[1], ok[3]), (ok[1], ok[0], ok[2], ok[3]), ok[::-1]], shapes)
    col = {"triangle": "#b91c1c", "square": "#a855f7", "circle": "#ef4444", "diamond": "#22c55e"}
    dr = lambda x, y, p: "".join(G._shape(x, y + j * 25, k, 10, col[k]) for j, k in enumerate(p))
    b = "".join(dr(70 + i * 70, 24, s[i]) for i in range(3)) + T(290, 74, "?", 34, bold=True) + "".join(T(20 + k * 74, 176, letters(k), 16, bold=True) + dr(48 + k * 74, 134, p) for k, p in enumerate(pick))
    return Q("f25", "The first three figures follow a pattern. Which figure comes next?", "Ba hình đầu theo một quy luật. Hình tiếp theo là hình nào?", let, [], ["Mỗi lần, hình ở DƯỚI CÙNG được chuyển lên TRÊN CÙNG, ba hình còn lại tụt xuống một bậc.", f"Hình thứ ba, đọc từ trên xuống: {', '.join(G.VS[k] for k in s[2])}.", f"Chuyển {G.VS[s[2][3]]} lên trên cùng: {', '.join(G.VS[k] for k in ok)}.", f"Đó là hình {let}."], svg(390, 230, b, 400), fig=True)


def g_who_bar(names, vals, conds, ask, sol):
    res = {dict(zip(p, vals))[ask] for p in itertools.permutations(names) if all(c[2](dict(zip(p, vals))) for c in conds)}
    assert len(res) == 1, res
    a = res.pop()
    b = "".join(L(20 + i * 30, 10, 20 + i * 30, 16 + len(vals) * 24, 1) + T(20 + i * 30, 32 + len(vals) * 24, i * 10, 11) for i in range(11)) + "".join(R(20, 16 + i * 24, v * 3, 15, BLUE, .8, 1.5) for i, v in enumerate(vals))
    return Q("f26", f"The bar graph shows the Maths scores of {', '.join(names[:-1])} and {names[-1]}, but the names are missing. {' '.join(c[0] for c in conds)} What is {ask}'s score?", f"Biểu đồ cho biết điểm Toán của {len(names)} bạn nhưng thiếu tên. {' '.join(c[1] for c in conds)} {ask} được mấy điểm?", a, sorted({v for v in vals if v != a}), sol(a), svg(345, 40 + len(vals) * 24, b, 400))


def g_line2(st, sol):
    names = list(st)
    res = set()
    for q in itertools.permutations(range(1, 6)):
        p = dict(zip(names, q))
        if sum(not f(p) for _, _, f in st.values()) == 1:
            res.add(next(n for n in names if p[n] == 3))
    assert len(res) == 1, res
    a = res.pop()
    return Q("f26", "Five friends stand in a line, one behind another. " + " ".join(f'{n} says: "{e}"' for n, (e, _, _) in st.items()) + " Exactly one of them is wrong. Who is in the middle of the line?", "Năm bạn đứng thành một hàng dọc. " + " ".join(f"{n}: {v}" for n, (_, v, _) in st.items()) + " Chỉ có đúng một bạn nói sai. Ai đứng chính giữa hàng?", a, [n for n in names if n != a], sol(a))


def g_medals(names, rows, sol):
    """Mỗi bạn nói 3 số, đúng một số; ba số thật khác nhau."""
    cand = [{r[i] for r in rows} | {-1 - i} for i in range(3)]
    s = [v for v in itertools.product(*cand) if len(set(v)) == 3 and all(sum(x == y for x, y in zip(v, r)) == 1 for r in rows)]
    assert len(s) == 1 and min(s[0]) > 0, s
    v = s[0]
    t = sum(v)
    return Q("f26", "Four players talk about the medals of their team. " + " ".join(f'{n} says: "We have {r[0]} gold, {r[1]} silver and {r[2]} bronze medals."' for n, r in zip(names, rows)) + " Each of them is correct about exactly ONE number. The numbers of gold, silver and bronze medals are all different. How many medals does the team have altogether?",
             "Bốn bạn nói về huy chương của đội. " + " ".join(f"{n}: {r[0]} vàng, {r[1]} bạc, {r[2]} đồng." for n, r in zip(names, rows)) + " Mỗi bạn chỉ nói đúng MỘT số. Số huy chương vàng, bạc, đồng khác nhau. Đội có tất cả bao nhiêu huy chương?", t, [sum(r) for r in rows] + [t + 1, t - 1], sol(v, t))


# ================================================================== BÀI 6
def g_age_child(s, k):
    c = s // (k + 1)
    assert c * (k + 1) == s
    return Q("f13", f"The total age of Mai and her father is {s}. Her father is {k} times as old as Mai. How old is Mai?", f"Tổng tuổi Mai và bố là {s}. Tuổi bố gấp {k} lần tuổi Mai. Mai mấy tuổi?", c, [c * k, s // k, c + 1, c - 1, c + 2], [f"Tuổi Mai là 1 phần, tuổi bố là {k} phần, tất cả {k + 1} phần.", f"1 phần: {s} : {k + 1} = {c}. Mai {c} tuổi.", f"Thử lại: bố {c * k} tuổi, {c} + {c * k} = {s}. Đúng.", f"Dễ sai: chia cho {k} thay vì {k + 1}."])


def g_ratio_big(t, k, big, small, box, vb, vs):
    s = t // (k + 1)
    assert s * (k + 1) == t
    a = s * k
    return Q("f13", f"There are {t} {big} and {small} in {box}. The number of {big} is {k} times the number of {small}. How many {big} are there?", f"Có {t} {vb} và {vs}. Số {vb} gấp {k} lần số {vs}. Có bao nhiêu {vb}?", a, [s, t // k, a - s, a + k, a - 2], [f"Số {vs} là 1 phần, số {vb} là {k} phần, tất cả {k + 1} phần.", f"1 phần: {t} : {k + 1} = {s}.", f"Số {vb}: {s} × {k} = {a}.", f"Dễ sai: chọn {s}, đó là số {vs}."])


def g_piles(n, k, th):
    s = n // (k + 1)
    assert s * (k + 1) == n
    b = s * k
    return Q("f13", f"{n} identical boxes are stacked into two piles. The taller pile is {k} times as high as the shorter pile. Each box is {th} cm high. Find the height of the taller pile.", f"Xếp {n} hộp giống nhau thành hai chồng, chồng cao gấp {k} lần chồng thấp. Mỗi hộp cao {th} cm. Chồng cao hơn cao bao nhiêu?", b * th, [s * th, n * th, b, b * th + th, b * th - th],
             [f"Chồng thấp là 1 phần, chồng cao là {k} phần, tất cả {k + 1} phần.", f"1 phần: {n} : {k + 1} = {s} hộp. Chồng cao có {s} × {k} = {b} hộp.", f"Chiều cao: {b} × {th} = {b * th} cm.", f"Dễ sai: dừng ở {b}, đó là số hộp chứ chưa phải chiều cao."], unit="cm")


def g_join_small(t, add, k):
    b = (t + add) // (k + 1)
    g = b * k
    assert b * (k + 1) == t + add and b > add and g + b - add == t
    return Q("f13", f"A club has {t} members at first. After {add} boys join the club, the number of girls is {k} times the number of boys. How many girls are there at first?", f"Lúc đầu câu lạc bộ có {t} bạn. Thêm {add} bạn nam thì số nữ gấp {k} lần số nam. Lúc đầu có bao nhiêu bạn nữ?", g, [b, b - add, g - add, g + add, g + 1],
             [f"Lúc sau có {t} + {add} = {t + add} bạn.", f"Lúc sau số nam là 1 phần, số nữ là {k} phần: {t + add} : {k + 1} = {b} bạn nam.", f"Số nữ: {b} × {k} = {g}.", f"Chỉ có bạn nam vào thêm nên số nữ lúc đầu cũng là {g}.", f"Dễ sai: trừ đi {add}. Số nữ không thay đổi nên không phải trừ."])


def g_take_small(t, eat, k):
    s = (t - eat) // (k + 1)
    assert s * (k + 1) == t - eat
    a = s + eat
    return Q("f13", f"A box has {t} chocolates: milk chocolates and dark chocolates. After Tom eats {eat} dark chocolates, the number of milk chocolates is {k} times the number of dark chocolates. How many dark chocolates are there at first?", f"Hộp có {t} viên sô cô la sữa và sô cô la đen. Tom ăn {eat} viên đen thì số viên sữa gấp {k} lần số viên đen. Lúc đầu có bao nhiêu viên đen?", a, [s, s * k, t // (k + 1), a + 1, a - 1],
             [f"Số viên còn lại: {t} − {eat} = {t - eat}.", f"Lúc sau số viên đen là 1 phần, số viên sữa là {k} phần: {t - eat} : {k + 1} = {s} viên đen.", f"Lúc đầu có thêm {eat} viên đen Tom đã ăn: {s} + {eat} = {a}.", f"Dễ sai: chọn {s}, đó là số viên đen LÚC SAU."])


def g_take_big(t, out, k):
    s = (t - out) // (k + 1)
    assert s * (k + 1) == t - out
    return Q("f13", f"A pirate has a box of {t} gold rings and silver rings. After he sells {out} gold rings, the number of gold rings is {k} times the number of silver rings. How many silver rings are there in the box?", f"Tên cướp biển có hộp {t} chiếc nhẫn vàng và nhẫn bạc. Bán đi {out} nhẫn vàng thì số nhẫn vàng gấp {k} lần số nhẫn bạc. Có bao nhiêu nhẫn bạc?", s, [s * k, s + out, (t - out) // k, s + 1, s - 1],
             [f"Số nhẫn còn lại: {t} − {out} = {t - out}.", f"Nhẫn bạc là 1 phần, nhẫn vàng là {k} phần, tất cả {k + 1} phần.", f"Nhẫn bạc: {t - out} : {k + 1} = {s} chiếc. Số nhẫn bạc không thay đổi.", f"Thử lại: nhẫn vàng còn {s * k}, và {s * k} + {s} = {t - out}. Đúng."])


def g_vox(vox, kind, side=1, unit="cm"):
    """kind: 'all' đếm cả đáy; 'ground' trừ mặt chạm đất; 'area' tính diện tích trừ mặt đáy; 'green' trừ mặt trước và mặt sau."""
    f = vox_faces(vox)
    n = len(vox)
    F_, S_, T_ = f["trước"], f["phải"], f["trên"]
    ground = sum(z == 0 for _, _, z in vox)
    tot = 2 * (F_ + S_ + T_)
    base = [f"Mặt nhìn về phía trước: {F_}, phía sau cũng {F_}.", f"Mặt nhìn về bên phải: {S_}, bên trái cũng {S_}. Nhớ đếm cả các mặt nằm trong khe, kể cả mặt bị che khuất trong hình.", f"Mặt nhìn lên trên: {T_}, nhìn xuống dưới cũng {T_}."]
    if kind == "all":
        return Q("f22", f"{n} cubes are glued together to make the solid below. The whole surface of the solid, including the bottom, is painted. How many cube faces are painted?", f"Dán {n} khối lập phương thành hình dưới đây rồi sơn hết mặt ngoài, kể cả mặt đáy. Có bao nhiêu mặt vuông nhỏ được sơn?", tot, [tot - ground, tot - 2, tot + 2, 6 * n, F_ + S_ + T_], base + [f"Tất cả: ({F_} + {S_} + {T_}) × 2 = {tot} mặt."], vox_svg(vox))
    if kind == "ground":
        a = tot - ground
        return Q("f22", f"{n} cubes are glued together to make the gate below. All the faces are painted, except for the faces that touch the ground. How many square faces are painted?", f"Dán {n} khối lập phương thành cái cổng. Sơn tất cả các mặt, trừ các mặt chạm đất. Có bao nhiêu mặt vuông nhỏ được sơn?", a, [tot, a - (T_ - ground) if T_ != ground else a - 2, a + 2, a - 2, 6 * n],
                 base + [f"Nếu sơn hết: ({F_} + {S_} + {T_}) × 2 = {tot} mặt.", f"Có {ground} khối đứng trên mặt đất, nên bớt {ground} mặt: {tot} − {ground} = {a} mặt.", "Dễ sai: bỏ luôn cả các mặt dưới của phần nằm trên cao. Những mặt đó không chạm đất nên vẫn được sơn."], vox_svg(vox))
    if kind == "green":
        a = 2 * (S_ + T_)
        return Q("f22", f"{n} identical cubes are glued together as shown below. All the faces at the front and at the back are painted red. All the other outside faces, including the bottom, are painted green. How many small square faces are green?", f"Dán {n} khối lập phương như hình. Mọi mặt phía trước và phía sau sơn đỏ, các mặt ngoài còn lại (kể cả đáy) sơn xanh lá. Có bao nhiêu mặt vuông nhỏ màu xanh lá?", a, [tot, 2 * F_, a - T_, S_ + T_, a - 4],
                 ["Không tính mặt trước và mặt sau vì đã sơn đỏ.", *base[1:], f"Tất cả: ({S_} + {T_}) × 2 = {a} mặt.", "Dễ sai: quên các mặt bên nằm giữa hai cột cao thấp khác nhau."], vox_svg(vox))
    k, sq = tot - ground, side * side
    assert T_ == ground
    return Q("f22", f"A worker uses {n} cubes of side {side} {unit} to build the letter T below. All the outside surfaces are painted, except for the bottom. Find the total painted area.", f"Xếp {n} khối lập phương cạnh {side} {unit} thành chữ T. Sơn tất cả mặt ngoài, trừ mặt đáy. Tính diện tích được sơn.", k * sq, [tot * sq, k, k * side, (k - T_) * sq, k * sq + 2 * sq],
             base[:2] + [f"Mặt nhìn lên trên: {T_}. Mặt đáy không sơn.", f"Số mặt được sơn: {F_} × 2 + {S_} × 2 + {T_} = {k} mặt.", f"Mỗi mặt: {side} × {side} = {sq} {unit}².", f"Diện tích: {k} × {sq} = {k * sq} {unit}²."], vox_svg(vox), unit=f"{unit}²")


# ================================================================== BÀI 7
def g_pool(a, b_):
    k = 130 / a
    b = R(14, 12, 130, 130, "#86efac", .8) + R(14 + (130 - b_ * k) / 2, 12 + (130 - b_ * k) / 2, b_ * k, b_ * k, "#38bdf8", .9)
    r = a * a - b_ * b_
    return Q("f21", f"A square playground has side {a} m. Inside it, there is a square sandpit with side {b_} m. Find the area of the rest of the playground.", f"Sân chơi hình vuông cạnh {a} m, bên trong có hố cát hình vuông cạnh {b_} m. Tính diện tích phần sân còn lại.", r, [(a - b_) ** 2, a * a, b_ * b_, r + 2, (a - b_) * 4],
             [f"Diện tích cả sân: {a} × {a} = {a * a} m².", f"Diện tích hố cát: {b_} × {b_} = {b_ * b_} m².", f"Phần còn lại: {a * a} − {b_ * b_} = {r} m².", f"Dễ sai: lấy {a} − {b_} = {a - b_} rồi nhân {a - b_} × {a - b_}. Phải trừ hai DIỆN TÍCH."], svg(160, 154, b, 180), unit="m²")


def g_grid_side(w, h, polys, holes, side, sol, what, vi):
    ar = lambda ps: sum(F.area2(p) for p in ps)
    n2 = ar(polys) - ar(holes)
    assert n2 % 2 == 0
    n, sq, s = n2 // 2, side * side, 24
    b = "".join(L(10 + i * s, 10, 10 + i * s, 10 + h * s, 1) for i in range(w + 1)) + "".join(L(10, 10 + i * s, 10 + w * s, 10 + i * s, 1) for i in range(h + 1))
    b += "".join(P([(10 + x * s, 10 + y * s) for x, y in p], op=.6, sw=2.5) for p in polys) + "".join(P([(10 + x * s, 10 + y * s) for x, y in p], "#fff", 1, 2) for p in holes)
    a = n * sq
    return Q("f21", f"Wendy paints {what} on a grid as shown below. Each cell of the grid is a square of side {side} cm. Find the painted area.", f"Wendy tô {vi} trên lưới ô vuông, mỗi ô có cạnh {side} cm. Tính diện tích phần được tô.", a, ([n, a + sq, a - sq, n * side, a + 2 * sq] if side > 1 else [a + ar(holes) // 2 or a + 1, a + 1, a - 1, a + 2, a - 2]),
             sol(n) + ([f"Mỗi ô: {side} × {side} = {sq} cm².", f"Diện tích: {n} × {sq} = {a} cm²."] if side > 1 else [f"Mỗi ô là 1 cm² nên diện tích là {a} cm²."]), svg(20 + w * s, 20 + h * s, b, 260), unit="cm²")


def g_word(ls, given, side):
    """ls = {chữ: hàng ô}; cho chu vi chữ given; hỏi tổng diện tích."""
    cells = {k: {(r, c) for r, row in enumerate(v) for c, ch in enumerate(row) if ch == "#"} for k, v in ls.items()}
    edge = lambda S: sum((r + a, c + b) not in S for r, c in S for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    e = edge(cells[given])
    n, b, ox = sum(map(len, cells.values())), "", 12
    for i, (k, S) in enumerate(cells.items()):
        b += "".join(R(ox + c * 24, 12 + r * 24, 24, 24, ("#fde047", "#fca5a5", "#86efac")[i], .8, 1.4) for r, c in sorted(S))
        ox += 24 * len(ls[k][0]) + 24
    a = n * side * side
    return Q("f21", f"Ella paints the letters {', '.join(ls)} on a grid of identical squares as shown below. The perimeter of the letter {given} is {e * side} cm. Find the total painted area.", f"Ella tô các chữ {', '.join(ls)} trên lưới ô vuông bằng nhau. Chu vi chữ {given} là {e * side} cm. Tính tổng diện tích được tô.", a, [len(cells[given]) * side * side, n * side, a + side * side, a - side * side, n * side * side * 2],
             [f"Đếm số cạnh ô vuông ở viền ngoài chữ {given}: {e} cạnh.", f"Cạnh mỗi ô: {e * side} : {e} = {side} cm. Mỗi ô có diện tích {side} × {side} = {side * side} cm².", "Đếm số ô: " + "; ".join(f"chữ {k} có {len(S)} ô" for k, S in cells.items()) + f". Tất cả {n} ô.", f"Diện tích: {n} × {side * side} = {a} cm².", f"Dễ sai: chỉ tính chữ {given}."], svg(ox - 12, 24 + 24 * len(ls[given]), b, 300), unit="cm²")


def g_mix_sq(u):
    q = G.g_mix(u)
    a = 24 * u * u
    return re_(q, en=f"Oscar puts 2 identical small rectangles and 4 identical squares together to make the big rectangle below. The perimeter of one square is {8 * u} cm. Find the area of the big rectangle.", vi=f"Oscar ghép 2 hình chữ nhật nhỏ giống nhau và 4 hình vuông giống nhau thành hình chữ nhật lớn. Chu vi một hình vuông là {8 * u} cm. Tính diện tích hình lớn.", wrong=[16 * u * u, 20 * u * u, a + 4 * u * u, 6 * u * 3 * u, a // 2],
               sol=[f"Cạnh hình vuông: {8 * u} : 4 = {2 * u} cm.", f"Chiều dài hình lớn bằng 3 cạnh hình vuông (nhìn hàng trên): {2 * u} × 3 = {6 * u} cm.", f"Chiều rộng hình lớn bằng 2 cạnh hình vuông (nhìn cột bên phải): {2 * u} × 2 = {4 * u} cm.", f"Diện tích: {6 * u} × {4 * u} = {a} cm²."])


def g_cshape(H, top, ti, bi, bot, t1, gap):
    sp = top - ti
    assert bot - bi == sp and t1 + gap < H
    pts = [(0, 0), (top, 0), (top, t1), (sp, t1), (sp, t1 + gap), (bot, t1 + gap), (bot, H), (0, H)]
    p = sum(abs(x1 - x2) + abs(y1 - y2) for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
    assert p == top + ti + bi + bot + 2 * H
    k = 150 / max(bot, top)
    X, Y = lambda x: 56 + x * k, lambda y: 26 + y * k
    b = P([(X(x), Y(y)) for x, y in pts]) + T(X(top / 2), 20, f"{top} cm", 13) + T(48, Y(H / 2) + 4, f"{H} cm", 13, "end") + T(X(sp + ti / 2), Y(t1) + 16, f"{ti} cm", 13) + T(X(sp + bi / 2), Y(t1 + gap) - 6, f"{bi} cm", 13) + T(X(bot / 2), Y(H) + 18, f"{bot} cm", 13)
    return Q("f21", "All the corners of the figure below are right angles. Find the perimeter of the figure.", "Mọi góc của hình đều là góc vuông. Tính chu vi của hình.", p, [2 * (max(top, bot) + H), top + ti + bi + bot + H, p + 2, p - 4, top * H],
             [f"Cộng các đoạn nằm ngang: {top} + {ti} + {bi} + {bot} = {top + ti + bi + bot} cm.", f"Các đoạn đứng ở phía bên phải (ba đoạn) ghép lại vừa bằng cạnh bên trái: {H} cm.", f"Tất cả đoạn đứng: {H} × 2 = {2 * H} cm.", f"Chu vi: {top + ti + bi + bot} + {2 * H} = {p} cm.", "Dễ sai: chỉ cộng các số ghi trên hình mà quên các đoạn đứng bên phải."], svg(220, 50 + H * k, b, 250), unit="cm")


def g_three_equal(s):
    A, p, k = 3 * s * s, 8 * s, 70
    b = R(12, 12, k, k, "#fdba74", .8) + R(12 + k, 12, 2 * k, k / 2, "#86efac", .8) + R(12 + k, 12 + k / 2, 2 * k, k / 2, "#93c5fd", .8) + T(12 + k / 2, 18 + k / 2, "An", 15) + T(12 + 2 * k, 18 + k / 4, "Binh", 14) + T(12 + 2 * k, 18 + 3 * k / 4, "Chi", 14)
    return Q("f21", f"A farmer divides a rectangular field into 3 parts with the same area, as shown below. An's part is a square. Binh's part and Chi's part are identical rectangles. The area of the whole field is {A} m². Find the perimeter of the whole field.", f"Bác nông dân chia thửa ruộng hình chữ nhật thành 3 phần có diện tích bằng nhau. Phần của An là hình vuông, phần của Bình và Chi là hai hình chữ nhật giống nhau. Cả thửa ruộng rộng {A} m². Tính chu vi thửa ruộng.", p, [4 * s, 6 * s, p + s, p - s, 10 * s],
             [f"Diện tích mỗi phần: {A} : 3 = {s * s} m².", f"Phần của An là hình vuông: {s} × {s} = {s * s}, nên cạnh là {s} m. Đó cũng là chiều rộng thửa ruộng.", f"Chiều dài cả thửa ruộng: {A} : {s} = {3 * s} m.", f"Chu vi: ({3 * s} + {s}) × 2 = {p} m."], svg(24 + 3 * k, 24 + k, b, 280), unit="m")


def g_towels(k, w):
    """2 nhóm, mỗi nhóm k mảnh đứng và 1 mảnh nằm; dài = k rộng. Hình lớn 2k x (k + 1)."""
    p, a, s = 2 * (2 * k + k + 1) * w, 2 * (k + 1) * w, 18
    b = "".join(R(12 + i * s, 12, s, k * s, "#fde047", .7) for i in range(k)) + R(12, 12 + k * s, k * s, s, "#fde047", .7) + R(12 + k * s, 12, k * s, s, "#fde047", .7) + "".join(R(12 + (k + i) * s, 12 + s, s, k * s, "#fde047", .7) for i in range(k))
    n = 2 * k + 2
    return Q("f21", f"A big rectangular carpet with perimeter {p} cm is made of {n} identical rectangular pieces as shown below. Find the perimeter of each piece.", f"Tấm thảm hình chữ nhật có chu vi {p} cm, ghép từ {n} mảnh chữ nhật giống nhau. Tính chu vi mỗi mảnh.", a, [p // n, a + 2 * w, a - 2 * w, k * w * w, p // 2],
             [f"Coi chiều rộng một mảnh là 1 phần. {k} mảnh đứng cạnh nhau rộng bằng một mảnh nằm ngang, nên chiều dài một mảnh là {k} phần.", f"Tấm thảm dài {k} + {k} = {2 * k} phần, rộng {k} + 1 = {k + 1} phần.", f"Chu vi tấm thảm: ({2 * k} + {k + 1}) × 2 = {2 * (3 * k + 1)} phần. Một phần: {p} : {2 * (3 * k + 1)} = {w} cm.", f"Chu vi một mảnh: ({k} + 1) × 2 = {2 * (k + 1)} phần, là {2 * (k + 1)} × {w} = {a} cm.", f"Dễ sai: lấy {p} chia cho {n}. Các cạnh bên trong cũng thuộc chu vi của từng mảnh."], svg(24 + 2 * k * s, 24 + (k + 1) * s, b, 240), unit="cm")


# ================================================================== BÀI 8
def g_card2(ds, name):
    xs = sorted({10 * a + b for a, b in itertools.permutations(ds, 2) if a and b % 2})
    odd = [d for d in ds if d % 2]
    b = "".join(R(10 + i * 50, 8, 42, 52, SHADE, .25) + T(31 + i * 50, 44, d, 27, bold=True) for i, d in enumerate(ds))
    n = len(xs)
    sol = ["Số lẻ nên hàng đơn vị phải là thẻ lẻ: " + ", ".join(map(str, odd)) + ".", "Mỗi thẻ chỉ dùng một lần" + (", và hàng chục không được là 0." if 0 in ds else ".")]
    sol += [f"Hàng đơn vị là {u}: {', '.join(str(x) for x in xs if x % 10 == u)}." for u in odd] + [f"Tất cả: {len(odd)} × {n // len(odd)} = {n} số."]
    return Q("f16", f"{name} has {len(ds)} number cards as shown below. {name} puts 2 of them together to make a 2-digit odd number. How many different odd numbers can {name} make?", f"{name} có {len(ds)} thẻ số. {name} ghép 2 thẻ thành số lẻ có 2 chữ số. Có thể được bao nhiêu số lẻ khác nhau?", n, [len(ds) * len(odd), n + 2, n - 1, n + 4, len(odd) * 2], sol, svg(10 + len(ds) * 50, 68, b, 280))


def g_cakes(each, k, first):
    a = first + (k - 1) * each
    return G.Tm(f"Clara makes paper lanterns one after another. Each lantern takes {each} minutes. She finishes the 1st lantern at {hm(first)}. What time does she finish the {nth(k)} lantern?", f"Clara làm lần lượt từng chiếc đèn giấy, mỗi chiếc {each} phút. Bạn làm xong chiếc thứ 1 lúc {hm(first)}. Bạn làm xong chiếc thứ {k} lúc mấy giờ?", a, [a + each, a - each, a + 10, a - 10, a + 5],
                [f"Chiếc thứ 1 đã xong lúc {hm(first)}, nên chỉ làm thêm {k} − 1 = {k - 1} chiếc.", f"{k - 1} × {each} = {(k - 1) * each} phút" + (f", là {gio((k - 1) * each)}." if (k - 1) * each >= 60 else "."), f"{luc(first)} thêm {gio((k - 1) * each)} là {luc(a)}.", f"Dễ sai: tính {k} chiếc, bị thừa một chiếc."])


def g_getup(prep, trip, arr):
    a = arr - trip - prep
    pick, let = pick_fig(a, [arr - trip, a - 60, a + 15, a - 10, a + 60], (prep, trip, arr))
    b = "".join(T(12 + i * 92, 50, letters(i), 16, bold=True) + clock(58 + i * 92, 50, 36, m) for i, m in enumerate(pick))
    return Q("f27", f"Every morning, Leo needs {prep} minutes to get ready and {trip} minutes to go to school. He arrives at school at {hm(arr)}. Which clock shows the time when Leo gets up?", f"Mỗi sáng Leo cần {prep} phút chuẩn bị và {trip} phút đi đến trường. Bạn đến trường lúc {hm(arr)}. Đồng hồ nào chỉ giờ Leo thức dậy?", let, [],
             [f"Từ lúc dậy đến lúc tới trường: {prep} + {trip} = {prep + trip} phút" + (f", là {gio(prep + trip)}." if prep + trip >= 60 else "."), f"Đếm lùi: {luc(arr)} bớt {gio(prep + trip)} là {luc(a)}.", f"Đồng hồ chỉ {luc(a)}: kim ngắn chỉ giờ, kim dài màu đỏ chỉ phút. Đó là đồng hồ {let}.", "Dễ sai: chỉ bớt thời gian đi đường mà quên thời gian chuẩn bị."], svg(470, 100, b, 500), fig=True)


# ================================================================== BỘ ĐỀ
COIN = ("Sam has {n} coins in his pocket: ${lo} coins and ${hi} coins. He has ${total} in total. How many ${hi} coins does he have?", "Sam có {n} đồng xu loại {lo} đô la và {hi} đô la, tất cả {total} đô la. Sam có mấy đồng {hi} đô la?")
COINLO = ("Rita saves {n} coins: ${lo} coins and ${hi} coins. She has ${total} in total. How many ${lo} coins does she have?", "Rita để dành {n} đồng xu loại {lo} đô la và {hi} đô la, tất cả {total} đô la. Rita có mấy đồng {lo} đô la?")
CAPS = ("A shop sells every cap for ${lo} and every bag for ${hi}. In one day, it sells {n} items and gets ${total}. How many bags does it sell?", "Cửa hàng bán mũ {lo} đô la một cái, túi {hi} đô la một cái. Một ngày bán {n} món được {total} đô la. Bán được mấy cái túi?")
DESK = ("A shop sells every lamp for ${lo} and every desk for ${hi}. It sells {n} items and gets ${total}. How many desks does it sell?", "Cửa hàng bán đèn {lo} đô la một cái, bàn {hi} đô la một cái. Bán {n} món được {total} đô la. Bán được mấy cái bàn?")
V = lambda *xs: [((x, 0), (x, 1)) for x in xs]
Hz = lambda *ys: [((0, y), (1, y)) for y in ys]


def lines_sol(v, h):
    s = []
    if v:
        s.append(f"{v} đường cắt dọc mở ra thành {2 * v} đường dọc, chia tờ giấy thành {2 * v + 1} cột.")
    if h:
        s.append(f"{h} đường cắt ngang mở ra thành {2 * h} đường ngang, chia tờ giấy thành {2 * h + 1} hàng.")
    return lambda n: s + [f"Tất cả: {2 * v + 1} × {2 * h + 1} = {n} mảnh." if v and h else f"Tất cả {n} mảnh."]


fam = F.g_avg3(27, 22, "Nora", "her mother", "her father")
fam = re_(fam, en="The average age of Nora, her mother and her father is 27. The average age of Nora and her mother is 22. How old is Nora's father?", vi="Trung bình tuổi của Nora, mẹ và bố là 27. Trung bình tuổi của Nora và mẹ là 22. Bố Nora bao nhiêu tuổi?",
          sol=["Đổi trung bình ra tổng. Tổng tuổi ba người: 27 × 3 = 81.", "Tổng tuổi Nora và mẹ: 22 × 2 = 44.", "Tuổi bố: 81 − 44 = 37.", "Dễ sai: lấy trung bình trừ trung bình. Phải đổi ra TỔNG trước."])
assert fam["ans"] == 37

shelf = G.g_order("Six things are on a shelf with 6 floors, one on each floor (the 1st floor is at the bottom): a robot, a drum, a train, a kite, a clock and a book.", "Sáu món đồ đặt trên kệ 6 tầng, mỗi tầng một món (tầng 1 ở dưới cùng): rô-bốt, trống, tàu hỏa, diều, đồng hồ, sách.", ["robot", "drum", "train", "kite", "clock", "book"],
    [("The drum is at the top or at the bottom of the shelf.", "Trống ở tầng trên cùng hoặc dưới cùng.", lambda p: p["drum"] in (1, 6)), ("The robot is 4 floors above the drum.", "Rô-bốt ở trên trống 4 tầng.", lambda p: p["robot"] == p["drum"] + 4),
     ("The train is 2 floors above the kite.", "Tàu hỏa ở trên diều 2 tầng.", lambda p: p["train"] == p["kite"] + 2), ("The clock is right below the kite.", "Đồng hồ ở ngay dưới diều.", lambda p: p["clock"] == p["kite"] - 1)], "book", (" On which floor is the book?", " Sách ở tầng mấy?"),
    lambda a: ["Kẻ 6 ô từ dưới lên, đánh số 1 đến 6. Rô-bốt ở trên trống nên trống không thể ở trên cùng. Vậy trống ở tầng 1, rô-bốt ở tầng 1 + 4 = 5.", "Còn các tầng 2, 3, 4, 6. Đồng hồ, diều, tàu hỏa: diều ngay trên đồng hồ, tàu hỏa trên diều 2 tầng.", "Thử diều ở tầng 2: đồng hồ phải ở tầng 1, đã có trống. Thử diều ở tầng 3: tàu hỏa phải ở tầng 5, đã có rô-bốt.", "Diều ở tầng 4: đồng hồ ở tầng 3, tàu hỏa ở tầng 6. Đúng hết.", f"Sách ở tầng còn lại: tầng {a}."])
cups = G.g_order("Five cups are in a row from left (cup 1) to right (cup 5). Each cup has one ball: white, black, orange, green or grey.", "Năm cái cốc xếp thành hàng từ trái (cốc 1) sang phải (cốc 5), mỗi cốc có một quả bóng: trắng, đen, cam, xanh lá hoặc xám.", ["white", "black", "orange", "green", "grey"],
    [("The black ball is in the 3rd cup to the right of the white ball.", "Bóng đen ở cốc thứ 3 tính về bên phải từ bóng trắng.", lambda p: p["black"] == p["white"] + 3), ("The orange ball is somewhere to the left of the white ball.", "Bóng cam ở đâu đó bên trái bóng trắng.", lambda p: p["orange"] < p["white"]),
     ("The grey ball is between the white ball and the green ball.", "Bóng xám ở giữa bóng trắng và bóng xanh lá.", lambda p: min(p["white"], p["green"]) < p["grey"] < max(p["white"], p["green"]))], "green", (" Which cup has the green ball?", " Bóng xanh lá ở cốc số mấy?"),
    lambda a: ["Bóng đen cách bóng trắng 3 cốc về bên phải: trắng ở cốc 1 và đen ở cốc 4, hoặc trắng ở cốc 2 và đen ở cốc 5.", "Bóng cam ở bên trái bóng trắng, nên trắng không thể ở cốc 1. Vậy trắng ở cốc 2, đen ở cốc 5, cam ở cốc 1.", "Còn cốc 3 và cốc 4 cho xám và xanh lá. Xám nằm giữa trắng (cốc 2) và xanh lá, nên xám ở cốc 3.", f"Bóng xanh lá ở cốc {a}."])
line = g_line2({"Kim": ("I am first.", "Mình đứng đầu hàng.", lambda p: p["Kim"] == 1), "Nick": ("I am right next to Kim.", "Mình đứng ngay cạnh Kim.", lambda p: abs(p["Nick"] - p["Kim"]) == 1), "Mai": ("I am second.", "Mình đứng thứ hai.", lambda p: p["Mai"] == 2),
                "Oli": ("There are exactly three people between Kim and me.", "Giữa Kim và mình có đúng ba người.", lambda p: abs(p["Oli"] - p["Kim"]) == 4), "Leo": ("There is exactly one person between Nick and me.", "Giữa Nick và mình có đúng một người.", lambda p: abs(p["Leo"] - p["Nick"]) == 2)},
    lambda a: ["Đánh số chỗ đứng từ 1 (đầu hàng) đến 5. Nếu Kim đứng đầu và Nick đứng cạnh Kim thì Nick ở chỗ 2. Nhưng Mai cũng nói mình ở chỗ 2.", "Vậy một trong ba bạn Kim, Nick, Mai nói sai. Oli và Leo nói đúng. Theo lời Oli, Kim và Oli đứng ở hai đầu hàng.",
               "Thử Kim nói sai: Kim ở chỗ 5, Oli ở chỗ 1, Mai ở chỗ 2, Nick cạnh Kim nên ở chỗ 4, Leo ở chỗ 3. Giữa Nick và Leo không có ai, nên Leo nói sai. Loại.", "Thử Nick nói sai: Kim 1, Oli 5, Mai 2. Nick và Leo ở chỗ 3 và 4, giữa hai bạn không có ai. Loại.",
               "Thử Mai nói sai: Kim 1, Oli 5, Nick 2, Leo ở chỗ 4 (cách Nick một người), Mai ở chỗ 3. Đúng hết.", f"Đứng chính giữa là {a}."])
who = g_who_bar(["Anna", "Ben", "Cara", "Dan", "Eve", "Finn"], [30, 80, 50, 90, 50, 60],
    [("Ben and Dan have the same score.", "Ben và Dan bằng điểm nhau.", lambda p: p["Ben"] == p["Dan"]), ("Eve's score is 50 more than Anna's score.", "Eve hơn Anna 50 điểm.", lambda p: p["Eve"] == p["Anna"] + 50), ("Cara's score is 40 more than Ben's score.", "Cara hơn Ben 40 điểm.", lambda p: p["Cara"] == p["Ben"] + 40)], "Finn",
    lambda a: ["Đọc các cột: 30, 80, 50, 90, 50, 60.", "Chỉ có hai cột bằng nhau là 50 và 50, nên Ben và Dan cùng được 50 điểm.", "Cara hơn Ben 40 điểm: 50 + 40 = 90.", "Eve hơn Anna 50 điểm: còn 30, 80, 60, chỉ có 80 − 30 = 50. Eve 80, Anna 30.", f"Còn lại {a} là điểm của Finn."])
assign = G.g_assign(["Alba", "Bruno", "Cleo", "Dora", "Eli"], [90, 54, 70, 31, 40], [("Alba's number is greater than Bruno's number.", "Số của Alba lớn hơn số của Bruno.", lambda p: p["Alba"] > p["Bruno"]), ("Bruno's number is divisible by 9.", "Số của Bruno chia hết cho 9.", lambda p: p["Bruno"] % 9 == 0), ("Cleo's number and Dora's number are both divisible by 10.", "Số của Cleo và số của Dora đều chia hết cho 10.", lambda p: p["Cleo"] % 10 == p["Dora"] % 10 == 0)], "Eli",
    lambda a: ["Số chia hết cho 9 là 90 và 54. Nếu Bruno là 90 thì không có số nào lớn hơn cho Alba. Vậy Bruno là 54.", "Alba lớn hơn 54: là 90 hoặc 70.", "Cleo và Dora chọn trong các số tròn chục 90, 70, 40. Ba số này chia cho Alba, Cleo và Dora là vừa hết.", f"Số còn lại là {a}, của Eli."])
days = G.g_daytalk([("Andy", "Yesterday was Sunday.", "hôm qua là Chủ nhật", {0}), ("Bea", "Today is Thursday.", "hôm nay là thứ Năm", {3}), ("Carl", "Tomorrow is Friday or Saturday.", "ngày mai là thứ Sáu hoặc thứ Bảy", {3, 4}), ("Dina", "Today is neither Monday nor Tuesday.", "hôm nay không phải thứ Hai, cũng không phải thứ Ba", {2, 3, 4, 5, 6}),
                    ("Ed", "The day before yesterday was Sunday.", "hôm kia là Chủ nhật", {1}), ("Fay", "Today is Saturday or Sunday.", "hôm nay là thứ Bảy hoặc Chủ nhật", {5, 6}), ("Gus", "The day after tomorrow is Wednesday or Friday.", "ngày kia là thứ Tư hoặc thứ Sáu", {0, 2})], 3, ["Dễ sai: \"yesterday was Sunday\" thì hôm nay là thứ Hai, không phải Chủ nhật."])
medals = g_medals(["Ethan", "Olga", "Pam", "Ron"], [(4, 6, 1), (10, 3, 7), (8, 6, 4), (7, 3, 10)], lambda v, t: ["Kẻ bảng bốn bạn, ba loại huy chương. Ethan chỉ đúng một số, nên thử từng số của Ethan.", "Thử 1: có 4 vàng. Ethan đã đúng nên 6 bạc là sai. Pam sai về vàng và bạc, nên đúng về đồng: 4 đồng. Khi đó số vàng bằng số đồng, trái đề bài. Loại.",
    "Thử 2: có 6 bạc. Ethan và Pam đã đúng. Olga và Ron sai về bạc. Olga đúng về vàng (10) thì Ron phải đúng về đồng (10), hai số bằng nhau. Olga đúng về đồng (7) thì Ron phải đúng về vàng (7), hai số cũng bằng nhau. Loại.",
    f"Thử 3: có 1 đồng. Pam sai về bạc và đồng, nên đúng về vàng: 8 vàng. Olga và Ron sai về vàng và đồng, nên đúng về bạc: 3 bạc. Đúng hết.", f"Tổng: {v[0]} + {v[1]} + {v[2]} = {t} huy chương."])

ROCKET = (6, 7, [[(2, 2), (3, 0), (4, 2)], [(2, 2), (4, 2), (4, 6), (2, 6)], [(2, 4), (2, 6), (1, 6)], [(4, 4), (4, 6), (5, 6)]], [], 3, lambda n: ["Đếm số ô: chia hình thành đầu, thân và hai cánh.", "Đầu: tam giác bằng một nửa hình chữ nhật 2 × 2, là 2 ô.", "Thân: 2 × 4 = 8 ô.", "Mỗi cánh: một nửa hình chữ nhật 1 × 2, là 1 ô. Hai cánh là 2 ô.", f"Tất cả: 2 + 8 + 2 = {n} ô."], "a rocket", "hình tên lửa")
CROWN = (6, 5, [[(0, 3), (1, 0), (2, 3)], [(2, 3), (3, 0), (4, 3)], [(4, 3), (5, 0), (6, 3)], [(0, 3), (6, 3), (6, 5), (0, 5)]], [], 1, lambda n: ["Chia hình thành ba đỉnh nhọn và phần đế.", "Mỗi đỉnh nhọn là tam giác bằng một nửa hình chữ nhật 2 × 3: 6 : 2 = 3 ô. Ba đỉnh: 9 ô.", "Đế: 6 × 2 = 12 ô.", f"Tất cả: 9 + 12 = {n} ô."], "a crown", "hình vương miện")
HOUSE = (10, 7, [[(1, 3), (5, 0), (9, 3)], [(1, 3), (9, 3), (9, 7), (1, 7)]], [[(4, 5), (6, 5), (6, 7), (4, 7)], [(2, 4), (3, 4), (3, 5), (2, 5)], [(7, 4), (8, 4), (8, 5), (7, 5)]], 1, lambda n: ["Mái nhà: tam giác bằng một nửa hình chữ nhật 8 × 3: 24 : 2 = 12 ô.", "Thân nhà nếu tô kín: 8 × 4 = 32 ô.", "Phần không tô: cửa ra vào 2 × 2 = 4 ô, hai cửa sổ 2 ô.", f"Phần được tô: 12 + 32 − 4 − 2 = {n} ô.", "Dễ sai: quên trừ cửa ra vào và cửa sổ."], "a house (the door and the two windows are not painted)", "hình ngôi nhà (cửa ra vào và hai cửa sổ không tô)")
CC = ["red", "yellow", "green", "purple", "blue", "orange", "brown"]

BO = [
 ("1a", "Bài 1, bài học: tính ngược, dãy số, trung bình cộng", [
    G.g_machine([("×", 4), ("−", 8), (":", 6)], 6), G.g_tower(9, 11, 6, 8), G.g_triples((12, 27, 41), 13, (10, 11), 3), G.g_paper(3527, 2884, 1946), G.g_house_no(7, 93, 14, 80),
    F.g_count_mult(2, 6), F.g_op_sum((3, 5), (4, 8), 18, 30), G.g_tri(16, "coloured"), F.g_avg_month("Minh", 127500, "June", 30, "tháng 6"), fam]),
 ("1b", "Bài 1, về nhà: tính ngược, phép toán mới, trung bình cộng", [
    g_square_back(9, 15, 2, 20, 3), g_three_adj([3, 5, 7, 10, 20, 30]), G.g_triples((35, 22, 48), 9, (6, 7), 2), F.g_crypt(["24AB", "C15", "1306"], 4404), g_paper3(347, 268, 195),
    G.g_pages_end(1568, 4), F.g_count_mult(2, 7), F.g_count_mult(3, 8), g_op_step2((5, 11), (4, 8), 13, 37), G.g_op_times((3, 3), (5, 4), 8, 15),
    g_op_count((2, 6), (5, 3), 20, 15), G.g_tri(18, "coloured"), G.g_tri(18, "white"), G.g_avg_need(73, 88, 80), G.g_avg_groups(18, 70, 12, 85)]),
 ("2a", "Bài 2, bài học: quy luật hình, dãy lặp lại, thứ ngày", [
    g_hexrow(9), g_diamond(9), F.g_match("stairs", 25), G.g_ribbon(["diamond", "star", "heart", "circle", "triangle"], 118, "diamond"), G.g_ribbon(["circle", "heart", "square", "star", "diamond"], 84, "square"),
    g_shelf(["purple", "green", "yellow", "red"], 139, "green"), G.g_pile(CC, 95, "top"), G.g_lastday("Monday", 5, "July", "tháng 7", 31), F.g_rate_day("Nina", "cycling", "Tuesday", 30, 780, "minutes", 13), G.g_course(18, 3, "Monday", "Oscar")]),
 ("2b", "Bài 2, về nhà: hình thứ mấy, dãy lặp lại, thứ ngày", [
    G.g_arms(20), G.g_house_row(28), g_cube_arms(45), F.g_match("stairs", 60), g_startri(15), G.g_grid_diag(15), G.g_ribbon(["triangle", "star", "circle", "heart", "square"], 68, "triangle"), G.g_ribbon(["triangle", "star", "circle", "heart", "square"], 68, "heart"),
    G.g_ribbon(["circle", "star", "circle", "square", "heart"], 117, "circle", "circle"), G.g_pile(["brown", "pink", "blue", "yellow", "red", "green", "purple"], 131, "top"), G.g_pile(["orange", "green", "red", "blue", "yellow"], 87, "bottom"), G.g_spin(("yellow", "red", "blue", "green"), 17),
    F.g_date(2027, 3, 4, 2027, 4, 4, "The school play"), F.g_rate_day("Hugo", "learning to cook", "Thursday", 3, 96, "dishes"), G.g_course(25, 4, "Wednesday", "Ivy")]),
 ("3a", "Bài 3, bài học: giả thiết tạm, gấp và cắt giấy", [
    G.g_legs(16, 46, "rabbits"), G.g_legs(24, 70, "chickens"), F.g_coins(15, 43, 1, 5, COIN[0], "hi", COIN[1]), F.g_coins(150, 2248, 12, 19, CAPS[0], "hi", CAPS[1]),
    g_open(1, ((0, -.25), (.6, 0), (0, .25)), [((0, -.6), (.25, 0), (0, .6)), ((0, -.4), (.4, -.4), (.4, .4), (0, .4)), (((0, -.25), (.6, 0), (0, .25)),), ((1, -.25), (.4, 0), (1, .25))],
           lambda c: ["Mở giấy ra: phần bị cắt được vẽ thêm một phần ĐỐI XỨNG qua chỗ gấp.", "Phần cắt là tam giác có cạnh nằm trên chỗ gấp, đầu nhọn chỉ sang phải. Phần đối xứng là tam giác có đầu nhọn chỉ sang trái.", "Hai tam giác dính nhau ở chỗ gấp, tạo thành một hình thoi nằm ngang ở giữa tờ giấy.", f"Đáp án là hình {c}.", "Dễ sai: chọn hình chỉ có một tam giác, quên phần đối xứng."]),
    g_open(2, ((0, 0), (.75, 0), (.2, .2), (0, .75)), [((0, 0), (.25, 0), (.7, .7), (0, .25)), ((0, 0), (.7, 0), (0, .7)), ((0, 0), (.55, 0), (.55, .55), (0, .55)), ((0, 0), (.7, 0), (.7, .25), (.25, .25), (.25, .7), (0, .7))],
           lambda c: ["Góc trên bên trái của miếng gấp là TÂM tờ giấy. Cạnh trên và cạnh trái là hai chỗ gấp.", "Phần cắt có hai đầu nhọn: một đầu chạy dọc chỗ gấp ngang ra bên phải, một đầu chạy dọc chỗ gấp dọc xuống dưới.", "Vẽ đối xứng sang ba phần còn lại: được ngôi sao bốn cánh, bốn đầu nhọn chỉ lên, xuống, trái, phải.", f"Đáp án là hình {c}.", "Dễ sai: chọn ngôi sao có đầu nhọn chỉ về bốn góc. Phải xem đầu nhọn nằm trên chỗ gấp hay ở giữa miếng gấp."]),
    F.g_fold(V(.25, .5, .75), lines_sol(3, 0)), g_fold3(), F.g_fold(V(.35, .7) + Hz(.35, .7), lines_sol(2, 2)),
    g_fold_kind([((0, 0), (1, 1)), ((1, 0), (0, 1))], "triangles", "hình tam giác", is_triangle, [4, 16, 12, 6], lambda a, n: ["Mở giấy ra: mỗi phần tư tờ giấy bị cắt theo hai đường chéo, thành 4 tam giác nhỏ.", "Tam giác nhỏ có cạnh nằm trên chỗ gấp sẽ dính với tam giác đối xứng bên kia, tạo thành hình vuông nằm nghiêng. Có 4 hình vuông như vậy.", "Tam giác nhỏ có cạnh nằm trên mép giấy thì đứng riêng. Mỗi phần tư có 2 tam giác như vậy.", f"Số mảnh hình tam giác: 4 × 2 = {a}.", "Dễ sai: lấy 4 × 4 = 16 mà quên các tam giác dính nhau ở chỗ gấp."])]),
 ("3b", "Bài 3, về nhà: giả thiết tạm, gấp và cắt giấy", [
    G.g_legs(38, 118, "chickens"), G.g_legs(45, 114, "rabbits"), F.g_coins(32, 108, 1, 5, COIN[0], "hi", COIN[1]), F.g_coins(36, 138, 2, 5, COINLO[0], "lo", COINLO[1]), F.g_coins(90, 1256, 11, 18, DESK[0], "hi", DESK[1]),
    F.g_fold(V(.5) + Hz(.35, .7), lines_sol(1, 2)),
    g_fold_kind(V(.5) + Hz(.5), "squares", "hình vuông", is_square, [4, 1, 8, 6], lambda a, n: ["Đường dọc mở ra thành 2 đường dọc, đường ngang mở ra thành 2 đường ngang, chia tờ giấy thành 3 × 3 = 9 mảnh.", "Coi cạnh miếng gấp là 2 phần. Mảnh ở chính giữa có cạnh 2 phần: là hình vuông.", "Bốn mảnh ở bốn góc có cạnh 1 phần: đều là hình vuông.", "Bốn mảnh ở giữa bốn cạnh dài 2 phần, rộng 1 phần: là hình chữ nhật, không phải hình vuông.", f"Số mảnh hình vuông: 1 + 4 = {a}.", "Dễ sai: trả lời luôn 9 mảnh mà không xem mảnh nào là hình vuông."]),
    G.g_circle(4), g_fold_diag(), G.g_punch([("o", .75, .45)], True), G.g_punch([("o", .25, .3), ("o", .25, .75), ("s", .72, .5)]), G.g_punch([("o", .45, .15), ("s", .8, .5), ("o", .8, -.3)], True)]),
 ("4a", "Bài 4, bài học: thay thế, biểu đồ", [
    G.g_chain(11, 7, 5, ("🎈", "🎁", "🧸")), G.g_two_lines(12, 5, 2, 3), G.g_fruit(25, "one"), G.g_balls(7, 10), F.g_shapes(9, 0, 0),
    g_puzzle(["🎩 + 🔔 = 🍬 + 🍬 + 🍬", "🎩 + 🍬 = 6 + 🔔", "🍬 + 🎩 + 🔔 = 28"], "🎩", "Mỗi hình thay cho một số. Tìm giá trị của cái mũ.", 10, [11, 7, 9, 12, 21], ["Dòng 1: mũ + chuông bằng 3 cái kẹo. Thay vào dòng 3: 1 kẹo + 3 kẹo = 4 kẹo = 28, nên một cái kẹo là 28 : 4 = 7.", "Dòng 2: mũ + kẹo = 6 + chuông. Thay vào dòng 3: 6 + chuông + chuông = 28, nên hai cái chuông là 28 − 6 = 22, một cái chuông là 11.", "Mũ: 28 − 7 − 11 = 10.", "Dễ sai: chọn 11, đó là giá trị của cái chuông."], {"🎩": 10, "🔔": 11, "🍬": 7}),
    F.g_bar_unit(["4A", "4B", "4C", "4D", "4E"], [7, 4, 9, 6, 3], 4, 0, 24, 2, "toys", "đồ chơi"), G.g_bar_all(["A", "B", "C", "D", "E"], [5, 9, 7, 4, 6], 1, 3, 30, "diff", "bottles", "vỏ chai"),
    G.g_bar_times(["green", "black", "brown", "red"], [10, 15, 40, 15], 3, 5, 2, "customers", "khách hàng", 2), G.g_bar_times(["green", "black", "brown", "red"], [15, 10, 35, 30], 3, 5, 3, "customers", "khách hàng")]),
 ("4b", "Bài 4, về nhà: cân thăng bằng, hình thay số, biểu đồ", [
    g_scales([("60 kg", "■■■■■"), ("■", "▲▲▲"), ("▲▲▲▲▲", "●")], "circle ●", "hình tròn", 20, [12, 4, 15, 60, 25], ["Cân 1: 5 hình vuông nặng 60 kg, nên một hình vuông nặng 60 : 5 = 12 kg.", "Cân 2: 3 hình tam giác nặng bằng 1 hình vuông, nên một tam giác nặng 12 : 3 = 4 kg.", "Cân 3: hình tròn nặng bằng 5 tam giác: 4 × 5 = 20 kg."]),
    g_scales([("32 kg", "●●●●"), ("●●", "●■■"), ("■■●●", "▲▲")], "triangle ▲", "hình tam giác", 12, [8, 4, 24, 16, 10], ["Cân 1: một hình tròn nặng 32 : 4 = 8 kg.", "Cân 2: bỏ một hình tròn ở hai bên, còn 1 hình tròn nặng bằng 2 hình vuông. Một hình vuông nặng 8 : 2 = 4 kg.", "Cân 3: 2 hình vuông và 2 hình tròn nặng 4 × 2 + 8 × 2 = 24 kg, bằng 2 tam giác.", "Một tam giác nặng 24 : 2 = 12 kg.", "Dễ sai: dừng ở 24 kg, đó là hai tam giác."]),
    g_puzzle(["🚀 + 🚀 + 🚀 = 18", "🌍 + 🚀 = 15", "👾 − 🌍 = 4"], "🚀 + 👾 + 🌍", "Mỗi hình thay cho một số. Tính giá trị của dòng cuối.", 28, [24, 26, 19, 30, 37], ["Dòng 1: tên lửa là 18 : 3 = 6.", "Dòng 2: trái đất là 15 − 6 = 9.", "Dòng 3: quái vật là 9 + 4 = 13.", "Tổng: 6 + 13 + 9 = 28."], {"🚀": 6, "🌍": 9, "👾": 13}),
    g_puzzle(["🐸 + 🐸 + 🐵 = 144", "🐵 + 👦 + 🐸 = 110", "🐸 = 🐵", "👓 ÷ 👦 = 5"], "🐵 + 🐵 − 👓 + 👦", "Mỗi hình thay cho một số. Tính giá trị của dòng cuối.", 40, [48, 12, 54, 70, 26], ["Ếch và khỉ bằng nhau, nên dòng 1 là 3 con ếch: 144 : 3 = 48. Ếch là 48, khỉ là 48.", "Dòng 2: bạn nhỏ là 110 − 48 − 48 = 14.", "Dòng 4: kính là 14 × 5 = 70.", "Dòng cuối: 48 + 48 − 70 + 14 = 40. Làm lần lượt từ trái sang phải.", "Dễ sai: lấy 70 + 14 rồi mới trừ. Chỉ trừ 70, còn 14 thì cộng."], {"🐸": 48, "🐵": 48, "👦": 14, "👓": 70}),
    G.g_two_lines(9, 6, 2, 4), G.g_fruit(18, "five"), G.g_bags(24, 9),
    g_puzzle(["👜 + 🎒 = 🧺", "👜 + 🎒 + 🎒 = 13", "🎒 + 🧺 + 🧺 = 22"], "👜 + 👜 + 🧺", "Mỗi hình thay cho một số. Tính giá trị của dòng cuối.", 19, [17, 18, 21, 22, 14], ["Dòng 3: thay mỗi cái giỏ bằng túi + ba lô. Được 2 túi và 3 ba lô bằng 22.", "Dòng 2 lấy hai lần: 2 túi và 4 ba lô bằng 13 × 2 = 26.", "Nhiều hơn đúng 1 ba lô: ba lô = 26 − 22 = 4.", "Túi = 13 − 4 − 4 = 5. Giỏ = 5 + 4 = 9.", "Dòng cuối: 5 + 5 + 9 = 19."], {"👜": 5, "🎒": 4, "🧺": 9}),
    g_puzzle(["👜 + 🎒 + 🧺 = 19", "👜 + 🎒 + 🎒 = 16", "🎒 + 🧺 + 🧺 = 15"], "👜 + 👜 + 🧺", "Mỗi hình thay cho một số. Tính giá trị của dòng cuối.", 26, [23, 25, 22, 29, 19], ["So sánh dòng 1 và dòng 2: khác nhau ở giỏ và ba lô. Giỏ hơn ba lô 19 − 16 = 3.", "Dòng 3: ba lô + giỏ + giỏ. Thay mỗi cái giỏ bằng ba lô + 3: 3 ba lô + 6 = 15, nên 3 ba lô = 9, ba lô = 3.", "Giỏ = 3 + 3 = 6. Túi = 16 − 3 − 3 = 10.", "Dòng cuối: 10 + 10 + 6 = 26."], {"👜": 10, "🎒": 3, "🧺": 6}),
    g_bar_known(["blue", "yellow", "red", "green", "black", "white"], [2, 4, 7, 5, 1, 3], 3, 15, 2, ("The bar graph shows the favourite colours of the students in a class.",), "Biểu đồ màu yêu thích của các bạn trong lớp."),
    G.g_bar_times(["green", "black", "brown", "red"], [20, 30, 60, 10], 3, 10, 2, "visitors", "khách", 2), G.g_bar_times(["green", "black", "brown", "red"], [20, 30, 50, 50], 3, 10, 3, "visitors", "khách"), g_picto([("Anna", 4), ("Peter", 7), ("Jack", 2), ("Amy", 5), ("Emily", 6)], 3),
    g_bar_known(["winter", "spring", "summer", "autumn"], [2, 3, 6, 4], 0, 14, 2, ("The bar graph shows the favourite seasons of some students.",), "Biểu đồ mùa yêu thích của các bạn."),
    G.g_scores([f"{i}0-{i}9" for i in range(1, 10)], [10, 20, 40, 50, 70, 60, 50, 30, 10], 40, 70, 10)]),
 ("5a", "Bài 5, bài học: quan sát hình, suy luận", [
    G.g_latin([(1, 2, 0), (0, 1, 2), (2, 0, 1)], [(0, 1, 2), (2, 0, 1), (1, 2, 0)], ("diamond", "circle", "square"), ("plus", "square", "triangle")), g_half_latin(("blue", "yellow", "green"), (4, 2, 7), [(1, 0, 2), (2, 1, 0), (0, 2, 1)], [(0, 1, 2), (1, 2, 0), (2, 0, 1)]),
    G.g_needles(0, 1, 5, 3), g_rot_tri((0, 3, 1), 1, 1), G.g_overlay([("#..##..#.", "#.#.#...."), (".##..##..", ".#.#.#..."), ("##.#..#.#", ".#.##...#")]),
    g_lines_xor([[{"trai", "tren"}, {"trai", "cheo1"}, {"duoi"}], [{"cheo2", "ngang"}, {"ngang", "phai"}, {"cheo2", "doc"}], [{"tren", "trai", "phai"}, {"trai", "doc", "duoi"}, {"tren", "phai", "ngang"}]], [{"doc", "ngang"}, {"tren", "doc", "ngang"}, {"duoi", "doc"}, {"duoi", "ngang"}]),
    who, shelf, G.g_suitcase([["Hugo", "Ivan"], ["Kate", "Liam", "Mona"], ["Nina", "Owen", "Paul"]], ["8:04", "8:10", "8:15", "8:21", "8:26", "8:33", "8:39", "8:47"], {3: "Liam", 5: "Owen", 6: "Ivan", 8: "Paul"}, 7), line]),
 ("5b", "Bài 5, về nhà: quan sát hình, suy luận", [
    g_flip(["green", "purple", "yellow"], [True, False, True]), g_union([("#...#....", "..#....#."), ("...#..##.", ".#......#"), ("..#.#...#", "#..#....." )]), g_dot_seq(1, 3), g_dots_rule([((3, 1), (1, 2)), ((4, 2), (3, 1)), ((4, 1), (1, 3))]), g_stack(["circle", "triangle", "square", "diamond"]),
    F.g_move(1, 2, 0, -1), g_lines_flip([([((0, 0), (2, 1))], [((0, 2), (1, 1))]), ([((0, 0), (1, 2))], [((1, 0), (1, 1))]), ([((0, 2), (2, 0))], [((0, 1), (1, 2))])]), G.g_swap([(("diamond", "circle"), ("square", "triangle")), (("circle", "square"), ("triangle", "diamond")), (("square", "diamond"), ("circle", "triangle"))]),
    assign, cups, G.g_guess(6, 2, 8), days, F.g_totals((16, 18, 20), 18, (66, 70, 72, 78), "gold coins", "đồng vàng", ("Finn", "Greg", "Hank", "Igor")), G.g_one_true(("Liam", "Mona", "Nick"), ("dolls", "kites", "drums"), ("con búp bê", "cái diều", "cái trống"), 8, 2, 5, 7, 3, 6), medals]),
 ("6a", "Bài 6, bài học: tổng và tỉ số, mặt khối lập phương", [
    G.g_bar_all(["A", "B", "C", "D", "E"], [4, 8, 6, 3, 9], 1, 4, 204, "top2", "cakes", "cái bánh"), g_age_child(54, 5), g_ratio_big(72, 3, "red beads", "white beads", "a box", "hạt đỏ", "hạt trắng"), F.g_join(45, 3, 5), G.g_rope(150, 4, 6), g_piles(24, 3, 4),
    G.g_faces([[1, 1, 1]]), G.g_faces([[3, 2, 1], [2, 2, 1], [1, 1, 1]]), g_vox({(x, y, z) for x, h in enumerate((2, 4, 1, 3)) for y in (0, 1) for z in range(h)}, "green"), F.g_paint([[3, 3, 1], [2, 1, 1]], 3)]),
 ("6b", "Bài 6, về nhà: tổng và tỉ số, mặt khối lập phương", [
    G.g_age_sum(65, 4), g_join_small(35, 5, 3), g_take_small(56, 5, 2), g_take_big(75, 3, 7), G.g_sheep(115), G.g_sticks(9, 4, 182), G.g_age_ago(58, 4, 4), G.g_park(82, 10, 8, 5),
    g_vox(heights([[2, 1, 2], [1, 0, 1]]), "all"), g_vox({(x, 1, z) for x in (0, 3) for z in range(3)} | {(x, 1, 3) for x in range(4)} | {(0, 0, 0), (3, 0, 0)}, "ground"), F.g_paint([[4, 2], [3, 1], [1, 1]], 2), g_vox({(x, 2, z) for x in range(3) for z in range(3)} | {(1, y, z) for y in (0, 1) for z in range(3)}, "area", 3, "dm")]),
 ("7a", "Bài 7, bài học: chu vi, diện tích", [
    G.g_tiles(["####"], 12, "per"), G.g_tiles([".#.", "###", ".#."], 4, "each"), G.g_tiles(["###..", "..#..", "..###"], 4, "total"), g_pool(9, 6), g_grid_side(*ROCKET), g_grid_side(*CROWN), G.g_two_sq(3, 8), G.g_mix(4), G.g_rearrange(3, 5)]),
 ("7b", "Bài 7, về nhà: chu vi, diện tích", [
    G.g_tiles(["#####"], 7, "each"), G.g_tiles(["####", "####"], 6, "per"), F.g_letter("L", ["#..", "#..", "###"], 4), F.g_letter("C", ["###", "#..", "#..", "#..", "###"], 3), G.g_frame(18, 10, 3),
    g_word({"T": ["###", ".#.", ".#.", ".#."], "O": ["###", "#.#", "#.#", "###"], "L": ["#..", "#..", "#..", "###"]}, "L", 4), g_grid_side(*HOUSE), G.g_overlap(9, 2), g_mix_sq(5), G.g_corner(6), g_cshape(15, 12, 7, 9, 14, 4, 7), G.g_u(26, 18, 20, 5), g_three_equal(30), g_towels(4, 6), G.g_rearrange(4, 6)]),
 ("8a", "Bài 8, bài học: liệt kê số, thời gian", [
    G.g_small_digits(7, "even "), F.g_digit_diff(2, "odd"), G.g_digit_prod(12), G.g_card3([3, 4, 6, 9], "odd", 470), G.g_run(420, 510, 25, 10), G.g_fast(450, 455, 15, 5), F.g_shift(4, 80, 30, 980)]),
 ("8b", "Bài 8, về nhà: liệt kê số, thời gian", [
    G.g_small_digits(6, ""), G.g_small_digits(8, "odd "), g_card2([9, 6, 1, 4, 3], "Amy"), G.g_digit_sum2(10, "odd"), g_card2([0, 3, 7, 8, 5], "Rosa"), F.g_digit_diff(4, "even"), G.g_digit_sum3(6, "even"), G.g_card3([0, 2, 4, 7], "less", 430),
    G.g_bus(555, 20, 6), g_cakes(15, 7, 530), g_getup(25, 35, 470), G.g_late(1330, 400, 35), G.g_runtable([("Ann", 810, 925), ("Bao", 985, 1115), ("Cam", 865, 985), ("Dat", 1210, 1335), ("Eva", 1040, 1190), ("Fin", 1130, 1235)], 120), G.g_slow(480, 7, 6),
    G.g_week(24, 420, 615), G.g_plant(9, 7, 605), G.g_line_time(9, 47, 3, 975), F.g_school(7, 45, 10, 4, 60, 450), G.g_stopclock(605, 15, 20), G.g_candle({"P": 47, "Q": 92, "R": 32, "S": 77, "T": 62}, 1115, 20, "S"),
    G.g_light(860, 892, 90), G.g_train([("A1", 1000, 300), ("A2", 1130, 395), ("A3", 1225, 470), ("A4", 1310, 520), ("A5", 1370, 610)], 1180), G.g_yard(545, 7, 4, 6)]),
]
SO_CAU = {"1a": 10, "1b": 15, "2a": 10, "2b": 15, "3a": 10, "3b": 12, "4a": 10, "4b": 15, "5a": 10, "5b": 15, "6a": 10, "6b": 12, "7a": 9, "7b": 15, "8a": 7, "8b": 23}  # đúng số câu của phiếu gốc
for _k, _t, _q in BO:
    assert len(_q) == SO_CAU[_k], (_k, len(_q))

# ------------------------------------------------------------------ đổi tên nhân vật và vài câu chữ còn giống phiếu gốc
TEN = {"Jack": "Kevin", "Jane": "Lara", "Tony": "Vincent", "Fred": "Gary", "Martin": "Dylan", "Howie": "Victor", "Candace": "Sophie", "Wendy": "Helen", "Thomas": "Simon", "Ashley": "Molly", "Jenny": "Paula", "Oliver": "Quinn", "Eve": "Zoe", "David": "Felix"}


def doi_ten(q):
    pat = re.compile(r"\b(" + "|".join(TEN) + r")\b")
    co = " ".join([q["en"], q["pic"] or ""])
    for a in set(pat.findall(co)):
        assert not re.search(rf"\b{TEN[a]}\b", co), (a, q["en"])
    f = lambda v: pat.sub(lambda m: TEN[m[0]], v) if isinstance(v, str) else v
    return dict(q, en=f(q["en"]), vi=f(q["vi"]), pic=f(q["pic"]), ans=f(q["ans"]), wrong=[f(w) for w in q["wrong"]], sol=[f(s) for s in q["sol"]])


def sua(ma, i, a, b):
    qs = next(q for k, _, q in BO if k == ma)
    assert a in qs[i - 1]["en"], (ma, i)
    qs[i - 1] = dict(qs[i - 1], en=qs[i - 1]["en"].replace(a, b))


BO = [(k, t, [doi_ten(q) for q in qs]) for k, t, qs in BO]
sua("4a", 1, "Each fruit", "Each picture")
sua("2b", 2, "From the pattern below, how many matchsticks are used to build a row of 28 houses?", "Look at the pattern below. How many matchsticks do we need for 28 houses in a row?")
sua("2b", 3, "Based on the pattern below, how many cubes are there in Figure 45?", "Look at the pattern below. Find the number of cubes in Figure 45.")
_q = BO[-1][2][22]
BO[-1][2][22] = dict(_q, en="Dylan runs laps around a rectangular garden with a coloured flag at every corner, as shown below. His speed never changes. He leaves the blue flag at 9:05. He gets to the yellow flag for the first time at 9:12, and to the green flag for the first time at 9:16. When does he get to the red flag for the 6th time?")
