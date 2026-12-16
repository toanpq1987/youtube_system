# -*- coding: utf-8 -*-
"""2 đề ôn End of unit test ngày 17/12/2026: math_frac_1 (cộng trừ phân số) và science_7 (hệ tiêu hoá, balanced diet)."""
import json, pathlib, re
from fractions import Fraction as Fr
from unit_figs_1712 import digestive
D = pathlib.Path(__file__).parent

def P(s):
    s = s.strip(); m = re.fullmatch(r"(\d+) (\d+)/(\d+)", s)
    if m: w, a, b = map(int, m.groups()); return w * b + a, b
    if "/" in s: a, b = map(int, s.split("/")); return a, b
    return int(s), 1

def mixed(n, d):
    return f"{n//d}" if n % d == 0 else (f"{n//d} {n%d}/{d}" if n > d else f"{n}/{d}")

def best(n, d):
    f = Fr(n, d); return mixed(f.numerator, f.denominator)

def forms(n, d):
    f = Fr(n, d); out = [best(n, d)]
    for k in range(1, 13):
        a, b = f.numerator * k, f.denominator * k
        if b > 60: break
        for s in (mixed(a, b), f"{a}/{b}"):
            if s not in out: out.append(s)
    return out

def calc(expr):
    """-> (câu hỏi, đáp án, lời giải)"""
    l, op, r = re.fullmatch(r"(.+?) ([+−]) (.+)", expr).groups()
    (a, b), (c, d) = P(l), P(r); st = []
    if " " in l: st.append(f"Đổi hỗn số (mixed number) ra phân số: {l} = {a}/{b}.")
    if " " in r: st.append(f"Đổi hỗn số (mixed number) ra phân số: {r} = {c}/{d}.")
    D_ = max(b, d); assert D_ % min(b, d) == 0
    if b == d: st.append(f"Hai mẫu số đã giống nhau (đều là {b}), nên giữ nguyên mẫu số.")
    for n_, d_ in ((a, b), (c, d)):
        if d_ != D_:
            k = D_ // d_; st.append(f"Mẫu số khác nhau. {D_} = {d_} × {k}, nên nhân cả tử và mẫu của {n_}/{d_} với {k}: {n_}/{d_} = {n_*k}/{D_}.")
    A, C = a * D_ // b, c * D_ // d; R = A + C if op == "+" else A - C; assert R > 0
    st.append(f"{'Cộng' if op=='+' else 'Trừ'} hai tử số, giữ nguyên mẫu số: {A}/{D_} {op} {C}/{D_} = {R}/{D_}.")
    f = Fr(R, D_)
    if f.denominator != D_ and f.denominator != 1:
        g = D_ // f.denominator; st.append(f"Rút gọn: chia cả tử và mẫu cho {g}, được {f.numerator}/{f.denominator}.")
    if R == D_: st.append("Tử số bằng mẫu số nên kết quả bằng 1.")
    elif f.denominator == 1: st.append(f"{R} chia {D_} bằng {f.numerator}.")
    elif f > 1: st.append(f"Tử số lớn hơn mẫu số, có thể viết thành hỗn số: {best(R, D_)}.")
    return [f"{expr} = {{}}", forms(R, D_), st], R, D_

def C(*e): return [calc(x)[0] for x in e]

def equiv(f, d, word):
    a, b = P(f); k = d // b
    return [f"Change {f} into {word}: {{}}", [f"{a*k}/{d}"], [f"Tự hỏi: {b} nhân mấy thì được {d}? {b} × {k} = {d}.", f"Nhân cả tử và mẫu với {k}: {f} = {a*k}/{d}."]]

def tf(eq, claim, why=None):
    q, R, d = calc(eq); ok = Fr(*P(claim)) == Fr(R, d); A = "Correct" if ok else "Wrong"
    return [f"{eq} = {claim}. {{}}", [A], q[2] + [f"So với đề: {claim} là " + ("đúng." if ok else "SAI. Kết quả đúng là " + best(R, d) + ".")], ["Correct", "Wrong"]]

def cmp1(eq):
    q, R, d = calc(eq); A = "equal to 1" if R == d else ("less than 1" if R < d else "more than 1")
    s = [x for x in q[2] if not x.startswith(("Rút gọn", "Tử số"))]
    return [f"{eq} is {{}}", [A], s + [f"So tử số với mẫu số: {R} " + ("bằng" if R == d else "bé hơn" if R < d else "lớn hơn") + f" {d}, nên kết quả {'bằng' if R==d else 'bé hơn' if R<d else 'lớn hơn'} 1."], ["less than 1", "equal to 1", "more than 1"]]

