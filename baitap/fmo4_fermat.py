# -*- coding: utf-8 -*-
"""Các dạng câu trong khóa ôn Vòng Quốc tế FMO khối 4 của Fermat (8 bài) mà fmo4_cauhoi.py chưa có.

Câu viết mới, số liệu mới, hình tự vẽ; không chép tài liệu Fermat (tài liệu ghi cấm sao chép, web lại công khai).
Đáp án được tính lại hoặc thử hết mọi trường hợp bằng assert. Dùng bởi make_de_fmo4.py.
"""
import itertools
import math
import random

from fmo4_cauhoi import DAYS, INK, L, P, Q, R, RED, SHADE, T, VD, bars_svg, cubes_svg, hm as _hm, svg

BLUE, GREEN = "#3b82f6", "#22c55e"
hm = lambda m: _hm(m % 1440)
gio = lambda m: f"{m // 60} giờ" + (f" {m % 60} phút" if m % 60 else "") if m >= 60 else f"{m} phút"
luc = lambda m: f"{m % 1440 // 60} giờ" + (f" {m % 60} phút" if m % 60 else "")
C = lambda x, y, r, fill="none", c=INK, w=2: f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>'
nth = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def pick_fig(ok, wrong, seed):
    """Trộn hình đúng với 4 hình sai. Trả về (danh sách 5 hình, chữ cái của hình đúng)."""
    out = []
    for w in wrong:
        if w != ok and w not in out:
            out.append(w)
    assert len(out) >= 4, (ok, out)
    pick = [ok] + out[:4]
    random.Random(str(seed)).shuffle(pick)
    return pick, "ABCDE"[pick.index(ok)]


