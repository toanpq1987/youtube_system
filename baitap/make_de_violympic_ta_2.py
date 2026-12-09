# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Tiếng Anh lớp 4, thi thử vòng cấp Trường lần 2 (09/12/2026) từ video quay màn hình
2026-12-09_19-45-30.mp4. Con làm được 300/300.

    python baitap/make_de_violympic_ta_2.py   -> baitap/de_violympic_ta_2.json

Lời các đoạn nghe chép bằng Whisper (model small.en), đoạn nghe cắt đúng một lần phát.
Câu 17-21: 5 câu hỏi của bài nghe về Anna. Câu 22-26: 5 câu hỏi của bài đọc về Starlight Primary School
(trùng bài đọc của đề 1, thứ tự lựa chọn khác).
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình/âm thanh HTML), ('multi' | 'drag')].
"""
import json
import re
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_ta_2.json"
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
    mc("Q1. Choose the correct answer:\nWhat do you want ... ?", ["drinks", "to drink", "drinking", "drink"], "to drink",
       ["Cấu trúc: want + to + động từ nguyên mẫu (muốn làm gì).",
        "What do you want to drink? = Bạn muốn uống gì?"]),
    mc("Q2. Choose the correct answer:\nCan Billy roller skate?", ["No, I can't.", "Skating is fun.", "He doesn't like skating.", "Yes, he can."],
       "Yes, he can.",
       ["Câu hỏi Can + chủ ngữ + động từ? thì trả lời Yes, ... can. hoặc No, ... can't.",
        "Billy là một bạn trai, nên trả lời bằng \"he\": Yes, he can.",
        "\"No, I can't.\" sai vì dùng \"I\" thay cho Billy. Hai câu còn lại không trả lời câu hỏi Can."]),
    mc("Q3. Choose the correct answer:\nHow many bookstores are there near your school?",
       ["Let's go to the bookstore!", "There are three.", "No, there aren't any trees.", "It's big and beautiful."],
       "There are three.",
       ["How many = có bao nhiêu, hỏi số lượng.", "Trả lời bằng There are + số: There are three. (Có ba hiệu sách.)"]),
    mc("Q4. Choose the correct answer:\nCan you ride ... ?", ["meals", "table", "a bike", "the guitar"], "a bike",
       ["ride = đi, cưỡi (xe đạp, ngựa). Ride a bike = đi xe đạp.",
        "\"the guitar\" đi với play (play the guitar). meals (bữa ăn) và table (cái bàn) không đi với ride."]),
    mc("Q5. Choose the correct answer:\nHe ... some lemonade.", ["to want", "wanting", "wants", "want"], "wants",
       ["Chủ ngữ \"He\" ở thì hiện tại đơn thì động từ thêm -s: want → wants.",
        "He wants some lemonade. = Cậu ấy muốn một ít nước chanh."]),
    mc("Q6. Choose the correct answer:\nIt's the twenty-ninth ... January.", ["in", "to", "on", "of"], "of",
       ["Cách đọc ngày: the + số thứ tự + of + tháng: the twenty-ninth of January (ngày 29 tháng 1)."]),
    drag("Q7. Choose the correct answer:\nHis birthday is [[1]] the twenty-first of October.", ["of", "on", "in", "to"], ["on"],
         ["Trước ngày cụ thể ta dùng \"on\": on the twenty-first of October.",
          "\"in\" dùng cho tháng hoặc năm khi không có ngày: in October."]),
    mc("Q8. Listen and choose the correct answer:", ["Yes, they can.", "No, she can't.", "He can swim.", "Yes, I can."], "Yes, I can.",
       ["Lời bài nghe: \"Can you swim? – Yes, I can.\"",
        "Người trả lời nói về chính mình nên dùng \"I\": Yes, I can."],
       audio("de2_q8")),
    drag("Q9. Choose the correct answer:\nAre you good [[1]] History?", ["with", "on", "at", "in"], ["at"],
         ["Cụm cố định: be good at + môn học/việc gì (giỏi về ...).",
          "Are you good at History? = Bạn có giỏi môn Lịch sử không?"]),
    drag("Q10. Choose the correct answer:\nIt's the [[1]] of December.", ["once", "oneth", "one", "first"], ["first"],
         ["Ngày trong tháng dùng số thứ tự: first, second, third, fourth...",
          "Số thứ tự của one là first (không có từ \"oneth\"). It's the first of December = Hôm nay là ngày 1 tháng 12."]),
]

S2 = [
    multi("Q11. Listen and choose ALL the correct sentences:",
          ["Lily can play the piano.", "Lily can't swim.", "Lily can cook.", "Lily can swim."],
          ["Lily can't swim.", "Lily can cook."],
          ["Lời bài nghe: \"Lily can cook, but she can't swim.\"",
           "Vậy chọn 2 câu: Lily can't swim. và Lily can cook.",
           "Bài nghe không nói về đàn piano. \"Lily can swim.\" trái với bài nghe."],
          audio("de2_q11")),
    drag("Q12. Read and match:\nWhat is the date today? – [[1]]\nWhat do you often do on Sunday morning? – [[2]]\nWhat subjects do we have on Fridays? – [[3]]",
         ["It's the sixteenth of August.", "We have English and Vietnamese.", "I often visit my grandparents."],
         ["It's the sixteenth of August.", "I often visit my grandparents.", "We have English and Vietnamese."],
         ["Hỏi ngày (date) thì trả lời bằng ngày tháng: It's the sixteenth of August.",
          "Hỏi thường làm gì (often do) thì trả lời bằng hoạt động: I often visit my grandparents.",
          "Hỏi có môn học gì (subjects) thì trả lời bằng tên môn: We have English and Vietnamese."]),
    multi("Q13. Read and choose ALL the correct sentences:\n"
          "Hi, my name is Bill. This is my friend, Nam. He is 9 years old. Nam likes music very much. He can play the guitar, "
          "and he can sing very well. But he can't play the piano. I like sports. I can play basketball and I can swim.",
          ["Nam can play the guitar.", "Bill likes music very much.", "Bill can play basketball.", "Nam can play the piano."],
          ["Nam can play the guitar.", "Bill can play basketball."],
          ["\"He can play the guitar\": \"He\" ở đây là Nam, nên Nam can play the guitar là đúng.",
           "\"I can play basketball\": \"I\" là Bill (người kể), nên Bill can play basketball là đúng.",
           "Người thích âm nhạc là Nam, không phải Bill (Bill thích thể thao). Nam không chơi được piano (he can't play the piano)."]),
    mc("Q14. Choose the correct answer:\nCan your mother swim? – ...", ["No, she can't.", "No, she can.", "Yes, she is.", "Yes, she can't."],
       "No, she can't.",
       ["Hỏi bằng Can thì trả lời Yes, ... can. hoặc No, ... can't. Mother là nữ nên dùng \"she\".",
        "\"No, she can.\" và \"Yes, she can't.\" sai vì Yes phải đi với can, No phải đi với can't. \"Yes, she is.\" sai vì câu hỏi dùng Can, không dùng is."]),
    mc("Q15. Choose the word whose underlined part is pronounced differently from the others (the underlined part is in brackets):",
       ["m(u)sic", "s(u)bject", "s(u)mmer", "S(u)nday"], "m(u)sic",
       ["Chữ u trong subject, summer, Sunday đọc là /ʌ/ (gần giống \"ă\").",
        "Chữ u trong music đọc là /juː/ (giống \"diu\"): /ˈmjuːzɪk/.",
        "Vậy music khác ba từ còn lại."]),
    drag("Q16. Reorder the words to make a correct sentence:\n" + boxes(7) + " .",
         ["Sundays", "the", "on", "My", "plays", "guitar", "sister"],
         ["My", "sister", "plays", "the", "guitar", "on", "Sundays"],
         ["Chủ ngữ: My sister. Động từ: plays (thêm -s vì là she). Cái gì: the guitar. Khi nào: on Sundays.",
          "Câu đúng: My sister plays the guitar on Sundays. (Chị tớ chơi đàn ghi-ta vào các ngày Chủ nhật.)"]),
]

L = audio("de2_anna")
ANNA = ("Lời bài nghe: \"Hi, I'm Anna. I study at Newton Primary School. I usually get up at 6:30 a.m. "
        "After breakfast, I walk to school at 6:45 a.m. My school starts at 8 a.m. My friends and I play chess during break time. "
        "We have lunch at school. I have maths and science in the afternoon. The school finishes at 4:30 p.m.\"")
S3 = [
    mc("Q17. Listen and answer. True or False?\nAnna walks to school at 6:45 a.m.", ["True", "False"], "True",
       ["Bài nghe có câu: \"After breakfast, I walk to school at 6:45 a.m.\" Câu này đúng (True).", ANNA]),
    mc("Q18. Listen and answer:\nWhat do Anna and her friends play during break time?", ["Chess", "Table tennis", "Badminton", "Football"], "Chess",
       ["Bài nghe có câu: \"My friends and I play chess during break time.\"",
        "chess = cờ vua, break time = giờ ra chơi.", ANNA]),
    fill("Q19. Listen and answer. Fill in the blank with ONE word:\nThe school ... at 4:30 p.m.", ["finishes"],
         ["Bài nghe có câu: \"The school finishes at 4:30 p.m.\" (Trường tan học lúc 4 giờ 30 chiều.)",
          "Chủ ngữ \"The school\" là it, nên finish thêm -es: finishes.", ANNA]),
    multi("Q20. Listen and answer. Choose ALL correct answers:\nWhich subjects does Anna have in the afternoon?",
          ["English", "Maths", "Art", "Science"], ["Maths", "Science"],
          ["Bài nghe có câu: \"I have maths and science in the afternoon.\"",
           "Vậy chọn 2 ô: Maths và Science.", ANNA]),
    mc("Q21. Listen and answer. Which statement is NOT TRUE according to the audio?",
       ["Anna gets up at 6:30 a.m.", "Anna studies at Newton Primary School.", "Anna's school starts at 8:00 a.m.", "Anna goes home for lunch."],
       "Anna goes home for lunch.",
       ["NOT TRUE = KHÔNG đúng.",
        "Bài nghe có câu: \"We have lunch at school.\" (Chúng tớ ăn trưa ở trường.) Vậy Anna KHÔNG về nhà ăn trưa.",
        "Ba câu còn lại đều đúng: get up at 6:30, Newton Primary School, school starts at 8 a.m.", ANNA]),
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
          "Từ cần điền: homework (bài tập về nhà). Chú ý chép đúng cả từ, không viết thiếu thành \"home\"."]),
    mc("Q23. Read and answer:\nWhat time is the laboratory open for science classes?",
       ["From 8:00 a.m. to 5:00 p.m.", "From 11:30 a.m. to 12:30 p.m.", "From 8:00 a.m. to 2:00 p.m.", "From 2:00 p.m. to 4:30 p.m."],
       "From 2:00 p.m. to 4:30 p.m.",
       ["Bài đọc: \"The lab is open only in the afternoon for science classes from 2:00 p.m. to 4:30 p.m.\"",
        "8 a.m. đến 5 p.m. là giờ của thư viện, 11:30 đến 12:30 là giờ của căng tin."]),
    mc("Q24. Read and answer. True or False?\nStudents can stay alone in the laboratory without a teacher.", ["False", "True"], "False",
       ["Bài đọc: \"you can't be here alone. A teacher must be with you all the time.\"",
        "Học sinh KHÔNG được ở một mình trong phòng thí nghiệm, nên câu này sai (False)."]),
    multi("Q25. Read and answer. Choose ALL places where you can find computers in Starlight Primary School:",
          ["In the school canteen", "In the library", "In the laboratory", "In the playground"],
          ["In the library", "In the laboratory"],
          ["Thư viện: \"lots of computers you can use\". Phòng thí nghiệm: \"Computers are here too\".",
           "Căng tin chỉ có lò vi sóng (microwave). Bài đọc không nói về sân chơi. Vậy chọn library và laboratory."]),
    mc("Q26. Read and answer. Which statement is NOT TRUE according to the text?",
       ["The library is open all day from 8 a.m. to 5 p.m.", "The laboratory is open all day in both the morning and afternoon.",
        "There is a microwave in the canteen to warm up food.", "Bella studies at Starlight Primary School."],
       "The laboratory is open all day in both the morning and afternoon.",
       ["NOT TRUE = KHÔNG đúng.",
        "Phòng thí nghiệm chỉ mở buổi chiều (open only in the afternoon), không mở cả ngày.",
        "Ba câu còn lại đều đúng với bài đọc."]),
]

S5 = [
    fill("Q27. Look and fill in the blank:\n_ _ _ _ _ / _ _ _ _\nMy school has a small ... on the second floor.",
         ["music room"],
         ["Trong tranh có đàn piano, đàn ghi-ta, trống, đàn gõ: đó là phòng âm nhạc.",
          "Gợi ý có 5 chữ cái, dấu cách, rồi 4 chữ cái: music room."],
         img("music_room")),
    fill("Q28. Listen and fill in the blank:\nMy brother ... very well.", ["can play the guitar"],
         ["Lời bài nghe: \"My brother can play the guitar very well.\"",
          "Điền cả cụm: can play the guitar (anh trai tớ chơi đàn ghi-ta rất giỏi)."],
         audio("de2_q28")),
    fill("Q29. Complete the sentence using the correct form of the present simple tense:\nMy father ... (work) in an office in the city center.",
         ["works"],
         ["Thì hiện tại đơn, chủ ngữ \"My father\" là he, nên động từ thêm -s: work → works.",
          "My father works in an office in the city center. (Bố tớ làm việc ở một văn phòng trong trung tâm thành phố.)"]),
    mc("Q30. Choose the word that has a stress pattern different from that of the other words.",
       ["Dessert", "Scissor", "Cycle", "Castle"], "Dessert",
       ["Trọng âm là âm tiết được đọc mạnh hơn.",
        "SCIS-sor, CY-cle, CAS-tle: trọng âm rơi vào âm tiết thứ nhất.",
        "des-SERT (món tráng miệng): trọng âm rơi vào âm tiết thứ hai. Vậy Dessert khác ba từ còn lại.",
        "Dễ nhầm: desert (sa mạc) nhấn âm đầu DE-sert, còn dessert (hai chữ s) nhấn âm sau."]),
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
    "pageTitle": "Violympic Tieng Anh lop 4 - Thi thu cap Truong lan 2 - An Chi",
    "heading": "Violympic Tiếng Anh lớp 4 · Thi thử cấp Trường lần 2 (09/12) · An Chi",
    "subtitle": "Đề con đã thi thử, dựng lại từ video · 30 câu (17-21 nghe, 22-26 đọc) · 30 phút",
    "key": "anchi_violympic_ta_2_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là đề thi thử Violympic Tiếng Anh lớp 4 vòng cấp Trường lần 2, con làm ngày 09/12/2026 "
        "và được 300/300. Đề có 30 câu, mỗi câu 10 điểm. Một số câu trùng với đề lần 1 (câu 1, 6, 7, 12, bài đọc câu 22-26, câu 27).</div>",
        "<div class='rule'>Câu 8, 11, 28 và câu 17-21 là câu nghe: bấm nút ▶ để nghe, được nghe lại. "
        "Sau khi nộp bài, mở \"Xem cách giải\" để đọc lời bài nghe.</div>",
        "<div class='rule'><b>Nhớ:</b> be good AT + môn học. Ngày 1 là the first (không có oneth). "
        "dessert (món tráng miệng) nhấn âm sau, desert (sa mạc) nhấn âm đầu.</div>",
    ]},
    "sections": [
        sec(1, "Từ vựng, câu hỏi, giới từ", "Câu 1-10", S1),
        sec(2, "Nghe, đọc, phát âm, sắp xếp câu", "Câu 11-16", S2),
        sec(3, "Nghe: Anna's day", "Câu 17-21 (5 câu hỏi của một bài nghe)", S3, group=True, media=L),
        sec(4, "Đọc hiểu: Starlight Primary School", "Câu 22-26 (5 câu hỏi về bài đọc)", S4, passage=PASSAGE, group=True),
        sec(5, "Nhìn tranh, nghe, chia động từ, trọng âm", "Câu 27-30", S5),
    ],
}

n = sum(len(s["items"]) for s in exam["sections"])
assert n == 30, n
OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, n, "câu")