def word(q, eq, pre):
    c = calc(eq)[0]; return [q + " {}", c[1], [pre + f" Phép tính: {eq}."] + c[2]]

frac = {"pageTitle": "Adding and Subtracting Fractions - An Chi", "heading": "Cộng trừ phân số (Unit quiz) · An Chi",
 "subtitle": "Unit 9.1 · cùng mẫu số · mẫu số là bội của nhau · hỗn số", "key": "anchi_math_frac1_v1", "minutes": 45, "grade": 4,
 "tips": {"title": "Nhớ 3 bước của cô Phương (đọc trước khi làm)", "collapsed": False, "html": [
  "<div class='rule'><b>Step 1.</b> Nhìn hai mẫu số (denominators) đã giống nhau chưa? Nếu khác, đổi phân số có <b>mẫu số bé hơn</b> sang mẫu số lớn hơn.<br><b>Step 2.</b> Cộng hoặc trừ <b>tử số</b> (numerators). <mark>Mẫu số giữ nguyên.</mark><br><b>Step 3.</b> Rút gọn (simplify) nếu được.</div>",
  "<div class='rule'><b>Cách gõ:</b> phân số gõ 3/4. Hỗn số gõ số nguyên, dấu cách, rồi phân số, ví dụ 1 3/4.</div>"]},
 "sections": [
 {"id": 1, "title": "Same denominator", "vi": "Mẫu số giống nhau", "time": 5, "type": "fill", "pts": 2, "en": "Add or subtract. Write the answer in its simplest form.", "viHint": "Chỉ cộng hoặc trừ tử số, giữ nguyên mẫu số. Xong thì rút gọn.", "ex": ["<b>Ví dụ:</b>", "2/4 + 1/4 = <mark>3/4</mark> (tử số 2 + 1 = 3, mẫu số vẫn là 4)."],
  "items": C("3/7 + 2/7", "5/9 − 1/9", "3/8 + 3/8", "11/12 − 5/12", "7/10 + 3/10", "8/7 + 2/7", "11/4 − 5/4", "9/10 − 4/10")},
 {"id": 2, "title": "Make the denominators the same", "vi": "Đổi sang phân số bằng nhau", "time": 5, "type": "fill", "pts": 2, "en": "Write the equivalent fraction.", "viHint": "Mẫu số nhân với mấy thì tử số cũng nhân với đúng số đó.", "ex": ["<b>Ví dụ:</b>", "Change 1/5 into tenths (mẫu số 10): 5 × 2 = 10, nên 1 × 2 = 2. Đáp án: <mark>2/10</mark>."],
  "items": [equiv("2/3", 6, "sixths (mẫu số 6)"), equiv("1/4", 12, "twelfths (mẫu số 12)"), equiv("1/2", 8, "eighths (mẫu số 8)"), equiv("4/5", 10, "tenths (mẫu số 10)"), equiv("5/3", 6, "sixths (mẫu số 6)"), equiv("3/4", 20, "twentieths (mẫu số 20)")]},
 {"id": 3, "title": "Different denominators", "vi": "Mẫu số khác nhau (mẫu này là bội của mẫu kia)", "time": 12, "type": "fill", "pts": 3, "en": "Add or subtract. Write the answer in its simplest form.", "viHint": "Đổi phân số có mẫu số bé hơn trước, rồi mới cộng hoặc trừ.", "ex": ["<b>Ví dụ:</b>", "2/3 + 1/6. Đổi 2/3 = 4/6. Rồi 4/6 + 1/6 = <mark>5/6</mark>."],
  "items": C("1/2 + 3/8", "3/10 + 2/5", "1/4 + 5/12", "5/6 − 1/3", "7/8 − 1/2", "9/10 − 2/5", "7/3 − 5/6", "3/4 + 5/8")},
 {"id": 4, "title": "Mixed numbers", "vi": "Phép tính có hỗn số", "time": 9, "type": "fill", "pts": 4, "en": "Calculate. Write the answer as a fraction or a mixed number.", "viHint": "Đổi hỗn số ra phân số trước: số nguyên nhân mẫu số, rồi cộng tử số.", "ex": ["<b>Ví dụ:</b>", "2 3/4 − 5/4. Đổi 2 3/4: 2 × 4 + 3 = 11, được 11/4. Rồi 11/4 − 5/4 = 6/4 = <mark>1 1/2</mark>."],
  "items": C("1 3/5 − 4/5", "2 1/6 + 4/6", "2 3/10 − 4/5", "1 5/8 + 3/4", "2 1/3 − 5/6")},
 {"id": 5, "title": "Prove it!", "vi": "Phép tính này đúng hay sai?", "time": 6, "type": "fill", "pts": 2, "en": "Is the calculation correct or wrong?", "viHint": "Tự tính lại ra nháp rồi mới chọn. Cẩn thận bạn nào cộng cả mẫu số.",
  "items": [tf("5/7 + 1/7", "6/14"), tf("1/6 + 5/18", "8/18"), tf("5/8 + 7/40", "12/48"), tf("2 4/9 − 2/3", "1 7/9"), tf("2 1/6 − 1/3", "1 4/6")]},
 {"id": 6, "title": "Less than, equal to or more than 1?", "vi": "So kết quả với 1", "time": 3, "type": "fill", "pts": 2, "en": "Choose the correct words.", "viHint": "Tử số bé hơn mẫu số thì bé hơn 1. Bằng nhau thì bằng 1. Lớn hơn thì lớn hơn 1.",
  "items": [cmp1("3/10 + 3/5"), cmp1("5/12 + 5/6"), cmp1("3/8 + 5/8"), cmp1("1/12 + 2/3")]},
 {"id": 7, "title": "Word problems", "vi": "Bài toán lời văn", "time": 5, "type": "fill", "pts": 2, "en": "Solve the problems. Write a fraction unless the question asks for slices.", "viHint": "altogether, in total nghĩa là tất cả: cộng. left, more than nghĩa là còn lại, hơn bao nhiêu: trừ.",
  "items": [word("Mia eats 1/4 of a cake. Ben eats 3/8 of the cake. What fraction do they eat altogether?", "1/4 + 3/8", "altogether là tất cả, nên làm phép cộng."),
   word("A bottle has 9/10 litre of juice. Tom drinks 1/2 litre. How many litres are left?", "9/10 − 1/2", "left là còn lại, nên làm phép trừ."),
   ["A pizza is cut into 12 slices. Linh eats 1/3 of it and Nam eats 1/6 of it. How many slices do they eat altogether? {}", ["6"], ["1/3 của 12 miếng: 12 chia 3 bằng 4 miếng.", "1/6 của 12 miếng: 12 chia 6 bằng 2 miếng.", "Tất cả: 4 + 2 = 6 miếng.", "Kiểm tra: 1/3 + 1/6 = 2/6 + 1/6 = 3/6, tức là một nửa cái bánh. Một nửa của 12 là 6, đúng."]],
   word("A red ribbon is 7/5 metres long. A blue ribbon is 3/10 metre long. How much longer is the red ribbon, in metres?", "7/5 − 3/10", "How much longer là dài hơn bao nhiêu, nên làm phép trừ."),
   ["What number do you add to 3/5 to make 9/5? {}", forms(6, 5), ["Tìm số cần thêm thì lấy số lớn trừ số bé: 9/5 − 3/5.", "Giữ nguyên mẫu số, trừ tử số: 9 − 3 = 6, được 6/5, hay là 1 1/5.", "Thử lại: 3/5 + 6/5 = 9/5, đúng."]]]}]}

