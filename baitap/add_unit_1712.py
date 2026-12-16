# -*- coding: utf-8 -*-
"""Thêm kiến thức các bài sau thi cuối kỳ 1 (23/11 - 16/12/2026) vào noi_dung_{math,science,english}.json.
Chạy lại nhiều lần không bị lặp. LƯU Ý: make_noi_dung_math.py ghi đè noi_dung_math.json, chạy nó xong phải chạy lại file này."""
import json, pathlib
D = pathlib.Path(__file__).parent
H = lambda t: {"type": "heading", "text": t, "level": 2}
p = lambda t, **k: {"type": "paragraph", "text": t, **k}
ul = lambda *i: {"type": "bullets", "items": list(i)}
T = lambda h, r, w: {"type": "table", "header": h, "rows": r, "widths": w}
B = lambda t, *l: {"type": "box", "title": t, "lines": list(l)}
I = lambda f, w, c: {"type": "image", "path": f"img/{f}.svg", "width_cm": w, "caption": c}

M1 = {"heading": "Unit quiz 17/12: Cộng trừ phân số (Unit 9.1)", "level": 1, "blocks": [
 p("Cô Phương báo: thứ Năm 17/12 có Unit quiz về cộng và trừ phân số. Cô khuyên con luyện lại các phiếu đã làm ở lớp. Phần này lấy từ 49 slide của cô và phiếu Adding and Subtracting Fractions.", bold=True),
 H("Từ tiếng Anh cần hiểu"),
 T(["Từ tiếng Anh", "Nghĩa", "Ví dụ"], [["numerator", "tử số, số ở trên", "trong 3/5, tử số là 3"], ["denominator", "mẫu số, số ở dưới", "trong 3/5, mẫu số là 5"], ["common denominator", "mẫu số chung, khi hai phân số có mẫu số giống nhau", "4/6 và 1/6 có mẫu số chung là 6"], ["equivalent fractions", "hai phân số bằng nhau", "2/3 = 4/6"], ["multiple", "bội số, kết quả khi nhân", "12 là bội số của 4 vì 4 × 3 = 12"], ["simplify", "rút gọn, chia cả tử và mẫu cho cùng một số", "4/8 = 1/2"], ["proper fraction", "phân số bé hơn 1, tử số bé hơn mẫu số", "3/5"], ["improper fraction", "phân số có tử số lớn hơn hoặc bằng mẫu số", "11/4"], ["mixed number", "hỗn số, gồm số nguyên và phân số", "2 3/4"]], [4, 7, 6]),
 H("Dạng 1. Mẫu số giống nhau"),
 ul(["Bước 1: ", "kiểm tra hai mẫu số đã giống nhau chưa."], ["Bước 2: ", "cộng hoặc trừ hai tử số, giữ nguyên mẫu số."], ["Bước 3: ", "rút gọn nếu được."]),
 B("Ví dụ 1", ["Đề: ", "7/8 − 3/8"], "Hai mẫu số đều là 8, giữ nguyên.", "Trừ tử số: 7 − 3 = 4, được 4/8.", "Rút gọn: chia cả tử và mẫu cho 4, được 1/2.", ["Đáp số: ", "1/2"]),
 H("Dạng 2. Mẫu số khác nhau, mẫu này là bội số của mẫu kia"),
 p("Đổi phân số có mẫu số bé hơn sang mẫu số lớn hơn. Nhân mẫu số với mấy thì nhân tử số với đúng số đó. Sau đó làm như Dạng 1."),
 I("frac_bar", 16, "Đổi 2/3 thành 4/6 rồi mới cộng với 1/6"),
 B("Ví dụ 2", ["Đề: ", "1/4 + 5/12"], "12 = 4 × 3, nên nhân cả tử và mẫu của 1/4 với 3: 1/4 = 3/12.", "Cộng tử số: 3/12 + 5/12 = 8/12.", "Rút gọn: chia cả tử và mẫu cho 4, được 2/3.", ["Đáp số: ", "2/3"]),
 B("Ví dụ 3", ["Đề: ", "5/3 − 7/6"], "6 = 3 × 2, nên 5/3 = 10/6.", "Trừ tử số: 10/6 − 7/6 = 3/6.", "Rút gọn: 3/6 = 1/2.", ["Đáp số: ", "1/2"]),
 H("Dạng 3. Có hỗn số"),
 p("Đổi hỗn số ra phân số trước khi tính. Cách đổi: lấy số nguyên nhân mẫu số, rồi cộng tử số. Mẫu số giữ nguyên."),
 B("Ví dụ 4", ["Đề: ", "2 3/4 − 5/4"], "Đổi 2 3/4: 2 × 4 + 3 = 11, được 11/4.", "Trừ tử số: 11/4 − 5/4 = 6/4.", "6 chia 4 được 1, dư 2, nên 6/4 = 1 2/4. Rút gọn thành 1 1/2.", ["Đáp số: ", "1 1/2"]),
 B("Ví dụ 5", ["Đề: ", "2 6/10 − 4/5. Bạn nói kết quả là 1 4/5. Đúng hay sai?"], "Đổi hỗn số: 2 6/10 = 26/10.", "Đổi 4/5 = 8/10.", "Trừ: 26/10 − 8/10 = 18/10 = 1 8/10 = 1 4/5.", ["Đáp số: ", "Bạn nói đúng."]),
 H("Lỗi dễ mắc khi cộng trừ phân số"),
 ul(["Cộng cả mẫu số: ", "8/7 + 2/7 = 10/14 là SAI. Đúng là 10/7. Mẫu số giữ nguyên."], ["Đổi mẫu số mà quên đổi tử số: ", "1/4 = 1/12 là SAI. Đúng là 1/4 = 3/12."], ["Quên phần số nguyên của hỗn số: ", "2 3/4 không phải là 3/4. Phải đổi thành 11/4."], ["Quên rút gọn: ", "làm xong luôn hỏi: tử số và mẫu số còn chia được cho cùng một số không?"]),
 H("Các kiểu câu hỏi trong slide của cô"),
 ul(["Prove it: ", "xem phép tính của bạn đúng hay sai và giải thích. Ví dụ 3/8 + 21/40 = 36/48 là sai. Đúng là 15/40 + 21/40 = 36/40."], ["So với 1: ", "1/12 + 5/6 = 11/12, bé hơn 1. 7/12 + 5/12 = 12/12, bằng 1. 7/12 + 5/6 = 17/12, lớn hơn 1."], ["Bài toán bánh pizza: ", "bánh cắt 12 miếng, một bạn ăn 1/3, một bạn ăn 1/4. Đổi ra 4/12 + 3/12 = 7/12, tức là 7 miếng."], ["Tìm số thiếu: ", "thêm mấy vào 2/3 để được 7/3? Lấy 7/3 − 2/3 = 5/3."], ["Trục số (number line): ", "trừ thì nhảy lùi sang trái, mỗi bước là một phần."]),
 ul(["Bài tập trong Workbook cô giao: ", "trang 95 bài 4, 5, 6. Trang 96 bài 7, 8, 9. Trang 97 bài 11, 12, 13."])]}

