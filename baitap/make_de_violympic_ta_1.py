# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Tiếng Anh lớp 4, thi thử vòng cấp Trường (09/12/2026) từ video quay màn hình
2026-12-09_19-30-28.mp4. Con làm được 270/300 (sai câu 1, 14, 27).

    python baitap/make_de_violympic_ta_1.py   -> baitap/de_violympic_ta_1.json

Câu 17-21: 5 câu hỏi của bài nghe "Ben's school" (đoạn nghe cắt từ video, hoctap/content/violympic_ta/audio).
Câu 22-26: 5 câu hỏi của bài đọc về trường Starlight Primary School.
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình/âm thanh HTML), ('multi' | 'drag')].
"""
import json
import re
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_ta_1.json"
SEP = " | "
BASE = "content/violympic_ta"


def img(name):
    return f'<img src="{BASE}/img/{name}.jpg" alt="">'


def audio(name):
    return (f'<audio controls preload="none" src="{BASE}/audio/{name}.mp3"></audio>'
            '<div class="small muted">Bấm nút ▶ để nghe. Được nghe lại nhiều lần.</div>')


def mc(q, opts, right, steps, pic=None):
    assert right in opts, (q, right)
    return [q + " {}", [right], steps, opts, pic or ""]


def multi(q, opts, rights, steps, pic=None):
    assert all(r in opts for r in rights), q
    ans = SEP.join(o for o in opts if o in rights)
    return [q + " {}", [ans], steps, opts, pic or "", "multi"]


def drag(q, tiles, answer, steps, pic=None):
    n = len(re.findall(r"\[\[\d+\]\]", q))
    assert n == len(answer) and all(a in tiles for a in answer), q
    return [q + " {}", [SEP.join(answer)], steps, tiles, pic or "", "drag"]


def fill(q, ans, steps, pic=None):
    return [q + "\nAnswer: {}", ans, steps, None, pic or ""]


def boxes(n):
    return " ".join(f"[[{i}]]" for i in range(1, n + 1))


S1 = [
    drag("Q1. Choose the correct answer:\nHer brother [[1]] roller skate.", ["is", "can't", "isn't", "does"], ["can't"],
         ["Sau chỗ trống là động từ nguyên mẫu \"roller skate\" (trượt patin), không có -s, không có -ing.",
          "Trước động từ nguyên mẫu ta dùng \"can\" hoặc \"can't\": Her brother can't roller skate = Anh trai cô ấy không biết trượt patin.",
          "\"is\" và \"isn't\" phải đi với V-ing (is roller skating). \"does\" đi với chủ ngữ số ít thì động từ phải nguyên mẫu nhưng câu khẳng định không dùng \"does\" như vậy.",
          "Lần thi thử con chọn \"is\" nên sai. Nhớ: is + V-ing, can/can't + động từ nguyên mẫu."]),
    drag("Q2. Choose the correct answer:\nHis birthday is [[1]] the twenty-first of October.", ["in", "to", "of", "on"], ["on"],
         ["Trước ngày cụ thể ta dùng \"on\": on the twenty-first of October (vào ngày 21 tháng 10).",
          "\"in\" dùng cho tháng hoặc năm khi không có ngày: in October, in 2026."]),
    mc("Q3. Choose the correct answer:\nIt's the twenty-ninth ... January.", ["on", "to", "in", "of"], "of",
       ["Cách đọc ngày: the + số thứ tự + of + tháng: the twenty-ninth of January (ngày 29 tháng 1).",
        "Từ \"of\" nối ngày với tháng."]),
    drag("Q4. Choose the correct answer:\nI can [[1]] a picture.", ["sing", "swim", "cook", "draw"], ["draw"],
         ["\"a picture\" là một bức tranh. Ta vẽ tranh: draw a picture.",
          "sing = hát, swim = bơi, cook = nấu ăn, không đi với \"a picture\"."]),
    drag("Q5. Look and match:\n1. [[1]]\n2. [[2]]\n3. [[3]]", ["roller skate", "ride a horse", "play the guitar"],
         ["ride a horse", "roller skate", "play the guitar"],
         ["Tranh 1: bạn gái ngồi trên lưng ngựa, đó là ride a horse (cưỡi ngựa).",
          "Tranh 2: bạn trai đi giày có bánh xe, đội mũ bảo hiểm, đó là roller skate (trượt patin).",
          "Tranh 3: bạn gái cầm đàn ghi-ta, đó là play the guitar (chơi đàn ghi-ta)."],
         img("hobbies_match")),
    mc("Q6. Choose the correct answer:\nWhat do you want ... ?", ["drinking", "drinks", "to drink", "drink"], "to drink",
       ["Cấu trúc: want + to + động từ nguyên mẫu (muốn làm gì).",
        "What do you want to drink? = Bạn muốn uống gì?"]),
    mc("Q7. Choose the correct answer:\n... is the date today?", ["When", "How", "Where", "What"], "What",
       ["Hỏi ngày tháng: What is the date today? = Hôm nay là ngày bao nhiêu?",
        "Trả lời: It's the ... of ... (ví dụ It's the ninth of December)."]),
    drag("Q8. Choose the correct answer:\nBen can't ride a horse, [[1]] he can ride a bike.", ["or", "and", "so", "but"], ["but"],
         ["Hai vế trái ngược nhau: không biết cưỡi ngựa, nhưng biết đi xe đạp.",
          "Nối hai ý trái ngược ta dùng \"but\" (nhưng). \"and\" nối hai ý giống nhau, \"so\" chỉ kết quả, \"or\" là hoặc."]),
    drag("Q9. Reorder the words to make a correct sentence:\n" + boxes(8) + " .",
         ["museums", "from", "There", "school", "two", "not far", "my", "are"],
         ["There", "are", "two", "museums", "not far", "from", "my", "school"],
         ["Câu \"có\" bắt đầu bằng There are + số lượng + danh từ số nhiều: There are two museums.",
          "Sau đó là vị trí: not far from my school (không xa trường của tôi).",
          "Câu đúng: There are two museums not far from my school."]),
    drag("Q10. Read and match:\nWhat is the date today? – [[1]]\nWhat do you often do on Sunday morning? – [[2]]\nWhat subjects do we have on Fridays? – [[3]]",
         ["We have English and Vietnamese.", "It's the sixteenth of August.", "I often visit my grandparents."],
         ["It's the sixteenth of August.", "I often visit my grandparents.", "We have English and Vietnamese."],
         ["Hỏi ngày (date) thì trả lời bằng ngày tháng: It's the sixteenth of August.",
          "Hỏi thường làm gì (often do) thì trả lời bằng hoạt động: I often visit my grandparents.",
          "Hỏi có môn học gì (subjects) thì trả lời bằng tên môn: We have English and Vietnamese."]),
]

S2 = [
    drag("Q11. Read and match:\n1. What day is it today? [[1]]\n2. Where is Peter from? [[2]]\n3. What nationality is Linda? [[3]]",
         ["She's Canadian.", "It's Wednesday.", "He's from America."],
         ["It's Wednesday.", "He's from America.", "She's Canadian."],
         ["What day = thứ mấy, trả lời bằng thứ: It's Wednesday.",
          "Where ... from = đến từ đâu, trả lời bằng tên nước: He's from America.",
          "What nationality = quốc tịch gì, trả lời bằng quốc tịch: She's Canadian (người Ca-na-đa)."]),
    fill("Q12. Complete the sentence with the correct form of the verb in brackets:\nMy sister ... (wash) the dishes every day.",
         ["washes"],
         ["\"every day\" là việc làm hằng ngày, dùng thì hiện tại đơn.",
          "Chủ ngữ \"My sister\" là she, nên động từ thêm -s/-es. Động từ tận cùng bằng -sh thì thêm -es: wash → washes."]),
    multi("Q13. Listen and choose ALL the correct sentences:",
          ["There isn't a garden.", "There are four buildings.", "There is a music room.", "There is a garden."],
          ["There isn't a garden.", "There are four buildings.", "There is a music room."],
          ["Lời bài nghe: \"My school has four buildings and a music room, but it doesn't have a garden.\"",
           "Nghĩa: Trường tớ có bốn tòa nhà và một phòng âm nhạc, nhưng không có vườn.",
           "Vậy chọn 3 câu: There isn't a garden. There are four buildings. There is a music room.",
           "\"There is a garden.\" trái ngược với \"There isn't a garden.\", nên không chọn."],
          audio("listen_q13")),
    drag("Q14. Reorder the words to make a correct sentence:\n" + boxes(4) + " ?", ["nationality", "What", "you", "are"],
         ["What", "nationality", "are", "you"],
         ["Câu hỏi quốc tịch: What nationality + are/is + chủ ngữ?",
          "\"What nationality\" luôn đi liền nhau ở đầu câu, sau đó mới đến \"are you\".",
          "Câu đúng: What nationality are you? (Bạn là người nước nào?)",
          "Lần thi thử con xếp \"What are you nationality?\" nên sai. Nếu muốn dùng \"your\" thì câu là What is your nationality?, nhưng đề chỉ có \"you\"."]),
    mc("Q15. Choose the correct answer:\n... write these words in English!", ["Let's", "What", "Why", "How"], "Let's",
       ["Câu kết thúc bằng dấu chấm than, là lời rủ cùng làm: Let's + động từ nguyên mẫu.",
        "Let's write these words in English! = Chúng mình hãy viết những từ này bằng tiếng Anh nhé!"]),
    mc("Q16. Choose the word whose underlined part is pronounced differently from the others (the underlined part is in brackets):",
       ["garden(s)", "building(s)", "room(s)", "desk(s)"], "desk(s)",
       ["Đuôi -s đọc là /s/ sau các âm vô thanh như /k/, /p/, /t/, /f/: desks đọc /desks/.",
        "Đuôi -s đọc là /z/ sau các âm hữu thanh: gardens, buildings, rooms đều đọc /z/.",
        "Vậy desks khác ba từ còn lại."]),
]

L = audio("listen_ben_school")
BEN = ("Lời bài nghe: \"Hi everyone. My name is Ben. My school is in the village. It is a new school. "
       "There are four buildings. We have a large computer room. There are two small gardens. "
       "We don't have a playground. I love my school facilities very much.\"")
S3 = [
    fill("Q17. Listen and answer. Fill in the blank with only ONE word:\nBen's school is in the ... .", ["village"],
         ["Bài nghe có câu: \"My school is in the village.\" (Trường tớ ở trong làng.)",
          "village = làng, ngôi làng.", BEN]),
    mc("Q18. Listen and answer. Choose the correct answer:\nHow many buildings are there at Ben's school?",
       ["There are five.", "There are two.", "There are three.", "There are four."], "There are four.",
       ["Bài nghe có câu: \"There are four buildings.\"",
        "How many buildings = có bao nhiêu tòa nhà, trả lời There are + số.", BEN]),
    mc("Q19. Listen and answer. True or False?\nThere are two small gardens at his school.", ["False", "True"], "True",
       ["Bài nghe có câu: \"There are two small gardens.\" Câu này đúng (True).", BEN]),
    mc("Q20. Listen and answer. Choose the correct answer:\nWhat facility is mentioned as being \"large\"?",
       ["The building", "The computer room", "The playground", "The garden"], "The computer room",
       ["facility = nơi, phòng có trong trường. large = lớn, rộng.",
        "Bài nghe có câu: \"We have a large computer room.\" (Chúng tớ có một phòng máy tính lớn.)",
        "Vườn thì nhỏ (small gardens), nên không chọn The garden.", BEN]),
    mc("Q21. Listen and answer. Which of the following is NOT TRUE according to the speaker?",
       ["There is a big playground for students.", "There are four buildings at the school.",
        "Ben's school is in the village.", "There is a computer room."],
       "There is a big playground for students.",
       ["NOT TRUE = KHÔNG đúng. Ta tìm câu sai so với bài nghe.",
        "Ba câu: bốn tòa nhà, trường ở trong làng, có phòng máy tính đều đúng với bài nghe (xem câu 17, 18, 20).",
        "Bài nghe có câu: \"We don't have a playground.\" (Trường không có sân chơi.) Nên câu \"There is a big playground for students.\" là câu không đúng.", BEN]),
]

PASSAGE = [
    "Hi! My name is Bella. I study at Starlight Primary School. Let's visit my school. "
    "Here is the library. It's open all day, from 8 a.m. in the morning to 5 p.m. in the afternoon. "
    "You can come to the library after your classes to do your homework. Inside, you'll find books, maps, and lots of computers you can use.",
    "Next, there's the laboratory. The lab is open only in the afternoon for science classes from 2:00 p.m. to 4:30 p.m. "
    "But remember, you can't be here alone. A teacher must be with you all the time. "
    "There are many tools and things we want to keep safe. Computers are here too, just like in the library.",
    "Lastly, there's the school canteen! It's open at lunchtime, from 11:30 a.m. to 12:30 p.m. "
    "If you have food you want to warm up, there's a microwave you can use.",
]

S4 = [
    fill("Q22. Read and answer. Fill in the blank with ONE word:\nYou can come to the library after your classes to do your ... .",
         ["homework"],
         ["Bài đọc: \"You can come to the library after your classes to do your homework.\"",
          "Từ cần điền: homework (bài tập về nhà)."]),
    mc("Q23. Read and answer:\nWhat time is the laboratory open for science classes?",
       ["From 8:00 a.m. to 2:00 p.m.", "From 11:30 a.m. to 12:30 p.m.", "From 8:00 a.m. to 5:00 p.m.", "From 2:00 p.m. to 4:30 p.m."],
       "From 2:00 p.m. to 4:30 p.m.",
       ["Bài đọc: \"The lab is open only in the afternoon for science classes from 2:00 p.m. to 4:30 p.m.\"",
        "8 a.m. đến 5 p.m. là giờ của thư viện, 11:30 đến 12:30 là giờ của căng tin. Đọc kỹ đúng nơi được hỏi."]),
    mc("Q24. Read and answer. True or False?\nStudents can stay alone in the laboratory without a teacher.", ["False", "True"], "False",
       ["Bài đọc: \"you can't be here alone. A teacher must be with you all the time.\"",
        "Học sinh KHÔNG được ở một mình trong phòng thí nghiệm, nên câu này sai (False)."]),
    multi("Q25. Read and answer. Choose ALL places where you can find computers in Starlight Primary School:",
          ["In the playground", "In the library", "In the school canteen", "In the laboratory"],
          ["In the library", "In the laboratory"],
          ["Thư viện: \"Inside, you'll find books, maps, and lots of computers\" – có máy tính.",
           "Phòng thí nghiệm: \"Computers are here too, just like in the library.\" – cũng có máy tính.",
           "Căng tin chỉ có lò vi sóng (microwave). Bài đọc không nói về sân chơi. Vậy chọn 2 ô: library và laboratory."]),
    mc("Q26. Read and answer. Which statement is NOT TRUE according to the text?",
       ["The library is open all day from 8 a.m. to 5 p.m.", "The laboratory is open all day in both the morning and afternoon.",
        "Bella studies at Starlight Primary School.", "There is a microwave in the canteen to warm up food."],
       "The laboratory is open all day in both the morning and afternoon.",
       ["NOT TRUE = KHÔNG đúng.",
        "Phòng thí nghiệm chỉ mở buổi chiều (open only in the afternoon), không mở cả ngày.",
        "Ba câu còn lại đều đúng với bài đọc."]),
]

S5 = [
    mc("Q27. Choose the word that has a stress pattern different from that of the other words.",
       ["Sunday", "Breakfast", "Guitar", "Dinner"], "Guitar",
       ["Trọng âm là âm tiết được đọc mạnh hơn.",
        "SUN-day, BREAK-fast, DIN-ner: trọng âm rơi vào âm tiết thứ nhất.",
        "gui-TAR: trọng âm rơi vào âm tiết thứ hai. Vậy Guitar khác ba từ còn lại.",
        "Lần thi thử con chọn Breakfast nên sai. Mẹo: đa số danh từ hai âm tiết nhấn âm đầu, guitar là trường hợp đặc biệt cần nhớ."]),
    fill("Q28. Look and fill in the blank:\n_ _ _ _ _ / _ _ _ _\nMy school has a small ... on the second floor.",
         ["music room"],
         ["Trong tranh có đàn piano, đàn ghi-ta, trống, đàn gõ: đó là phòng âm nhạc.",
          "Gợi ý có 5 chữ cái, dấu cách, rồi 4 chữ cái: music room.",
          "My school has a small music room on the second floor. (Trường tớ có một phòng âm nhạc nhỏ ở tầng hai.)"],
         img("music_room")),
    mc("Q29. Choose the word whose underlined part is pronounced differently from the others (the underlined part is in brackets):",
       ["wh(y)", "(y)ear", "(y)et", "(y)olk"], "wh(y)",
       ["Chữ y đứng đầu từ đọc là /j/: year, yet, yolk.",
        "Chữ y ở cuối từ why đọc là /aɪ/ (giống \"ai\").",
        "Vậy why khác ba từ còn lại."]),
    drag("Q30. Reorder the words to make a correct sentence:\n" + boxes(5) + " ?", ["some", "Would", "milk", "like", "you"],
         ["Would", "you", "like", "some", "milk"],
         ["Câu mời lịch sự: Would you like + some + đồ ăn/đồ uống?",
          "Câu đúng: Would you like some milk? (Bạn có muốn uống chút sữa không?)"]),
]


def sec(i, title, vi, items, passage=None, group=False, media=None):
    s = {"id": i, "title": title, "vi": vi, "time": 6, "type": "fill", "pts": 10,
         "en": "Choose, drag or type the correct answer.",
         "viHint": "Câu có ô lựa chọn: bấm vào ô đúng. Câu kéo thả: kéo thẻ vào ô trống. Câu nghe: bấm ▶ để nghe. Câu chọn nhiều đáp án phải chọn đủ các ô đúng.",
         "wide": True, "items": items}
    if passage:
        s["passage"] = passage
    if group:  # cả bài nghe/bài đọc và các câu hỏi hiện chung một trang như đề gốc
        s["group"] = True
    if media:
        s["media"] = media
    return s


exam = {
    "pageTitle": "Violympic Tieng Anh lop 4 - Thi thu cap Truong - An Chi",
    "heading": "Violympic Tiếng Anh lớp 4 · Thi thử cấp Trường (09/12) · An Chi",
    "subtitle": "Đề con đã thi thử, dựng lại từ video · 30 câu (17-21 nghe, 22-26 đọc) · 30 phút",
    "key": "anchi_violympic_ta_1_v2",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là đề thi thử Violympic Tiếng Anh lớp 4, vòng cấp Trường, con làm ngày 09/12/2026 và được 270/300 "
        "(sai câu 1, 14, 27). Đề có 30 câu, mỗi câu 10 điểm.</div>",
        "<div class='rule'>Câu 13 và câu 17-21 là câu nghe: bấm nút ▶ để nghe, được nghe lại. "
        "Câu 22-26 hỏi về bài đọc về trường Starlight Primary School.</div>",
        "<div class='rule'><b>Nhớ:</b> can/can't + động từ nguyên mẫu (can't roller skate). "
        "Câu hỏi quốc tịch: What nationality are you? "
        "Trọng âm: guitar nhấn âm thứ hai (gui-TAR).</div>",
    ]},
    "sections": [
        sec(1, "Từ vựng, giới từ, câu hỏi", "Câu 1-10", S1),
        sec(2, "Ngữ pháp, nghe, phát âm", "Câu 11-16", S2),
        sec(3, "Nghe: Ben's school", "Câu 17-21 (5 câu hỏi của một bài nghe)", S3, group=True, media=L),
        sec(4, "Đọc hiểu: Starlight Primary School", "Câu 22-26 (5 câu hỏi về bài đọc)", S4, passage=PASSAGE, group=True),
        sec(5, "Trọng âm, nhìn tranh, sắp xếp câu", "Câu 27-30", S5),
    ],
}

n = sum(len(s["items"]) for s in exam["sections"])
assert n == 30, n
OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, n, "câu")
