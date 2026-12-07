# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Toán Tiếng Anh (thi thử Cấp Trường, 07/12/2026) từ video quay màn hình.

    python baitap/make_de_violympic.py   -> baitap/de_violympic_1.json

Câu trắc nghiệm được viết thành câu điền: con ghi chữ cái (A, B, C, D) hoặc ghi luôn đáp án.
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_1.json"


def mc(q, opts, right, steps, extra=()):
    """Câu trắc nghiệm: liệt kê A-D trong đề, chấp nhận chữ cái hoặc nội dung đáp án."""
    letters = "ABCD"
    k = opts.index(right)
    text = q + " " + "   ".join(f"<b>{letters[i]}.</b> {o}" for i, o in enumerate(opts)) + " · Answer (A, B, C or D): {}"
    return [text, [letters[k], right, *extra], steps]


def fill(q, ans, steps):
    return [q + " Answer: {}", ans, steps]


S1 = [
    mc("Q1. Write the number 18 248 201 in words:",
       ["Eighteen thousand, two hundred forty-eight million, two hundred one",
        "Eighty thousand, two hundred forty-eight million, two hundred one",
        "Eighteen million, two hundred forty-eight thousand, two hundred one",
        "Eighty million, two hundred forty-eight thousand, two hundred one"],
       "Eighteen million, two hundred forty-eight thousand, two hundred one",
       ["Tách số thành từng lớp 3 chữ số từ phải sang trái: 18 | 248 | 201.",
        "Lớp triệu là 18 (eighteen million), lớp nghìn là 248 (two hundred forty-eight thousand), lớp đơn vị là 201 (two hundred one).",
        "Chú ý: eighteen là 18, eighty là 80. Đáp án là C."]),
    fill("Q2. Fill in the blank: 6 days = ..... hours.", ["144"],
         ["Một ngày có 24 giờ.", "6 ngày có 6 × 24 = 144 giờ."]),
    fill("Q3. Fill the number in the blank: 85 + (32 + 15) = (85 + 15) + ...", ["32"],
         ["Trong phép cộng, ta đổi chỗ và nhóm các số tùy ý mà tổng không đổi.",
          "Vế trái có ba số 85, 32, 15. Vế phải đã có 85 và 15, còn thiếu 32."]),
    mc("Q4. What is the perimeter of a square with side lengths of 12 dm?",
       ["480cm", "240cm", "48cm", "24cm"], "480cm",
       ["Chu vi hình vuông bằng cạnh nhân 4: 12 × 4 = 48 dm.",
        "Các đáp án đều tính bằng xăng-ti-mét, nên đổi: 1 dm = 10 cm, vậy 48 dm = 480 cm. Đáp án là A."], ["480"]),
    mc("Q5. How many days are there in 33 weeks?", ["165", "198", "201", "231"], "231",
       ["Một tuần có 7 ngày.", "33 tuần có 33 × 7 = 231 ngày. Đáp án là D."]),
    mc("Q6. Choose the number represented by the cat in the picture: 🐱 − 134 286 = 425 713",
       ["559999", "559899", "559909", "560999"], "559999",
       ["Con mèo là số bị trừ. Muốn tìm số bị trừ, ta lấy hiệu cộng với số trừ.",
        "425 713 + 134 286 = 559 999. Đáp án là A."]),
    mc("Q7. Find x: 638 + x + 42 = 42 + (638 + 285).", ["275", "385", "285", "295"], "285",
       ["Hai vế đều có 638 và 42. Tổng không đổi khi đổi chỗ các số hạng.",
        "Vậy x phải bằng số còn lại ở vế phải: x = 285. Đáp án là C."]),
    mc("Q8. Choose the correct symbol: 4 tons 25 kg ... 425 kg.", ["<", ">", "="], ">",
       ["Đổi về cùng đơn vị ki-lô-gam: 1 tấn (ton) = 1000 kg, nên 4 tấn 25 kg = 4000 kg + 25 kg = 4025 kg.",
        "4025 kg lớn hơn 425 kg, nên điền dấu >. Đáp án là B."]),
    mc("Q9. The year 1700 belongs to which century?", ["XVIII", "XVII", "XVI", "XIX"], "XVII",
       ["Thế kỉ 17 gồm các năm từ 1601 đến 1700.",
        "Năm 1700 là năm cuối cùng của thế kỉ 17, chưa sang thế kỉ 18. Viết bằng số La Mã: XVII. Đáp án là B.",
        "Dễ nhầm: năm tròn trăm như 1700, 1800, 1900 vẫn thuộc thế kỉ cũ."], ["17"]),
    fill("Q10. Convert: 8 quintals = ... kg.", ["800"],
         ["Một tạ (quintal) bằng 100 kg.", "8 tạ = 8 × 100 = 800 kg."]),
]