M2 = {"heading": "Unit 8: Xác suất (Probability), đã kiểm tra ngày 10/12", "level": 1, "blocks": [
 p("Unit này học từ ngày 2/12 đến ngày 10/12. Phần này để con xem lại khi cần."),
 I("prob_scale", 16, "Thang khả năng (likelihood scale): từ không thể xảy ra đến chắc chắn xảy ra"),
 T(["Từ tiếng Anh", "Nghĩa", "Ví dụ với con xúc xắc 6 mặt"], [["impossible", "không thể xảy ra", "tung được số 7"], ["unlikely", "ít khả năng xảy ra", "tung được số 6"], ["even chance", "khả năng xảy ra bằng khả năng không xảy ra, đúng một nửa", "tung được số lẻ: 3 trong 6 mặt"], ["likely", "nhiều khả năng xảy ra", "tung được 1, 2, 3, 4 hoặc 5"], ["certain", "chắc chắn xảy ra", "tung được số bé hơn 7"], ["outcome", "kết quả có thể xảy ra", "1, 2, 3, 4, 5, 6"]], [4, 7, 6]),
 B("Dễ lẫn: even chance và equally likely", ["Even chance: ", "nói về MỘT kết quả. Nó có một nửa khả năng xảy ra. Ví dụ tung đồng xu được mặt ngửa."], ["Equally likely: ", "so sánh HAI hay nhiều kết quả. Chúng có khả năng như nhau. Ví dụ tung xúc xắc được số 1 và được số 6: mỗi số đều là 1 trong 6. Nhưng được số 1 không phải là even chance."]),
 ul(["Viết xác suất bằng phân số: ", "số cách con muốn viết ở trên, tổng số cách viết ở dưới. Ví dụ túi có 8 thẻ, trong đó 4 thẻ A: xác suất lấy được A là 4/8 = 1/2."], ["Experiment (thí nghiệm): ", "làm đi làm lại một việc nhiều lần để xem mỗi kết quả xảy ra bao nhiêu lần."], ["Simulation (mô phỏng): ", "dùng mô hình, ví dụ máy tính, để làm thử."], ["Hai điều cô dặn nhớ: ", "kết quả thí nghiệm có thể khác với xác suất tính trước. Muốn kết quả đáng tin thì phải thử thật nhiều lần."], ["Câu bẫy: ", "tung đồng xu 10 lần được 3 ngửa, 7 sấp thì chưa kết luận được đồng xu bị lệch, vì số lần thử còn quá ít."])]}