# ================================================================== BÀI 1. Số học
def g_machine(ops, end):
    """ops = [("×", 3), ("+", 7), (":", 4)]; tìm số đầu."""
    inv = {"×": ":", ":": "×", "+": "−", "−": "+"}
    do = {"×": lambda a, b: a * b, "+": lambda a, b: a + b, "−": lambda a, b: a - b, ":": lambda a, b: a // b if a % b == 0 else None}
    x, sol = end, ["Đi ngược từ số cuối về số đầu, mỗi bước làm phép tính ngược lại: cộng đổi thành trừ, nhân đổi thành chia."]
    for o, k in reversed(ops):
        y = do[inv[o]](x, k)
        assert y is not None and y > 0
        sol.append(f"Bước \"{o} {k}\" đi ngược là {x} {inv[o]} {k} = {y}.")
        x = y
    z = x
    for o, k in ops:
        z = do[o](z, k)
    assert z == end
    sol.append(f"Số đầu tiên là {x}. Thử lại: làm xuôi từ {x} thì được đúng {end}.")
    b, n = "", len(ops) + 1
    for i in range(n):
        b += C(34 + i * 96, 46, 24, SHADE if i in (0,) else "none") + T(34 + i * 96, 53, "?" if i == 0 else end if i == n - 1 else "", 20, bold=True)
        if i < n - 1:
            b += L(62 + i * 96, 46, 100 + i * 96, 46) + P([(100 + i * 96, 40), (106 + i * 96, 46), (100 + i * 96, 52)], INK, 1) + T(82 + i * 96, 34, f"{ops[i][0]} {ops[i][1]}", 15, bold=True)
    fw = end
    for o, k in ops:
        fw = do[o](fw, k) or fw
    return Q("f06", "Find the number in the circle with the question mark.", "Tìm số ở hình tròn có dấu hỏi.", x, [fw if fw < 1000 else x + 5, x + 1, x - 1, x + 2, x * 2], sol, svg(20 + n * 96, 92, b, 440))


def g_tower(a, b_, c, d):
    """Tháp số 4 tầng: cho a, c ở đáy, số thứ nhất tầng 2, số thứ hai tầng 3. Hỏi số trên cùng."""
    r2 = [a + b_, b_ + c, c + d]
    r3 = [r2[0] + r2[1], r2[1] + r2[2]]
    top = sum(r3)
    rows = [["?"], ["", r3[1]], [r2[0], "", ""], [a, "", c, ""]]
    b = ""
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            x, y = 100 - i * 28 + j * 56, 10 + i * 36
            b += R(x, y, 56, 36, SHADE if v == "?" else "none", .5) + T(x + 28, y + 25, v, 18, bold=True)
    return Q("f06", "Boxes are stacked so that the number on each box is the sum of the numbers on the two boxes right below it. What is the number on the top box?", "Mỗi hộp ghi tổng hai số ở hai hộp ngay bên dưới. Số ở hộp trên cùng là bao nhiêu?", top,
             [top + a, top - c, top - 2, top + 3, r3[0]], [f"Hộp thứ nhất ở tầng hai là {r2[0]} = {a} + số bên cạnh. Số thứ hai ở đáy: {r2[0]} − {a} = {b_}.", f"Hộp thứ hai ở tầng hai: {b_} + {c} = {r2[1]}.",
              f"Hộp thứ nhất ở tầng ba: {r2[0]} + {r2[1]} = {r3[0]}.", f"Hộp trên cùng: {r3[0]} + {r3[1]} = {top}.", "Dễ sai: đi tìm hết mọi ô. Chỉ cần tìm những ô dẫn tới hộp trên cùng."], svg(256, 164, b, 260))


def g_triples(vals, n, show, ask):
    """vals = 3 số lặp lại; show = 2 vị trí được cho (từ 1); ask = vị trí hỏi."""
    S, v = sum(vals), lambda i: vals[(i - 1) % 3]
    assert len({i % 3 for i in show}) == 2 and (ask % 3) not in {i % 3 for i in show}
    a = v(ask)
    same = [i for i in range(1, n + 1) if i % 3 == ask % 3]
    b = "".join(R(8 + (i - 1) * 34, 10, 34, 34, SHADE if i == ask else "none", .5) + T(25 + (i - 1) * 34, 33, "?" if i == ask else v(i) if i in show else "", 16, bold=True) for i in range(1, n + 1))
    return Q("f01", f"Numbers are written in the cells below so that the sum of any 3 consecutive cells is {S}. Find the number in the cell with the question mark.", f"Viết số vào các ô sao cho 3 ô liền nhau bất kỳ luôn có tổng {S}. Tìm số ở ô có dấu hỏi.", a,
             [v(show[0]), v(show[1]), S - v(show[0]), a + 5, a - 5], ["Ba ô liền nhau luôn có cùng một tổng, nên cứ sau 3 ô thì số lặp lại.",
              f"Ô thứ {show[0]} là {v(show[0])}, ô thứ {show[1]} là {v(show[1])}. Hai ô này là hai số khác nhau trong nhóm ba số.", f"Số còn lại của nhóm: {S} − {v(show[0])} − {v(show[1])} = {a}.",
              f"Số {a} nằm ở các ô thứ {', '.join(map(str, same))}, trong đó có ô dấu hỏi."], svg(16 + n * 34, 54, b, 420))


def g_paper(A, B, D):
    """Ba tờ giấy ghi số có 4 chữ số xếp chồng: A dưới cùng (hở 2 số đầu), B giữa (hở 2 số cuối), D trên cùng."""
    S, r = A + B + D, 0
    r = A + B
    a, b2 = str(A), str(B)
    assert sum(1 for x in range(100) for y in range(100) if int(a[:2]) * 100 + x + y * 100 + int(b2[2:]) == r and y >= 10) == 1
    b = R(20, 66, 100, 38, "#fecaca", 1) + "".join(T(34 + i * 22, 94, a[i], 26, bold=True) for i in range(2))
    b += R(74, 62, 106, 38, "#bbf7d0", 1) + "".join(T(144 + i * 22, 90, b2[2 + i], 26, bold=True) for i in range(2))
    b += f'<g transform="rotate(-62 104 82)">' + R(52, 58, 104, 48, "#fde68a", 1) + "".join(T(70 + i * 22, 91, d, 26, bold=True) for i, d in enumerate(str(D))) + "</g>"
    return Q("f12", f"Three friends each write a 4-digit number on a piece of paper and place the papers on a table as shown below. The sum of the three numbers is {S}. Find the number on the paper that was placed on the table FIRST.",
             f"Ba bạn mỗi bạn viết một số có 4 chữ số rồi đặt giấy lên bàn. Tổng ba số là {S}. Tìm số trên tờ giấy được đặt xuống ĐẦU TIÊN.", A, [B, D, A + 10, A - 10, A + 1],
             [f"Tờ đặt đầu tiên nằm dưới cùng: tờ có hai chữ số đầu là {a[:2]}.", f"Tờ trên cùng nhìn thấy đủ: {D}. Tổng hai tờ bị che: {S} − {D} = {r}.",
              f"Đặt tính: {a[:2]}?? cộng ??{b2[2:]} bằng {r}. Hai chữ số cuối: ?? + {b2[2:]} có hai chữ số cuối là {r % 100:02d}, nên ?? là {a[2:]}" + (" (có nhớ 1 sang hàng trăm)." if int(a[2:]) + int(b2[2:]) >= 100 else "."),
              f"Số cần tìm là {A}. Tờ ở giữa là {B}. Thử lại: {A} + {B} = {r}. Đúng."], svg(200, 160, b.replace(INK, "#1e293b"), 230))


def g_house_no(o1, o2, e1, e2):
    n1, n2 = (o2 - o1) // 2 + 1, (e2 - e1) // 2 + 1
    return Q("f11", f"On the left side of a street, the houses have all the odd numbers from {o1} to {o2}. On the right side, the houses have all the even numbers from {e1} to {e2}. How many houses are there on the street?",
             f"Bên trái đường là các nhà số lẻ từ {o1} đến {o2}. Bên phải là các nhà số chẵn từ {e1} đến {e2}. Có tất cả bao nhiêu nhà?", n1 + n2, [n1 + n2 - 2, n1 + n2 - 1, n1 + n2 + 1, n1, (o2 - o1 + e2 - e1)],
             [f"Số lẻ liền nhau cách nhau 2. Bên trái: ({o2} − {o1}) : 2 + 1 = {n1} nhà.", f"Số chẵn liền nhau cũng cách nhau 2. Bên phải: ({e2} − {e1}) : 2 + 1 = {n2} nhà.", f"Tất cả: {n1} + {n2} = {n1 + n2} nhà.", "Dễ sai: quên cộng 1 ở mỗi bên."])


def g_pages_end(n, d):
    k = sum(1 for i in range(1, n + 1) if i % 10 == d)
    last = max(i for i in range(1, n + 1) if i % 10 == d)
    return Q("f11", f"A book has {n} pages numbered from 1. Anna puts a sticker on every page whose number ends with {d}. How many stickers does she use?", f"Quyển sách có {n} trang, đánh số từ 1. Anna dán nhãn vào mọi trang có số tận cùng là {d}. Bạn dùng bao nhiêu nhãn?", k, [k - 1, k + 1, n // 10 + 2 if n // 10 + 2 != k else k + 2, k - 2, k + 10],
             [f"Các trang được dán: {d}, {d + 10}, {d + 20}, ..., {last}. Dãy này cách đều 10.", f"Số trang: ({last} − {d}) : 10 + 1 = {(last - d) // 10} + 1 = {k}.", "Dễ sai: quên cộng 1, hoặc lấy cả số lớn hơn số trang của sách."])


def g_op_times(e1, e2, a, b):
    f = lambda x, y: [x * i for i in range(1, y + 1)]
    t = sum(f(a, b))
    assert t == a * b * (b + 1) // 2
    s = lambda x, y: " + ".join(map(str, f(x, y)))
    return Q("f10", f"Given that {e1[0]} ⊙ {e1[1]} = {s(*e1)} and {e2[0]} ⊙ {e2[1]} = {s(*e2)}, find the value of {a} ⊙ {b}.", f"Cho quy luật của phép toán mới ⊙ như trên. Tính {a} ⊙ {b}.", t, [a * b, sum(range(a, b + 1)) if b > a else t + b, t - a * b, t + a, t - a],
             [f"Nhìn ví dụ: số đứng trước là số đầu tiên và cũng là khoảng cách; số đứng sau cho biết có bao nhiêu số.", f"{a} ⊙ {b} có {b} số, cách đều {a}: {a} + {2 * a} + {3 * a} + ... Số cuối: {a} × {b} = {a * b}.", f"Tổng: ({a} + {a * b}) × {b} : 2 = {t}.", "Dễ sai: nhầm với phép toán cộng các số liên tiếp từ số trước đến số sau. Phải kiểm tra quy luật với CẢ HAI ví dụ."])


def _tri(k, ox, s=20):
    b = ""
    for r in range(k):
        for c in range(r + 1):
            x, y = ox + (k - r) * s / 2 + c * s, 12 + r * s * .87
            b += P([(x, y + s * .87), (x + s, y + s * .87), (x + s / 2, y)], SHADE, .9, 1.2)
    return b


def g_tri(n, ask):
    c, w = n * (n + 1) // 2, n * (n - 1) // 2
    b, ox = "", 12
    for k in (1, 2, 3, 4):
        b += _tri(k, ox) + T(ox + 10 + k * 10, 104, f"Group {k}", 12)
        ox += k * 20 + 34
    if ask == "coloured":
        en, vi, a, wr, sol = "How many coloured triangles are there", "có bao nhiêu tam giác tô màu", c, [w, c + n, n * n, c - 1, c + 1], [f"Hình 1 có 1, hình 2 có 1 + 2, hình 3 có 1 + 2 + 3 tam giác tô màu.", f"Hình {n}: 1 + 2 + ... + {n} = (1 + {n}) × {n} : 2 = {c}."]
    elif ask == "white":
        en, vi, a, wr, sol = "How many white triangles are there", "có bao nhiêu tam giác trắng (nằm giữa các tam giác màu)", w, [c, w + n, w - 1, w + 1, n * n], ["Hình 2 có 1 tam giác trắng, hình 3 có 1 + 2, hình 4 có 1 + 2 + 3. Mỗi lần cộng đến số ngay trước số thứ tự của hình.", f"Hình {n}: 1 + 2 + ... + {n - 1} = (1 + {n - 1}) × {n - 1} : 2 = {w}.", f"Dễ sai: cộng đến {n}, đó là số tam giác TÔ MÀU ({c})."]
    else:
        en, vi, a, wr, sol = "How many small triangles (coloured and white) are there altogether", "có tất cả bao nhiêu tam giác nhỏ, cả màu và trắng", n * n, [c, w, n * n - n, n * n + 1, 2 * n], ["Đếm cả màu và trắng: hình 1 có 1, hình 2 có 4, hình 3 có 9, hình 4 có 16.", "Đó là 1 × 1, 2 × 2, 3 × 3, 4 × 4.", f"Hình {n}: {n} × {n} = {n * n}."]
    return Q("f02", f"Refer to the pattern below. {en} in the {nth(n)} group?", f"Theo quy luật dưới đây, hình thứ {n} {vi}?", a, wr, sol, svg(ox, 112, b, 400))


def g_avg_groups(n1, a1, n2, a2):
    t, n = n1 * a1 + n2 * a2, n1 + n2
    assert t % n == 0
    a = t // n
    return Q("f09", f"In a class, the average mark of {n1} boys is {a1} and the average mark of {n2} girls is {a2}. Find the average mark of the whole class.", f"Điểm trung bình của {n1} bạn nam là {a1}, của {n2} bạn nữ là {a2}. Tính điểm trung bình của cả lớp.", a, [(a1 + a2) // 2, a + 1, a - 1, a + 2, a1 + 1],
             [f"Tổng điểm của các bạn nam: {n1} × {a1} = {n1 * a1}. Tổng điểm của các bạn nữ: {n2} × {a2} = {n2 * a2}.", f"Cả lớp có {n1} + {n2} = {n} bạn, tổng điểm {t}.", f"Trung bình cả lớp: {t} : {n} = {a}.", f"Dễ sai: lấy ({a1} + {a2}) : 2. Cách đó chỉ đúng khi số nam bằng số nữ."])


def g_avg_need(x, y, avg):
    z = 3 * avg - x - y
    return Q("f09", f"Andy got {x} marks and Bella got {y} marks in a Maths test. The average mark of Andy, Bella and Chris is {avg}. What is Chris's mark?", f"Andy được {x} điểm, Bella được {y} điểm. Trung bình của ba bạn Andy, Bella và Chris là {avg}. Chris được mấy điểm?", z, [avg, z + 1, z - 1, z - 3, (x + y) // 2],
             [f"Tổng điểm ba bạn: {avg} × 3 = {3 * avg}.", f"Điểm của Chris: {3 * avg} − {x} − {y} = {z}.", f"Thử lại: ({x} + {y} + {z}) : 3 = {avg}. Đúng."])


# ================================================================== BÀI 2. Quy luật, thứ ngày
def g_arms(n):
    b, ox = "", 26
    for k in (1, 2, 3):
        m = 2 * k - 1
        for r in range(m):
            for c in range(m):
                if r == k - 1 or c == k - 1:
                    b += R(ox + c * 17, 12 + (3 - k + r) * 17, 17, 17, SHADE, .6, 1.3)
        b += T(ox + m * 8.5, 116, f"Figure {k}", 12)
        ox += m * 17 + 34
    a = 4 * n - 3
    return Q("f02", f"Based on the pattern below, how many squares are there in the {nth(n)} figure?", f"Theo quy luật dưới đây, hình thứ {n} có bao nhiêu ô vuông?", a, [4 * n, 4 * n + 1, a - 4, a + 2, 5 * n - 4],
             ["Hình 1 có 1 ô, hình 2 có 5 ô, hình 3 có 9 ô. Mỗi lần thêm 4 ô (mỗi cánh dài thêm 1 ô).", f"Từ hình 1 đến hình {n} có {n - 1} lần thêm: 1 + {n - 1} × 4 = {a} ô.", f"Dễ sai: lấy {n} × 4. Hình 1 chỉ có 1 ô, nên chỉ có {n - 1} lần thêm."], svg(ox - 10, 124, b, 330))


def g_house_row(n):
    b, ox = "", 14
    for k in (1, 2, 3):
        for i in range(k):
            x = ox + i * 30
            b += L(x, 44, x + 30, 44, 3) + L(x, 74, x + 30, 74, 3) + L(x, 44, x, 74, 3) + L(x, 44, x + 15, 18, 3) + L(x + 15, 18, x + 30, 44, 3)
        b += L(ox + k * 30, 44, ox + k * 30, 74, 3) + T(ox + k * 15, 94, f"{k} house" + ("s" if k > 1 else ""), 12)
        ox += k * 30 + 34
    a = 5 * n + 1
    return Q("f02", f"From the pattern below, how many matchsticks are used to build a row of {n} houses?", f"Theo quy luật dưới đây, cần bao nhiêu que diêm để xếp dãy {n} ngôi nhà?", a, [6 * n, 5 * n, a + 5, a - 5, 5 * n + 6 if n != 1 else 4],
             ["Nhà thứ nhất cần 6 que. Nhà tiếp theo dùng chung một bức tường nên chỉ thêm 5 que.", f"Dãy {n} nhà: 6 + {n - 1} × 5 = {a} que.", f"Dễ sai: lấy {n} × 6. Làm vậy thì bức tường chung bị đếm hai lần."], svg(ox - 20, 102, b, 360))


def g_grid_diag(n):
    b, ox = "", 10
    for k in (1, 2, 3):
        for i in range(k + 1):
            b += L(ox, 14 + i * 24, ox + k * 24, 14 + i * 24, 3) + L(ox + i * 24, 14, ox + i * 24, 14 + k * 24, 3)
        for r in range(k):
            for c in range(k):
                b += L(ox + c * 24, 14 + r * 24, ox + c * 24 + 24, 38 + r * 24, 2.5, RED)
        b += T(ox + k * 12, 106, f"Figure {k}", 12)
        ox += k * 24 + 34
    a = 2 * n * (n + 1) + n * n
    return Q("f02", f"Howie uses matchsticks to make the figures below. How many matchsticks are needed for the {nth(n)} figure?", f"Howie dùng que diêm xếp các hình dưới đây. Hình thứ {n} cần bao nhiêu que diêm?", a, [2 * n * (n + 1), a - n, a + n, 5 * n * n, a + 2],
             [f"Hình thứ {n} là lưới {n} hàng, {n} cột, mỗi ô có thêm một que chéo.", f"Que nằm ngang: {n + 1} hàng, mỗi hàng {n} que: {n + 1} × {n} = {n * (n + 1)}. Que đứng cũng có {n * (n + 1)} que.", f"Que chéo: mỗi ô một que, có {n} × {n} = {n * n} que.",
              f"Tất cả: {n * (n + 1)} + {n * (n + 1)} + {n * n} = {a} que.", "Thử với hình 1: 2 + 2 + 1 = 5 que. Đúng với hình vẽ."], svg(ox - 16, 114, b, 330))


SHAPES = {"star": ("★", "ngôi sao"), "circle": ("●", "hình tròn"), "square": ("■", "hình vuông"), "triangle": ("▲", "hình tam giác"), "heart": ("♥", "trái tim"), "diamond": ("◆", "hình thoi")}


def g_ribbon(group, total, start, ask=None):
    """Dải hình lặp lại; mảnh vẽ bắt đầu ở phần tử đầu của group, nhưng dải thật bắt đầu bằng start."""
    m, s = len(group), group.index(start)
    g = group[s:] + group[:s]
    full, r = divmod(total, m)
    b = "".join(T(24 + i * 32, 40, SHAPES[group[i % m]][0], 28) for i in range(2 * m + 1)) + T(24 + (2 * m + 1) * 32, 38, "...", 22) + T(4, 38, "", 10)
    base = [f"Dải bắt đầu bằng {SHAPES[start][1]}, nên viết lại một nhóm: {', '.join(SHAPES[x][1] for x in g)}. Nhóm có {m} hình.", f"{total} : {m} = {full}" + (f" dư {r}." if r else ", chia hết.")]
    pic = svg(40 + (2 * m + 1) * 32, 56, b, 420)
    if ask is None:
        a = g[r - 1]
        return Q("f01", f"A long ribbon has {total} drawings. A piece of the ribbon is shown below. If the first drawing on the ribbon is a {start}, what is the last drawing?", f"Dải ruy băng dài có {total} hình. Dưới đây là một mảnh của dải. Nếu hình đầu tiên của dải là {SHAPES[start][1]} thì hình cuối cùng là hình gì?", a, [x for x in group if x != a],
                 base + [(f"Dư {r} nên hình cuối là hình thứ {r} của nhóm: {SHAPES[a][1]}." if r else f"Chia hết thì hình cuối là hình cuối cùng của nhóm: {SHAPES[a][1]}."), "Dễ sai: bắt đầu nhóm từ hình đầu tiên nhìn thấy trong mảnh vẽ. Phải bắt đầu từ hình đề bài nói."], pic)
    k = g.count(ask) * full + g[:r].count(ask)
    return Q("f01", f"A long ribbon has {total} drawings. A piece of the ribbon is shown below. If the first drawing on the ribbon is a {start}, how many {ask}s are there on the ribbon?", f"Dải ruy băng có {total} hình. Dưới đây là một mảnh của dải. Hình đầu tiên của dải là {SHAPES[start][1]}. Hỏi có bao nhiêu {SHAPES[ask][1]}?", k, [k - 1, k + 1, full, k + 2, total - k],
             base + [f"Mỗi nhóm có {g.count(ask)} {SHAPES[ask][1]}, {full} nhóm có {g.count(ask) * full}.", f"{r} hình thừa là {', '.join(SHAPES[x][1] for x in g[:r])}: thêm {g[:r].count(ask)}." if r else "Không có hình thừa.", f"Tất cả: {k}."], pic)


VC = {"red": "đỏ", "blue": "xanh dương", "green": "xanh lá", "yellow": "vàng", "orange": "cam", "purple": "tím", "pink": "hồng", "brown": "nâu"}
HEX = {"red": "#ef4444", "blue": "#3b82f6", "green": "#22c55e", "yellow": "#facc15", "orange": "#fb923c", "purple": "#a855f7", "pink": "#f9a8d4", "brown": "#b45309"}


def g_pile(cols, k, ask):
    m = len(cols)
    p = list(cols)
    for _ in range(k):
        p = p[1:] + p[:1]
    a, r = p[0] if ask == "top" else p[-1], k % m
    b = "".join(R(20, 10 + i * 24, 130, 24, HEX[c], .85) + T(85, 28 + i * 24, c, 15, fill="#111827", bold=True) for i, c in enumerate(cols))
    fin = f"Sau {r} lần, quyển trên cùng là quyển thứ {r + 1} lúc đầu: {VC[p[0]]}."
    if ask == "bottom":
        fin += f" Quyển vừa được chuyển xuống nằm dưới cùng: {VC[a]}."
    return Q("f01", f"{m} books are in a pile as shown below. Each time, the book on the top is moved to the bottom of the pile. After {k} moves, which colour is the book on the {ask} of the pile?", f"Chồng sách có {m} quyển. Mỗi lần lấy quyển trên cùng chuyển xuống dưới cùng. Sau {k} lần, quyển ở {'trên cùng' if ask == 'top' else 'dưới cùng'} màu gì?", a, [c for c in cols if c != a],
             [f"Sau {m} lần chuyển, chồng sách trở lại như lúc đầu.", f"{k} : {m} = {k // m}" + (f" dư {r}. Chỉ cần làm thử {r} lần." if r else ", chia hết. Chồng sách giống hệt lúc đầu."), fin,
              "Dễ sai: lệch một quyển. Sau 1 lần chuyển thì quyển trên cùng là quyển THỨ HAI, không phải quyển thứ nhất."], svg(170, 20 + m * 24, b, 180))


def g_spin(cells, k):
    """Hình vuông 2x2 (theo chiều kim đồng hồ từ góc trên trái), mỗi lần xoay 1/4 vòng theo chiều kim đồng hồ."""
    rot = lambda c, t: tuple(c[(i - t) % 4] for i in range(4))
    s0 = tuple(cells)
    s1 = rot(s0, 1)
    ok = rot(s1, k)
    mir = (ok[1], ok[0], ok[3], ok[2])
    pick, let = pick_fig(ok, [rot(ok, 1), rot(ok, 3), rot(ok, 2), mir], (cells, k))

    def sq(ox, oy, c, z=26):
        return "".join(R(ox + dx * z, oy + dy * z, z, z, HEX[v], .85) + T(ox + dx * z + z / 2, oy + dy * z + z * .68, v[0].upper(), 15, fill="#111827", bold=True) for (dx, dy), v in zip(((0, 0), (1, 0), (1, 1), (0, 1)), c))
    b = sq(60, 24, s0) + T(86, 94, "Figure 1", 12) + T(150, 46, "turn", 12) + L(126, 52, 172, 52) + P([(172, 46), (180, 52), (172, 58)], INK, 1) + sq(190, 24, s1) + T(216, 94, "Figure 2", 12) + T(292, 46, f"turn {k} more times", 10) + L(250, 52, 336, 52) + P([(336, 46), (344, 52), (336, 58)], INK, 1) + R(354, 24, 52, 52) + T(380, 60, "?", 26, bold=True)
    for i, c in enumerate(pick):
        b += T(16 + i * 86, 146, "ABCDE"[i], 16, bold=True) + sq(28 + i * 86, 114, c, 24)
    n = k % 4
    return Q("f03", f"Each time, Jane turns the square clockwise as shown from Figure 1 to Figure 2. If she turns Figure 2 another {k} times, which figure does she get?", f"Mỗi lần Jane xoay hình vuông theo chiều kim đồng hồ như từ Hình 1 sang Hình 2. Xoay Hình 2 thêm {k} lần nữa thì được hình nào?", let, [],
             ["Xoay 4 lần thì hình trở lại như cũ.", f"{k} : 4 = {k // 4}" + (f" dư {n}. Chỉ cần xoay Hình 2 thêm {n} lần." if n else ", chia hết. Hình giống hệt Hình 2."), f"Làm vậy được hình {let}.", "Dễ sai: xoay từ Hình 1. Đề nói xoay tiếp từ Hình 2."], svg(440, 172, b, 460), fig=True)


def g_course(n, brk, start, name="Riley"):
    d = (n - 1) * (brk + 1)
    i = DAYS.index(start)
    a = DAYS[(i + d) % 7]
    return Q("f04", f"{name} joins a Maths course with {n} lessons. Between any two consecutive lessons, there is a {brk}-day break. If the first lesson is on {start}, which day of the week is the last lesson?", f"{name} học khóa Toán {n} buổi. Giữa hai buổi liền nhau nghỉ {brk} ngày. Buổi đầu vào {VD[start]}, buổi cuối vào thứ mấy?", a, [DAYS[(i + d + k) % 7] for k in (1, 6, 2, 5)],
             [f"Nghỉ {brk} ngày ở giữa thì buổi sau cách buổi trước {brk} + 1 = {brk + 1} ngày.", f"Từ buổi 1 đến buổi {n} có {n - 1} khoảng: {n - 1} × {brk + 1} = {d} ngày.", f"{d} : 7 = {d // 7}" + (f" dư {d % 7}. Từ {start} đếm tiến {d % 7} ngày: {a} ({VD[a]})." if d % 7 else f", chia hết, nên vẫn là {a} ({VD[a]})."),
              f"Dễ sai: lấy khoảng cách là {brk} ngày, hoặc lấy {n} khoảng thay vì {n - 1}."])


def g_lastday(day, d, month, vi_month, last):
    i, k = DAYS.index(day), last - d
    a = DAYS[(i + k) % 7]
    return Q("f04", f"Today is {day}, {d} {month}. Which day of the week is the last day of this month?", f"Hôm nay là {VD[day]}, ngày {d} {vi_month}. Ngày cuối cùng của tháng này là thứ mấy?", a, [DAYS[(i + k + j) % 7] for j in (1, 6, 3, 4)],
             [f"{vi_month[0].upper() + vi_month[1:]} có {last} ngày, nên ngày cuối là ngày {last}.", f"Từ ngày {d} đến ngày {last}: {last} − {d} = {k} ngày.", f"{k} : 7 = {k // 7}" + (f" dư {k % 7}. Từ {day} đếm tiến {k % 7} ngày: {a} ({VD[a]})." if k % 7 else f", chia hết, nên vẫn là {a} ({VD[a]})."), "Mẹo nhớ tháng có 31 ngày: nắm tay lại, khớp ngón tay nhô lên là 31 ngày, chỗ lõm là 30 ngày (riêng tháng 2 có 28 hoặc 29)."])


# ================================================================== BÀI 3. Giả thiết tạm, gấp cắt
def g_legs(n, legs, ask):
    r = (legs - 2 * n) // 2
    c = n - r
    assert 2 * c + 4 * r == legs and c > 0 and r > 0
    if ask == "rabbits":
        a, o = r, c
        sol = [f"Hỏi số thỏ, nên giả sử tất cả {n} con đều là gà: {n} × 2 = {2 * n} chân.", f"Thiếu so với thật: {legs} − {2 * n} = {legs - 2 * n} chân.", "Mỗi con thỏ bị coi là gà thì thiếu 4 − 2 = 2 chân.", f"Số thỏ: {legs - 2 * n} : 2 = {r} con."]
    else:
        a, o = c, r
        sol = [f"Hỏi số gà, nên giả sử tất cả {n} con đều là thỏ: {n} × 4 = {4 * n} chân.", f"Thừa so với thật: {4 * n} − {legs} = {4 * n - legs} chân.", "Mỗi con gà bị coi là thỏ thì thừa 4 − 2 = 2 chân.", f"Số gà: {4 * n - legs} : 2 = {c} con."]
    return Q("f07", f"There are {n} chickens and rabbits on a farm. They have {legs} legs in total. How many {ask} are there?", f"Trang trại có {n} con gà và thỏ, tất cả {legs} cái chân. Có bao nhiêu con {'thỏ' if ask == 'rabbits' else 'gà'}?", a, [o, a + 1, a - 1, a + 2, a + 4], sol + [f"Thử lại: {c} × 2 + {r} × 4 = {legs}. Đúng."])


def _hole(x, y, k, z=1.0):
    if k == "o":
        return C(x, y, 5 * z, "#fff", w=1.5)
    if k == "s":
        return R(x - 4.5 * z, y - 4.5 * z, 9 * z, 9 * z, "#fff", 1, 1.5)
    return P([(x - 5.5 * z, y + 4.5 * z), (x + 5.5 * z, y + 4.5 * z), (x, y - 5.5 * z)], "#fff", 1, 1.5)


def g_punch(holes, diag=False):
    """Gấp hai lần rồi đục lỗ; hỏi mở ra trông thế nào. holes = [(kiểu, u, v)] trên miếng gấp, tâm giấy là (0,0).
    diag=False: miếng gấp là góc dưới phải; diag=True: gấp theo hai đường chéo, miếng gấp là tam giác bên phải (|v| < u)."""
    if diag:
        G = [lambda x, y: (x, y), lambda x, y: (y, x), lambda x, y: (-y, -x), lambda x, y: (-x, -y)]
        assert all(abs(v) < u - .12 for _, u, v in holes)
    else:
        G = [lambda x, y: (x, y), lambda x, y: (-x, y), lambda x, y: (x, -y), lambda x, y: (-x, -y)]
    rd = lambda s: tuple(sorted((k, round(x, 2), round(y, 2)) for k, x, y in s))
    full = lambda hs, g=G: rd({(k, *f(u, v)) for k, u, v in hs for f in g})
    ok = full(holes)
    if diag:
        turn = [lambda x, y: (x, y), lambda x, y: (-y, x), lambda x, y: (-x, -y), lambda x, y: (y, -x)]
        wr = [full(holes, turn), full([(k, u, -v) for k, u, v in holes]), full(holes, G[:2]), full(holes, G[::3]), full([(k, 1.15 - u if 1.15 - u > abs(v) + .12 else u - .25, v) for k, u, v in holes])]
    else:
        shift = [lambda x, y: (x, y), lambda x, y: (x - 1, y), lambda x, y: (x, y - 1), lambda x, y: (x - 1, y - 1)]
        wr = [full(holes, shift), full([(k, 1 - u, 1 - v) for k, u, v in holes]), full(holes, G[:2]), full([(k, 1 - u, v) for k, u, v in holes]), full([(k, u, 1 - v) for k, u, v in holes])]
    pick, let = pick_fig(ok, wr, holes)
    pap, z = "#93c5fd", 80

    def sheet(ox, oy, hs, z):
        return R(ox, oy, z, z, pap, .9) + "".join(_hole(ox + z / 2 + x * z / 2, oy + z / 2 + y * z / 2, k, .85) for k, x, y in hs)
    if diag:
        b = R(20, 12, z, z, pap, .9) + L(20, 12, 20 + z, 12 + z, 2, dash="6 5")
        b += P([(140, 12), (140 + z, 12), (140 + z, 12 + z)], pap, .9) + L(140 + z / 2, 12 + z / 2, 140 + z, 12, 2, dash="6 5")
        b += P([(262, 57), (262 + 45 * 1.0, 12), (262 + 45, 102)], pap, .9) + "".join(_hole(262 + u * 45, 57 + v * 45, k) for k, u, v in holes)
    else:
        b = R(20, 12, z, z, pap, .9) + L(20, 12 + z / 2, 20 + z, 12 + z / 2, 2, dash="6 5")
        b += R(140, 12 + z / 2, z, z / 2, pap, .9) + L(140 + z / 2, 12 + z / 2, 140 + z / 2, 12 + z, 2, dash="6 5")
        b += R(262, 12, z, z, pap, .9) + "".join(_hole(262 + u * z, 12 + v * z, k, 1.3) for k, u, v in holes)
    b += T(60, 118, "Fold 1", 12) + T(180, 118, "Fold 2", 12) + T(302, 118, "Cut holes" + (" (bigger view)" if not diag else ""), 12)
    for i, hs in enumerate(pick):
        b += T(12 + i * 92, 152, "ABCDE"[i], 16, bold=True) + sheet(24 + i * 92, 136, hs, 66)
    how = ("The first fold is along one diagonal, the second fold is along the other diagonal.", "Lần một gấp theo một đường chéo (phần dưới bên trái gấp lên), lần hai gấp theo đường chéo còn lại (phần bên trên gấp xuống).") if diag else ("First the top half is folded down, then the left half is folded to the right.", "Lần một gấp nửa trên xuống, lần hai gấp nửa trái sang phải.")
    n = len(ok)
    nm = {"o": "tròn", "s": "vuông"}
    if diag:
        where = ["Phần giấy bên phải (giữa hai đường chéo) phải giống hệt miếng gấp. Từ đó soi gương qua hai đường chéo để ra ba phần còn lại."]
    else:
        where = ["Góc trên bên trái của miếng gấp là TÂM tờ giấy. Phần dưới bên phải của tờ giấy mở ra phải giống hệt miếng gấp."]
        where += [f"Lỗ {nm[k]}: {'gần' if u < .5 else 'xa'} chỗ gấp dọc nên hai lỗ trái và phải nằm {'gần' if u < .5 else 'xa'} nhau; {'gần' if v < .5 else 'xa'} chỗ gấp ngang nên hai lỗ trên và dưới nằm {'gần' if v < .5 else 'xa'} nhau." for k, u, v in holes]
    return Q("f20", f"Jack folds a square sheet of paper in half twice and cuts out some small holes as shown below. {how[0]} What does the paper look like after he unfolds it?", f"Jack gấp đôi tờ giấy vuông hai lần rồi cắt vài lỗ nhỏ. {how[1]} Mở ra thì tờ giấy trông như thế nào?", let, [],
             ["Mở giấy từng bước, đi ngược lại thứ tự gấp. Mỗi lần mở, vẽ thêm lỗ ĐỐI XỨNG qua chỗ gấp (như soi gương).", f"Miếng gấp có {len(holes)} lỗ. Mở một lần được {2 * len(holes)} lỗ, mở hai lần được {n} lỗ. Gạch bỏ hình không có đủ {n} lỗ.",
              *where, f"Đáp án là hình {let}.", "Dễ sai: chép y nguyên miếng gấp bốn lần. Phải lật ngược như soi gương."], svg(480, 212, b, 500), fig=True)


def g_circle(k):
    b = C(60, 62, 46, "#fde68a") + L(14, 62, 106, 62, 2, dash="6 5")
    b += f'<path d="M134 62 A46 46 0 0 0 226 62 Z" fill="#fde68a" stroke="{INK}" stroke-width="2"/>' + L(180, 62, 180, 108, 2, dash="6 5")
    b += f'<path d="M262 20 L262 104 A84 84 0 0 0 346 20 Z" fill="#fde68a" stroke="{INK}" stroke-width="2"/>'
    for i in range(1, k + 1):
        t = math.radians(90 * i / (k + 1))
        b += L(262, 20, 262 + 84 * math.cos(t), 20 + 84 * math.sin(t), 3.5, RED)
    b += T(60, 128, "Fold 1", 12) + T(180, 128, "Fold 2", 12) + T(302, 128, "Cut (red lines)", 12)
    a = 4 * k
    return Q("f20", f"Anna folds a round piece of paper in half twice, then cuts along the {k} red lines from the centre as shown below. How many pieces of paper does she get?", f"Anna gấp đôi tờ giấy tròn hai lần rồi cắt theo {k} đường đỏ đi từ tâm. Bạn được bao nhiêu mảnh giấy?", a, [4 * (k + 1), k + 1, a + 2, a - 2, 2 * k],
             [f"Miếng gấp có 4 lớp giấy. Mở ra thì mỗi đường đỏ thành 4 đường cắt, tất cả {k} × 4 = {a} đường cắt đi từ tâm.", f"Có {a} đường cắt từ tâm thì hình tròn chia thành {a} mảnh (giống cắt bánh pizza).", f"Dễ sai: miếng gấp chia thành {k + 1} phần, lấy {k + 1} × 4 = {4 * (k + 1)}. Hai phần ở mép gấp dính sang lớp bên cạnh, nên không tách thành mảnh riêng."], svg(370, 138, b, 420))


# ================================================================== BÀI 4. Thay thế, biểu đồ
def g_chain(a, b, c, f=("🍎", "🍌", "🍇")):
    x, y, z = f
    ans = a + c - b
    assert ans > 0
    return Q("f14", f"Each fruit stands for a number: {x} + {x} + {x} = {3 * a} ; {y} + {y} + {x} = {2 * b + a} ; {z} + {y} + {x} = {a + b + c}. Find the value of {x} + {z} − {y}.", "Mỗi loại quả thay cho một số. Tính giá trị của dòng cuối.", ans, [a + b + c, a + c, ans + 1, ans - 1, ans + 2],
             [f"Dòng 1: 3 quả {x} là {3 * a}, nên {x} = {3 * a} : 3 = {a}.", f"Dòng 2: 2 quả {y} là {2 * b + a} − {a} = {2 * b}, nên {y} = {b}.", f"Dòng 3: {z} = {a + b + c} − {a} − {b} = {c}.", f"{a} + {c} − {b} = {ans}."])


def g_two_lines(a, b, m, n):
    """a + b = s ; m*a + n*b = t, m < n. Hỏi a."""
    s, t, k = a + b, m * a + n * b, m
    A, B = "🔴", "🟦"
    return Q("f14", f"Each shape stands for a number: {A} + {B} = {s} ; {' + '.join([A] * m + [B] * n)} = {t}. Find the value of {A}.", "Mỗi hình thay cho một số. Tìm giá trị của hình tròn đỏ.", a, [b, a + 1, a - 1, t - k * s, s, a + 2],
             [f"Trong dòng 2 lấy ra {k} cặp, mỗi cặp có một hình tròn và một hình vuông: {k} × {s} = {k * s}.", f"Còn lại {n - k} hình vuông: {t} − {k * s} = {(n - k) * b}, nên một hình vuông là {b}.", f"Hình tròn: {s} − {b} = {a}.", f"Dễ sai: chọn {b}, đó là số của hình vuông."])


def g_fruit(st, given):
    """dâu + chanh = nho ; 2 chanh = dâu + nho ; dâu = st (given='one') hoặc 2 dâu + nho = 5*st (given='five')."""
    le, gr = 2 * st, 3 * st
    assert st + le == gr and 2 * le == st + gr
    last = (f"A strawberry weighs {st} g.", f"Một quả dâu nặng {st} g.") if given == "one" else (f"Two strawberries and a bunch of grapes weigh {5 * st} g together.", f"Hai quả dâu và một chùm nho nặng tất cả {5 * st} g.")
    s = ["Cân 1: nho = dâu + chanh.", "Cân 2: chanh + chanh = dâu + nho. Thay nho bằng dâu + chanh: chanh + chanh = dâu + dâu + chanh.", "Bỏ một quả chanh ở cả hai bên: chanh = dâu + dâu. Một quả chanh nặng bằng 2 quả dâu.", "Vậy nho = dâu + chanh, nặng bằng 3 quả dâu."]
    s += [f"Nho nặng 3 × {st} = {gr} g."] if given == "one" else [f"Hai quả dâu và chùm nho nặng bằng 5 quả dâu, là {5 * st} g. Một quả dâu: {5 * st} : 5 = {st} g.", f"Nho nặng 3 × {st} = {gr} g."]
    b = ""
    for i, (l, r) in enumerate((("🍓🍋", "🍇"), ("🍋🍋", "🍓🍇"))):
        ox = 14 + i * 190
        b += L(ox, 50, ox + 150, 50, 3) + P([(ox + 75, 50), (ox + 58, 82), (ox + 92, 82)]) + T(ox + 30, 42, l, 26) + T(ox + 120, 42, r, 26)
    return Q("f14", f"The scales below are balanced: one strawberry and one lemon weigh the same as a bunch of grapes; two lemons weigh the same as one strawberry and a bunch of grapes. {last[0]} What is the weight of the bunch of grapes?",
             f"Hai cân đều thăng bằng: một dâu và một chanh nặng bằng một chùm nho; hai chanh nặng bằng một dâu và một chùm nho. {last[1]} Chùm nho nặng bao nhiêu?", gr, [le, st, gr + st, gr - 5, gr + 5], s, svg(360, 92, b, 400), unit="g")


def g_balls(w, p):
    """2 đen = 2 trắng + p ; 3 đen + trắng = đen + q."""
    assert p % 2 == 0
    bl = w + p // 2
    q = 2 * bl + w
    b = ""
    for i, (l, r) in enumerate((("⚫⚫", f"⚪⚪ + {p} g"), ("⚫⚫⚫⚪", f"⚫ + {q} g"))):
        ox = 14 + i * 205
        b += L(ox, 50, ox + 175, 50, 3) + P([(ox + 87, 50), (ox + 70, 82), (ox + 104, 82)]) + T(ox + 40, 42, l, 17) + T(ox + 134, 42, r, 15)
    return Q("f14", f"The scales below are balanced. All black balls have the same weight, and all white balls have the same weight. Find the weight of a black ball.", "Hai cân đều thăng bằng. Các bóng đen nặng bằng nhau, các bóng trắng nặng bằng nhau. Một quả bóng đen nặng bao nhiêu?", bl, [w, bl + 2, bl - 1, q // 3, bl + 1],
             ["Cân 2: bỏ một bóng đen ở cả hai bên, còn 2 bóng đen và 1 bóng trắng nặng " + f"{q} g.", f"Cân 1: 2 bóng đen nặng bằng 2 bóng trắng và {p} g. Thay vào: 3 bóng trắng và {p} g nặng {q} g.", f"3 bóng trắng: {q} − {p} = {3 * w} g, nên một bóng trắng nặng {w} g.", f"2 bóng đen: 2 × {w} + {p} = {2 * bl} g. Một bóng đen nặng {bl} g.", f"Dễ sai: dừng lại ở bóng trắng ({w} g)."], svg(410, 92, b, 430), unit="g")


def g_bags(a, c):
    """A + B + C = B + p ; A = C + d ; 2A = B."""
    b_, p, d = 2 * a, a + c, a - c
    assert d > 0
    return Q("f14", f"Three bags A, B and C are put on balanced scales. Bags A, B and C together weigh the same as bag B and a {p} kg weight. Bag A weighs the same as bag C and a {d} kg weight. Two bags like A weigh the same as bag B. Find the total weight of A, B and C.",
             f"Ba túi A, B, C trên các cân thăng bằng. A, B, C cộng lại nặng bằng túi B và quả cân {p} kg. Túi A nặng bằng túi C và quả cân {d} kg. Hai túi A nặng bằng túi B. Tìm tổng cân nặng của A, B và C.", a + b_ + c, [p, b_, p + d, a + b_, a + b_ + c + 10],
             [f"Cân 1: bỏ túi B ở hai bên, A + C = {p} kg.", f"Cân 2: A hơn C {d} kg. Biết tổng và hiệu: A = ({p} + {d}) : 2 = {a} kg, C = {p} − {a} = {c} kg.", f"Cân 3: B = 2 × {a} = {b_} kg.", f"Tổng: {a} + {b_} + {c} = {a + b_ + c} kg."], unit="kg")


def g_bar_all(labels, units, i, j, val, kind, thing, vi):
    """kind 'diff': i hơn j là val; kind 'top2': hai cột dài nhất cộng lại là val. Hỏi tổng tất cả."""
    k = units[i] - units[j] if kind == "diff" else units[i] + units[j]
    one = val // k
    assert one * k == val and k > 0 and (kind == "diff" or sorted(units)[-2:] == sorted((units[i], units[j])))
    t = sum(units)
    cond = (f"Team {labels[i]} has {val} more {thing} than team {labels[j]}.", f"Đội {labels[i]} nhiều hơn đội {labels[j]} {val}.") if kind == "diff" else (f"The two teams with the most {thing} have {val} {thing} in total.", f"Hai đội nhiều nhất có tổng {val}.")
    s1 = f"Đội {labels[i]} dài {units[i]} khoảng, đội {labels[j]} dài {units[j]} khoảng, " + (f"chênh nhau {k} khoảng." if kind == "diff" else f"cộng lại {k} khoảng.")
    return Q("f23", f"The bar graph shows the number of {thing} of {len(labels)} teams, but the numbers on the graph are missing. {cond[0]} How many {thing} do all the teams have altogether?", f"Biểu đồ cho biết số {vi} của {len(labels)} đội nhưng thiếu con số. {cond[1]} Hỏi tất cả các đội có bao nhiêu {vi}?", t * one,
             [t, (t - 1) * one, (t + 1) * one, (t + 2) * one, t * one + val], ["Đếm số khoảng của từng cột.", s1, f"{k} khoảng là {val}, nên 1 khoảng là {val} : {k} = {one}.", f"Tất cả: {' + '.join(map(str, units))} = {t} khoảng, là {t} × {one} = {t * one}."], bars_svg(labels, [], units=units))


def g_bar_times(labels, vals, miss, step, k, thing, vi, ref=None):
    """Tổng gấp k lần cột ref (hoặc gấp k lần cột bị thiếu nếu ref=None). Hỏi cột bị thiếu."""
    rest = sum(v for i, v in enumerate(vals) if i != miss)
    a = vals[miss]
    known = " + ".join(str(v) for i, v in enumerate(vals) if i != miss)
    if ref is None:
        assert rest + a == k * a
        c, cv = f"The total number of {thing} is {k} times the number of {thing} who chose {labels[miss]}.", f"Tổng số {vi} gấp {k} lần số người chọn {labels[miss]}."
        sol = [f"Coi số người chọn {labels[miss]} là 1 phần thì tổng là {k} phần. Các cột còn lại là {k} − 1 = {k - 1} phần.", f"Các cột còn lại: {known} = {rest}.", f"1 phần: {rest} : {k - 1} = {a}.", f"Dễ sai: lấy {rest} : {k}. Tổng có cả cột bị thiếu."]
        wr = [rest // k, a * k, rest, a + step, a - step]
    else:
        assert rest + a == k * vals[ref]
        c, cv = f"The total number of {thing} is {k} times the number of {thing} who chose {labels[ref]}.", f"Tổng số {vi} gấp {k} lần số người chọn {labels[ref]}."
        sol = [f"Số người chọn {labels[ref]} là {vals[ref]}, nên tổng là {vals[ref]} × {k} = {k * vals[ref]}.", f"Các cột đã biết: {known} = {rest}.", f"Cột bị thiếu: {k * vals[ref]} − {rest} = {a}."]
        wr = [k * vals[ref], rest, a + step, a - step, a + 2 * step]
    return Q("f23", f"The bar graph shows the favourite colours of some {thing}. The bar of {labels[miss]} is missing. {c} How many {thing} chose {labels[miss]}?", f"Biểu đồ màu yêu thích, thiếu cột {labels[miss]}. {cv} Có bao nhiêu người chọn {labels[miss]}?", a, wr, sol, bars_svg(labels, vals, step, miss))


def g_scores(labels, vals, lo, hi, step):
    """Phần thưởng: từ lo điểm được bút, từ hi điểm được sách. Hỏi số bạn chỉ được bút."""
    st = [int(l.split("-")[0]) for l in labels]
    ins = [v for s, v in zip(st, vals) if lo <= s < hi]
    a, allp = sum(ins), sum(v for s, v in zip(st, vals) if s >= lo)
    return Q("f23", f"The graph shows the marks of students in an English contest. Every student with {lo} marks or more gets a pen, and every student with {hi} marks or more also gets a book. How many students get ONLY a pen?", f"Biểu đồ điểm thi Tiếng Anh. Từ {lo} điểm trở lên được một cái bút, từ {hi} điểm trở lên được thêm một quyển sách. Có bao nhiêu bạn CHỈ được bút?", a, [allp, allp - a, a + step, a - step, a + 2 * step],
             [f"Chỉ được bút nghĩa là từ {lo} điểm trở lên nhưng chưa tới {hi} điểm.", f"Các cột đó: {' + '.join(map(str, ins))} = {a} bạn.", f"Dễ sai: cộng cả các bạn từ {hi} điểm (được cả bút và sách), ra {allp}."], bars_svg(labels, vals, step))


# ================================================================== BÀI 5. Quan sát, suy luận
def _shape(x, y, k, r, fill="none"):
    if k == "circle":
        return C(x, y, r, fill)
    if k == "square":
        return R(x - r * .9, y - r * .9, r * 1.8, r * 1.8, fill)
    if k == "diamond":
        return P([(x, y - r * 1.15), (x + r * 1.15, y), (x, y + r * 1.15), (x - r * 1.15, y)], fill, 1)
    if k == "triangle":
        return P([(x, y - r), (x + r, y + r * .8), (x - r, y + r * .8)], fill, 1)
    if k == "plus":
        return L(x - r, y, x + r, y, 3) + L(x, y - r, x, y + r, 3)
    raise KeyError(k)


VS = {"circle": "hình tròn", "square": "hình vuông", "diamond": "hình thoi", "triangle": "hình tam giác", "plus": "dấu cộng"}


def g_latin(outs, ins, os_, is_):
    """Bảng 3x3 kiểu loại trừ: mỗi hàng đủ 3 hình ngoài và 3 hình trong. outs/ins: 3 hàng là 3 hoán vị."""
    for t in (outs, ins):
        assert all(sorted(r) == [0, 1, 2] for r in t)
    ok = (outs[2][2], ins[2][2])
    o, i = ok
    wr = [(o, (i + 1) % 3), (o, (i + 2) % 3), ((o + 1) % 3, i), ((o + 2) % 3, i)]
    pick, let = pick_fig(ok, wr, (outs, ins))
    cell = lambda x, y, c: _shape(x, y, os_[c[0]], 21) + _shape(x, y, is_[c[1]], 8, INK)
    b = ""
    for r in range(3):
        for c in range(3):
            x, y = 120 + c * 62, 38 + r * 62
            b += R(x - 31, y - 31, 62, 62, sw=1.2) + (T(x, y + 10, "?", 30, bold=True) if r == c == 2 else cell(x, y, (outs[r][c], ins[r][c])))
    for k, c in enumerate(pick):
        b += T(14 + k * 76, 238, "ABCDE"[k], 16, bold=True) + cell(48 + k * 76, 232, c)
    return Q("f25", "Which figure should replace the question mark?", "Hình nào thay cho dấu hỏi?", let, [],
             ["Đây là quy luật loại trừ: mỗi hàng có đủ ba hình bên ngoài và đủ ba hình bên trong, không hình nào lặp lại.", f"Hàng cuối đã có hình ngoài là {VS[os_[outs[2][0]]]} và {VS[os_[outs[2][1]]]}, nên còn thiếu {VS[os_[o]]}.",
              f"Hàng cuối đã có hình trong là {VS[is_[ins[2][0]]]} và {VS[is_[ins[2][1]]]}, nên còn thiếu {VS[is_[i]]}.", f"Chọn hình {let}: bên ngoài là {VS[os_[o]]}, bên trong là {VS[is_[i]]}."], svg(390, 268, b, 400), fig=True)


def g_overlay(rows):
    """Chồng hai lưới 3x3: ô tô ở cả hai hình thì mất, ô chỉ tô ở một hình thì giữ. rows = 3 cặp chuỗi 9 ký tự."""
    S = lambda s: frozenset(i for i, c in enumerate(s) if c == "#")
    rows = [(S(a), S(b)) for a, b in rows]
    assert all(a & b and a ^ b for a, b in rows)
    A, B = rows[2]
    ok = A ^ B
    pick, let = pick_fig(ok, [A | B, A & B, A - B, B - A, frozenset(range(9)) - ok], (sorted(A), sorted(B)))

    def g(ox, oy, s, z=20):
        return "".join(R(ox + (i % 3) * z, oy + i // 3 * z, z, z, BLUE if i in s else "none", .85, 1.3) for i in range(9))
    b = ""
    for r, (a, c) in enumerate(rows):
        y = 8 + r * 70
        b += g(50, y, a) + T(135, y + 38, "+", 24) + g(160, y, c) + L(236, y + 30, 262, y + 30) + P([(262, y + 24), (270, y + 30), (262, y + 36)], INK, 1)
        b += g(286, y, a ^ c) if r < 2 else T(316, y + 42, "?", 34, bold=True)
    for k, s in enumerate(pick):
        b += T(12 + k * 80, 250, "ABCDE"[k], 16, bold=True) + g(24 + k * 80, 228, s, 16)
    return Q("f25", "Look at the first two rows to find the rule. Which figure should replace the question mark?", "Nhìn hai hàng đầu để tìm quy luật. Hình nào thay cho dấu hỏi?", let, [],
             ["Chồng hai hình lên nhau rồi so từng ô.", "Ô được tô ở CẢ HAI hình thì biến mất (thành trắng). Ô chỉ được tô ở MỘT hình thì giữ lại.", f"Hàng cuối: có {len(A & B)} ô bị trùng nên mất, còn lại {len(ok)} ô.", f"Đáp án là hình {let}.", "Dễ sai: gộp tất cả các ô lại mà không xóa ô trùng. Phải kiểm tra quy luật với cả hai hàng đầu."], svg(410, 286, b, 420), fig=True)


def g_needles(a0, da, b0, db):
    """Hai kim: kim dài đỏ quay da bước, kim ngắn xanh quay db bước (mỗi bước 45 độ, dương là theo chiều kim đồng hồ)."""
    seq = [((a0 + da * i) % 8, (b0 + db * i) % 8) for i in range(4)]
    ok = seq[3]
    x, y = ok
    wr = [w for w in (((x + da) % 8, y), (x, (y - db) % 8), ((x - da) % 8, y), (x, (y + db) % 8), ((x + 4) % 8, y), (x, (y + 4) % 8)) if w[0] != w[1]]
    assert all(p != q for p, q in seq)
    pick, let = pick_fig(ok, wr, seq)

    def dial(ox, oy, s, r=32):
        p = lambda t, k: (ox + k * math.sin(math.radians(45 * t)), oy - k * math.cos(math.radians(45 * t)))
        return C(ox, oy, r, w=1.5) + "".join(C(*p(t, r - 4), 1.6, INK, w=0) for t in range(8)) + L(ox, oy, *p(s[0], r - 7), 4, RED) + L(ox, oy, *p(s[1], r * .5), 6, BLUE) + C(ox, oy, 3, INK)
    b = "".join(dial(50 + i * 96, 42, seq[i]) for i in range(3)) + T(338, 54, "?", 34, bold=True)
    for i, s in enumerate(pick):
        b += T(10 + i * 84, 130, "ABCDE"[i], 16, bold=True) + dial(48 + i * 84, 126, s, 26)
    w = lambda d: f"{abs(d)} nấc {'theo' if d > 0 else 'ngược'} chiều kim đồng hồ"
    return Q("f03", "Which figure comes next in the pattern below?", "Hình nào tiếp theo trong quy luật dưới đây?", let, [], ["Nhìn từng kim một. Vòng tròn có 8 nấc.", f"Kim dài màu đỏ mỗi lần quay {w(da)}.", f"Kim ngắn màu xanh mỗi lần quay {w(db)}.", f"Quay thêm một lần từ hình thứ ba thì được hình {let}.", "Dễ sai: chỉ kiểm tra một kim. Gạch bỏ đáp án sai kim đỏ trước, rồi xem kim xanh."], svg(430, 162, b, 440), fig=True)


def g_swap(rows):
    """Hai hình đổi phần bên trong cho nhau. rows = 3 lần ((ngoài, trong), (ngoài, trong))."""
    f = lambda p: ((p[0][0], p[1][1]), (p[1][0], p[0][1]))
    ok = f(rows[2])
    (a, i), (c, j) = rows[2]
    pick, let = pick_fig(ok, [rows[2], ((a, i), (c, i)), ((a, j), (c, j)), ((c, j), (a, i)), ((c, i), (a, j))], rows)
    cell = lambda x, y, k, z=1: _shape(x, y, k[0], 20 * z) + _shape(x, y, k[1], 8 * z, SHADE)
    b = ""
    for r, p in enumerate(rows):
        y = 32 + r * 58
        b += cell(60, y, p[0]) + cell(120, y, p[1]) + L(160, y, 196, y) + P([(196, y - 6), (204, y), (196, y + 6)], INK, 1)
        q = f(p)
        b += cell(245, y, q[0]) + cell(305, y, q[1]) if r < 2 else T(275, y + 12, "?", 34, bold=True)
    for k, p in enumerate(pick):
        b += T(10 + k * 104, 224, "ABCDE"[k], 16, bold=True) + cell(40 + k * 104, 218, p[0], .75) + cell(78 + k * 104, 218, p[1], .75)
    return Q("f25", "Look at the first two rows to find the rule. Which pair of figures should replace the question mark?", "Nhìn hai hàng đầu để tìm quy luật. Cặp hình nào thay cho dấu hỏi?", let, [],
             ["Hình bên ngoài giữ nguyên chỗ, hai hình nhỏ bên trong ĐỔI CHỖ cho nhau.", f"Hàng cuối: {VS[a]} đang chứa {VS[i]}, {VS[c]} đang chứa {VS[j]}.", f"Đổi chỗ: {VS[a]} chứa {VS[j]}, {VS[c]} chứa {VS[i]}. Đó là hình {let}."], svg(520, 246, b, 480), fig=True)


def g_order(en, vi, items, conds, ask, wrong_n, sol, code="f26"):
    """Xếp n vật vào vị trí 1..n theo gợi ý; hỏi vị trí của ask. Thử hết mọi cách xếp."""
    n = len(items)
    res = {dict(zip(items, p))[ask] for p in itertools.permutations(range(1, n + 1)) if all(c[2](dict(zip(items, p))) for c in conds)}
    assert len(res) == 1, res
    a = res.pop()
    return Q(code, en + " " + " ".join(c[0] for c in conds) + wrong_n[0], vi + " " + " ".join(c[1] for c in conds) + wrong_n[1], a, [x for x in range(1, n + 1) if x != a], sol(a))


def g_assign(names, nums, conds, ask, sol):
    res = {dict(zip(names, p))[ask] for p in itertools.permutations(nums) if all(c[2](dict(zip(names, p))) for c in conds)}
    assert len(res) == 1, res
    a = res.pop()
    return Q("f26", f"{', '.join(names[:-1])} and {names[-1]} each choose a different number from {', '.join(map(str, nums))}. " + " ".join(c[0] for c in conds) + f" Find {ask}'s number.", f"Mỗi bạn chọn một số khác nhau trong {', '.join(map(str, nums))}. " + " ".join(c[1] for c in conds) + f" Tìm số của {ask}.", a, [x for x in nums if x != a], sol(a))


def g_daytalk(says, k, sol):
    """says = [(tên, câu tiếng Anh, nghĩa, tập ngày đúng (0 = thứ Hai))]; đúng k câu đúng."""
    cnt = [sum(d in s[3] for s in says) for d in range(7)]
    ok = [d for d in range(7) if cnt[d] == k]
    assert len(ok) == 1, cnt
    a = DAYS[ok[0]]
    return Q("f26", f"{len(says)} friends are talking about the day of the week. " + " ".join(f'{n} says: "{e}"' for n, e, _, _ in says) + f" Exactly {k} of them are correct. Which day of the week is it today?", f"{len(says)} bạn nói về thứ trong tuần. " + " ".join(f"{n}: {v}." for n, _, v, _ in says) + f" Đúng {k} bạn nói đúng. Hôm nay là thứ mấy?", a,
             [DAYS[(ok[0] + j) % 7] for j in (1, 2, 5, 6)], ["Kẻ bảng 7 ngày. Với mỗi bạn, đánh dấu vào những ngày làm cho câu nói đúng."] + [f"{n}: đúng nếu hôm nay là {', '.join(VD[DAYS[d]] for d in sorted(s))}." for n, _, _, s in says] + [f"Cột có đúng {k} dấu là {VD[a]}. Hôm nay là {a}."] + sol)


def g_one_true(names, things, vis, a, a2, b, b2, c, c2, order=(0, 1, 2)):
    """Ba bạn, mỗi bạn nói 3 số và chỉ đúng 1. Cấu trúc: (a,b,c), (a2,b,c2), (a,b2,c2) cho nghiệm (a2, b2, c)."""
    rows = [(a, b, c), (a2, b, c2), (a, b2, c2)]
    cand = [{r[i] for r in rows} | {-1} for i in range(3)]
    sols = [v for v in itertools.product(*cand) if all(sum(x == y for x, y in zip(v, r)) == 1 for r in rows)]
    assert sols == [(a2, b2, c)], sols
    t = a2 + b2 + c
    say = lambda r, th: ", ".join(f"{r[i]} {th[i]}" for i in order[:2]) + (" and " if th is things else " và ") + f"{r[order[2]]} {th[order[2]]}"
    return Q("f26", f"{names[0]}, {names[1]} and {names[2]} talk about the things in a box. " + " ".join(f'{n} says: "There are {say(r, things)}."' for n, r in zip(names, rows)) + " Each of them is correct about exactly ONE thing and wrong about the other two. How many things are there in the box altogether?",
             "Ba bạn nói về đồ vật trong hộp. " + " ".join(f"{n}: có {say(r, vis)}." for n, r in zip(names, rows)) + " Mỗi bạn chỉ nói đúng về MỘT loại, sai về hai loại kia. Hỏi trong hộp có tất cả bao nhiêu đồ vật?", t, [a + b + c, a + b2 + c2, a2 + b + c2, t + 1, t - 1, t + 2],
             [f"Kẻ bảng ba bạn, ba loại đồ vật. {names[0]} chỉ đúng một loại, nên thử từng loại.",
              f"Thử 1: có {a} {vis[0]}. Khi đó {names[0]} và {names[2]} đều đã đúng một lần, nên các số còn lại của hai bạn phải sai. {names[1]} chỉ còn có thể đúng ở số {vis[1]} ({b}) hoặc số {vis[2]} ({c2}), nhưng {b} là số {names[0]} nói, {c2} là số {names[2]} nói, nên bạn đó sẽ đúng hai lần. Loại.",
              f"Thử 2: có {b} {vis[1]}. Khi đó {names[0]} và {names[1]} đều đã đúng một lần. {names[2]} phải đúng ở {a} {vis[0]} hoặc {c2} {vis[2]}, nhưng hai số này trùng với {names[0]} hoặc {names[1]}. Loại.",
              f"Thử 3: có {c} {vis[2]}. Khi đó {names[1]} sai về {vis[2]} và {vis[1]}, nên đúng về {vis[0]}: {a2}. {names[2]} đúng về {vis[1]}: {b2}. Mọi điều kiện đều hợp.", f"Tổng: {a2} + {b2} + {c} = {t}."])


def g_guess(x, y, c):
    """Đoán xc: đúng một chữ số, sai vị trí. Đoán yc: đúng một chữ số, đúng vị trí. Đáp số yx."""
    ok = [n for n in range(10, 100) if n // 10 != n % 10
          and (n % 10 == x) + (n // 10 == c) == 1 and n // 10 != x and n % 10 != c
          and (n // 10 == y) + (n % 10 == c) == 1 and n % 10 != y and n // 10 != c]
    a = y * 10 + x
    assert ok == [a], ok
    return Q("f26", f"Tom writes a 2-digit number with two different digits. Mia guesses {x}{c}. Tom says: \"One digit is correct, but it is in the wrong place.\" Mia guesses {y}{c}. Tom says: \"One digit is correct, and it is in the right place.\" What is Tom's number?", f"Tom viết một số có hai chữ số khác nhau. Mia đoán {x}{c}: đúng một chữ số nhưng sai vị trí. Mia đoán {y}{c}: đúng một chữ số và đúng vị trí. Tìm số của Tom.", a,
             [x * 10 + y, c * 10 + y, x * 10 + c, y * 10 + c, c * 10 + x], [f"Hai lần đoán đều có chữ số {c} ở hàng đơn vị. Nếu {c} đúng thì hai lần phải được trả lời giống nhau (cùng đúng vị trí hoặc cùng sai vị trí). Tom trả lời khác nhau, nên {c} không phải chữ số đúng.",
              f"Lần 1: chữ số {x} đúng nhưng sai vị trí, nên {x} ở hàng đơn vị.", f"Lần 2: chữ số {y} đúng và đúng vị trí, nên {y} ở hàng chục.", f"Số cần tìm là {a}."])


def g_line(sol):
    """Năm bạn xếp hàng, đúng một bạn nói sai."""
    names = ["Nam", "Lan", "Hoa", "Minh", "Vy"]
    st = {"Nam": lambda p: p["Nam"] == 1, "Lan": lambda p: p["Lan"] == 1, "Hoa": lambda p: p["Hoa"] == 2, "Minh": lambda p: p["Minh"] == p["Lan"] + 1, "Vy": lambda p: p["Vy"] == 5}
    res = set()
    for q in itertools.permutations(range(1, 6)):
        p = dict(zip(names, q))
        if sum(not f(p) for f in st.values()) == 1:
            res.add(next(n for n in names if p[n] == 3))
    assert len(res) == 1, res
    a = res.pop()
    return Q("f26", "Five friends stand in a line. Nam says: \"I am first.\" Lan says: \"I am first.\" Hoa says: \"I am second.\" Minh says: \"Lan is right in front of me.\" Vy says: \"I am last.\" Exactly one of them is wrong. Who is in the middle of the line?", "Năm bạn xếp một hàng. Nam: mình đứng đầu. Lan: mình đứng đầu. Hoa: mình đứng thứ hai. Minh: Lan đứng ngay trước mình. Vy: mình đứng cuối. Chỉ có đúng một bạn nói sai. Ai đứng chính giữa hàng?", a, [n for n in names if n != a], sol(a))


def g_suitcase(piles, times, known, ask):
    """piles: danh sách chồng, từ dưới lên; ai ở dưới đến trước. known {thứ tự: tên}; hỏi người thứ ask."""
    ns = [x for p in piles for x in p]
    res = set()
    for q in itertools.permutations(ns):
        if all(q[k - 1] == v for k, v in known.items()) and all(q.index(p[i]) < q.index(p[i + 1]) for p in piles for i in range(len(p) - 1)):
            res.add(q[ask - 1])
    assert len(res) == 1, res
    a = res.pop()
    b = ""
    for i, p in enumerate(piles):
        for j, x in enumerate(p):
            b += R(24 + i * 110, 92 - j * 32, 90, 28, HEX[["yellow", "pink", "green", "orange"][j % 4]], .8) + T(69 + i * 110, 112 - j * 32, x, 16, fill="#111827", bold=True)
    b += L(10, 122, 24 + len(piles) * 110, 122, 3)
    w = 44
    for k in range(len(times)):
        b += R(10 + k * w, 136, w, 26, SHADE, .35, 1.2) + T(10 + k * w + w / 2, 154, times[k], 13) + R(10 + k * w, 162, w, 26, sw=1.2) + T(10 + k * w + w / 2, 180, known.get(k + 1, "?" if k + 1 == ask else ""), 13, bold=True)
    pile = next(p for p in piles if a in p)
    return Q("f26", f"{len(ns)} passengers put their suitcases on piles one by one when they arrive at a station, as shown below. The table shows the time when each person arrived, but some names are missing. Who was the {nth(ask)} person to arrive?", f"{len(ns)} hành khách đến ga, lần lượt xếp va li thành chồng. Bảng cho biết giờ đến của từng người nhưng thiếu vài tên. Ai đến thứ {ask}?", a, [x for x in ns if x != a],
             ["Va li nằm dưới được đặt trước, nên người đó đến trước."] + a_sol(piles, known, ask, a, pile), svg(max(24 + len(piles) * 110, 20 + len(times) * w), 196, b, 400))


def a_sol(piles, known, ask, a, pile):
    left = [x for p in piles for x in p if x not in known.values()]
    out = [f"Những người chưa có trong bảng: {', '.join(left)}."]
    for x in left:
        if x == a:
            continue
        p = next(q for q in piles if x in q)
        up = [y for y in p[p.index(x) + 1:] if y in known.values() and next(k for k, v in known.items() if v == y) < ask]
        assert up, (x, "không loại được bằng một bước")
        out.append(f"Va li của {x} nằm dưới va li của {up[0]}, nên {x} đến trước {up[0]}, không thể là người thứ {ask}.")
    return out + [f"Chỉ còn {a}. Người đến thứ {ask} là {a}."]


# ================================================================== BÀI 6. Tổng tỉ, mặt khối
def g_age_sum(s, k):
    c = s // (k + 1)
    assert c * (k + 1) == s
    m = c * k
    return Q("f13", f"The sum of Anna's age and her mother's age is {s}. Her mother's age is {k} times Anna's age. How old is her mother?", f"Tổng tuổi Anna và mẹ là {s}. Tuổi mẹ gấp {k} lần tuổi Anna. Mẹ bao nhiêu tuổi?", m, [c, m + k, m - k, s // k, m + 1], [f"Tuổi Anna là 1 phần, tuổi mẹ là {k} phần, tất cả {k + 1} phần.", f"1 phần: {s} : {k + 1} = {c}, là tuổi Anna.", f"Tuổi mẹ: {c} × {k} = {m}.", f"Dễ sai: chọn {c}, đó là tuổi Anna. Đề hỏi tuổi mẹ."])


def g_park(total, inn, out, k):
    """Lúc đầu total ô tô và xe máy; thêm inn ô tô, bớt out xe máy thì ô tô gấp k lần xe máy. Hỏi xe máy lúc đầu."""
    n = total + inn - out
    m = n // (k + 1)
    assert m * (k + 1) == n
    a = m + out
    assert m * k - inn > 0 and (total - a + inn) == k * (a - out)
    return Q("f13", f"At first, there were {total} cars and motorbikes in a parking lot. After {inn} cars arrived and {out} motorbikes left, the number of cars is {k} times the number of motorbikes. How many motorbikes were there at first?", f"Lúc đầu bãi xe có {total} ô tô và xe máy. Thêm {inn} ô tô đến và {out} xe máy đi thì số ô tô gấp {k} lần số xe máy. Lúc đầu có bao nhiêu xe máy?", a, [m, total - a, m * k, a + 2, a - inn if a > inn else a + 5],
             [f"Số xe lúc sau: {total} + {inn} − {out} = {n}.", f"Lúc sau xe máy là 1 phần, ô tô là {k} phần: {n} : {k + 1} = {m} xe máy.", f"Lúc đầu có thêm {out} xe máy chưa đi: {m} + {out} = {a}.", f"Dễ sai: chọn {m}, đó là số xe máy LÚC SAU."])


def g_rope(total, k, n):
    s = total // (k + 1)
    lg = s * k
    assert s * (k + 1) == total and lg % n == 0
    p = lg // n
    a = min(s, p)
    assert s != p
    return Q("f13", f"Kayla cuts a {total} cm rope into 2 pieces. The longer piece is {k} times as long as the shorter piece. Then she cuts the longer piece into {n} equal pieces. What is the length of the SHORTEST piece she has now?", f"Kayla cắt sợi dây {total} cm thành 2 đoạn, đoạn dài gấp {k} lần đoạn ngắn. Rồi cắt đoạn dài thành {n} phần bằng nhau. Đoạn NGẮN NHẤT bây giờ dài bao nhiêu?", a, [max(s, p), lg, total // n, a + 2, a - 1],
             [f"Đoạn ngắn 1 phần, đoạn dài {k} phần: {total} : {k + 1} = {s} cm là đoạn ngắn.", f"Đoạn dài: {s} × {k} = {lg} cm. Cắt làm {n} phần, mỗi phần {lg} : {n} = {p} cm.", f"So sánh {s} cm và {p} cm: ngắn nhất là {a} cm.", "Dễ sai: chọn luôn đoạn ngắn lúc đầu mà không so sánh với các phần mới cắt."], unit="cm")


def g_sheep(total):
    n = total // 5
    assert n * 5 == total
    return Q("f13", f"A boy counts the heads and the legs of his sheep. The total number of heads and legs is {total}. How many EYES do his sheep have altogether?", f"Cậu bé đếm đầu và chân của đàn cừu, tất cả {total}. Đàn cừu có bao nhiêu con MẮT?", 2 * n, [n, 4 * n, 2 * n + 2, 2 * n - 2, total // 2], ["Mỗi con cừu có 1 đầu và 4 chân, là 5.", f"Số cừu: {total} : 5 = {n} con.", f"Mỗi con 2 mắt: {n} × 2 = {2 * n} con mắt.", f"Dễ sai: chọn {n}, đó là số con cừu."])


def g_sticks(r, g, total):
    n = total // (r + g)
    assert n * (r + g) == total
    a = n * (r - g)
    return Q("f13", f"To make one picture, Amy uses {r} red sticks and {g} green sticks. She uses {total} sticks in total. How many more red sticks than green sticks does she use?", f"Mỗi hình Amy dùng {r} que đỏ và {g} que xanh. Bạn dùng tất cả {total} que. Số que đỏ nhiều hơn số que xanh bao nhiêu?", a, [n * r, n * g, n, a + r - g, a - (r - g)], [f"Mỗi hình dùng {r} + {g} = {r + g} que.", f"Số hình: {total} : {r + g} = {n} hình.", f"Mỗi hình có que đỏ nhiều hơn que xanh {r} − {g} = {r - g} que. Tất cả: {n} × {r - g} = {a} que."])


def g_age_ago(s, y, k):
    n = s - 2 * y
    c = n // (k + 1)
    assert c * (k + 1) == n
    a = c + y
    return Q("f13", f"The sum of the ages of Ashley and her teacher is {s} now. {y} years ago, the teacher's age was {k} times Ashley's age. How old is Ashley now?", f"Tổng tuổi Ashley và cô giáo bây giờ là {s}. {y} năm trước, tuổi cô gấp {k} lần tuổi Ashley. Ashley bây giờ mấy tuổi?", a, [c, s // (k + 1), a + 1, a - 1, a + 2],
             [f"{y} năm trước, CẢ HAI người đều kém đi {y} tuổi, nên tổng tuổi là {s} − {y} − {y} = {n}.", f"Lúc đó Ashley là 1 phần, cô là {k} phần: {n} : {k + 1} = {c} tuổi.", f"Bây giờ Ashley: {c} + {y} = {a} tuổi.", f"Dễ sai: chỉ bớt {y} một lần, hoặc quên cộng lại {y} năm."])


def _views(h):
    front = sum(max(r[c] for r in h) for c in range(len(h[0])))
    right, top = sum(max(r) for r in h), sum(1 for r in h for x in r if x)
    H = lambda r, c: h[r][c] if 0 <= r < len(h) and 0 <= c < len(h[0]) else 0
    side = sum(max(0, h[r][c] - H(r + a, c + b)) for r in range(len(h)) for c in range(len(h[0])) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    assert side == 2 * front + 2 * right
    return front, right, top


def g_faces(h):
    f, r, t = _views(h)
    n, a = sum(map(sum, h)), 2 * (f + r + t)
    return Q("f22", f"{n} identical cubes are glued together to make the solid below. All the outside surfaces, including the bottom, are painted. How many cube faces are painted?", f"Dán {n} khối lập phương giống nhau thành hình dưới đây rồi sơn hết mặt ngoài, kể cả mặt đáy. Có bao nhiêu mặt vuông nhỏ được sơn?", a, [a - t, f + r + t, 6 * n, a + 2, a - 2],
             [f"Nhìn từ trước có {f} mặt, từ sau cũng {f} mặt.", f"Nhìn từ bên phải có {r} mặt, từ bên trái cũng {r} mặt.", f"Nhìn từ trên có {t} mặt, từ dưới cũng {t} mặt.", f"Tất cả: ({f} + {r} + {t}) × 2 = {a} mặt.", "Dễ sai: đọc lướt đề. Câu này sơn CẢ mặt đáy; câu nào ghi \"except for the bottom\" thì mới bỏ mặt đáy."], cubes_svg(h))


def g_two_colour(h):
    f, r, t = _views(h)
    n, a = sum(map(sum, h)), 2 * (r + t)
    return Q("f22", f"{n} identical cubes are glued together to make the solid below. All the faces seen from the front and from the back are painted red. All the remaining outside faces, including the bottom, are painted green. How many small square faces are green?", f"Dán {n} khối lập phương thành hình dưới đây. Mọi mặt nhìn thấy từ phía trước và phía sau sơn đỏ, các mặt ngoài còn lại (kể cả đáy) sơn xanh lá. Có bao nhiêu mặt vuông nhỏ màu xanh lá?", a, [2 * (f + r + t), 2 * f, a - t, r + t, a + 2],
             ["Không tính mặt trước và mặt sau vì đã sơn đỏ.", f"Mặt trên có {t}, mặt dưới có {t}.", f"Mặt bên phải: nhìn từ bên phải thấy {r} mặt, bên trái cũng {r} mặt.", f"Tất cả: ({t} + {r}) × 2 = {a} mặt."], cubes_svg(h))


# ================================================================== BÀI 7. Chu vi, diện tích
def _cells(rows, s=30):
    cells = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
    e = sum((r + a, c + b) not in cells for r, c in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return len(cells), e, svg(24 + s * max(map(len, rows)), 24 + s * len(rows), "".join(R(12 + c * s, 12 + r * s, s, s, SHADE, .35) for r, c in sorted(cells)), 40 + s * max(map(len, rows)))


def g_tiles(rows, side, given):
    """given 'total': cho tổng diện tích; 'each': diện tích mỗi ô; 'per': chu vi mỗi ô. Hỏi chu vi hình."""
    n, e, pic = _cells(rows)
    a = e * side
    c = {"total": (f"The total area of the figure is {n * side * side} cm².", f"Tổng diện tích của hình là {n * side * side} cm².", [f"Hình có {n} ô vuông. Mỗi ô: {n * side * side} : {n} = {side * side} cm².", f"{side} × {side} = {side * side}, nên cạnh mỗi ô là {side} cm."]),
         "each": (f"The area of each square is {side * side} cm².", f"Diện tích mỗi ô vuông là {side * side} cm².", [f"{side} × {side} = {side * side}, nên cạnh mỗi ô là {side} cm."]),
         "per": (f"The perimeter of each square is {4 * side} cm.", f"Chu vi mỗi ô vuông là {4 * side} cm.", [f"Cạnh mỗi ô: {4 * side} : 4 = {side} cm."])}[given]
    return Q("f21", f"The figure below is made of {n} identical squares. {c[0]} Find the perimeter of the figure.", f"Hình dưới đây ghép từ {n} ô vuông giống nhau. {c[1]} Tính chu vi của hình.", a, [n * 4 * side, a + 2 * side, a - 2 * side, n * side, e * side * side], c[2] + [f"Đếm số cạnh ô vuông ở viền ngoài: {e} cạnh.", f"Chu vi: {e} × {side} = {a} cm.", f"Dễ sai: lấy chu vi một ô nhân với {n}. Các cạnh nằm bên trong không thuộc chu vi."], pic, unit="cm")


def g_frame(w, h, t):
    W, H = w + 2 * t, h + 2 * t
    a, k = W * H - w * h, 180 / W
    b = R(40, 12, W * k, H * k, "#93c5fd", .7) + R(40 + t * k, 12 + t * k, w * k, h * k, "#fff", 1) + T(40 + W * k / 2, 18 + H * k / 2, "photo", 15, fill="#334155") + T(40 + W * k / 2, 30 + H * k, f"the frame is {t} cm wide on every side", 12)
    return Q("f21", f"A photo is {w} cm long and {h} cm wide. It is put inside a frame which is {t} cm wide on every side, as shown below. Find the area of the frame (the blue part).", f"Tấm ảnh dài {w} cm, rộng {h} cm, đặt trong khung có bề rộng {t} cm ở mọi phía. Tính diện tích khung (phần xanh).", a, [W * H, (w + t) * (h + t) - w * h, w * h, a + 4, a - 4 * t],
             [f"Khung thêm {t} cm ở CẢ HAI bên, nên cạnh lớn dài {w} + {t} + {t} = {W} cm, rộng {h} + {t} + {t} = {H} cm.", f"Diện tích cả khung và ảnh: {W} × {H} = {W * H} cm².", f"Diện tích ảnh: {w} × {h} = {w * h} cm².", f"Diện tích khung: {W * H} − {w * h} = {a} cm².", f"Dễ sai: chỉ cộng {t} cm một lần."], svg(260, 40 + H * k, b, 280), unit="cm²")


def g_overlap(side, ov):
    per_ov, W = 2 * (side + ov), 2 * side - ov
    a, k = 2 * (W + side), 200 / W
    b = R(20, 24, side * k, side * k, BLUE, .4) + R(20 + (side - ov) * k, 24, side * k, side * k, BLUE, .4) + T(20 + (side - ov / 2) * k, 18, f"{ov} cm", 13)
    return Q("f21", f"Two identical square papers overlap to make a rectangle as shown below. The overlapping part is a rectangle with perimeter {per_ov} cm and width {ov} cm. Find the perimeter of the whole rectangle.", f"Hai tờ giấy vuông giống nhau đặt chồng một phần, tạo thành hình chữ nhật. Phần chồng nhau có chu vi {per_ov} cm, rộng {ov} cm. Tính chu vi cả hình chữ nhật.", a, [2 * (2 * side + side), 8 * side - per_ov if 8 * side - per_ov != a else a + 4, a + 2 * ov, a - 2, 4 * side],
             [f"Phần chồng nhau: dài + rộng = {per_ov} : 2 = {per_ov // 2} cm, nên chiều dài là {per_ov // 2} − {ov} = {side} cm. Đó cũng là cạnh hình vuông.", f"Chiều dài cả hình: {side} + {side} − {ov} = {W} cm (phần chồng chỉ tính một lần).", f"Chu vi: ({W} + {side}) × 2 = {a} cm.", f"Dễ sai: lấy {side} + {side} mà quên bớt phần chồng nhau."], svg(240, 36 + side * k, b, 250), unit="cm")


def g_two_sq(a, b_):
    """Hai hình vuông nhỏ cạnh a (trên), b_ (dưới), a < b_, xếp dọc bên trái hình vuông lớn; chu vi phần trắng."""
    assert a < b_
    S = a + b_
    seg = [b_, S, a, b_, b_ - a, a]
    p, k = sum(seg), 150 / S
    assert p == 2 * S + 2 * b_
    b = R(20, 12, 150, 150) + R(20, 12, a * k, a * k, "#fca5a5", .8) + R(20, 12 + a * k, b_ * k, b_ * k, "#fdba74", .8) + T(20 + a * k / 2, 17 + a * k / 2, f"{a * a} cm²", 12) + T(20 + b_ * k / 2, 17 + a * k + b_ * k / 2, f"{b_ * b_} cm²", 13)
    return Q("f21", f"Two small squares fit exactly along one side of a big square, as shown below. The areas of the small squares are {a * a} cm² and {b_ * b_} cm². Find the perimeter of the white part.", f"Hai hình vuông nhỏ đặt vừa khít dọc một cạnh hình vuông lớn. Diện tích hai hình nhỏ là {a * a} cm² và {b_ * b_} cm². Tính chu vi phần màu trắng.", p, [4 * S, p - (b_ - a), p + 2 * a, S * S - a * a - b_ * b_, p - 6],
             [f"Cạnh hai hình vuông nhỏ: {a} cm và {b_} cm (vì {a} × {a} = {a * a}, {b_} × {b_} = {b_ * b_}). Cạnh hình lớn: {a} + {b_} = {S} cm.", f"Đi một vòng quanh phần trắng, bắt đầu từ cạnh trên: {S} − {a} = {b_}; cạnh phải {S}; cạnh dưới {S} − {b_} = {a}; đi lên {b_}; bậc ngang {b_} − {a} = {b_ - a}; đi lên {a}.", f"Chu vi: {' + '.join(map(str, seg))} = {p} cm.", "Dễ sai: quên đoạn bậc ngang ở giữa. Dùng bút đánh dấu từng đoạn đã cộng."], svg(190, 176, b, 210), unit="cm")


def g_mix(u):
    """2 hình chữ nhật nhỏ (4u x u) và 4 hình vuông (2u): hình lớn 6u x 4u."""
    p, a, k = 10 * u, 24 * u * u, 30
    b = "".join(R(14 + i * 2 * k, 12, 2 * k, 2 * k, "#a5b4fc", .8) for i in range(3)) + R(14 + 4 * k, 12 + 2 * k, 2 * k, 2 * k, "#a5b4fc", .8) + "".join(R(14, 12 + (2 + i) * k, 4 * k, k, "#fde047", .8) for i in range(2))
    return Q("f21", f"David puts 2 identical small rectangles and 4 identical squares together to make the big rectangle below. The perimeter of one small rectangle is {p} cm. Find the area of the big rectangle.", f"David ghép 2 hình chữ nhật nhỏ giống nhau và 4 hình vuông giống nhau thành hình chữ nhật lớn. Chu vi một hình chữ nhật nhỏ là {p} cm. Tính diện tích hình lớn.", a, [16 * u * u, 20 * u * u, a + 4 * u * u, 12 * u * u, p * 6],
             ["Coi chiều rộng hình chữ nhật nhỏ là 1 phần. Hai hình chữ nhật chồng lên nhau cao bằng một hình vuông, nên cạnh hình vuông là 2 phần.", "Chiều dài hình chữ nhật nhỏ bằng 2 hình vuông, là 4 phần.", f"Chu vi hình chữ nhật nhỏ: (4 + 1) × 2 = 10 phần. Một phần: {p} : 10 = {u} cm.", f"Hình lớn: dài 6 phần là {6 * u} cm, rộng 4 phần là {4 * u} cm.", f"Diện tích: {6 * u} × {4 * u} = {a} cm²."], svg(28 + 6 * k, 24 + 4 * k, b, 230), unit="cm²")


def g_corner(s):
    """3 hình vuông + 1 hình chữ nhật thành hình vuông lớn cạnh 3s."""
    k = 48
    b = R(14, 12, 3 * k, k, "#cbd5e1", .9) + R(14, 12 + k, 2 * k, 2 * k) + R(14 + 2 * k, 12 + k, k, k) + R(14 + 2 * k, 12 + 2 * k, k, k)
    return Q("f21", f"Candace puts 3 squares and 1 rectangle together to make a bigger square as shown below. The perimeter of the smallest square is {4 * s} cm. Find the perimeter of the shaded rectangle.", f"Candace ghép 3 hình vuông và 1 hình chữ nhật thành một hình vuông lớn. Chu vi hình vuông nhỏ nhất là {4 * s} cm. Tính chu vi hình chữ nhật tô đậm.", 8 * s, [6 * s, 12 * s, 10 * s, 4 * s, 3 * s * s],
             [f"Cạnh hình vuông nhỏ nhất: {4 * s} : 4 = {s} cm.", f"Hai hình vuông nhỏ xếp chồng cao bằng hình vuông vừa, nên cạnh hình vừa là {2 * s} cm.", f"Cạnh hình lớn: {2 * s} + {s} = {3 * s} cm.", f"Hình tô đậm dài {3 * s} cm, rộng {3 * s} − {2 * s} = {s} cm. Chu vi: ({3 * s} + {s}) × 2 = {8 * s} cm."], svg(28 + 3 * k, 24 + 3 * k, b, 190), unit="cm")


def g_rearrange(k, u):
    """1 hình vuông cạnh k phần và k hình chữ nhật k x 1; bỏ k - 2 hình, còn 2 hình đứng hai bên hình vuông."""
    p1, p2 = 2 * (2 * k + k), 2 * (k + 2 + k)
    d = (p1 - p2) * u
    a = p2 * u
    z = 84
    b = R(14, 12, z, z, "#c4b5fd", .8) + "".join(R(14 + z, 12 + i * z / k, z, z / k, "#fde047", .8) for i in range(k)) + T(14 + z, 116, "Jack", 14)
    x = 230
    b += R(x, 12, z / k, z, "#fde047", .8) + R(x + z / k, 12, z, z, "#c4b5fd", .8) + R(x + z / k + z, 12, z / k, z, "#fde047", .8) + T(x + z / k + z / 2, 116, "Jane", 14)
    away = {1: "one rectangle", 2: "two rectangles", 3: "three rectangles"}[k - 2]
    q = Q("f21", f"Jack puts one square and {k} identical rectangles together to make a big rectangle. Then Jane takes away {away} and rearranges the figure as shown below. The perimeter decreases by {d} cm. Find the perimeter of Jane's figure.", f"Jack ghép một hình vuông và {k} hình chữ nhật giống nhau thành hình chữ nhật lớn. Jane bỏ đi {k - 2} hình chữ nhật rồi xếp lại như hình. Chu vi giảm {d} cm. Tính chu vi hình của Jane.", a, [p1 * u, a - d, a + 2 * u, a - 2 * u, a + d + 2],
             [f"Coi chiều rộng hình chữ nhật nhỏ là 1 phần thì cạnh hình vuông là {k} phần, chiều dài hình chữ nhật nhỏ cũng {k} phần.", f"Hình của Jack: dài {k} + {k} = {2 * k} phần, rộng {k} phần. Chu vi: ({2 * k} + {k}) × 2 = {p1} phần.", f"Hình của Jane: dài 1 + {k} + 1 = {k + 2} phần, rộng {k} phần. Chu vi: ({k + 2} + {k}) × 2 = {p2} phần.",
              f"Giảm {p1} − {p2} = {p1 - p2} phần, là {d} cm. Một phần: {d} : {p1 - p2} = {u} cm.", f"Chu vi hình của Jane: {p2} × {u} = {a} cm.", f"Dễ sai: chọn {p1 * u} cm, đó là chu vi hình của Jack."], svg(max(360, x + int(2 * z / k) + z + 12), 126, b, 400), unit="cm")
    return dict(q, seed_pic=svg(360, 126, b, 400))  # giữ thứ tự lựa chọn của đề đã đăng


def g_u(W, left, d, base):
    """Mảnh đất chữ U: đáy W, cạnh trái left, khe bên phải sâu d; đáy dày base (không cho biết trong đề)."""
    right = d + base
    p = W + left + right + W + (left - base) + d
    assert p == 2 * (W + left + d) and base < left
    k, H = 150 / W, right
    x1, x2 = .4 * W, .62 * W
    pts = [(0, H - left), (x1, H - left), (x1, d), (x2, d), (x2, 0), (W, 0), (W, H), (0, H)]
    b = P([(50 + x * k, 14 + y * k) for x, y in pts], op=.35) + T(50 + W * k / 2, 32 + H * k, f"{W} m", 14) + T(44, 18 + (H - left / 2) * k, f"{left} m", 14, "end") + T(50 + x2 * k + 5, 18 + d * k / 2, f"{d} m", 13, "start")
    return Q("f21", "Mrs Wendy measures three sides of her land and shows them below. All the corners are right angles. Find the perimeter of her land.", "Cô Wendy đo ba cạnh của mảnh đất. Mọi góc đều là góc vuông. Tính chu vi mảnh đất.", p, [2 * (W + left), 2 * (W + d), W + left + d, p + 4, p - 8],
             [f"Các đoạn nằm ngang phía trên cộng lại bằng cạnh đáy: {W} m. Tất cả đoạn ngang: {W} × 2 = {2 * W} m.", f"Các đoạn đứng: cạnh trái {left} m và đoạn {d} m đã biết. Còn cạnh phải và đoạn đứng bên trái khe.", f"Cạnh phải dài hơn {d} m đúng bằng bề dày của đáy; đoạn đứng bên trái khe ngắn hơn {left} m cũng đúng bằng bề dày đó. Bù cho nhau, hai đoạn này cộng lại là {d} + {left} = {d + left} m.", f"Chu vi: {2 * W} + ({left} + {d}) × 2 = {p} m."], svg(230, 44 + H * k, b, 240), unit="m")


# ================================================================== BÀI 8. Liệt kê
def _list(code_en, vi, xs, sol, wr=()):
    n = len(xs)
    return Q("f16", code_en, vi, n, list(wr) + [n + 1, n - 1, n + 2, n - 2, n + 4], sol + [f"Có {n} số."])


def g_small_digits(k, kind):
    f = {"": lambda x: True, "even ": lambda x: x % 2 == 0, "odd ": lambda x: x % 2 == 1}[kind]
    xs = [x for x in range(10, 100) if x // 10 < k and x % 10 < k and f(x)]
    us = sorted({x % 10 for x in xs})
    v = {"": "", "even ": "chẵn ", "odd ": "lẻ "}[kind]
    return _list(f"How many 2-digit {kind}numbers have both digits smaller than {k}?", f"Có bao nhiêu số {v}có 2 chữ số mà cả hai chữ số đều nhỏ hơn {k}?", xs, [f"Hàng chục nhỏ hơn {k} và khác 0: từ 1 đến {k - 1}, có {k - 1} cách.", f"Hàng đơn vị nhỏ hơn {k}" + (f" và là số {v.strip()}" if v else "") + f": {', '.join(map(str, us))}, có {len(us)} cách" + (" (được là 0)." if 0 in us else "."), f"{k - 1} × {len(us)} = {len(xs)}."], [k * len(us), (k - 1) * (k - 1)])


def g_digit_sum2(s, kind):
    xs = [x for x in range(10, 100) if x // 10 + x % 10 == s and x % 2 == (kind == "odd")]
    v = {"odd": "lẻ", "even": "chẵn"}[kind]
    allx = [x for x in range(10, 100) if x // 10 + x % 10 == s]
    return _list(f"How many 2-digit {kind} numbers have a digit sum of {s}?", f"Có bao nhiêu số {v} có 2 chữ số mà tổng hai chữ số là {s}?", xs, [f"Viết hết các số có tổng hai chữ số là {s}: {', '.join(map(str, allx))}.", f"Chỉ giữ số {v}: {', '.join(map(str, xs))}."], [len(allx)])


def g_digit_prod(p):
    xs = [x for x in range(100, 1000) if math.prod(map(int, str(x))) == p]
    gr = {}
    for x in xs:
        gr.setdefault("".join(sorted(str(x))), []).append(x)
    return _list(f"How many 3-digit numbers have digits whose product is {p}?", f"Có bao nhiêu số có 3 chữ số mà tích các chữ số là {p}?", xs, [f"Tìm các bộ ba chữ số có tích {p}, rồi đổi chỗ các chữ số."] + [f"Bộ {', '.join(k)}: {', '.join(map(str, v))}, có {len(v)} số." for k, v in gr.items()] + ["Dễ sai: quên bộ có chữ số 1, hoặc bộ có hai chữ số giống nhau."])


def g_digit_sum3(s, kind):
    xs = [x for x in range(100, 1000) if sum(map(int, str(x))) == s and x % 2 == (kind == "odd")]
    v = {"odd": "lẻ", "even": "chẵn"}[kind]
    gr = {}
    for x in xs:
        gr.setdefault(x // 100, []).append(x)
    return _list(f"How many 3-digit {kind} numbers have a digit sum of {s}?", f"Có bao nhiêu số {v} có 3 chữ số mà tổng các chữ số là {s}?", xs, ["Viết theo hàng trăm cho khỏi sót."] + [f"Hàng trăm là {k}: {', '.join(map(str, y))}." for k, y in gr.items()])


def g_card3(ds, cond, bound=None):
    """Ghép 3 thẻ khác nhau; cond 'odd'/'even'/'less'."""
    ps = {int("".join(map(str, p))) for p in itertools.permutations(ds, 3) if p[0]}
    if cond == "less":
        xs, en, vi = sorted(x for x in ps if x < bound), f"a 3-digit number less than {bound}", f"số có 3 chữ số nhỏ hơn {bound}"
    else:
        xs, en, vi = sorted(x for x in ps if x % 2 == (cond == "odd") and x > bound), f"a 3-digit {cond} number greater than {bound}", f"số {'lẻ' if cond == 'odd' else 'chẵn'} có 3 chữ số lớn hơn {bound}"
    gr = {}
    for x in xs:
        gr.setdefault(x // 100, []).append(x)
    b = "".join(R(10 + i * 50, 8, 42, 52, SHADE, .25) + T(31 + i * 50, 44, d, 27, bold=True) for i, d in enumerate(ds))
    q = _list(f"Lily has {len(ds)} number cards as shown below. She puts 3 of them together to make {en}. How many different numbers can she make?", f"Lily có {len(ds)} thẻ số. Bạn ghép 3 thẻ thành {vi}. Có thể được bao nhiêu số khác nhau?", xs, ["Mỗi thẻ chỉ dùng một lần, nên các chữ số trong một số phải khác nhau."] + [f"Hàng trăm là {k}: {', '.join(map(str, y))}." for k, y in gr.items()])
    q["pic"] = svg(10 + len(ds) * 50, 68, b, 240)
    return q


# ------------------------------------------------------------------ giờ
def Tm(en, vi, a, wr, sol, pic=None, code="f27"):
    return Q(code, en, vi, hm(a), [hm(w) for w in wr], sol, pic)


def g_run(s, e, less, early):
    d = e - s
    fe, fd = e - early, d - less
    a = fe - fd
    return Tm(f"In the morning, Tony runs from {hm(s)} to {hm(e)}. Fred runs {less} minutes less than Tony and finishes {early} minutes earlier than Tony. What time does Fred start running?", f"Buổi sáng, Tony chạy từ {hm(s)} đến {hm(e)}. Fred chạy ít hơn Tony {less} phút và chạy xong sớm hơn Tony {early} phút. Fred bắt đầu chạy lúc mấy giờ?", a, [s - early, s + less + early, s + less, s, s - less, a + 10],
              [f"Tony chạy trong {gio(d)}.", f"Fred chạy trong {gio(d)} bớt {less} phút, là {gio(fd)}.", f"Fred chạy xong lúc {luc(e)} bớt {early} phút, là {luc(fe)}.", f"Fred bắt đầu lúc {luc(fe)} bớt {gio(fd)}, là {luc(a)}.", "Dễ sai: \"less\" là chạy ít thời gian hơn, \"earlier\" là sớm hơn. Hai chữ này khác nhau."])


def clock(ox, oy, r, m):
    h, mi = (m / 60 % 12) * 30, m % 60 * 6
    p = lambda t, k: (ox + k * math.sin(math.radians(t)), oy - k * math.cos(math.radians(t)))
    b = C(ox, oy, r, "#fff", "#1e293b") + "".join(L(*p(t * 30, r * .88), *p(t * 30, r * .97), 1.6, "#1e293b") for t in range(12))
    if r > 34:
        b += "".join(T(p(t * 30, r * .74)[0], p(t * 30, r * .74)[1] + 4, t, 11, fill="#1e293b") for t in range(1, 13))
    return b + L(ox, oy, *p(h, r * .45), 4.5, "#1e293b") + L(ox, oy, *p(mi, r * (.62 if r > 34 else .75)), 2.5, RED) + C(ox, oy, 2.5, "#1e293b")


def g_fast(must, show, trip, early):
    real = must - early - trip
    a = show - real
    assert a > 0
    return Q("f27", f"Amy must be at school at exactly {hm(must)}. When she leaves home, the clock at home shows the time below. She takes {trip} minutes to get to school and arrives {early} minutes early. How many minutes is the clock at home ahead of the real time?", f"Amy phải có mặt ở trường lúc đúng {luc(must)}. Khi rời nhà, đồng hồ ở nhà chỉ như hình. Bạn đi mất {trip} phút và đến sớm {early} phút. Đồng hồ ở nhà chạy nhanh hơn giờ thật bao nhiêu phút?", a, [abs(show - must), trip + early, a - early, a + early, a + trip],
             [f"Amy đến trường thật lúc {luc(must)} bớt {early} phút, là {luc(must - early)}.", f"Amy rời nhà thật lúc {luc(must - early)} bớt {trip} phút, là {luc(real)}.", f"Lúc đó đồng hồ ở nhà chỉ {luc(show)}.", f"Đồng hồ nhanh hơn: từ {luc(real)} đến {luc(show)} là {a} phút."], svg(120, 116, clock(60, 58, 50, show), 130), unit="minutes")


def g_stopclock(shown, ago, fix):
    a = shown + ago + fix
    pick, let = pick_fig(a, [shown + ago, shown + fix, a + 60, a - 60, a + 15, shown], (shown, ago, fix))
    b = clock(200, 58, 50, shown) + "".join(T(12 + i * 82, 150, "ABCDE"[i], 16, bold=True) + clock(50 + i * 82, 152, 30, m) for i, m in enumerate(pick))
    return Q("f27", f"Thomas sees that his clock stopped {ago} minutes ago. The first picture shows the time on the stopped clock. It takes him {fix} minutes to change the battery. Which clock shows the correct time when he finishes?", f"Thomas thấy đồng hồ đã chết từ {ago} phút trước. Hình đầu là giờ trên đồng hồ chết. Bạn thay pin mất {fix} phút. Lúc thay xong, đồng hồ nào chỉ đúng giờ?", let, [],
             [f"Đồng hồ chết lúc {luc(shown)}: kim ngắn chỉ giờ, kim dài chỉ phút.", f"Lúc Thomas nhìn thấy: thêm {ago} phút là {luc(shown + ago)}.", f"Lúc thay pin xong: thêm {fix} phút là {luc(a)}.", f"Đồng hồ {let} chỉ {luc(a)}. Nhớ kim ngắn nằm giữa hai số khi chưa đến giờ tròn."], svg(420, 190, b, 440), fig=True)


def g_bus(first, every, k):
    a = first + (k - 1) * every
    return Tm(f"Eve is waiting for Amy at a bus stop. The first bus comes at {hm(first)}, and then a bus comes every {every} minutes. Amy is on the {nth(k)} bus. What time does Amy's bus come?", f"Eve chờ Amy ở bến xe. Xe thứ nhất đến lúc {hm(first)}, sau đó cứ {every} phút có một xe. Amy ở xe thứ {k}. Xe của Amy đến lúc mấy giờ?", a, [a + every, a - every, a + 5, a - 5, a + 10],
              [f"Từ xe thứ 1 đến xe thứ {k} có {k - 1} khoảng thời gian.", f"{k - 1} × {every} = {(k - 1) * every} phút" + (f", là {gio((k - 1) * every)}." if (k - 1) * every >= 60 else "."), f"{luc(first)} thêm {gio((k - 1) * every)} là {luc(a)}.", f"Dễ sai: lấy {k} khoảng. Xe đầu tiên đã đến lúc {hm(first)} rồi."])


def g_plant(n, each, end):
    a = end - (n - 1) * each
    return Tm(f"Fred plants {n} trees one after another. Each tree takes {each} minutes. He finishes the last tree at {hm(end)}. What time does he finish the FIRST tree?", f"Fred trồng {n} cây lần lượt, mỗi cây mất {each} phút. Trồng xong cây cuối lúc {hm(end)}. Bạn trồng xong cây ĐẦU TIÊN lúc mấy giờ?", a, [a - each, a + each, a + 5, a - 5, a + 10],
              [f"Từ lúc xong cây thứ 1 đến lúc xong cây thứ {n}, Fred trồng thêm {n - 1} cây.", f"{n - 1} × {each} = {(n - 1) * each} phút.", f"{luc(end)} bớt {gio((n - 1) * each)} là {luc(a)}.", f"Dễ sai: bớt {n} lần thì ra lúc BẮT ĐẦU trồng ({hm(a - each)}), không phải lúc xong cây đầu."])


def g_slow(start, hours, slow):
    now = start + hours * 60
    a = now - hours * slow
    return Tm(f"Anna's watch shows the correct time at {hm(start)}. But every hour, it falls {slow} minutes behind the real time. It is now {hm(now)} on the same day. What time does the watch show?", f"Lúc {hm(start)} đồng hồ của Anna chạy đúng. Nhưng cứ mỗi giờ nó chậm {slow} phút. Bây giờ là {hm(now)} cùng ngày. Đồng hồ của Anna chỉ mấy giờ?", a, [now, now + hours * slow, now - slow, a - slow, a + slow],
              [f"Từ {hm(start)} đến {hm(now)} là {hours} giờ.", f"Đồng hồ chậm {hours} × {slow} = {hours * slow} phút.", f"Chậm nghĩa là chỉ số giờ nhỏ hơn giờ thật: {luc(now)} bớt {hours * slow} phút là {luc(a)}.", "Dễ sai: cộng thêm thay vì bớt đi. \"Behind\" là chậm, \"ahead\" là nhanh."])


def g_candle(heights, start, every, ask):
    """heights {chữ: độ cao còn lại}; nến thắp cách nhau every phút; thắp trước thì ngắn hơn."""
    o = sorted(heights, key=heights.get)
    k = o.index(ask) + 1
    a = start + (k - 1) * every
    b = L(10, 132, 30 + len(heights) * 44, 132, 5)
    for i, (c, h) in enumerate(heights.items()):
        x = 24 + i * 44
        b += R(x, 130 - h, 24, h, "#fde68a", .9) + f'<ellipse cx="{x + 12}" cy="{122 - h}" rx="5" ry="8" fill="#f97316"/>' + T(x + 12, 124, c, 15, fill="#111827", bold=True)
    return Tm(f"There are {len(heights)} candles of the same height and they burn at the same speed. Starting from {hm(start)}, Peter lights one candle every {every} minutes. The picture shows the candles now. What time did Peter light candle {ask}?", f"Có {len(heights)} cây nến cao bằng nhau, cháy nhanh như nhau. Từ {hm(start)}, cứ {every} phút Peter thắp một cây. Hình vẽ các cây nến lúc này. Peter thắp cây {ask} lúc mấy giờ?", a, [start + j * every for j in range(len(heights)) if j != k - 1],
              ["Cây được thắp trước thì cháy lâu hơn nên NGẮN hơn.", f"Xếp từ ngắn đến cao: {', '.join(o)}. Đó cũng là thứ tự thắp.", f"Cây {ask} được thắp thứ {k}, cách cây đầu {k - 1} lần {every} phút" + (f": {(k - 1) * every} phút." if k > 1 else "."), f"{luc(start)} thêm {gio((k - 1) * every) if k > 1 else '0 phút'} là {luc(a)}.", "Dễ sai: nghĩ cây cao nhất được thắp đầu tiên."], svg(40 + len(heights) * 44, 142, b, 320))


def g_light(first, last, sec):
    d = (last - first) * 60
    n = d // sec + 1
    return Q("f27", f"Thomas waits near a traffic light. The light first turns red at {hm(first)}. After that, it turns red again every {sec} seconds. Thomas leaves right after {hm(last)}. How many times does he see the light turn red?", f"Đèn giao thông chuyển đỏ lần đầu lúc {hm(first)}, sau đó cứ {sec} giây lại chuyển đỏ. Thomas rời đi ngay sau {hm(last)}. Bạn thấy đèn chuyển đỏ bao nhiêu lần?", n, [n - 1, n + 1, (last - first), n - 2, n + 2],
             [f"Từ {hm(first)} đến {hm(last)} là {last - first} phút, bằng {last - first} × 60 = {d} giây.", f"{d} : {sec} = {d // sec}" + (f" (dư {d % sec})" if d % sec else "") + f". Có {d // sec} lần chuyển đỏ sau lần đầu.", f"Cộng cả lần đầu tiên: {d // sec} + 1 = {n} lần.", "Dễ sai: quên lần đầu tiên."])


def g_train(rows, now):
    """rows = [(tên, giờ đi, giờ đến hôm sau)] theo thứ tự giờ đi."""
    nx = next(r for r in rows if r[1] > now)
    dur = lambda r: r[2] + 1440 - r[1]
    a = dur(nx)
    w = 62
    b = ""
    for i, (h, f) in enumerate((("Train", lambda r: r[0]), ("Leaves", lambda r: hm(r[1])), ("Arrives", lambda r: hm(r[2])))):
        b += R(10, 10 + i * 28, 70, 28, SHADE, .35, 1.2) + T(45, 29 + i * 28, h, 13, bold=True) + "".join(R(80 + j * w, 10 + i * 28, w, 28, sw=1.2) + T(80 + j * w + w / 2, 29 + i * 28, f(r), 14) for j, r in enumerate(rows))
    return Q("f27", f"At {hm(now)}, Lucy arrives at a station and reads the timetable below. She takes the first train that she can catch. All the trains arrive on the next day. How many minutes does she spend on the train?", f"Lúc {hm(now)} Lucy đến ga và xem bảng giờ tàu. Bạn đi chuyến đầu tiên có thể đi. Mọi chuyến đều đến nơi vào ngày hôm sau. Lucy ngồi trên tàu bao nhiêu phút?", a, [dur(r) for r in rows if r is not nx] + [a + 60, a - 60, a - 40],
             [f"Chuyến đầu tiên còn đi được sau {hm(now)} là tàu {nx[0]}, đi lúc {hm(nx[1])}.", f"Từ {hm(nx[1])} đến nửa đêm (24 giờ): {gio(1440 - nx[1])}.", f"Từ nửa đêm đến {hm(nx[2])}: {gio(nx[2])}.", f"Tất cả: {gio(a)}, bằng {a // 60} × 60 + {a % 60} = {a} phút.", "Dễ sai: chọn chuyến đã chạy mất rồi, hoặc đổi 1 giờ thành 100 phút."], svg(90 + len(rows) * w, 104, b, 440))


def g_yard(start, t1, t2, k):
    """Chạy quanh sân chữ nhật từ cờ xanh dương: tới cờ vàng mất t1 phút (cạnh dài), cờ xanh lá thêm t2 phút, rồi cờ đỏ. Hỏi lần thứ k tới cờ đỏ."""
    lap = 2 * (t1 + t2)
    f = start + 2 * t1 + t2
    a = f + (k - 1) * lap
    b = R(60, 24, 200, 110, "#86efac", .5, 3)
    for x, y, c, n in ((60, 24, "#ef4444", "red"), (260, 24, "#22c55e", "green"), (260, 134, "#facc15", "yellow"), (60, 134, "#3b82f6", "blue")):
        b += C(x, y, 9, c) + T(x + (18 if x > 100 else -18), y + 5, n, 14, "start" if x > 100 else "end")
    b += T(160, 166, "start at blue, run to yellow, then green, then red", 12)
    return Tm(f"A rectangular yard has a flag at each corner as shown below. At {hm(start)}, Martin starts running around the yard from the blue flag at a constant speed. He reaches the yellow flag for the first time at {hm(start + t1)} and the green flag for the first time at {hm(start + t1 + t2)}. What time does he reach the red flag for the {nth(k)} time?",
              f"Sân hình chữ nhật có cờ ở bốn góc. Lúc {hm(start)}, Martin chạy từ cờ xanh dương với tốc độ không đổi, đến cờ vàng lần đầu lúc {hm(start + t1)}, đến cờ xanh lá lần đầu lúc {hm(start + t1 + t2)}. Martin đến cờ đỏ lần thứ {k} lúc mấy giờ?", a, [a + lap, a - lap, start + k * lap, a - t1, a + t2],
              [f"Từ cờ xanh dương đến cờ vàng (cạnh dài): {t1} phút. Từ cờ vàng đến cờ xanh lá (cạnh ngắn): {t2} phút.", f"Hai cạnh đối diện của hình chữ nhật bằng nhau, nên từ xanh lá đến đỏ cũng {t1} phút. Đến cờ đỏ lần đầu lúc {hm(f)}.", f"Chạy một vòng: ({t1} + {t2}) × 2 = {lap} phút.", f"Từ lần 1 đến lần {k} là {k - 1} vòng: {k - 1} × {lap} = {(k - 1) * lap} phút.", f"{luc(f)} thêm {gio((k - 1) * lap)} là {luc(a)}."], svg(330, 176, b, 340))


def g_late(sched, trip, late):
    a = sched + late + trip
    return Tm(f"A bus should leave at {hm(sched)} and the trip takes {trip // 60} hours {trip % 60} minutes. However, the bus leaves {late} minutes later than the scheduled time. What time does the bus arrive (on the next day)?", f"Xe buýt phải đi lúc {hm(sched)}, đi mất {gio(trip)}. Nhưng xe đi muộn {late} phút. Xe đến nơi lúc mấy giờ (ngày hôm sau)?", a, [a - late, a - 2 * late, a + 60, a - 60, a + late],
              [f"Giờ xe đi thật: {hm(sched)} thêm {late} phút là {hm(sched + late)}.", f"Từ {hm(sched + late)} đến nửa đêm: {gio(1440 - (sched + late) % 1440)}." if (sched + late) < 1440 else "Xe đi sau nửa đêm.", f"Còn lại {gio(trip - (1440 - sched - late))} sau nửa đêm, nên xe đến lúc {hm(a)}.", "Dễ sai: viết 24 giờ rồi đếm tiếp thành 25, 26 giờ. Qua nửa đêm thì đếm lại từ 0."])


def g_line_time(p, q, each, start):
    a = start + (q - p) * each
    return Tm(f"At a concert, each person needs {each} minutes to check in, one after another. Jenny is the {nth(p)} person and Oliver is the {nth(q)} person in the line. Jenny starts checking in at {hm(start)}. What time does Oliver start checking in?", f"Mỗi người cần {each} phút để vào cửa, lần lượt từng người. Jenny đứng thứ {p}, Oliver đứng thứ {q}. Jenny bắt đầu lúc {hm(start)}. Oliver bắt đầu lúc mấy giờ?", a, [a - each, a + each, a + 10, a - 10, a + 60],
              [f"Từ lúc Jenny bắt đầu đến lúc Oliver bắt đầu, những người từ thứ {p} đến thứ {q - 1} vào cửa: {q} − {p} = {q - p} người.", f"{q - p} × {each} = {(q - p) * each} phút" + (f", là {gio((q - p) * each)}." if (q - p) * each >= 60 else "."), f"{luc(start)} thêm {gio((q - p) * each)} là {luc(a)}."])


def g_week(total, s, e):
    d = e - s
    rest = total * 60 - 6 * d
    a = s + rest
    return Tm(f"Anna needs to work {total} hours a week. From Monday to Saturday, she works from {hm(s)} to {hm(e)} every day. On Sunday, she also starts at {hm(s)}. What time does she finish on Sunday?", f"Anna phải làm {total} giờ một tuần. Từ thứ Hai đến thứ Bảy, ngày nào bạn cũng làm từ {hm(s)} đến {hm(e)}. Chủ nhật cũng bắt đầu lúc {hm(s)}. Chủ nhật Anna làm xong lúc mấy giờ?", a, [a + 30, a - 30, a + 60, a - 60, e],
              [f"Mỗi ngày làm {gio(d)}, bằng {d} phút. Từ thứ Hai đến thứ Bảy có 6 ngày: 6 × {d} = {6 * d} phút, là {gio(6 * d)}.", f"Chủ nhật còn phải làm: {total} giờ bớt {gio(6 * d)} là {gio(rest)}.", f"{luc(s)} thêm {gio(rest)} là {luc(a)}.", "Dễ sai: đếm từ thứ Hai đến thứ Bảy là 5 ngày. Đúng là 6 ngày."])


def g_runtable(rows, limit):
    k = sum(e - s > limit for _, s, e in rows)
    w, b = 62, ""
    for i, (h, f) in enumerate((("Name", lambda r: r[0]), ("Start", lambda r: hm(r[1])), ("Finish", lambda r: hm(r[2])))):
        b += R(10, 10 + i * 28, 62, 28, SHADE, .35, 1.2) + T(41, 29 + i * 28, h, 13, bold=True) + "".join(R(72 + j * w, 10 + i * 28, w, 28, sw=1.2) + T(72 + j * w + w / 2, 29 + i * 28, f(r), 14) for j, r in enumerate(rows))
    return Q("f27", f"The table shows when some students start and finish their running practice. Every student who runs for MORE than {limit // 60} hours gets a reward. How many students get a reward?", f"Bảng ghi giờ bắt đầu và giờ xong của các bạn tập chạy. Bạn nào chạy HƠN {limit // 60} giờ thì được thưởng. Có bao nhiêu bạn được thưởng?", k, [x for x in range(1, len(rows) + 1) if x != k],
             ["Tính thời gian chạy của từng bạn: " + "; ".join(f"{n}: {gio(e - s)}" for n, s, e in rows) + ".", f"Những bạn hơn {limit // 60} giờ: {', '.join(n for n, s, e in rows if e - s > limit)}. Có {k} bạn.", "Dễ sai: \"more than\" là HƠN, đúng bằng thì không được tính."], svg(80 + len(rows) * w, 104, b, 460))