S2 = [
    mc("Q11. The greatest 6-digit number with all digits different is ...",
       ["999999", "987654", "876543", "987645"], "987654",
       ["Các chữ số phải khác nhau, nên không được dùng 999999.",
        "Muốn số lớn nhất, ta đặt chữ số lớn nhất ở hàng cao nhất: 9, rồi 8, 7, 6, 5, 4.",
        "Số đó là 987 654. Đáp án là B."]),
    fill("Q12. The sum of two numbers is 146 and their difference is 72. The larger number is ...", ["109"],
         ["Số lớn = (tổng + hiệu) : 2.", "Số lớn = (146 + 72) : 2 = 218 : 2 = 109.",
          "Thử lại: số bé là 146 − 109 = 37, và 109 − 37 = 72. Đúng."]),
    fill("Q13. A square piece of paper, with a perimeter of 48 cm, is to be cut into three rectangles of the same size "
         "(three equal strips side by side). What is the area, in cm², of each rectangle that was cut out?", ["48"],
         ["Cạnh hình vuông là 48 : 4 = 12 cm.",
          "Cắt thành 3 dải bằng nhau theo chiều dọc: mỗi hình chữ nhật dài 12 cm, rộng 12 : 3 = 4 cm.",
          "Diện tích mỗi hình chữ nhật là 12 × 4 = 48 cm²."]),
    mc("Q14. A rectangular garden has the same perimeter as a square with side length 40 m. "
       "Its length is 8 m greater than its width. What is its width?", ["40 m", "44 m", "32 m", "36 m"], "36 m",
       ["Chu vi hình vuông là 40 × 4 = 160 m, đây cũng là chu vi khu vườn.",
        "Nửa chu vi (chiều dài cộng chiều rộng) là 160 : 2 = 80 m.",
        "Chiều rộng = (tổng − hiệu) : 2 = (80 − 8) : 2 = 36 m. Đáp án là D."], ["36"]),
    mc("Q15. Workers repaired 5 km of road in three days. They repaired 1200 m on day one and twice that distance on day two. "
       "How many meters did they repair on day three?", ["2400 m", "3600 m", "1200 m", "1400 m"], "1400 m",
       ["Đổi 5 km = 5000 m.", "Ngày thứ hai sửa 1200 × 2 = 2400 m.",
        "Ngày thứ ba sửa 5000 − 1200 − 2400 = 1400 m. Đáp án là D."], ["1400"]),
    mc("Q16. Anna has a cookie recipe that makes 48 cookies and calls for 4 cups of flour. "
       "If she only wants to make 72 cookies, how many cups of flour would she need?",
       ["8 cups", "4 cups", "7 cups", "6 cups"], "6 cups",
       ["Mỗi cốc bột làm được 48 : 4 = 12 cái bánh.", "Muốn làm 72 cái bánh cần 72 : 12 = 6 cốc bột. Đáp án là D."], ["6"]),
    fill("Q17. Maria has 24 oranges and Mia has 12 oranges. How many oranges does Maria have to give Mia "
         "to make them have the same number of oranges?", ["6"],
         ["Maria hơn Mia 24 − 12 = 12 quả.",
          "Mỗi quả Maria cho đi thì khoảng cách giảm 2 quả (Maria bớt 1, Mia thêm 1). Nên Maria cho Mia 12 : 2 = 6 quả.",
          "Thử lại: Maria còn 18 quả, Mia có 18 quả. Bằng nhau."]),
    mc("Q18. John puts 7 matchsticks on a line. Each matchstick is 4 cm away from the next one. "
       "How far is the last matchstick from the first one?", ["28cm", "35cm", "3dm", "24cm"], "24cm",
       ["7 que diêm xếp thành hàng thì có 7 − 1 = 6 khoảng cách.",
        "Que cuối cách que đầu 6 × 4 = 24 cm. Đáp án là D.",
        "Ghi chú: trên Violympic câu này viết \"the sixth matchstick\" nhưng đáp án đúng là 24 cm, tức là tính tới que cuối cùng."], ["24"]),
    mc("Q19. Find the value of the expression A = a × b − b × c when a = 50; b = 8; c = 12.",
       ["A = 506", "A = 4704", "A = 304", "A = 4004"], "A = 304",
       ["Thay số: A = 50 × 8 − 8 × 12.", "Nhân trước, trừ sau: 400 − 96 = 304. Đáp án là C."], ["304"]),
    fill("Q20. Calculate: 8 tons 10 decakilograms − 5 quintals 7 kg = ..... kg.", ["7593"],
         ["Đổi về ki-lô-gam: 1 tấn = 1000 kg, 1 yến (decakilogram) = 10 kg, 1 tạ (quintal) = 100 kg.",
          "8 tấn 10 yến = 8000 + 100 = 8100 kg. 5 tạ 7 kg = 500 + 7 = 507 kg.",
          "8100 − 507 = 7593 kg."]),
]

