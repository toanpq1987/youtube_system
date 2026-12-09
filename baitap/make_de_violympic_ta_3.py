# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Tiếng Anh lớp 4, thi thử vòng Cấp Cụm Trường (09/12/2026) từ video quay màn hình
2026-12-09_20-15-33.mp4. Phụ huynh làm để lấy đề cho An Chi (300/300), không phải bài của con.

    python baitap/make_de_violympic_ta_3.py   -> baitap/de_violympic_ta_3.json

Lời các đoạn nghe chép bằng Whisper (model small.en), mỗi đoạn cắt đúng một lần phát.
Câu 17-21: 5 câu hỏi của bài nghe về Cindy. Câu 22-26: 5 câu hỏi của bài đọc về Lucy ở Đà Nẵng.
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình/âm thanh HTML), ('multi' | 'drag')].
"""
import json
import re
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_ta_3.json"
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
    fill("Q1. Complete the sentence with the correct form of the verb in brackets:\nNam ... (love) learning English because he wants to talk with foreign friends.",
         ["loves"],
         ["Câu nói về sở thích, dùng thì hiện tại đơn.",
          "Chủ ngữ \"Nam\" là he, nên động từ thêm -s: love → loves."]),
    mc("Q2. Choose the correct answer:\nIs your birthday in October? – Yes, it ... .", ["do", "does", "is", "isn't"], "is",
       ["Câu hỏi bắt đầu bằng Is thì trả lời Yes, it is. hoặc No, it isn't.",
        "Trả lời Yes nên chọn \"is\"."]),
    drag("Q3. Choose the correct answer:\nHa Long [[1]] was beautiful.", ["Mountains", "River", "Bay", "Lake"], ["Bay"],
         ["Vịnh Hạ Long tiếng Anh là Ha Long Bay (bay = vịnh).",
          "Mountains = núi, River = sông, Lake = hồ."]),
    drag("Q4. Choose the correct answer:\nWhen is your birthday? – It is [[1]] November.", ["on", "to", "in", "at"], ["in"],
         ["Trước tháng (không có ngày) ta dùng \"in\": in November.",
          "Nếu có ngày cụ thể thì dùng \"on\": on the fifth of November."]),
    mc("Q5. Choose the correct answer:\nMy brother ... History and Geography because he loves learning about the world.",
       ["is like", "likes", "liking", "like"], "likes",
       ["Thì hiện tại đơn, chủ ngữ \"My brother\" là he, nên like thêm -s: likes.",
        "\"is like\" sai vì không dùng is cùng động từ like. Câu sau cũng dùng \"he loves\" (có -s)."]),
    drag("Q6. Choose the correct answer:\nIs your school sports day in May? – No, it [[1]].", ["don't", "is", "aren't", "isn't"], ["isn't"],
         ["Câu hỏi bắt đầu bằng Is thì trả lời ngắn bằng is/isn't.", "Trả lời No nên chọn \"isn't\": No, it isn't."]),
    drag("Q7. Rearrange letters to make a correct word:\n" + boxes(10),
         ["a", "b", "l", "e", "s", "l", "k", "t", "a", "b"],
         ["b", "a", "s", "k", "e", "t", "b", "a", "l", "l"],
         ["Tranh là quả bóng rổ. Bóng rổ tiếng Anh là basketball.",
          "basketball ghép từ basket (cái rổ) và ball (quả bóng): b-a-s-k-e-t-b-a-l-l, có 10 chữ cái."],
         img("basketball")),
    mc("Q8. Choose the correct answer:\n... your brother at the hospital yesterday? – Yes, he was.", ["Was", "Were", "Are", "Is"], "Was",
       ["Có \"yesterday\" (hôm qua) nên dùng quá khứ: was/were.",
        "Chủ ngữ \"your brother\" là số ít (he), nên dùng Was. Câu trả lời cũng là \"he was\"."]),
    drag("Q9. Choose the correct answer:\nWhere [[1]] your sister yesterday afternoon? – She was at the library.", ["is", "were", "are", "was"], ["was"],
         ["\"yesterday afternoon\" là chiều hôm qua, dùng quá khứ.",
          "\"your sister\" là she (số ít) nên dùng was. Câu trả lời cũng dùng \"She was\"."]),
    mc("Q10. Choose the word that has a different stress pattern from the others:", ["painter", "music", "subject", "prefer"], "prefer",
       ["PAIN-ter, MU-sic, SUB-ject: trọng âm rơi vào âm tiết thứ nhất.",
        "pre-FER (thích hơn): trọng âm rơi vào âm tiết thứ hai. Vậy prefer khác ba từ còn lại."]),
]

S2 = [
    drag("Q11. Read and match:\n1. What day is it today? – [[1]]\n2. Do you have English today? – [[2]]\n3. What's your favourite subject? – [[3]]\n"
         "4. When do you have Science? – [[4]]\n5. Why do you like Maths? – [[5]]",
         ["It's Thursday.", "It's music.", "Because I want to be a maths teacher.", "Yes, I do.", "I have it on Friday."],
         ["It's Thursday.", "Yes, I do.", "It's music.", "I have it on Friday.", "Because I want to be a maths teacher."],
         ["What day = thứ mấy → It's Thursday.",
          "Câu hỏi Do you ...? → trả lời Yes, I do.",
          "favourite subject = môn học yêu thích → It's music.",
          "When = khi nào → I have it on Friday.",
          "Why = tại sao → trả lời bắt đầu bằng Because: Because I want to be a maths teacher."]),
    mc("Q12. Choose the correct answer:\nWhat time ... your brother ... breakfast every morning?", ["is / having", "do / have", "does / has", "does / have"],
       "does / have",
       ["Câu hỏi thì hiện tại đơn với chủ ngữ \"your brother\" (he) dùng trợ động từ does.",
        "Sau does thì động từ giữ nguyên mẫu: have (không phải has).",
        "What time does your brother have breakfast every morning? = Anh bạn ăn sáng lúc mấy giờ mỗi sáng?"]),
    mc("Q13. Listen and choose the word whose underlined part is pronounced differently from the others (the underlined part is in brackets):",
       ["p(u)pil", "S(u)nday", "s(u)n", "s(u)mmer"], "p(u)pil",
       ["Bài nghe đọc lần lượt: summer, sun, pupil, Sunday.",
        "Chữ u trong summer, sun, Sunday đọc là /ʌ/ (gần giống \"ă\").",
        "Chữ u trong pupil đọc là /juː/ (giống \"diu\"): /ˈpjuːpl/. Vậy pupil khác ba từ còn lại."],
       audio("de3_q13")),
    drag("Q14. Match the questions with the correct answers:\nWhen do you have Art? – [[1]]\nWhat is your favourite subject? – [[2]]\n"
         "Where were you last summer? – [[3]]\nWhen is your school sports day? – [[4]]",
         ["It is Science.", "It is in October.", "I was on the beach.", "I have it on Mondays."],
         ["I have it on Mondays.", "It is Science.", "I was on the beach.", "It is in October."],
         ["When do you have Art? hỏi vào thứ mấy có môn Mĩ thuật → I have it on Mondays.",
          "favourite subject → It is Science.",
          "Where were you last summer? hỏi nơi chốn trong quá khứ → I was on the beach.",
          "When is your school sports day? hỏi thời gian (tháng) → It is in October."]),
    drag("Q15. Reorder the words to make a correct sentence:\n" + boxes(8) + " ?",
         ["you", "the", "books", "library", "in", "read", "school", "Do"],
         ["Do", "you", "read", "books", "in", "the", "school", "library"],
         ["Câu hỏi hiện tại đơn: Do + you + động từ ...?",
          "Do you read books (Bạn có đọc sách) + in the school library (trong thư viện của trường)?",
          "Chú ý: \"the\" đứng trước \"school library\", không đứng trước \"books\". Câu đúng: Do you read books in the school library?"]),
    fill("Q16. Listen and fill in the blank:\nThey ... Paris last weekend.", ["were in"],
         ["Lời bài nghe: \"They were in Paris last weekend.\"",
          "Điền 2 từ: were in. \"last weekend\" là quá khứ, \"They\" đi với were; ở thành phố nào thì dùng \"in\"."],
         audio("de3_q16")),
]

L = audio("de3_cindy")
CINDY = ("Lời bài nghe: \"Hi, my name is Cindy. Last summer holiday, in August, my family had a brilliant vacation in Sydney, Australia. "
         "The weather was warm and sunny. We visited famous places like the Opera House and walked around the beautiful harbour. "
         "My sister Lucy and I ate delicious ice cream and took many photos. We stayed at a hotel near the beach for five days. "
         "It was a wonderful summer holiday.\"")
S3 = [
    mc("Q17. Listen and answer:\nAccording to the speaker, where did Cindy's family go on summer holiday last August?",
       ["Da Lat", "London", "Sydney", "Tokyo"], "Sydney",
       ["Bài nghe có câu: \"my family had a brilliant vacation in Sydney, Australia.\"", CINDY]),
    multi("Q18. Listen and answer. According to the speaker, choose ALL the activities Cindy and her family did in Sydney:",
          ["ate delicious ice cream", "visited the Opera House", "took many photos", "slept in a tent in the mountains"],
          ["ate delicious ice cream", "visited the Opera House", "took many photos"],
          ["Bài nghe: \"We visited famous places like the Opera House\" và \"ate delicious ice cream and took many photos.\"",
           "Gia đình Cindy ở khách sạn gần biển, không ngủ lều trên núi. Vậy chọn 3 ô đầu.", CINDY]),
    fill("Q19. Listen and answer. Fill in the blank with only ONE word according to the speaker:\nCindy's family had a brilliant ... in Sydney, Australia.",
         ["vacation"],
         ["Bài nghe có câu: \"my family had a brilliant vacation in Sydney, Australia.\"",
          "vacation = kỳ nghỉ (giống holiday).", CINDY]),
    mc("Q20. Listen and answer:\nAccording to the speaker, how long did Cindy's family stay at the hotel near the beach?",
       ["For five days", "For two weeks", "For one month", "For ten days"], "For five days",
       ["Bài nghe có câu: \"We stayed at a hotel near the beach for five days.\"", CINDY]),
    mc("Q21. Listen and answer. Which of the following statements is NOT TRUE according to the speaker?",
       ["The weather in Sydney was warm and sunny.", "Cindy went to Sydney with her family in August.",
        "Cindy's family visited Sydney in December.", "Cindy stayed at a hotel near the beach for five days."],
       "Cindy's family visited Sydney in December.",
       ["NOT TRUE = KHÔNG đúng.",
        "Bài nghe nói kỳ nghỉ hè vào tháng Tám: \"Last summer holiday, in August\". Không phải tháng Mười Hai (December).",
        "Ba câu còn lại đều đúng với bài nghe.", CINDY]),
]

PASSAGE = [
    "My name is Lucy. Last summer holiday, I went to Da Nang beach with my family by plane. "
    "We went jogging on the beach and went swimming. After that we ate seafood then we visited Ba Na Hills and played the games there. "
    "We bought some souvenirs for our friends.",
    "In the evening, we saw Rong Bridge and ate some local food. The weather was very cool, the sky had many stars and the Moon was very light. "
    "We took a minibus around Da Nang city at night. Our last summer holiday was very wonderful.",
]

S4 = [
    mc("Q22. Read and answer:\nHow did Lucy and her family go to Da Nang beach?", ["By plane", "By motorbike", "By coach", "By train"], "By plane",
       ["Bài đọc: \"I went to Da Nang beach with my family by plane.\"", "by plane = bằng máy bay."]),
    mc("Q23. Read and answer:\nWhat did Lucy and her family do at Ba Na Hills?",
       ["They went fishing.", "They flew kites.", "They went swimming.", "They played games."], "They played games.",
       ["Bài đọc: \"we visited Ba Na Hills and played the games there.\"",
        "Đi bơi là ở bãi biển, không phải ở Bà Nà."]),
    fill("Q24. Read and answer. Fill in the blank with only ONE word:\nLucy and her family bought some ... for their friends.", ["souvenirs"],
         ["Bài đọc: \"We bought some souvenirs for our friends.\"", "souvenirs = quà lưu niệm. Chú ý viết đúng chính tả: s-o-u-v-e-n-i-r-s."]),
    multi("Q25. Read and answer. Choose ALL the activities Lucy and her family did during their trip according to the text:",
          ["bought souvenirs for friends", "climbed high trees", "visited Ba Na Hills", "ate seafood"],
          ["bought souvenirs for friends", "visited Ba Na Hills", "ate seafood"],
          ["Bài đọc có: \"ate seafood\", \"visited Ba Na Hills\", \"bought some souvenirs for our friends\".",
           "Bài đọc không nói leo cây (climbed high trees). Vậy chọn 3 ô."]),
    mc("Q26. Read and answer. Which of the following statements is NOT TRUE according to the passage?",
       ["Lucy took a minibus around Da Nang city at night.", "Lucy and her family bought souvenirs for their friends.",
        "Lucy and her family went to Da Nang beach by train.", "The weather was very cool with stars in the sky."],
       "Lucy and her family went to Da Nang beach by train.",
       ["NOT TRUE = KHÔNG đúng.",
        "Gia đình Lucy đi Đà Nẵng bằng máy bay (by plane), không phải tàu hỏa (by train).",
        "Ba câu còn lại đúng với bài đọc: đi minibus quanh thành phố buổi tối, mua quà lưu niệm, "
        "trời mát và có nhiều sao (\"The weather was very cool, the sky had many stars\")."]),
]

S5 = [
    drag("Q27. Listen and complete the conversation:\nTom: Where [[1]] you yesterday, Linda?\nLinda: I [[2]] at [[3]].\n"
         "Tom: What did you do?\nLinda: I did my [[4]] and helped my parents.",
         ["housework", "homework", "was", "school", "were", "home"],
         ["were", "was", "home", "homework"],
         ["Lời bài nghe: \"Where were you yesterday, Linda? – I was at home. – What did you do? – I did my homework and helped my parents.\"",
          "you đi với were, I đi với was. do homework = làm bài tập về nhà (housework là việc nhà)."],
         audio("de3_q27")),
    drag("Q28. Complete the dialogue:\nA: [[1]] you in the countryside last weekend?\nB: No, I wasn't.\nA: [[2]] were you?\nB: I was on the beach.\n"
         "A: [[3]] did you do there?\nB: I [[4]] volleyball with my friends. How about you? Where were you last weekend?\n"
         "A: I was in the mountains.\nB: What [[5]] you do there?\nA: I [[6]] a picture.",
         ["painted", "Where", "did", "Were", "played", "What"],
         ["Were", "Where", "What", "played", "did", "painted"],
         ["Câu trả lời \"No, I wasn't\" nên câu hỏi bắt đầu bằng Were: Were you in the countryside...?",
          "\"I was on the beach\" trả lời câu hỏi nơi chốn: Where were you?",
          "\"did you do\" hỏi làm gì: What did you do there?",
          "Kể việc đã làm trong quá khứ: I played volleyball, I painted a picture. Câu hỏi What did you do there?"]),
    fill("Q29. Listen and fill in the blank:\nLinda ... the zoo yesterday.", ["was at"],
         ["Lời bài nghe: \"Where were you yesterday, Linda? – I was at the zoo.\"",
          "Viết lại về Linda: Linda was at the zoo yesterday. Điền 2 từ: was at."],
         audio("de3_q29")),
    fill("Q30. Write \"was\" or \"were\":\nBen ... on the beach last weekend.", ["was"],
         ["\"last weekend\" là quá khứ. Ben là một người (he) nên dùng was."]),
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
    "pageTitle": "Violympic Tieng Anh lop 4 - Thi thu cap Cum Truong - An Chi",
    "heading": "Violympic Tiếng Anh lớp 4 · Thi thử cấp Cụm Trường · An Chi",
    "subtitle": "Đề thi thử, dựng lại từ video · 30 câu (17-21 nghe, 22-26 đọc) · 30 phút",
    "key": "anchi_violympic_ta_3_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là đề thi thử Violympic Tiếng Anh lớp 4 vòng cấp Cụm Trường. Đề có 30 câu, mỗi câu 10 điểm. "
        "Nhiều câu về thì quá khứ: was / were.</div>",
        "<div class='rule'>Câu 13, 16, 27, 29 và câu 17-21 là câu nghe: bấm nút ▶ để nghe, được nghe lại. "
        "Sau khi nộp bài, mở \"Xem cách giải\" để đọc lời bài nghe.</div>",
        "<div class='rule'><b>Nhớ:</b> I / he / she / it + was; you / we / they + were. "
        "Câu hỏi với does thì động từ giữ nguyên mẫu (does ... have). in + tháng, on + ngày.</div>",
    ]},
    "sections": [
        sec(1, "Ngữ pháp, giới từ, từ vựng", "Câu 1-10", S1),
        sec(2, "Hỏi đáp, phát âm, sắp xếp câu", "Câu 11-16", S2),
        sec(3, "Nghe: Cindy's holiday", "Câu 17-21 (5 câu hỏi của một bài nghe)", S3, group=True, media=L),
        sec(4, "Đọc hiểu: Lucy's summer holiday", "Câu 22-26 (5 câu hỏi về bài đọc)", S4, passage=PASSAGE, group=True),
        sec(5, "Nghe và hoàn thành hội thoại, was / were", "Câu 27-30", S5),
    ],
}

n = sum(len(s["items"]) for s in exam["sections"])
assert n == 30, n
OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, n, "câu")
