# -*- coding: utf-8 -*-
"""Bài học IOE lớp 4 trên web (tab Kiến thức) -> baitap/noi_dung_ioe4.json.

Nguồn: thư mục TaiLieuFacebookIOE (3 PDF, 4 ảnh, 6 video khác nhau) và 4 bài viết phụ huynh gửi ngày 29/12/2026.
Lời văn và ví dụ viết lại cho An Chi. Âm thanh: python (có edge-tts) baitap/make_de_ioe4b.py --audio
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LESSON_AUDIO = {}
SECS = []


def sec(h):
    SECS.append({"heading": h, "level": 1, "blocks": []})


def add(b):
    SECS[-1]["blocks"].append(b)


def h(t):
    add({"type": "heading", "text": t, "level": 2})


def p(t):
    add({"type": "paragraph", "text": t, "bold": False})


def ul(*items):
    add({"type": "bullets", "items": [list(i) if isinstance(i, tuple) else i for i in items]})


def box(title, *lines):
    add({"type": "box", "title": title, "lines": [list(x) if isinstance(x, tuple) else x for x in lines]})


def tb(header, rows, widths=None):
    b = {"type": "table", "header": header, "rows": rows}
    if widths:
        b["widths"] = widths
    add(b)


def au(name, text, label=None):
    LESSON_AUDIO[f"bh_{name}"] = [("W", w.strip() + ("" if w.strip()[-1] in ".?!" else ".")) for w in text.split("|")]
    add({"type": "audio", "src": f"audio/bh_{name}.mp3", "label": label or "Nghe và đọc theo: " + ", ".join(w.strip() for w in text.split("|"))})


# ------------------------------------------------------------------ 1
sec("Bài 1. Cách học và thứ tự làm đề")
p("Bộ bài học này giúp con sửa phần phát âm và các bẫy hay mất điểm trong IOE. Mỗi ngày con học một bài khoảng 15 đến 20 phút, nghe và đọc to theo, rồi làm đề đi kèm.")
tb(["Ngày", "Con học", "Con làm đề"], [
    ["Ngày 1", "Bài 2 và Bài 3: nguyên âm", "Đọc to lại các bảng, nghe hai lần"],
    ["Ngày 2", "Bài 5: đuôi -s, -es, -ed", "Phát âm 1"],
    ["Ngày 3", "Bài 4 và Bài 6: phụ âm, chữ câm, trọng âm", "Phát âm 2"],
    ["Ngày 4", "Bài 7: năm cái bẫy (nửa đầu)", "Bẫy hay sai 1"],
    ["Ngày 5", "Bài 7 (nửa sau) và Bài 8: giới từ", "Bẫy hay sai 2"],
    ["Ngày 6", "Bài 9: kiến thức mở rộng", "Kiến thức mở rộng, Phát âm 3"],
    ["Ngày 7", "Bài 10: thói quen khi thi", "Tổng hợp 1. Hôm sau làm Tổng hợp 2"],
], [2, 7, 7])
box("Cách đọc các bảng phát âm", "Phần cách đọc ghi bằng chữ tiếng Việt chỉ để con dễ nhớ. Âm đúng là âm con nghe được khi bấm nút ▶.")

# ------------------------------------------------------------------ 2
sec("Bài 2. Nguyên âm ngắn, nguyên âm dài và chữ e câm")
p("Tiếng Anh có 5 chữ cái nguyên âm: a, e, i, o, u. Mỗi chữ có một cách đọc ngắn và một cách đọc dài. Cách đọc dài giống tên của chữ đó trong bảng chữ cái.")
h("Quy tắc 1: nguyên âm bị kẹp giữa hai phụ âm thì đọc ngắn")
tb(["Chữ", "Đọc ngắn", "Ví dụ"], [
    ["a", "giữa \"a\" và \"e\", miệng mở rộng", "cat, bag, hat"], ["e", "như \"e\"", "bed, pen, red"], ["i", "như \"i\", đọc nhanh", "sit, pig, fish"],
    ["o", "gần như \"o\"", "hot, dog, box"], ["u", "gần như \"ă\"", "cup, sun, bus"]], [2, 6, 6])
au("ngan", "cat|bed|pig|hot|sun")
h("Quy tắc 2: có chữ e ở cuối thì e câm, nguyên âm trước nó đọc dài")
tb(["Chữ", "Đọc dài", "Không có e", "Thêm e câm"], [
    ["a", "ây", "hat (cái mũ)", "hate (ghét)"], ["i", "ai", "kit (bộ đồ nghề)", "kite (con diều)"], ["o", "âu", "not (không)", "note (ghi chú)"], ["u", "iu", "cut (cắt)", "cute (dễ thương)"]], [2, 3, 6, 6])
au("ecam", "hat|hate|kit|kite|not|note|cut|cute", "Nghe từng cặp: hat - hate, kit - kite, not - note, cut - cute")
h("Quy tắc 3: từ ngắn kết thúc bằng một nguyên âm thì đọc đúng tên chữ cái")
p("Ví dụ: go, no, so (đọc là \"âu\"); we, he, she (đọc là \"i\"); hi (đọc là \"ai\").")
box("Từ ngoại lệ, phải học thuộc", ("some, come, love: ", "có e ở cuối nhưng chữ o đọc ngắn, gần như \"ă\"."), ("have: ", "chữ a đọc ngắn như trong cat."), ("give: ", "chữ i đọc ngắn như trong pig."), ("to, do: ", "chữ o đọc là \"u\"."))
au("ngoaile", "some|come|love|have|give|to|do")

# ------------------------------------------------------------------ 3
sec("Bài 3. Hai chữ cái đi cùng nhau")
p("Khi hai nguyên âm đi cùng nhau, chúng thường đọc thành một âm. Con nhớ cách đọc hay gặp trước, rồi nhớ từ ngoại lệ.")
tb(["Cặp chữ", "Thường đọc là", "Ví dụ", "Ngoại lệ hay ra đề"], [
    ["ea", "\"i\" dài", "tea, eat, meat, clean", "bread, head, weather (đọc là \"e\"); bear, pear (đọc là \"e-ơ\")"],
    ["ee", "\"i\" dài", "see, tree, green", ""],
    ["oo", "\"u\" dài", "moon, zoo, school, food", "book, look, cook, good, foot (\"u\" ngắn)"],
    ["ow", "\"ao\"", "cow, now, brown, town", "snow, window, yellow, grow (đọc là \"âu\")"],
    ["ou", "\"ao\"", "house, mouse, cloud", "country, young (gần như \"ă\")"],
    ["ai, ay", "\"ây\"", "rain, train, day, play", "chair, hair (có r nên đọc là \"e-ơ\")"],
    ["oa", "\"âu\"", "boat, coat, road", ""],
    ["igh", "\"ai\"", "high, night, light", ""],
    ["oi, oy", "\"oi\"", "coin, boy, toy", ""]], [2, 3, 6, 8])
au("ea", "tea|eat|clean|bread|head|weather")
au("oo", "moon|school|book|good")
au("ow", "cow|now|snow|window")
box("Câu nhớ ba từ ea ngoại lệ", "Trời (weather) mưa, lấy bánh mì (bread) che cái đầu (head).")
h("Nguyên âm đi với chữ r")
tb(["Cặp chữ", "Đọc là", "Ví dụ"], [["ar", "\"a\" dài", "car, star, park"], ["or", "\"o\" dài", "horse, sport, morning"], ["ir, ur", "\"ơ\" dài", "bird, girl, nurse, turtle"], ["er ở cuối từ", "\"ơ\" nhẹ và ngắn", "teacher, sister, water"]], [3, 4, 7])
au("r", "car|horse|bird|nurse|teacher")

# ------------------------------------------------------------------ 4
sec("Bài 4. Phụ âm và chữ câm")
h("Chữ c và chữ g đổi cách đọc theo chữ đứng sau")
tb(["Chữ", "Đứng trước e, i, y", "Đứng trước chữ khác"], [["c", "đọc là \"x\": city, cinema, pencil", "đọc là \"k\": cat, cow, cup"], ["g", "đọc như chữ j trong jump: giraffe, gym, page", "đọc là \"g\": goat, game, garden"]], [2, 7, 6])
p("Ngoại lệ của chữ g: get, give, girl vẫn đọc là \"g\".")
au("cg", "city|cat|giraffe|goat|girl")
h("Chữ s đứng đầu hoặc đứng giữa từ")
ul(("Đứng đầu từ: ", "đọc nhẹ là \"x\", ví dụ sun, see, sing."), ("Nằm giữa hai nguyên âm: ", "thường đọc rung là \"z\", ví dụ music, visit, nose. Từ basic là ngoại lệ, đọc là \"x\"."), ("Hai từ phải thuộc: ", "sugar và sure đọc cong môi như sh."))
au("s", "sun|music|visit|basic|sugar|sure")
h("ch, sh, th, ph")
tb(["Cặp chữ", "Cách đọc", "Ví dụ"], [
    ["ch", "bật hơi mạnh", "chair, chicken, cheese"], ["ch (ngoại lệ)", "đọc là \"k\"", "school, stomach"], ["sh", "chu môi, thổi hơi", "ship, fish, shop"],
    ["th thổi hơi", "đầu lưỡi giữa hai hàm răng, cổ họng KHÔNG rung", "three, thank, bath, mouth, birthday"], ["th rung", "đầu lưỡi giữa hai hàm răng, cổ họng RUNG", "this, that, mother, weather"], ["ph", "đọc là \"f\"", "phone, photo, elephant"]], [3, 7, 6])
au("th", "three|thank|bath|this|that|mother", "Nghe hai kiểu th: three, thank, bath (thổi hơi); this, that, mother (rung)")
au("ch", "chair|chicken|school|stomach")
h("Chữ câm: phải viết nhưng không đọc")
tb(["Chữ câm", "Khi nào", "Ví dụ"], [["k", "từ bắt đầu bằng kn", "knife, knee, know"], ["w", "từ bắt đầu bằng wr", "write, wrong"], ["b", "từ kết thúc bằng mb", "climb, comb, lamb"], ["gh", "sau chữ i", "night, light, high"], ["h, s, t", "học thuộc từng từ", "hour, island, listen, castle"]], [2, 5, 6])
au("cam", "knife|write|climb|night|hour|island|listen")

# ------------------------------------------------------------------ 5
sec("Bài 5. Đuôi -s, -es và đuôi -ed")
p("Đây là dạng phát âm hay ra nhất. Bí quyết là nghe ÂM cuối cùng của từ gốc, không nhìn chữ cái cuối cùng.")
h("Ba cách đọc đuôi -s, -es")
tb(["Đọc là", "Khi từ gốc kết thúc bằng", "Ví dụ"], [
    ["\"iz\" (thêm một tiếng)", "âm gió: s, x, z, sh, ch, ge, ce", "boxes, watches, brushes, oranges, dances"],
    ["\"x\" (nhẹ)", "âm t, p, k, f, và th thổi hơi", "cats, maps, books, laughs, months"],
    ["\"z\" (rung)", "các âm còn lại", "dogs, pens, bananas, plays, goes"]], [4, 6, 6])
au("es", "boxes|watches|brushes|cats|books|maps|dogs|pens|plays", "Nghe ba nhóm: boxes, watches, brushes; cats, books, maps; dogs, pens, plays")
box("Dễ sai", "goes, does, potatoes viết es nhưng chỉ đọc là \"z\", không thêm tiếng.", "laughs viết gh nhưng âm cuối là \"f\", nên đuôi s đọc là \"x\".")
h("Ba cách đọc đuôi -ed")
tb(["Đọc là", "Khi từ gốc kết thúc bằng", "Ví dụ"], [
    ["\"iđ\" (thêm một tiếng)", "âm t hoặc đ", "wanted, visited, painted, needed"],
    ["\"t\" (nhẹ)", "âm k, p, f, x, sh, ch", "cooked, helped, washed, watched, danced"],
    ["\"đ\"", "các âm còn lại", "played, cleaned, listened, loved"]], [4, 6, 6])
au("ed", "wanted|visited|painted|cooked|helped|washed|played|cleaned|listened", "Nghe ba nhóm: wanted, visited, painted; cooked, helped, washed; played, cleaned, listened")
box("Ba bước làm câu phát âm", "Bước 1: đọc to cả bốn từ.", "Bước 2: với đuôi s hoặc ed, bỏ đuôi đi rồi nghe âm cuối của từ gốc.", "Bước 3: tìm hai từ chắc chắn giống nhau trước, rồi so hai từ còn lại với chúng.")

# ------------------------------------------------------------------ 6
sec("Bài 6. Âm tiết và trọng âm")
h("Đếm âm tiết")
p("Âm tiết là một tiếng đọc lên. Con vỗ tay theo từng tiếng: cat (1), ti-ger (2), ba-na-na (3), wa-ter-me-lon (4).")
box("Dễ sai", "played có 1 tiếng, nhưng wanted có 2 tiếng.", "Wednesday viết dài nhưng chỉ có 2 tiếng.", "Chữ e câm không tạo thành tiếng: cake có 1 tiếng.")
au("amtiet", "tiger|banana|watermelon|played|wanted|Wednesday")
h("Trọng âm của từ có hai âm tiết")
tb(["Loại từ", "Thường nhấn", "Ví dụ", "Ngoại lệ hay ra đề"], [
    ["Danh từ (người, đồ vật)", "tiếng thứ nhất", "TEA-cher, STU-dent, MON-day, WA-ter", "ho-TEL, Ja-PAN, gui-TAR"],
    ["Tính từ (tả đặc điểm)", "tiếng thứ nhất", "HAP-py, SUN-ny, CLE-ver, PRET-ty", ""],
    ["Động từ (hành động)", "tiếng thứ hai", "be-GIN, for-GET, en-JOY, re-LAX", "LIS-ten, O-pen, VI-sit, STU-dy"]], [4, 3, 6, 5])
p("Mẹo thứ hai: âm \"ơ\" nhẹ không bao giờ là trọng âm. Trong teacher, tiếng cuối đọc là \"ơ\" nhẹ nên tiếng đầu được nhấn. Trong a-GAIN, tiếng đầu là \"ơ\" nhẹ nên tiếng sau được nhấn.")
au("trongam", "teacher|happy|begin|enjoy|hotel|guitar|listen|visit")

# ------------------------------------------------------------------ 7
sec("Bài 7. Năm cái bẫy hay mất điểm")
h("Bẫy 1: this, that, these, those")
tb(["", "Ở gần (chạm tới được)", "Ở xa (phải chỉ tay)"], [["Một đồ vật, đi với is", "This is my umbrella.", "That is a plane."], ["Nhiều đồ vật, đi với are", "These are my pencils.", "Those are kites."]], [4, 5, 5])
box("Hai câu hỏi trước khi chọn", "Một hay nhiều? Con nhìn đuôi s của danh từ và nhìn is hoặc are.", "Gần hay xa? Con nhìn tranh.", "Khi trả lời: What's this? thì đáp It's ... ; What are these? thì đáp They're ...")
h("Bẫy 2: nửa câu sau đổi ý")
p("Đề viết một ý quen thuộc ở đầu, rồi đổi ý ở cuối. Ví dụ: I often go by bike, but today I'm walking. Câu hỏi How does she go to school TODAY? thì đáp án là đi bộ, không phải xe đạp.")
ul(("Các từ báo hiệu: ", "but (nhưng), today (hôm nay), usually (thường), NOT, CAN'T."))
h("Bẫy 3: số ít và số nhiều")
ul("Sau How many luôn là danh từ số nhiều: How many monkeys are there?", "Đã có a hoặc an thì không thêm s: a dog, không viết a dogs.", ("Số nhiều đặc biệt: ", "child → children, foot → feet, tooth → teeth, man → men, mouse → mice."), ("much và many: ", "much đi với thứ không đếm từng cái (much water, much milk); many đi với thứ đếm được (many bottles)."), "There is a ruler and a pen on the desk là câu đúng, vì vật đứng ngay sau is là một cái.")
h("Bẫy 4: động từ và thì")
tb(["Con hay sai", "Câu đúng", "Vì sao"], [
    ["The music room next to the library.", "The music room is next to the library.", "Câu tả vị trí phải có is."],
    ["What is Laura do on Sunday?", "What does Laura do on Sunday?", "Có động từ do ở sau thì dùng does."],
    ["Does she likes milk?", "Does she like milk?", "Đã có does thì động từ không thêm s."],
    ["Alex and Bill are at the zoo yesterday.", "Alex and Bill were at the zoo yesterday.", "Có yesterday thì dùng quá khứ."],
    ["We goed to Hue last week.", "We went to Hue last week.", "Quá khứ của go là went."],
    ["She studys English.", "She studies English.", "Phụ âm và y thì đổi y thành i rồi thêm es."]], [5, 5, 5])
box("Thêm -ing", ("Gấp đôi chữ cuối: ", "skip → skipping, swim → swimming, run → running, sit → sitting."), ("Bỏ e câm: ", "dance → dancing, skate → skating."), ("Chỉ thêm ing: ", "play → playing, watch → watching."))
p("Quá khứ hay gặp: go → went, eat → ate, make → made, do → did, have → had, see → saw, buy → bought, take → took.")
h("Bẫy 5: từ đọc giống nhau nhưng viết khác nhau")
tb(["Đọc giống nhau", "Nghĩa", "Mẹo phân biệt"], [
    ["sun - son", "mặt trời - con trai", "sun ở trên trời, son là một người"], ["see - sea", "nhìn thấy - biển", "sau can là see; sau the là sea"],
    ["two - too - to", "số 2 - cũng vậy - đến", "too hay đứng cuối câu"], ["our - hour", "của chúng tôi - tiếng đồng hồ", "hour đi với số: one hour"],
    ["their - there", "của họ - ở đó, có", "their + danh từ; there + is, are"], ["hear - here", "nghe thấy - ở đây", "trong hear có ear (cái tai)"],
    ["write - right", "viết - đúng, bên phải", "write my name; turn right"], ["ate - eight", "đã ăn - số 8", "ate + món ăn"]], [4, 5, 6])
au("donga", "The sun is hot.|This is my son.|I can see the sea.|We wait for one hour.|This is our school.", "Nghe các câu: The sun is hot. This is my son. I can see the sea. We wait for one hour. This is our school.")
box("A hay an: nghe âm đầu, không nhìn chữ đầu", ("an hour: ", "chữ h câm, bắt đầu bằng nguyên âm."), ("a uniform: ", "chữ u đọc là \"iu\", không dùng an."), "Tên nhạc cụ có the: play the piano. Tên môn thể thao không có the: play badminton.")

# ------------------------------------------------------------------ 8
sec("Bài 8. Giới từ và cụm từ lớp 4")
h("on, over, above đều là \"ở trên\"")
tb(["Từ", "Khi nào dùng", "Ví dụ"], [["on", "chạm vào bề mặt", "The book is on the table. The picture is on the wall."], ["over", "ở ngay phía trên không chạm, bay qua, hoặc phủ lên", "The plane flies over the city. There is a blanket over the bed."], ["above", "cao hơn, không chạm, không cần thẳng hàng", "The clock is above the table."]], [2, 6, 8])
h("in, on, at chỉ thời gian")
tb(["Từ", "Đi với", "Ví dụ"], [["at", "giờ, ban đêm", "at 7 o'clock, at night"], ["on", "thứ, ngày", "on Monday, on my birthday"], ["in", "buổi, tháng, mùa, năm", "in the morning, in June, in summer"]], [2, 5, 7])
h("Chỉ vị trí")
p("between A and B (ở giữa A và B), next to (bên cạnh), near (gần), opposite (đối diện), behind (phía sau), in front of (phía trước), on the beach (ở bãi biển).")
h("Cụm từ nên thuộc")
ul("go shopping (đi mua sắm), take a photo (chụp ảnh), birthday party (tiệc sinh nhật)", "a carton of milk (một hộp sữa), last weekend (cuối tuần trước)", "do homework (làm bài tập), brush my teeth (đánh răng), play the piano (chơi đàn pi-a-nô)", "on foot (đi bộ), by bus (bằng xe buýt)")
p("Câu lệnh trong đề: Fill in the blanks (điền vào chỗ trống), Match the words (nối từ), Circle the answer (khoanh đáp án), Check your work (kiểm tra lại bài).")

# ------------------------------------------------------------------ 9
sec("Bài 9. Kiến thức mở rộng bằng tiếng Anh")
p("Có câu IOE không hỏi ngữ pháp mà hỏi hiểu biết. Con học từ khoá trong câu hỏi trước, rồi mới học câu trả lời.")
h("Địa lí")
tb(["Từ khoá", "Nghĩa", "Nên nhớ"], [["capital", "thủ đô", "Viet Nam: Ha Noi. Japan: Tokyo. England: London. Australia: Canberra (không phải Sydney). Canada: Ottawa"], ["continent", "châu lục", "Asia, Europe, Africa, America. Viet Nam is in Asia"], ["ocean", "đại dương", "Lớn nhất: the Pacific Ocean"], ["island", "hòn đảo", "Phu Quoc. Chữ s câm"], ["mountain", "núi", "Cao nhất Việt Nam: Fansipan. Cao nhất thế giới: Everest"], ["river", "sông", "Dài nhất thế giới thường được dạy là the Nile"]], [3, 3, 9])
tb(["Nước (country)", "Người nước đó (nationality)"], [["Viet Nam", "Vietnamese"], ["Japan", "Japanese"], ["England", "English"], ["Britain", "British"], ["America", "American"], ["Australia", "Australian"]], [5, 6])
h("Lịch sử, văn hoá, ngày lễ")
tb(["Ngày", "Tên tiếng Anh", "Nghĩa"], [["1 January", "New Year's Day", "Năm mới"], ["8 March", "Women's Day", "Quốc tế Phụ nữ"], ["1 June", "Children's Day", "Quốc tế Thiếu nhi"], ["2 September", "National Day", "Quốc khánh"], ["20 November", "Teachers' Day", "Ngày Nhà giáo Việt Nam"], ["25 December", "Christmas Day", "Giáng sinh"], ["15 tháng 8 âm lịch", "Mid-Autumn Festival", "Tết Trung thu"]], [4, 5, 5])
ul(("Uncle Ho ", "đọc Tuyên ngôn Độc lập ở quảng trường Ba Đình ngày 2/9/1945."), ("Tet: ", "banh chung, fireworks (pháo hoa), decorate the house (trang trí nhà)."), ("Trang phục: ", "Viet Nam: ao dai. Japan: kimono. Korea: hanbok."), ("museum: ", "bảo tàng, nơi giữ đồ vật cổ."))
h("Thể thao, âm nhạc")
ul("Badminton và tennis dùng racket (cây vợt).", "Một đội bóng đá trên sân có eleven players (11 cầu thủ).", "Summer Olympic Games tổ chức 4 năm một lần.", "guitar thường có 6 dây (strings); đàn bầu có 1 dây; piano có 88 phím (keys).", "Van Cao viết Quốc ca Việt Nam.")
h("Đời sống, khoa học")
ul("Đèn đỏ (red): Stop. Đèn xanh (green): Go.", "Số khẩn cấp ở Việt Nam: 113 công an, 114 cứu hoả, 115 cấp cứu.", "Năm nhuận có 366 ngày. February có 28 hoặc 29 ngày.", "Reduce, reuse, recycle: giảm bớt, dùng lại, tái chế.", "Con sống trên hành tinh (planet) Earth. Hành tinh quay quanh the Sun.")
box("Từ hay viết sai chính tả", "Wednesday, February, different, island, museum, beautiful, favourite, violin.", "Con đọc chậm từng phần khi viết: Wed-nes-day, Feb-ru-ary, diff-er-ent.")

# ------------------------------------------------------------------ 10
sec("Bài 10. Thói quen khi thi")
ul("Đọc câu hỏi và cả bốn lựa chọn trước khi bấm.", "Nhìn cuối câu để tìm yesterday, last, ago.", "Gặp chữ CORRECT hoặc INCORRECT thì đọc lại đề một lần nữa.", "Loại bớt đáp án chắc chắn sai trước, rồi so hai đáp án còn lại.", "Gõ xong một từ dài, đọc lại từng chữ cái trước khi xác nhận.", "Câu nào khó quá thì chọn một đáp án rồi đi tiếp, không dừng lại quá lâu.")

DOC = {"title": "IOE LỚP 4: PHÁT ÂM VÀ CÁC BẪY HAY SAI", "subtitle": "An Chi · 10 bài học ngắn, có nghe và đọc theo",
       "note": "Đi kèm 8 đề mới: 3 đề phát âm, 2 đề bẫy hay sai, 1 đề kiến thức mở rộng, 2 đề tổng hợp.", "sections": SECS}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    (HERE / "noi_dung_ioe4.json").write_text(json.dumps(DOC, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK", len(SECS), "bài,", len(LESSON_AUDIO), "đoạn nghe")
