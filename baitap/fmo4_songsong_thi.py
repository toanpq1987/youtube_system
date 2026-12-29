# -*- coding: utf-8 -*-
"""Đề FMO khối 4 song song từng câu với đề thi thử Vòng Quốc tế (Mock test 2026-2027) của Fermat.

Câu số n cùng dạng, cùng mức điểm với câu n của đề thi thử, nhưng số liệu, lời văn và hình đều mới
(đề gốc ghi bản quyền của Fermat Education, web hoctap công khai nên không chép). Dùng bởi make_de_fmo4.py.
"""
import itertools
import math

import fmo4_cauhoi as F
import fmo4_songsong as S
from fmo4_cauhoi import INK, L, P, Q, R, SHADE, T, bars_svg, svg
from fmo4_fermat import C, HEX, pick_fig

DARK = "#1e293b"


# ------------------------------------------------------------------ câu 1: góc xoay, hình thêm cạnh
GOC = ["trên bên trái", "trên bên phải", "dưới bên phải", "dưới bên trái"]


def _khung(x, y, goc, n, s=66):
    """Khung vuông tâm (x, y): thước góc nằm ở góc số goc, đa giác n cạnh nằm ở góc đối diện."""
    h, i = s / 2, s / 2 - 9
    dx, dy = [(-1, -1), (1, -1), (1, 1), (-1, 1)][goc]
    b = R(x - h, y - h, s, s) + L(x + dx * i, y + dy * i, x - dx * i, y + dy * i, 3) + L(x + dx * i, y + dy * i, x + dx * i, y - dy * i, 3)
    cx, cy, r = x - dx * 11, y - dy * 11, 14
    t0 = -math.pi / 2 + (math.pi / 4 if n == 4 else 0)
    return b + P([(cx + r * math.cos(t0 + 2 * math.pi * k / n), cy + r * math.sin(t0 + 2 * math.pi * k / n)) for k in range(n)], SHADE, .5)


def c1():
    dau = [(2, 3), (3, 4), (0, 5)]
    ok = (1, 6)
    pick, let = pick_fig(ok, [(1, 5), (0, 6), (2, 6), (3, 6)], "mock1")
    b = "".join(_khung(52 + i * 92, 42, *q) for i, q in enumerate(dau)) + T(330, 56, "?", 40, bold=True)
    b += "".join(T(42 + i * 78, 104, "ABCDE"[i] + ")", 15, bold=True) + _khung(42 + i * 78, 146, *q) for i, q in enumerate(pick))
    return Q("f03", "Look at the pattern below. Which figure comes next?", "Quan sát quy luật dưới đây. Hình tiếp theo là hình nào?", let, [],
             ["Quan sát riêng từng phần: phần thước góc (hai nét đậm) và phần hình nhỏ tô màu.", "Thước góc nằm ở góc " + ", rồi ".join(GOC[g] for g, _ in dau) + ". Mỗi lần nó xoay sang góc kế tiếp theo chiều kim đồng hồ. Hình tiếp theo thước góc ở góc trên bên phải.",
              "Hình nhỏ có 3 cạnh, rồi 4 cạnh, rồi 5 cạnh. Mỗi lần thêm 1 cạnh, nên hình tiếp theo có 6 cạnh. Hình nhỏ luôn nằm ở góc đối diện với thước góc, tức là góc dưới bên trái.", f"Hình có đủ cả hai điều đó là hình {let}.", "Dễ sai: chỉ xem một phần rồi chọn ngay. Phải kiểm tra cả vị trí và số cạnh."], svg(396, 186, b, 440), fig=True)


# ------------------------------------------------------------------ câu 2: biểu đồ cột đôi
def c2():
    v = [(7, 5), (9, 8), (10, 4), (8, 3), (4, 9)]
    ok = [p for p in v if p[0] > 8 and p[1] < 6]
    assert len(ok) == 1
    a = sum(ok[0])
    b, y0, u = "", 190, 16
    for i in range(0, 11, 2):
        b += L(40, y0 - i * u, 372, y0 - i * u, .7) + T(32, y0 - i * u + 5, i, 13, "end")
    for i, (x, y) in enumerate(v):
        b += R(54 + i * 64, y0 - x * u, 20, x * u, "#3b82f6", .9, 1.3) + R(76 + i * 64, y0 - y * u, 20, y * u, "#f97316", .9, 1.3)
    b += R(80, 206, 13, 13, "#3b82f6", .9, 1) + T(99, 217, "Storybooks", 13, "start") + R(220, 206, 13, 13, "#f97316", .9, 1) + T(239, 217, "Comic books", 13, "start")
    return Q("f23", "The chart shows the numbers of storybooks and comic books that 5 children have, but the children's names are missing. Tom has more than 8 storybooks and fewer than 6 comic books. How many books does Tom have altogether?", "Biểu đồ cho biết số sách truyện chữ (Storybooks) và số truyện tranh (Comic books) của 5 bạn, nhưng thiếu tên. Tom có nhiều hơn 8 quyển truyện chữ và ít hơn 6 quyển truyện tranh. Tom có tất cả bao nhiêu quyển?",
             a, [sum(p) for p in v if sum(p) != a], ["Cột xanh là truyện chữ, cột cam là truyện tranh. Cột nào dừng ở giữa hai vạch thì lấy số lẻ ở giữa.", "Nhiều hơn 8 quyển truyện chữ: chỉ có bạn thứ hai (9 quyển) và bạn thứ ba (10 quyển). Bạn có đúng 8 quyển không được tính.", "Bạn thứ hai có 8 quyển truyện tranh, không ít hơn 6. Bạn thứ ba có 4 quyển truyện tranh, đúng.", f"Tom là bạn thứ ba: 10 + 4 = {a} quyển.", "Dễ sai: \"more than 8\" nghĩa là nhiều hơn 8, không lấy số 8."], svg(384, 228, b, 440))