S1 = {"heading": "Unit quiz 17/12: Hệ tiêu hoá và chế độ ăn cân bằng", "level": 1, "blocks": [
 p("Bài kiểm tra cuối unit về Digestive system và Balanced diet. Phần này lấy từ hai bài tuần 17 của cô Kiara và sách Learner's Book trang 96, 97.", bold=True),
 H("Hệ tiêu hoá (digestive system)"),
 p("Digestion (sự tiêu hoá) là quá trình cơ thể làm nhỏ thức ăn. The process of breaking down food in the body is called digestion."),
 I("digestive", 16, "Thức ăn đi theo thứ tự từ 1 đến 5"),
 T(["Thứ tự", "Cơ quan", "Nghĩa", "Việc nó làm (viết bằng tiếng Anh)"], [["1", "mouth", "miệng", "chews food and makes saliva (nhai thức ăn và tạo nước bọt)"], ["2", "oesophagus", "thực quản", "pushes food down to the stomach (đẩy thức ăn xuống dạ dày)"], ["3", "stomach", "dạ dày", "mixes food with digestive juices (trộn thức ăn với dịch tiêu hoá)"], ["4", "small intestine", "ruột non", "absorbs nutrients into the blood (hút chất dinh dưỡng vào máu)"], ["5", "large intestine", "ruột già", "absorbs water and forms waste (hút nước và tạo chất thải)"]], [2, 4, 3, 9]),
 p("Cuối cùng chất thải ra khỏi cơ thể: Waste leaves the body."),
 B("Dễ lẫn: ruột non và ruột già", ["Small intestine (ruột non): ", "hút NUTRIENTS, là chất dinh dưỡng."], ["Large intestine (ruột già): ", "hút WATER, là nước."]),
 H("Chế độ ăn cân bằng (balanced diet)"),
 p("A balanced diet means eating the right kinds of food and the right amount of food. Nghĩa là ăn đúng loại và đúng lượng. Chế độ ăn cân bằng cho ta năng lượng (energy), giúp ta lớn lên (grow) và khoẻ mạnh (stay healthy)."),
 T(["Chất", "Làm gì cho cơ thể", "Có trong"], [["carbohydrates (tinh bột)", "give us energy (cho năng lượng)", "rice, bread, noodles, potato"], ["proteins (chất đạm)", "build and repair our bodies (xây dựng và sửa chữa cơ thể)", "chicken, beans, fish, eggs, meat"], ["fats (chất béo)", "give us energy and protect us (cho năng lượng và bảo vệ)", "cheese, nuts, avocado, oil"], ["fibre (chất xơ)", "helps food move through our body (giúp thức ăn di chuyển)", "vegetables, fruit, beans, brown rice, wholewheat bread"], ["vitamins", "keep us healthy and strong (giúp khoẻ mạnh)", "fruit, vegetables"], ["minerals (chất khoáng)", "help our bones, teeth and body (giúp xương, răng và cơ thể)", "milk, fruit, vegetables, fish, meat"], ["water (nước)", "helps our body work well (giúp cơ thể hoạt động tốt)", "nước uống"]], [5, 8, 6]),
 H("Tháp thức ăn (food pyramid)"),
 ul(["Ăn nhiều nhất: ", "fruit and vegetables, ở đáy tháp."], ["Tầng trên: ", "carbohydrates, rồi đến proteins."], ["Ăn ít nhất: ", "fats, oils and sugar, ở đỉnh tháp. Quá nhiều thì có hại."]),
 H("Ý nhỏ trong sách hay bị hỏi"),
 ul(["Bad carbohydrate: ", "sugar (đường), có nhiều trong cakes, candy, cola. Tốt hơn là brown rice và wholewheat bread."], ["Fibre comes from plants: ", "chất xơ có từ thực vật. Chất xơ cần nước (water) để giúp thức ăn đi qua hệ tiêu hoá dễ dàng."], ["Calcium: ", "makes our bones and teeth strong (xương và răng chắc)."], ["Iron: ", "makes our blood healthy (máu khoẻ)."], ["Sodium: ", "có trong muối. Ăn quá nhiều muối không tốt."], ["Water: ", "carries substances around the body (mang các chất đi khắp cơ thể), and sweat cools us down (mồ hôi làm mát cơ thể)."]),
 H("Câu viết nên thuộc"),
 ul("A balanced diet gives us energy and helps us grow.", "The small intestine absorbs nutrients from food into the blood.", "The large intestine absorbs water and forms waste.", "Fibre helps food pass easily through the digestive system.", "Calcium makes our bones and teeth strong."),
 H("Chính tả hệ tiêu hoá"),
 p("digestion, digestive system, oesophagus, stomach, intestine, saliva, nutrients, carbohydrates, protein, vitamins, minerals, fibre, balanced diet")]}