S3 = [
    mc("Q21. It requires 42 minutes to cut a piece of wood into 7 sections. If the time for each cut is the same, "
       "how many minutes are required to cut a piece of wood into 12 sections? (You can only cut one piece of wood into two at a time.)",
       ["61 minutes", "72 minutes", "77 minutes", "47 minutes"], "77 minutes",
       ["Cắt thành 7 đoạn thì chỉ cần cắt 7 − 1 = 6 lần. Mỗi lần cắt mất 42 : 6 = 7 phút.",
        "Cắt thành 12 đoạn cần 12 − 1 = 11 lần, mất 11 × 7 = 77 phút. Đáp án là C."], ["77"]),
    mc("Q22. Choose the correct answer: 20 years = ... century.", ["1/5", "1/8", "1/2", "1/4"], "1/5",
       ["Một thế kỉ có 100 năm.", "20 năm là 20/100 thế kỉ, rút gọn thành 1/5 thế kỉ. Đáp án là A."]),
    mc("Q23. A rectangular shop is 12 m wide and 18 m long. A shelf runs around its entire inside perimeter. "
       "It costs 8 dollars per meter. How much does it cost?", ["576 dollars", "480 dollars", "240 dollars", "288 dollars"], "480 dollars",
       ["Kệ chạy quanh chu vi cửa hàng: (12 + 18) × 2 = 60 m.",
        "Mỗi mét giá 8 đô-la, nên tổng là 60 × 8 = 480 đô-la. Đáp án là B.",
        "Dễ nhầm: chỉ cộng 12 + 18 = 30 m mà quên nhân 2 thì ra 240 đô-la (đáp án C), là sai."], ["480"]),
    mc("Q24. The sum of two numbers is 176. Adding 14 to the smaller number makes it equal to the larger number. "
       "What is the larger number?", ["100", "81", "90", "95"], "95",
       ["\"Thêm 14 vào số bé thì bằng số lớn\" nghĩa là hiệu hai số là 14.",
        "Số lớn = (176 + 14) : 2 = 190 : 2 = 95. Đáp án là D."]),
    fill("Q25. Given a sequence: 2, 0, 2, 5, 2, 0, 2, 5, 2, 0, 2, 5, ... What is the 1000th number?", ["5"],
         ["Dãy lặp lại nhóm 4 số: 2, 0, 2, 5.",
          "1000 : 4 = 250, không dư. Số thứ 1000 là số cuối của nhóm thứ 250, tức là 5."]),
    fill("Q26. ABCD is a four-digit number with four different digits. The product of its digits is 36. "
         "How many such numbers are there?", ["24"],
         ["Tìm 4 chữ số khác nhau có tích 36: chỉ có bộ 1, 2, 3, 6 (vì 1 × 2 × 3 × 6 = 36).",
          "Các bộ khác như 1, 4, 9 chỉ có 3 chữ số, thêm chữ số nữa thì phải là 1, bị trùng.",
          "Xếp 4 chữ số khác nhau: hàng nghìn 4 cách, hàng trăm 3 cách, hàng chục 2 cách, hàng đơn vị 1 cách: 4 × 3 × 2 × 1 = 24 số."]),
    mc("Q27. 3rd October is Tuesday. Which day of the week is 15th next month?",
       ["Tuesday", "Monday", "Wednesday", "Thursday"], "Wednesday",
       ["Tháng 10 có 31 ngày. Từ 3/10 đến 31/10 là 28 ngày, thêm 15 ngày của tháng 11: tổng 43 ngày.",
        "43 = 6 × 7 + 1. Sau 6 tuần lại là thứ Ba, thêm 1 ngày là thứ Tư (Wednesday). Đáp án là C."]),
    fill("Q28. The difference between two numbers is 275. Writing the digit 5 to the right of the smaller number "
         "gives the larger number. What is their sum?", ["335"],
         ["Viết thêm chữ số 5 vào bên phải số bé: số lớn = số bé × 10 + 5.",
          "Hiệu = số lớn − số bé = số bé × 9 + 5 = 275, nên số bé × 9 = 270, số bé = 30.",
          "Số lớn là 305. Tổng là 30 + 305 = 335."]),
    mc("Q29. How many 3-digit odd numbers are there such that the product of digits is 18?",
       ["10 numbers", "12 numbers", "4 numbers", "6 numbers"], "10 numbers",
       ["Các bộ 3 chữ số có tích 18: (1, 2, 9), (1, 3, 6), (2, 3, 3).",
        "Số lẻ thì chữ số hàng đơn vị lẻ. Bộ (1, 2, 9): hàng đơn vị là 1 hoặc 9, mỗi cách xếp được 2 số: 4 số (291, 921, 129, 219).",
        "Bộ (1, 3, 6): hàng đơn vị là 1 hoặc 3: 4 số (361, 631, 163, 613). Bộ (2, 3, 3): hàng đơn vị là 3: 2 số (233, 323).",
        "Tổng: 4 + 4 + 2 = 10 số. Đáp án là A."], ["10"]),
    fill("Q30. Different letters stand for different digits. If SAD + SBD + SCD = 2024, where each one is a three-digit number, "
         "what is S + A + B + C + D?", ["34"],
         ["Cộng hàng đơn vị: D + D + D = 3 × D có chữ số tận cùng là 4. Chỉ có D = 8 (3 × 8 = 24), viết 4 nhớ 2.",
          "Phần còn lại: 300 × S + 10 × (A + B + C) + 24 = 2024, nên 30 × S + (A + B + C) = 200.",
          "Ba chữ số khác nhau cộng lại nhiều nhất là 9 + 8 + 7 = 24, nên 30 × S phải từ 176 đến 200: chỉ có S = 6 (30 × 6 = 180), khi đó A + B + C = 20 (ví dụ 9 + 7 + 4).",
          "S + A + B + C + D = 6 + 20 + 8 = 34."]),
]