# ------------------------------------------------------------------ câu 3: chữ N trên lưới
def c3(side=3):
    pts = [(0, 0), (1, 0), (3, 4), (3, 0), (4, 0), (4, 6), (3, 6), (1, 2), (1, 6), (0, 6)]
    n = F.area2(pts)
    n = n // 2 if n == 32 else n
    assert n == 16
    k, a = 26, n * side * side
    b = "".join(L(14 + i * k, 8, 14 + i * k, 20 + 6 * k, .6) for i in range(5)) + "".join(L(8, 14 + i * k, 20 + 4 * k, 14 + i * k, .6) for i in range(7)) + P([(14 + x * k, 14 + y * k) for x, y in pts], "#ef4444", .5)
    return Q("f21", f"A letter N is coloured red on the grid below. The side of every small square is {side} cm. Find the area of the letter N.", f"Chữ N được tô đỏ trên lưới. Cạnh mỗi ô vuông nhỏ dài {side} cm. Tính diện tích chữ N.", a, [n, n * side, 12 * side * side, a + 4 * side * side],
             ["Hai cột đứng hai bên: mỗi cột có 6 ô, tất cả 6 × 2 = 12 ô.", "Phần chéo ở giữa: kẻ theo đường lưới thì chia được thành 4 tam giác. Mỗi tam giác bằng một nửa hình chữ nhật gồm 2 ô, tức là bằng 1 ô. Phần chéo bằng 4 ô.", "Chữ N bằng 12 + 4 = 16 ô.", f"Mỗi ô có diện tích {side} × {side} = {side * side} cm².", f"Diện tích chữ N: 16 × {side * side} = {a} cm².", f"Dễ sai: lấy 16 × {side}. Phải nhân với diện tích của một ô, không phải cạnh của ô."], svg(28 + 4 * k, 28 + 6 * k, b, 190), unit="cm²")


# ------------------------------------------------------------------ câu 4: vòng chồng nhau
def c4():
    luot = ["yellow", "green", "red", "blue"]  # lượt 1..4
    vi = {"yellow": "vàng", "green": "xanh lá", "red": "đỏ", "blue": "xanh dương"}
    vong = [0, 1, 2, 3, 2, 1, 0, 3]  # lượt của 8 vòng, đi quanh
    tam = [(75, 105), (128, 56), (220, 42), (312, 56), (365, 105), (312, 154), (220, 168), (128, 154)]
    ke = {tuple(sorted((vong[i], vong[(i + 1) % 8]))) for i in range(8)}
    assert [p for p in itertools.permutations(range(4)) if all(p.index(x) < p.index(y) for x, y in ke)] == [(0, 1, 2, 3)]
    b = ""
    for t in range(4):
        for i in range(8):
            if vong[i] == t:
                x, y = tam[i]
                b += f'<ellipse cx="{x}" cy="{y}" rx="60" ry="33" fill="none" stroke="{DARK}" stroke-width="12"/><ellipse cx="{x}" cy="{y}" rx="60" ry="33" fill="none" stroke="{HEX[luot[t]]}" stroke-width="8.5"/>'
    q = Q("f26", "Kim plays a ring game. In every round she drops 2 rings of the same colour on the floor. After 4 rounds, the 8 rings lie as shown below. Which colour did she drop in the 2nd round?", "Kim chơi thả vòng. Mỗi lượt bạn thả 2 vòng cùng màu xuống sàn. Sau 4 lượt, 8 chiếc vòng nằm như hình. Lượt thứ 2 bạn thả vòng màu gì?",
          "Green", ["Yellow", "Red", "Blue", "Cannot be determined"], ["Ở chỗ hai vòng cắt nhau, vòng nằm TRÊN được thả SAU, vòng nằm DƯỚI được thả TRƯỚC.", "Vàng luôn nằm dưới xanh lá, nên vàng thả trước xanh lá.", "Xanh lá luôn nằm dưới đỏ, nên xanh lá thả trước đỏ.", "Đỏ luôn nằm dưới xanh dương, nên đỏ thả trước xanh dương.", "Thứ tự thả: vàng, xanh lá, đỏ, xanh dương. Lượt thứ 2 là xanh lá (Green).", "Dễ sai: nhầm vòng nằm dưới là thả sau. Mẹo: tìm màu không đè lên màu nào, đó là lượt 1."], svg(440, 214, b, 440))
    return q


