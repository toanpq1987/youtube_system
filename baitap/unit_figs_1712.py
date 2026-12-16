# -*- coding: utf-8 -*-
"""Hình SVG cho bài ôn test 17/12: hệ tiêu hoá, cộng trừ phân số, thang khả năng."""
import pathlib
IMG = pathlib.Path(__file__).with_name("img")
INK = "#1f2d3d"
F = "font-family:'Segoe UI',Arial,sans-serif"

def svg(w, h, b):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" style="{F}"><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg>'

def t(x, y, s, size=16, a="middle", w=700, c=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{w}" fill="{c}">{s}</text>'

def ln(x1, y1, x2, y2, w=2, c=INK):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

def digestive(q=False):
    b = '<path d="M150 30 q55 -22 80 25 q12 28 2 50 q-6 18 -34 20 l0 25 q70 8 78 60 l8 225 l-200 0 l8 -225 q6 -50 62 -60 l0 -28 q-20 -10 -24 -40 q-12 -6 -2 -16 q0 -24 22 -36z" fill="#fbe9dc" stroke="#c9a58c" stroke-width="2"/>'
    b += '<path d="M131 92 q22 -8 40 2" fill="none" stroke="#b3261e" stroke-width="6" stroke-linecap="round"/>'
    b += '<path d="M171 95 q14 6 14 30 L185 195" fill="none" stroke="#d9776b" stroke-width="10" stroke-linecap="round"/>'
    b += '<path d="M183 192 q52 -14 50 30 q-4 38 -48 36 q-16 -2 -14 -16 q24 -2 18 -26z" fill="#e58a7d" stroke="#8c2f26" stroke-width="2.5"/>'
    b += '<path d="M126 400 L126 290 q0 -14 14 -14 L232 276 q14 0 14 14 L246 385 q0 14 -30 14 L192 399 L192 425" fill="none" stroke="#8c2f26" stroke-width="24" stroke-linejoin="round"/>'
    b += '<path d="M126 400 L126 290 q0 -14 14 -14 L232 276 q14 0 14 14 L246 385 q0 14 -30 14 L192 399 L192 425" fill="none" stroke="#d9776b" stroke-width="19" stroke-linejoin="round"/>'
    b += '<path d="M152 304 h62 q12 0 12 9 t-12 9 h-52 q-12 0 -12 9 t12 9 h52 q12 0 12 9 t-12 9 h-52 q-12 0 -12 9 t12 9 h40" fill="none" stroke="#f2b5a7" stroke-width="10" stroke-linecap="round"/>'
    L = [(150, 92, 62, "mouth", "chews food, makes saliva"), (188, 150, 138, "oesophagus", "pushes food down to the stomach"),
         (226, 224, 214, "stomach", "mixes food with digestive juices"), (214, 331, 296, "small intestine", "absorbs nutrients into the blood"),
         (250, 378, 378, "large intestine", "absorbs water and forms waste")]
    for i, (x, y, ly, n, f) in enumerate(L, 1):
        b += ln(x, y, 322, ly, 2) + f'<circle cx="{x}" cy="{y}" r="4" fill="{INK}"/><circle cx="338" cy="{ly}" r="15" fill="{INK}"/>' + t(338, ly + 6, i, 17, c="#fff")
        if not q:
            b += t(362, ly + 1, n, 21, "start") + t(362, ly + 22, f, 16, "start", 400)
    return svg(650 if not q else 370, 460, b)

def fr(x, y, n, d, c=INK, s=24):
    return t(x, y - 6, n, s, c=c) + ln(x - 15, y, x + 15, y, 2.5, c) + t(x, y + s - 1, d, s, c=c)

def bar(x, y, w, n, fills, lab):
    b, u = "", w / n
    for i in range(n):
        b += f'<rect x="{x+i*u}" y="{y}" width="{u}" height="42" fill="{fills.get(i,"#fff")}" stroke="{INK}" stroke-width="2"/>'
        if i in fills: b += t(x + i * u + u / 2, y + 27, lab, 17)
    return b

def fracbar():
    O, P = "#f9c58b", "#cdb4ea"
    b = bar(30, 20, 360, 3, {0: O, 1: O}, "1/3") + bar(30, 72, 360, 6, {0: O, 1: O, 2: O, 3: O, 4: P}, "1/6")
    b += fr(440, 72, 2, 3) + t(470, 80, "+") + fr(500, 72, 1, 6) + t(532, 80, "=") + fr(564, 72, 4, 6, "#1b7f3b") + t(594, 80, "+") + fr(624, 72, 1, 6) + t(656, 80, "=") + fr(688, 72, 5, 6, "#b3261e")
    b += t(210, 140, "2/3 dài đúng bằng 4/6, thêm 1/6 nữa thành 5/6", 16, w=400)
    return svg(720, 155, b)

def scale():
    b = ln(60, 70, 660, 70, 4)
    for x, n, p in [(60, "impossible", "0"), (360, "even chance", "1/2"), (660, "certain", "1")]:
        b += ln(x, 56, x, 84, 4) + t(x, 42, n, 19) + t(x, 110, p, 20)
    b += t(210, 60, "unlikely", 18, c="#b3261e") + t(510, 60, "likely", 18, c="#1b7f3b")
    return svg(720, 125, b)

if __name__ == "__main__":
    for n, s in {"digestive": digestive(), "digestive_q": digestive(True), "frac_bar": fracbar(), "prob_scale": scale()}.items():
        (IMG / f"{n}.svg").write_text(s, encoding="utf-8")
    print("ok")