def sec(i, title, vi, items):
    return {"id": i, "title": title, "vi": vi, "time": 10, "type": "fill", "pts": 10,
            "en": "Câu có A, B, C, D: ghi chữ cái. Câu không có lựa chọn: chỉ ghi số, không ghi đơn vị.",
            "viHint": "Đọc kỹ đơn vị đo trong đề và trong đáp án. Đổi về cùng một đơn vị rồi mới tính.",
            "wide": True, "items": items}


exam = {
    "pageTitle": "Violympic Toan Tieng Anh - Thi thu Cap Truong 1 - An Chi",
    "heading": "Violympic Toán Tiếng Anh · Thi thử Cấp Trường số 1 · An Chi",
    "subtitle": "Đề con đã thi thử ngày 07/12/2026 (được 290/300) · 30 câu · 30 phút",
    "key": "anchi_violympic_1_v1",
    "minutes": 30,
    "grade": 4,
    "tips": {"title": "Kết quả lần thi thật và lời dặn", "collapsed": True, "html": [
        "<div class='rule'>Lần thi thử trên Violympic ngày 07/12/2026, con đúng <b>29/30 câu (290/300 điểm)</b>. "
        "Câu 30 (phép tính chữ SAD + SBD + SCD) con chưa kịp làm xong vì hết giờ.</div>",
        "<div class='rule'><b>Lời dặn:</b> câu dễ (câu 1 đến 20) làm nhanh để dành thời gian cho các câu cuối khó hơn. "
        "Câu nào nghĩ quá 2 phút thì ghi tạm một đáp án rồi làm câu sau.</div>",
    ]},
    "sections": [
        sec(1, "Numbers and measurement", "Số và đổi đơn vị (câu 1-10)", S1),
        sec(2, "Word problems", "Toán có lời văn (câu 11-20)", S2),
        sec(3, "Challenge", "Câu khó (câu 21-30)", S3),
    ],
}

OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, sum(len(s["items"]) for s in exam["sections"]), "câu")