# ------------------------------------------------------------------ câu 6: mọi ô 2 x 2 có tổng bằng nhau
def c6():
    r1, r2 = [32, 15, "F", 11, "", "E"], [18, 20, 27, "", 14, 19]
    s1, s2 = 32 + 18, 15 + 20
    f, e = s1 - 27, s2 - 19
    full1, full2 = [32, 15, f, 11, s1 - 14, e], [18, 20, 27, s2 - 11, 14, 19]
    assert len({full1[i] + full1[i + 1] + full2[i] + full2[i + 1] for i in range(5)}) == 1
    a = f - e
    b = "".join(R(8 + i * 50, 8 + j * 42, 50, 42, SHADE, .18) + T(33 + i * 50, 36 + j * 42, x, 20, bold=True, fill=F.RED if x in ("E", "F") else INK) for j, r in enumerate((r1, r2)) for i, x in enumerate(r))
    return Q("f14", "Every empty cell in the table below has a hidden number. The four numbers in any 2 × 2 square always add up to the same total. Find F − E.", "Mỗi ô trống trong bảng có một số bị giấu. Bốn số trong mọi hình vuông 2 × 2 luôn có tổng bằng nhau. Tính F − E.", a, [a + 1, a - 1, a + 2, a + 10],
             ["Lấy hai hình vuông 2 × 2 cạnh nhau. Chúng có chung cột ở giữa, nên hai cột ở hai bên phải có tổng bằng nhau. Vậy cột 1, cột 3, cột 5 có tổng bằng nhau; cột 2, cột 4, cột 6 có tổng bằng nhau.", f"Cột 1: 32 + 18 = {s1}. Cột 3 cũng có tổng {s1}, nên F = {s1} − 27 = {f}.", f"Cột 2: 15 + 20 = {s2}. Cột 6 cũng có tổng {s2}, nên E = {s2} − 19 = {e}.", f"F − E = {f} − {e} = {a}."], svg(316, 100, b, 360))


# ------------------------------------------------------------------ câu 8: bảng giờ xe buýt
def c8():
    ben = ["School", "Library", "Park", "Stadium", "Zoo"]
    xe = [["8:05", "8:32", "8:50", "9:21", "9:45"], ["9:00", "9:28", "9:47", "10:15", "10:41"], ["10:10", "10:37", "10:56", "11:31", "11:52"]]
    m = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
    den = "9:35"
    x = next(c for c in xe if m(c[1]) >= m(den))
    a = m(x[3]) - m(x[1])
    assert x is xe[2]
    b = "".join(R(8 + (0 if i == 0 else 92 + (i - 1) * 76), 8, 92 if i == 0 else 76, 27, SHADE, .35, 1.2) + T(54 if i == 0 else 138 + (i - 1) * 76, 27, h, 14, bold=True) for i, h in enumerate(["Stop", "Bus 1", "Bus 2", "Bus 3"]))
    for j, t in enumerate(ben):
        y = 35 + j * 27
        b += R(8, y, 92, 27, SHADE, .12, 1.2) + T(54, y + 19, t, 14) + "".join(R(100 + i * 76, y, 76, 27, sw=1.2) + T(138 + i * 76, y + 19, c[j], 14) for i, c in enumerate(xe))
    return Q("f27", f"The table shows the times of three buses. Lucy gets to the Library stop at {den} and catches the next bus to the Stadium. How many minutes does she spend on the bus?", f"Bảng ghi giờ của ba chuyến xe buýt. Lucy đến trạm Library (thư viện) lúc {den} và đi chuyến kế tiếp đến Stadium (sân vận động). Bạn ngồi trên xe bao nhiêu phút?", a,
             [m(xe[0][3]) - m(xe[0][1]), m(xe[1][3]) - m(xe[1][1]), m(x[4]) - m(x[1]), m(x[3]) - m(den)], ["Nhìn hàng Library: xe đi qua lúc 8:32, 9:28 và 10:37.", "Lucy đến lúc 9:35 nên chuyến 8:32 và chuyến 9:28 đã chạy mất rồi. Bạn phải đi chuyến 3, lúc 10:37.", "Vẫn ở cột chuyến 3, nhìn xuống hàng Stadium: 11:31.", f"Từ 10:37 đến 11:00 là 23 phút, từ 11:00 đến 11:31 là 31 phút. Tất cả: 23 + 31 = {a} phút.", "Dễ sai: đọc nhầm sang cột của chuyến đã chạy mất, hoặc tính cả thời gian đứng chờ. Hãy lấy bút khoanh cột đúng trước khi tính."], svg(336, 178, b, 400))