E1 = {"heading": "Unit 4: Special occasions (tuần 16 đến tuần 18)", "level": 1, "blocks": [
 p("Cô Kiara báo bài kiểm tra cuối unit này vào ngày 15/12. Phần này để con xem lại."),
 H("Từ vựng về lễ hội"),
 T(["Từ", "Nghĩa"], [["celebration", "lễ kỷ niệm, buổi ăn mừng"], ["festival", "lễ hội"], ["fireworks", "pháo hoa"], ["costume", "trang phục hoá trang"], ["feast", "bữa tiệc lớn"], ["decorations", "đồ trang trí"], ["lanterns", "đèn lồng"], ["parade", "cuộc diễu hành"], ["symbol", "biểu tượng"], ["lucky money", "tiền lì xì"]], [5, 10]),
 H("Present continuous: đang làm hoặc kế hoạch sắp tới"),
 p("Công thức: am, is hoặc are, rồi đến động từ thêm -ing."),
 ul("I am reading. She is playing. They are dancing.", "We are having a celebration next week. (kế hoạch đã định)", "Grandma is making a cake next month.", "I am not singing at the celebration.", "Are you listening? Yes, I am."),
 H("Who, which, that"),
 ul(["Who: ", "dùng cho người. The people who live in my apartment building."], ["Which: ", "dùng cho vật. A picture which I took yesterday."], ["That: ", "dùng được cho cả người và vật. A paint colour that I like."]),
 H("Present perfect và past perfect (cô Phương, 4/12 và 11/12)"),
 ul(["Present perfect: ", "have hoặc has và động từ cột 3. Việc đã xảy ra và còn ảnh hưởng đến bây giờ. She has gone home, so now she is getting dry."], ["Past perfect: ", "had và động từ cột 3. Việc xảy ra trước một việc khác trong quá khứ. I had run all the way, but I was still late."]),
 H("Tính từ trái nghĩa"),
 p("rude và polite; hardworking và lazy; calm và anxious; tough và weak; clever và stupid; jolly và weepy.")]}

def put(m, secs, at, marks):
    f = D / f"noi_dung_{m}.json"; d = json.loads(f.read_text(encoding="utf-8"))
    names = {s["heading"] for s, _ in secs}
    d["sections"] = [s for s in d["sections"] if s["heading"] not in names]
    for s, pos in secs:
        i = 0 if pos == 0 else next(k for k, x in enumerate(d["sections"]) if x["heading"].startswith(pos))
        d["sections"].insert(i, s)
    last = next(s for s in d["sections"] if s["heading"].startswith("Phần 7"))["blocks"][0]["items"]
    for x in marks:
        if x not in last: last.append(x)
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); print(m, [s["heading"] for s in d["sections"]])

if __name__ == "__main__":
    import sys; sys.stdout.reconfigure(encoding="utf-8")
    put("math", [(M2, "Phần 4"), (M1, 0)], 0, [["Bài tháng 12: ", "đã đọc hết slide Add, subtract fractions, phiếu luyện cộng trừ phân số và 2 phiếu xác suất. Slide Probability L2 chỉ xem dạng lưới. Slide Probability L1, L3 và Blooket chưa mở."]])
    put("science", [(S1, 0)], 0, ["Bài tháng 12: đã đọc chữ của cả hai bộ slide Digestive system tuần 17 và trang sách 96, 97. Không thấy cô đăng bài Science tuần 16."])
    put("english", [(E1, "Phần 4")], 0, ["Bài tháng 12: đã đọc chữ của 3 bộ slide Unit 4. Chưa mở Audio 1.mp3 (14/12), Audio.mp3 và phiếu A2 Key Listening (26/11), slide Perfect verbs và Blooket ngày 4/12."])