def M(q, opts, i, *sol): return [q + " {}", [opts[i]], list(sol), opts]
G = ["carbohydrates", "protein", "fruit and vegetables", "healthy fats"]
def food(f, i, why): return [f"{f}: {{}}", [G[i]], [why], G]
sci = {"pageTitle": "Science Unit Quiz Practice - An Chi", "heading": "Digestive system and Balanced diet (Unit quiz) · An Chi",
 "subtitle": "Hệ tiêu hoá · Chế độ ăn cân bằng · Learner's Book trang 96 và 97", "key": "anchi_science_07_v1", "minutes": 40, "grade": 4,
 "sections": [
 {"id": 1, "title": "Organs and their jobs", "vi": "Nối cơ quan với việc nó làm", "time": 3, "type": "match", "pts": 2, "en": "Match each organ to its job.", "viHint": "Kéo dây từ bên trái sang bên phải.",
  "options": ["A. absorbs nutrients into the blood", "B. chews food and makes saliva", "C. absorbs water and forms waste", "D. pushes food down to the stomach", "E. mixes food with digestive juices"],
  "items": [["mouth", "B"], ["oesophagus", "D"], ["stomach", "E"], ["small intestine", "A"], ["large intestine", "C"]]},
 {"id": 2, "title": "What does it do for my body?", "vi": "Nối chất với việc nó làm cho cơ thể", "time": 4, "type": "match", "pts": 2, "en": "Match each part of a balanced diet to what it does.", "viHint": "Carbohydrates chỉ cho năng lượng. Fats vừa cho năng lượng vừa bảo vệ cơ thể.",
  "options": ["A. helps food move through our body", "B. build and repair our bodies", "C. give us energy and protect us", "D. give us energy", "E. help our bones, teeth and body", "F. helps our body work well", "G. keep us healthy and strong"],
  "items": [["carbohydrates", "D"], ["proteins", "B"], ["fats", "C"], ["fibre", "A"], ["vitamins", "G"], ["minerals", "E"], ["water", "F"]]},
 {"id": 3, "title": "The journey of food", "vi": "Đường đi của thức ăn", "time": 4, "type": "fill", "pts": 2, "en": "Look at the picture. Choose the correct organ.", "viHint": "Thứ tự: mouth, oesophagus, stomach, small intestine, large intestine.",
  "items": [[f"Number {n} is the {{}}", [a], [s], ["mouth", "oesophagus", "stomach", "small intestine", "large intestine"], digestive(True)] for n, a, s in
   [(2, "oesophagus", "Số 2 là cái ống nối từ miệng xuống dạ dày. Đó là oesophagus (thực quản)."), (3, "stomach", "Số 3 là cái túi ở cuối thực quản. Đó là stomach (dạ dày)."), (4, "small intestine", "Số 4 là ống nhỏ cuộn nhiều vòng ở giữa. Đó là small intestine (ruột non)."), (5, "large intestine", "Số 5 là ống to bao quanh bên ngoài. Đó là large intestine (ruột già).")]]},
 {"id": 4, "title": "Sort the food groups", "vi": "Xếp thức ăn vào đúng nhóm", "time": 4, "type": "fill", "pts": 2, "en": "Choose the correct food group.", "viHint": "Cô Kiara chia 4 nhóm như trong bài Activity 1.",
  "items": [food("rice", 0, "Cơm, bánh mì, mì sợi, khoai tây là carbohydrates (tinh bột)."), food("beans", 1, "Trong bài của cô, beans (đậu) thuộc nhóm protein (chất đạm)."), food("cheese", 3, "Trong bài của cô, cheese (phô mai) thuộc nhóm healthy fats (chất béo tốt)."), food("carrots", 2, "Cà rốt là rau củ, thuộc nhóm fruit and vegetables."), food("chicken", 1, "Thịt gà là protein (chất đạm)."), food("nuts", 3, "Trong bài của cô, nuts (các loại hạt) thuộc nhóm healthy fats."), food("potato", 0, "Khoai tây là carbohydrates: cô ghi rice, bread, noodles, potato."), food("apple", 2, "Táo là trái cây, thuộc nhóm fruit and vegetables.")]},
 {"id": 5, "title": "Choose the correct answer", "vi": "Chọn đáp án đúng", "time": 7, "type": "fill", "pts": 2, "en": "Choose the correct answer.", "viHint": "Đọc hết các lựa chọn rồi mới chọn.",
  "items": [
   M("Which organ absorbs water?", ["small intestine", "large intestine", "stomach"], 1, "Large intestine (ruột già) hút nước. Small intestine (ruột non) hút chất dinh dưỡng (nutrients)."),
   M("Which is the correct food path?", ["oesophagus, mouth, stomach", "mouth, oesophagus, stomach", "oesophagus, stomach, mouth"], 1, "Thức ăn vào miệng (mouth) trước, rồi xuống thực quản (oesophagus), rồi tới dạ dày (stomach)."),
   M("Which system digests food?", ["nervous system", "endocrine system", "digestive system"], 2, "Digest là tiêu hoá, nên hệ làm việc này là digestive system (hệ tiêu hoá)."),
   M("What does fibre need to help food move through the body?", ["water", "sugar", "fat"], 0, "Chất xơ (fibre) cần nước (water) để giúp thức ăn đi qua hệ tiêu hoá dễ dàng."),
   M("Where does fibre come from?", ["meat", "plants", "milk"], 1, "Sách viết: Fibre comes from plants. Chất xơ có từ thực vật, ví dụ rau, trái cây, đậu, gạo lứt."),
   M("Which is an example of a bad carbohydrate?", ["brown rice", "sugar", "wholewheat bread"], 1, "Sugar (đường) là carbohydrate không tốt nếu ăn nhiều. Brown rice và wholewheat bread là carbohydrates tốt."),
   M("Which food should we eat the least of?", ["fruit and vegetables", "proteins", "fats, oils and sugar"], 2, "Trong tháp thức ăn, fats, oils and sugar nằm trên đỉnh, phần nhỏ nhất, nên ăn ít nhất."),
   M("Which mineral makes our bones and teeth strong?", ["iron", "sodium", "calcium"], 2, "Calcium (canxi) làm xương và răng chắc. Iron (sắt) làm máu khoẻ. Sodium có trong muối."),
   M("Which mineral makes our blood healthy?", ["iron", "calcium", "sodium"], 0, "Iron (sắt) làm máu khoẻ. Calcium làm xương và răng chắc."),
   M("Which lunch is the most balanced?", ["rice and noodles", "rice, chicken, vegetables, fruit and water", "cake and candy"], 1, "Bữa ăn cân bằng có đủ: carbohydrates (rice), protein (chicken), rau, trái cây và nước.")]},
 {"id": 6, "title": "Complete the sentences", "vi": "Điền từ trong khung", "time": 6, "type": "fill", "pts": 2, "en": "Complete the sentences with the words in the box.", "viHint": "Mỗi từ dùng một lần.", "bank": ["energy", "fibre", "nutrients", "stomach", "digestion", "balanced diet", "saliva", "waste"],
  "items": [["Carbohydrates give us {}.", ["energy"], ["Carbohydrates cho cơ thể năng lượng (energy)."]],
   ["Fruit, vegetables and whole grains give us {}.", ["fibre", "fiber"], ["Rau, trái cây và ngũ cốc nguyên hạt cho ta chất xơ (fibre)."]],
   ["The small intestine absorbs {} from food into the blood.", ["nutrients"], ["Ruột non hút chất dinh dưỡng (nutrients) vào máu."]],
   ["Food is mixed with digestive juices in the {}.", ["stomach"], ["Dạ dày (stomach) trộn thức ăn với dịch tiêu hoá."]],
   ["The process of breaking down food in the body is called {}.", ["digestion"], ["Quá trình làm nhỏ thức ăn trong cơ thể gọi là digestion (sự tiêu hoá)."]],
   ["We eat the right kinds and the right amount of food. This is a {}.", ["balanced diet"], ["Ăn đúng loại và đúng lượng gọi là balanced diet (chế độ ăn cân bằng)."]],
   ["The mouth chews food and makes {}.", ["saliva"], ["Miệng nhai thức ăn và tạo ra nước bọt (saliva)."]],
   ["The large intestine absorbs water and forms {}.", ["waste"], ["Ruột già hút nước và tạo chất thải (waste)."]]]},
 {"id": 7, "title": "Spelling", "vi": "Viết đúng chính tả", "time": 3, "type": "fill", "pts": 1, "wide": True, "en": "Write the whole word.", "viHint": "Gõ cả từ, không chỉ chữ còn thiếu.",
  "items": [[f"{g} ({v}): {{}}", [w], [f"Từ đúng là: {w}."]] for g, v, w in [("oe _ oph _ gus", "thực quản", "oesophagus"), ("st _ m _ ch", "dạ dày", "stomach"), ("int _ st _ ne", "ruột", "intestine"), ("d _ gest _ on", "sự tiêu hoá", "digestion"), ("carb _ hydr _ tes", "tinh bột", "carbohydrates"), ("v _ t _ mins", "chất vi ta min", "vitamins")]]},
 {"id": 8, "type": "writing", "title": "Writing: My balanced lunch", "vi": "Viết về bữa trưa cân bằng của em", "time": 9, "en": "Write about your balanced lunch. Use all 4 ideas.", "viHint": "Viết 4 đến 5 câu ngắn. Viết hoa đầu câu và có dấu chấm cuối câu.", "task": "Write 30 words about a balanced lunch. Say what each food does for your body.", "minWords": 30,
  "ideas": [["Carbohydrate", "What gives you energy?", "món cho năng lượng"], ["Protein", "What builds and repairs your body?", "món giúp cơ thể lớn lên"], ["Fruit or vegetables", "What gives you fibre and vitamins?", "rau hoặc trái cây"], ["Water", "Why do you drink water?", "vì sao cần uống nước"]],
  "hint": "Gợi ý: My lunch has ___. ___ gives me ___. I drink water because ___.", "grammarNote": "rice gives, chicken helps (một món thì động từ thêm -s); carrots give (nhiều món thì không thêm -s)",
  "sample": "My balanced lunch has rice, chicken, carrots, an apple and water. Rice gives me energy. Chicken helps to build and repair my body. Carrots and apples give me fibre and vitamins. I drink water because it helps my body work well."}]}
for n, e in (("math_frac_1", frac), ("science_7", sci)):
    (D / f"de_{n}.json").write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
if __name__ == "__main__":
    import sys; sys.stdout.reconfigure(encoding="utf-8")
    for s in frac["sections"]:
        print("#", s["title"])
        for it in s["items"]: print("  ", it[0], "|", it[1][0], "|", it[1][1:5], "|", it[2][-1])