# ------------------------------------------------------------------ câu 9: ghép thẻ số
def c9(ds=(6, 1, 4, 3), hi=350):
    xs = sorted(x for x in (100 * p + 10 * q + r for p, q, r in itertools.permutations(ds, 3)) if x % 2 == 0 and x < hi)
    a = len(xs)
    b = "".join(R(10 + i * 50, 8, 42, 52, SHADE, .25) + T(31 + i * 50, 44, d, 27, bold=True) for i, d in enumerate(ds))
    tr = lambda h: ", ".join(str(x) for x in xs if x // 100 == h)
    return Q("f16", f"Nora has the 4 number cards below. She picks 3 cards to make a 3-digit even number less than {hi}. How many different numbers can she make?", f"Nora có 4 thẻ số dưới đây. Bạn lấy 3 thẻ ghép thành số chẵn có 3 chữ số nhỏ hơn {hi}. Có thể được bao nhiêu số khác nhau?", a, [a - 1, a + 1, a - 3, a + 3],
             ["Số chẵn nên hàng đơn vị là 4 hoặc 6. Mỗi thẻ chỉ dùng một lần.", f"Số nhỏ hơn {hi} nên hàng trăm là 1 hoặc 3.", f"Hàng trăm là 1: {tr(1)}.", f"Hàng trăm là 3: {tr(3)}. Số 364 lớn hơn {hi} nên không được.", f"Tất cả có {a} số.", "Dễ sai: quên số 346, vì 346 vẫn nhỏ hơn 350."], svg(212, 68, b, 240))


# ------------------------------------------------------------------ câu 10: đèn trên cầu thang
def c10(first=8, second=20, last=248):
    d = second - first
    n, r = divmod(last - first, d)
    assert r == 0
    a = n + 1
    b, x, y = "", 14, 150
    for i in range(9):
        b += L(x, y, x, y - 13) + L(x, y - 13, x + 26, y - 13)
        if i in (1, 4, 7):
            b += L(x + 13, y - 13, x + 13, y - 38, 2) + C(x + 13, y - 45, 7, "#facc15")
        x, y = x + 26, y - 13
    b += R(x, 18, 34, y + 0 - 18, "#cbd5e1", .5) + T(x + 17, 13, "Tower", 11)
    return Q("f24", f"A long staircase goes up to a lighthouse. The first lamp stands on step {first}, the second lamp stands on step {second}, and the last lamp stands on step {last}. The number of steps from each lamp to the next one is always the same. How many lamps are there on the staircase?", f"Một cầu thang dài dẫn lên ngọn hải đăng. Đèn đầu tiên ở bậc {first}, đèn thứ hai ở bậc {second}, đèn cuối cùng ở bậc {last}. Từ mỗi đèn đến đèn kế tiếp luôn cách nhau số bậc bằng nhau. Trên cầu thang có bao nhiêu đèn?", a,
             [n, a + 1, a + 10, n * 2], [f"Hai đèn liền nhau cách nhau {second} − {first} = {d} bậc.", f"Từ đèn đầu đến đèn cuối: {last} − {first} = {last - first} bậc.", f"Số khoảng cách: {last - first} : {d} = {n} khoảng.", f"Số đèn nhiều hơn số khoảng cách 1: {n} + 1 = {a} đèn.", "Dễ sai: quên cộng 1."], svg(300, 160, b, 320))


# ------------------------------------------------------------------ câu 11: chữ nhật chia thành các hình vuông
def c11(k=4, s=5):
    dt, a = k * s * s, 2 * (k * s + s)
    mau = ["#86efac", "#fda4af", "#93c5fd", "#fde047"]
    b = "".join(R(10 + i * 72, 10, 72, 72, mau[i], .6) + T(46 + i * 72, 54, "🌳🌷🌻🌱"[i], 26) for i in range(k))
    return Q("f21", f"A rectangular park is made of four equal square lawns in a row, as shown below. The total area of the park is {dt} m². Find the perimeter of the park.", f"Công viên hình chữ nhật gồm bốn bãi cỏ hình vuông bằng nhau xếp thành một hàng. Diện tích cả công viên là {dt} m². Tính chu vi công viên.", a, [4 * s, 4 * s * k, a - 2 * s, k * s + s],
             [f"Diện tích một hình vuông: {dt} : {k} = {s * s} m².", f"{s} × {s} = {s * s}, nên cạnh hình vuông là {s} m.", f"Công viên rộng {s} m, dài {s} × {k} = {k * s} m.", f"Chu vi cả công viên: ({k * s} + {s}) × 2 = {a} m.", f"Dễ sai: dừng ở {s} × 4 = {4 * s} m. Đó chỉ là chu vi của MỘT hình vuông. Đề hỏi chu vi cả hình chữ nhật."], svg(308, 92, b, 340), unit="m")


# ------------------------------------------------------------------ câu 14: biểu đồ thiếu tên
def c14():
    ten, v = ["Lan", "Minh", "Hana", "Omar", "Rosa"], [50, 90, 30, 70, 80]
    dk = [lambda p: p["Lan"] == max(v), lambda p: p["Hana"] == p["Omar"] + 30, lambda p: p["Minh"] == p["Lan"] - 20]
    kq = [p for p in (dict(zip(t, v)) for t in itertools.permutations(ten)) if all(f(p) for f in dk)]
    assert len(kq) == 1
    a = kq[0]["Rosa"]
    return Q("f26", "Lan, Minh, Hana, Omar and Rosa each grow a sunflower. The chart shows the heights of the five sunflowers in centimetres. Lan's sunflower is the tallest. Hana's sunflower is 30 cm taller than Omar's. Minh's sunflower is 20 cm shorter than Lan's. How tall is Rosa's sunflower?", "Lan, Minh, Hana, Omar và Rosa mỗi bạn trồng một cây hoa hướng dương. Biểu đồ cho biết chiều cao năm cây (cm). Cây của Lan cao nhất. Cây của Hana cao hơn cây của Omar 30 cm. Cây của Minh thấp hơn cây của Lan 20 cm. Cây của Rosa cao bao nhiêu?", a, [x for x in v if x != a],
             ["Đọc biểu đồ: năm cây cao 50, 90, 30, 70 và 80 cm.", "Lan cao nhất: 90 cm. Minh: 90 − 20 = 70 cm.", "Còn lại 50, 30 và 80. Hana hơn Omar 30 cm: chỉ có 80 − 50 = 30. Vậy Hana 80 cm, Omar 50 cm.", f"Cây của Rosa là cây còn lại: {a} cm."], bars_svg(["①", "②", "③", "④", "⑤"], v, 10), unit="cm")


# ------------------------------------------------------------------ câu 15: bức tường gạch
def c15(n=10):
    hang = lambda k: [k + 2 - i % 2 for i in range(k + 1)]  # từ dưới lên
    a = sum(hang(n))
    b, x, w, h, y0 = "", 8, 20, 13, 84
    for k in (1, 2, 3, 4):
        for i, c in enumerate(hang(k)):
            b += "".join(R(x + (k + 2 - c) * w / 2 + j * w, y0 - (i + 1) * h, w, h, "#ea580c", .75, 1.2) for j in range(c))
        b += T(x + (k + 2) * w / 2, 104, f"Wall {k}", 13)
        x += (k + 2) * w + 16
    chan, le = (n + 1) // 2, (n + 2) // 2  # số hàng ngắn, số hàng dài
    assert le * (n + 2) + chan * (n + 1) == a
    return Q("f02", f"Bob builds brick walls that follow the pattern below. How many bricks are there in Wall {n}?", f"Bob xây các bức tường gạch theo quy luật dưới đây. Bức tường số {n} có bao nhiêu viên gạch?", a, [a - 1, a - (n + 2), (n + 1) * (n + 2), a - 6],
             ["Đếm số hàng: tường 1 có 2 hàng, tường 2 có 3 hàng, tường 3 có 4 hàng. Số hàng luôn hơn số thứ tự của tường 1 đơn vị.", "Đếm hàng dưới cùng: tường 1 có 3 viên, tường 2 có 4 viên, tường 3 có 5 viên. Hàng dưới cùng hơn số thứ tự 2 đơn vị. Đi lên trên thì một hàng dài, một hàng ngắn hơn 1 viên, cứ thế xen kẽ.",
              f"Tường {n} có {n + 1} hàng. Hàng dài có {n + 2} viên, hàng ngắn có {n + 1} viên.", f"Hàng dưới cùng là hàng dài, nên có {le} hàng dài và {chan} hàng ngắn.", f"Số gạch: {le} × {n + 2} + {chan} × {n + 1} = {le * (n + 2)} + {chan * (n + 1)} = {a} viên.", "Kiểm tra lại cách tính với tường 2: 2 hàng dài 4 viên và 1 hàng ngắn 3 viên là 4 × 2 + 3 = 11 viên. Đúng với hình.", f"Dễ sai: nhầm số hàng dài và số hàng ngắn. Có {n + 1} hàng là số lẻ, nên hàng dài nhiều hơn hàng ngắn 1 hàng."], svg(x, 112, b, 460))


# ------------------------------------------------------------------ câu 16: dãy lặp, xóa bớt
def c16(g=(5, 1, 0, 4), n=67, x=29):
    day = [g[i % 4] for i in range(n)]
    a, s = sum(day[x:]), sum(g)
    (q1, r1), (q2, r2) = divmod(n, 4), divmod(x, 4)
    t1, t2 = sum(day), sum(day[:x])
    du = lambda r: " + ".join(map(str, g[:r]))
    return Q("f01", f"Peter writes the first {n} numbers of the pattern {', '.join(map(str, g * 3))}, ... Then he crosses out the first {x} numbers. Find the sum of the numbers that are not crossed out.", f"Peter viết {n} số đầu tiên của dãy {', '.join(map(str, g * 3))}, ... Rồi bạn gạch bỏ {x} số đầu tiên. Tính tổng các số không bị gạch.", a, [t2, (n - x) // 4 * s, a + 4, a - 5, t1],
             [f"Dãy lặp lại nhóm 4 số {', '.join(map(str, g))}. Tổng một nhóm: {' + '.join(map(str, g))} = {s}.", f"Tổng {n} số đầu: {n} : 4 = {q1} dư {r1}. Có {q1} nhóm, thêm {r1} số {', '.join(map(str, g[:r1]))}. Tổng: {q1} × {s} + {du(r1)} = {t1}.", f"Tổng {x} số bị gạch: {x} : 4 = {q2} dư {r2}. Có {q2} nhóm, thêm số {g[0]}. Tổng: {q2} × {s} + {du(r2)} = {t2}.", f"Tổng các số còn lại: {t1} − {t2} = {a}.",
              f"Dễ sai: lấy {n} − {x} = {n - x} số rồi bắt đầu lại từ số {g[0]}. Số đầu tiên còn lại là số thứ {x + 1} của dãy, là số {day[x]}, không phải số {g[0]}."])


# ------------------------------------------------------------------ câu 17: khu vườn hình chữ U
def c17(nha=14, ho=9, cao=21):
    rong = nha + 2 * ho
    dt, a = rong * cao, 2 * (rong + cao - ho) + 2 * (nha - ho)
    k = 6.2
    x0, y0, W, H, h, n = 10, 12, rong * k, cao * k, ho * k, nha * k
    vuon = lambda x: P([(x, y0 + h), (x + h, y0 + h), (x + h, y0 + n), (x + h + n, y0 + n), (x + h + n, y0 + h), (x + W, y0 + h), (x + W, y0 + H), (x, y0 + H)], "#4ade80", .7)
    b = vuon(x0) + R(x0, y0, h, h, "#60a5fa", .8) + R(x0 + h + n, y0, h, h, "#60a5fa", .8) + R(x0 + h, y0, n, n, "#fde047", .8)
    b += T(x0 + h / 2, y0 + h / 2 + 5, "Pool", 13) + T(x0 + W - h / 2, y0 + h / 2 + 5, "Pool", 13) + T(x0 + W / 2, y0 + n / 2 + 5, "Barn", 15) + T(x0 + W / 2, y0 + H - 14, "Field", 15)
    x1 = x0 + W + 44
    b += T(x0 + W + 22, y0 + H / 2 + 10, "➜", 26) + vuon(x1) + T(x1 + W / 2, y0 + H - 14, "Perimeter = ?", 15)
    return Q("f21", f"Mrs Reed owns a rectangular piece of land with an area of {dt} m². She builds a square barn of area {nha * nha} m² and two equal square pools, each of area {ho * ho} m², as shown below. The rest of the land is a field. Find the perimeter of the field.", f"Bà Reed có mảnh đất hình chữ nhật diện tích {dt} m². Bà xây một nhà kho hình vuông (Barn) diện tích {nha * nha} m² và hai hồ bơi hình vuông bằng nhau (Pool), mỗi hồ {ho * ho} m². Phần còn lại là cánh đồng (Field). Tính chu vi cánh đồng.",
             a, [2 * (rong + cao - ho), 2 * (rong + cao), a - (nha - ho), dt - nha * nha - 2 * ho * ho], [f"{nha} × {nha} = {nha * nha} nên cạnh nhà kho là {nha} m. {ho} × {ho} = {ho * ho} nên cạnh hồ bơi là {ho} m.", f"Chiều dài mảnh đất: {ho} + {nha} + {ho} = {rong} m. Chiều rộng mảnh đất: {dt} : {rong} = {cao} m.", f"Cạnh bên của cánh đồng: {cao} − {ho} = {cao - ho} m.", f"Đẩy đáy khe lõm lên trên thì được hình chữ nhật dài {rong} m, rộng {cao - ho} m. Chu vi: ({rong} + {cao - ho}) × 2 = {2 * (rong + cao - ho)} m.",
                 f"Còn hai cạnh bên của khe lõm, mỗi cạnh: {nha} − {ho} = {nha - ho} m. Hai cạnh: {2 * (nha - ho)} m.", f"Chu vi cánh đồng: {2 * (rong + cao - ho)} + {2 * (nha - ho)} = {a} m.", "Dễ sai: quên hai cạnh bên của khe lõm."], svg(x1 + W + 10, y0 + H + 10, b, 520), unit="m")


# ------------------------------------------------------------------ câu 19: máy đọc thẻ
def c19():
    so = {"⭐": 3, "🌙": 7, "☂": 5, "♣": 2}
    the = ["☂♣☂", "⭐🌙⭐", "♣⭐♣", "🌙☂🌙", "⭐☂⭐"]
    thieu = 2
    may = [int("".join(str(so[c]) for c in t)) for i, t in enumerate(the) if i != thieu]
    may = [may[i] for i in (2, 0, 3, 1)]
    ok = set()
    for i in range(5):  # thử mọi cách ghép 4 thẻ với 4 số
        for p in itertools.permutations([t for j, t in enumerate(the) if j != i]):
            m, good = {}, True
            for t, n in zip(p, may):
                for c, d in zip(t, str(n)):
                    good &= m.setdefault(c, d) == d
            if good and len(set(m.values())) == len(m):
                ok.add(i)
    assert ok == {thieu}, ok
    let = "ABCDE"[thieu]
    b = ""
    for i, t in enumerate(the):
        x, y = 34 + (i % 3) * 142, 8 + (i // 3) * 52
        b += T(x - 12, y + 27, "ABCDE"[i] + ")", 15, bold=True) + f'<rect x="{x + 4}" y="{y}" width="104" height="42" rx="8" fill="{SHADE}" fill-opacity=".15" stroke="{INK}" stroke-width="1.6"/>' + "".join(T(x + 24 + j * 32, y + 30, c, 24) for j, c in enumerate(t))
    b += "".join(R(24 + i * 106, 124, 84, 40, "#38bdf8", .45) + T(66 + i * 106, 151, n, 21, bold=True) for i, n in enumerate(may))
    t = {c: v for c, v in so.items()}
    return Q("f12", "Every picture on the five cards A, B, C, D and E stands for a different digit. A machine reads a card and shows it as a 3-digit number. Four of the cards are put into the machine, one by one in some order, and the machine shows the four numbers below. Which card is NOT put into the machine?", "Mỗi hình trên năm thẻ A, B, C, D, E thay cho một chữ số khác nhau. Máy đọc thẻ rồi hiện số có 3 chữ số. Người ta cho bốn thẻ vào máy, không theo thứ tự, và máy hiện bốn số dưới đây. Thẻ nào KHÔNG được cho vào máy?", let, [],
             ["Nhìn chữ số ở hai đầu: có hai số bắt đầu và kết thúc bằng 3, là 353 và 373. Có hai thẻ bắt đầu và kết thúc bằng hình ngôi sao, là thẻ B và thẻ E. Vậy ngôi sao là 3.", "Hai hình ở giữa của thẻ B và thẻ E là mặt trăng và cái ô, nên chúng là 5 và 7.", "Có số 757, là số có 7 ở hai đầu và 5 ở giữa. Thẻ D có mặt trăng ở hai đầu và cái ô ở giữa. Vậy mặt trăng là 7, cái ô là 5.", "Số còn lại là 525: hai đầu là 5, tức là cái ô ở hai đầu. Đó là thẻ A, và hình cây ba lá là 2.", f"Bốn thẻ đã dùng là A, B, D, E. Thẻ {let} không được cho vào máy (nếu cho vào thì máy phải hiện số 232)."], svg(452, 174, b, 460), fig=True)


# ------------------------------------------------------------------ câu 20: khối có khe ẩn
def c20(side=2):
    v = {(x, y, z) for y in (0, 1, 2) for x in range(5) for z in (0, 1) if y != 1 or 1 <= x <= 3}
    f = S.vox_faces(v)
    n, sq, tren = len(v), side * side, f["trên"]
    a = 2 * f["trước"] + 2 * f["phải"] + tren
    kheo = 2 * 10 + 2 * f["phải"] + tren  # quên các mặt trong khe
    return Q("f22", f"Oscar glues {n} identical cubes with edges of {side} cm together. The solid has 2 layers, and the two layers are exactly the same. He paints all the outside faces blue, but he does not paint the bottom. Find the area that is painted blue.", f"Oscar dán {n} khối lập phương cạnh {side} cm lại với nhau. Khối có 2 tầng, hai tầng giống hệt nhau. Bạn sơn xanh tất cả các mặt ngoài, trừ mặt đáy. Tính diện tích được sơn xanh.", a * sq, [kheo * sq, (a + tren) * sq, a * side, (a - 4) * sq],
             ["Nhìn từ trên xuống: hàng trước có 5 khối, hàng giữa có 3 khối, hàng sau có 5 khối. Hai đầu của hàng giữa bị lõm vào, tạo thành hai cái khe.", f"Mặt nhìn lên trên: 5 + 3 + 5 = {tren} mặt.", "Mặt nhìn về phía trước: hàng trước có 5 × 2 = 10 mặt. Hàng sau còn hở ra ở hai khe: 2 × 2 = 4 mặt. Tất cả 14 mặt.", "Mặt nhìn về phía sau cũng có 14 mặt.", "Mặt nhìn sang phải: 3 hàng, mỗi hàng cao 2 khối, là 3 × 2 = 6 mặt. Mặt nhìn sang trái cũng 6 mặt.", f"Số mặt được sơn: {tren} + 14 × 2 + 6 × 2 = {a} mặt.", f"Mỗi mặt: {side} × {side} = {sq} cm². Diện tích: {a} × {sq} = {a * sq} cm².", "Dễ sai: quên các mặt nằm trong hai khe vì không nhìn thấy hết trong hình. Hãy vẽ hình nhìn từ trên xuống rồi mới đếm."], S.vox_svg(v), unit="cm²")


# ------------------------------------------------------------------ câu 21: dự đoán kết quả chạy đua
def c21():
    ten = ["Liam", "Maya", "Noah", "Olga", "Pete"]
    noi = [(("Noah", 1), ("Maya", 2)), (("Noah", 2), ("Olga", 5)), (("Maya", 3), ("Liam", 2)), (("Liam", 4), ("Pete", 5))]
    kq = [p for p in (dict(zip(ten, t)) for t in itertools.permutations(range(1, 6))) if all((p[a[0]] == a[1]) + (p[b[0]] == b[1]) == 1 for a, b in noi)]
    assert len(kq) == 1
    a = next(k for k, v in kq[0].items() if v == 2)
    assert a == "Pete"
    return Q("f08", "Liam, Maya, Noah, Olga and Pete are in a swimming race. Before the race, four of them guess the results.\nLiam: \"Noah will be first. Maya will be second.\"\nMaya: \"Noah will be second. Olga will be fifth.\"\nNoah: \"Maya will be third. Liam will be second.\"\nOlga: \"Liam will be fourth. Pete will be fifth.\"\nAfter the race, they see that each of these four children made one correct guess and one wrong guess. Who finished second? Write the name.",
             "Liam, Maya, Noah, Olga và Pete thi bơi. Trước cuộc thi, bốn bạn đoán kết quả. Liam: Noah nhất, Maya nhì. Maya: Noah nhì, Olga thứ năm. Noah: Maya thứ ba, Liam nhì. Olga: Liam thứ tư, Pete thứ năm. Mỗi bạn đoán đúng một ý và sai một ý. Ai về nhì? Viết tên bạn đó.", a, [],
             ["Liam có đúng một ý đúng, nên xét hai trường hợp: hoặc Noah về nhất, hoặc Maya về nhì.", "Trường hợp Maya về nhì: Noah không thể về nhì, nên ý đúng của bạn Maya là Olga thứ năm. Khi đó Pete không thể thứ năm, nên Liam thứ tư. Nhưng như vậy cả hai ý của bạn Noah (Maya thứ ba, Liam nhì) đều sai. Không được.", "Vậy Noah về nhất. Khi đó ý \"Noah về nhì\" sai, nên Olga thứ năm.", "Olga thứ năm thì Pete không thể thứ năm, nên Liam thứ tư.", "Liam thứ tư thì ý \"Liam về nhì\" sai, nên Maya thứ ba.", "Các hạng 1, 3, 4, 5 đã có người. Còn hạng 2 là của Pete.", "Mẹo: chọn một câu để chia hai trường hợp, thử đến khi gặp điều vô lí thì loại."])


GAP = [((0, 1), (.5, 0)), ((.5, 0), (1, 1))]
STICK = ("Omar buys {n} packs of stickers. A small pack has {lo} stickers and a large pack has {hi} stickers. He gets {total} stickers in total. How many small packs does he buy?", "Omar mua {n} gói hình dán. Gói nhỏ có {lo} hình, gói to có {hi} hình. Tất cả có {total} hình. Omar mua bao nhiêu gói nhỏ?")
THI = [
    c1(), c2(), c3(), c4(), S.g_piles(40, 4, 3), c6(), F.g_rate_day("Ben", "learning origami", "Tuesday", 3, 75, "models"), c8(), c9(), c10(),
    c11(), F.g_coins(38, 210, 3, 7, STICK[0], "lo", STICK[1]),
    F.g_fold(GAP, lambda n: ["Hai đường cắt chia miếng nhỏ thành 3 phần.", "Phần bên trái có góc trên bên trái là tâm giấy, dính cả hai chỗ gấp: mở ra bốn phần dính nhau thành 1 mảnh ở giữa.", "Phần bên phải chỉ nằm trên chỗ gấp ngang (cạnh trên): hai nửa trên dưới dính nhau, được 2 mảnh.", "Phần tam giác ở giữa chỉ chạm chỗ gấp ở một điểm nhọn đã bị cắt đứt, cạnh đáy là mép giấy: không dính nhau, được 4 mảnh.", f"Tất cả: 1 + 2 + 4 = {n} mảnh."]),
    c14(), c15(),
    c16(), c17(), S.g_puzzle(["🦊 + 🐼 = 🐸 + 🐸", "🦊 + 🦊 = 🐸 + 5", "🐼 + 🦊 + 🐼 = 🐸 + 🐸 + 🐸 + 6"], "🐼", "Mỗi con vật thay cho một số. Dựa vào ba dòng tính, tìm số của gấu trúc 🐼.", 23, [11, 17, 29, 21],
                                 ["Dòng 1 cho biết 🦊 + 🐼 bằng hai con 🐸.", "Trong dòng 3, thay 🐼 + 🦊 bằng 🐸 + 🐸: được 🐸 + 🐸 + 🐼 = 🐸 + 🐸 + 🐸 + 6. Bỏ hai con 🐸 ở mỗi bên: 🐼 = 🐸 + 6.", "Trong dòng 1, thay 🐼 bằng 🐸 + 6: 🦊 + 🐸 + 6 = 🐸 + 🐸. Bỏ một con 🐸 ở mỗi bên: 🐸 = 🦊 + 6.", "Trong dòng 2, thay 🐸 bằng 🦊 + 6: 🦊 + 🦊 = 🦊 + 6 + 5. Bỏ một con 🦊 ở mỗi bên: 🦊 = 11.", "🐸 = 11 + 6 = 17. 🐼 = 17 + 6 = 23.", "Thử lại dòng 3: 23 + 11 + 23 = 57 và 17 + 17 + 17 + 6 = 57. Đúng."], {"🦊": 11, "🐼": 23, "🐸": 17}),
    c19(), c20(), c21()]
THI[17]["en"] = "Each animal stands for a number.\n🦊 + 🐼 = 🐸 + 🐸\n🦊 + 🦊 = 🐸 + 5\n🐼 + 🦊 + 🐼 = 🐸 + 🐸 + 🐸 + 6\nFind the value of the panda 🐼."  # mỗi phép tính một dòng cho dễ đọc
assert len(THI) == 21
