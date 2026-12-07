# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Toán Tiếng Anh (thi thử Cấp Trường lần 2, 07/12/2026) từ video quay màn hình.

    python baitap/make_de_violympic_2.py   -> baitap/de_violympic_2.json

Làm theo kiểu Violympic: từng câu một (mode "oneByOne"), câu trắc nghiệm có ô bấm.
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình SVG)].
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_2.json"

SVG_RAYS = ('<svg viewBox="0 0 230 150" xmlns="http://www.w3.org/2000/svg" stroke="currentColor" stroke-width="3" fill="none">'
            '<line x1="20" y1="135" x2="20" y2="12"/><line x1="20" y1="135" x2="215" y2="135"/>'
            '<line x1="20" y1="135" x2="170" y2="45"/></svg>')
SVG_NOTCH = ('<svg viewBox="0 0 150 105" xmlns="http://www.w3.org/2000/svg" stroke="currentColor" stroke-width="3" fill="none">'
             '<path d="M10 10 H55 V48 H95 V10 H140 V95 H10 Z"/></svg>')


def mc(q, opts, right, steps, pic=None):
    it = [q + " {}", [right], steps, opts]
    if pic:
        it.append(pic)
    return it


def fill(q, ans, steps, pic=None):
    it = [q + " Answer: {}", ans, steps]
    if pic:
        it += [None, pic]
    return it


S1 = [
    mc("Q1. One square centimeter is the area of a square with a side length of:", ["1 cm", "1 m", "1 mm", "1 dm"], "1 cm",
       ["Xăng-ti-mét vuông (cm²) là diện tích của hình vuông có cạnh dài 1 cm.",
        "Tương tự: 1 dm² là diện tích hình vuông cạnh 1 dm, 1 m² là diện tích hình vuông cạnh 1 m."]),
    fill("Q2. Compare using >, < or =: 5 weeks 4 days ..... 38 days.", [">"],
         ["Một tuần có 7 ngày, nên 5 tuần 4 ngày = 5 × 7 + 4 = 35 + 4 = 39 ngày.",
          "39 ngày lớn hơn 38 ngày, nên điền dấu >."]),
    mc("Q3. How many acute angles are formed by the three rays shown?", ["4", "2", "1", "3"], "2",
       ["Acute angle là góc nhọn (nhỏ hơn góc vuông). Right angle là góc vuông.",
        "Ba tia chung gốc tạo ra 3 góc: góc giữa tia đứng và tia xiên, góc giữa tia xiên và tia nằm ngang, góc giữa tia đứng và tia nằm ngang.",
        "Tia đứng và tia nằm ngang tạo thành góc vuông, không phải góc nhọn. Hai góc còn lại đều nhỏ hơn góc vuông, nên có 2 góc nhọn."],
       SVG_RAYS),
    mc("Q4. Which of these numbers is the smallest?", ["368 127", "386 712", "386 172", "368 721"], "368 127",
       ["So sánh từ hàng cao nhất. Hàng trăm nghìn đều là 3.",
        "Hàng chục nghìn: 368 127 và 368 721 có chữ số 6, nhỏ hơn 8 của hai số còn lại.",
        "So 368 127 với 368 721: đến hàng trăm thì 1 nhỏ hơn 7. Số nhỏ nhất là 368 127."]),
    mc("Q5. Which number has a 0 in the ten-millions place?", ["518 032 714", "105 846 250", "154 204 160", "140 918 320"], "105 846 250",
       ["Ten-millions place là hàng chục triệu: với số có 9 chữ số, đó là chữ số thứ hai tính từ trái sang.",
        "518 032 714 có chữ số 1, 105 846 250 có chữ số 0, 154 204 160 có chữ số 5, 140 918 320 có chữ số 4.",
        "Số cần tìm là 105 846 250."]),
    mc("Q6. Which number has a 6 in the hundred-thousands place?", ["36 482 541", "562 341", "15 246 401", "652 341"], "652 341",
       ["Hundred-thousands place là hàng trăm nghìn: chữ số thứ sáu tính từ phải sang.",
        "36 482 541 có chữ số 4, 562 341 có chữ số 5, 15 246 401 có chữ số 2, 652 341 có chữ số 6.",
        "Số cần tìm là 652 341. Chú ý 36 482 541 có chữ số 6 nhưng ở hàng triệu."]),
    fill("Q7. Calculate: 526 314 + 184 275 = ?", ["710589", "710 589", "710.589", "710,589"],
         ["Đặt tính rồi cộng từ hàng đơn vị: 4 + 5 = 9; 1 + 7 = 8; 3 + 2 = 5; 6 + 4 = 10, viết 0 nhớ 1; 2 + 8 + 1 = 11, viết 1 nhớ 1; 5 + 1 + 1 = 7.",
          "Kết quả: 710 589."]),
    mc("Q8. Choose the correct symbol: 3 m² + 2500 cm² ... 325 dm².", [">", "=", "<"], "=",
       ["Đổi về đề-xi-mét vuông: 1 m² = 100 dm², nên 3 m² = 300 dm². 100 cm² = 1 dm², nên 2500 cm² = 25 dm².",
        "Vế trái: 300 + 25 = 325 dm², bằng vế phải. Điền dấu =."]),
    mc("Q9. There are 8 pencils in a packet. Julia has 224 pencils. How many packets of pencils does she have?",
       ["28", "1082", "216", "1792"], "28",
       ["Mỗi gói có 8 cái bút chì. Số gói là 224 : 8 = 28 gói.",
        "Dễ nhầm: 224 − 8 = 216 và 224 × 8 = 1792 đều là phép tính sai."]),
    fill("Q10. A rectangle has a length of 27 m and a width of 9 m. What is the area of this rectangle (in m²)?", ["243"],
         ["Diện tích hình chữ nhật = chiều dài × chiều rộng.", "27 × 9 = 243 m²."]),
]

S2 = [
    mc("Q11. In which number does the digit 3 have the greatest value?", ["46 173 589", "12 358", "534 172", "3 879"], "534 172",
       ["Giá trị của chữ số 3 phụ thuộc vào hàng của nó.",
        "46 173 589: 3 ở hàng nghìn, giá trị 3000. 12 358: 3 ở hàng trăm, giá trị 300. 534 172: 3 ở hàng chục nghìn, giá trị 30 000. 3 879: 3 ở hàng nghìn, giá trị 3000.",
        "Lớn nhất là 30 000, trong số 534 172."]),
    mc("Q12. Choose the correct answer: 3 days 8 hours = ... hours.", ["308", "38", "80", "72"], "80",
       ["Một ngày có 24 giờ, nên 3 ngày = 3 × 24 = 72 giờ.", "3 ngày 8 giờ = 72 + 8 = 80 giờ.",
        "Dễ nhầm: 72 mới chỉ là 3 ngày, chưa cộng 8 giờ."]),
    fill("Q13. If a + b = 10, find the value of the five-digit number a2b4a plus the five-digit number b4a2b.", ["107070", "107 070"],
         ["Viết hai số thẳng hàng rồi cộng theo từng hàng: a2b4a + b4a2b.",
          "Hàng chục nghìn: a + b = 10. Hàng nghìn: 2 + 4 = 6. Hàng trăm: b + a = 10. Hàng chục: 4 + 2 = 6. Hàng đơn vị: a + b = 10.",
          "Tổng = 10 × 10 000 + 6 × 1000 + 10 × 100 + 6 × 10 + 10 = 100 000 + 6000 + 1000 + 60 + 10 = 107 070.",
          "Thử với a = 3, b = 7: 32 743 + 74 327 = 107 070. Đúng."]),
    mc("Q14. How many numbers are there that are less than 105?", ["94 numbers", "95 numbers", "105 numbers", "104 numbers"], "105 numbers",
       ["Ở đây là số tự nhiên, bắt đầu từ 0: 0, 1, 2, ..., 104.",
        "Từ 1 đến 104 có 104 số, thêm số 0 nữa là 105 số.",
        "Dễ nhầm: quên số 0 thì ra 104."]),
    mc("Q15. If 7 cakes cost 63 000 VND, then the cost of 9 cakes is", ["54 000 VND", "72 000 VND", "45 000 VND", "81 000 VND"], "81 000 VND",
       ["Giá một cái bánh: 63 000 : 7 = 9000 đồng.", "Giá 9 cái bánh: 9000 × 9 = 81 000 đồng."]),
    fill("Q16. Fill in the blank: 2025 × 6 + 2025 × 7 = (6 + 7) × ......", ["2025"],
         ["Hai tích có chung thừa số 2025, nên gom lại: 2025 × 6 + 2025 × 7 = (6 + 7) × 2025.", "Số cần điền là 2025."]),
    mc("Q17. A road's length rounds to 7600 m to the nearest hundred. Which could be its actual length?",
       ["7650 m", "7624 m", "7549 m", "7712 m"], "7624 m",
       ["Làm tròn đến hàng trăm: nhìn chữ số hàng chục. Từ 5 trở lên thì làm tròn lên, dưới 5 thì giữ nguyên.",
        "7624 có hàng chục là 2, làm tròn thành 7600. 7650 làm tròn thành 7700, 7549 thành 7500, 7712 thành 7700.",
        "Đáp án là 7624 m."]),
    mc("Q18. Choose the correct symbol: 3 tons 50 kg ... 30 quintals 80 kg.", ["<", ">", "="], "<",
       ["Đổi về ki-lô-gam: 3 tấn 50 kg = 3000 + 50 = 3050 kg. 30 tạ 80 kg = 3000 + 80 = 3080 kg.",
        "3050 bé hơn 3080, nên điền dấu <."]),
    mc("Q19. Anna has a cookie recipe that makes 48 cookies and calls for 4 cups of flour. If she only wants to make 72 cookies, "
       "how many cups of flour would she need?", ["4 cups", "7 cups", "8 cups", "6 cups"], "6 cups",
       ["Mỗi cốc bột làm được 48 : 4 = 12 cái bánh.", "Muốn làm 72 cái bánh cần 72 : 12 = 6 cốc bột."]),
    mc("Q20. How many right angles are there in the figure below?", ["9", "6", "10", "8"], "8",
       ["Hình có 8 đỉnh (8 chỗ gấp khúc), chỗ nào hai cạnh cũng vuông góc với nhau.",
        "4 góc ở 4 đỉnh ngoài của hình, cộng 4 góc ở phần lõm phía trên (2 góc ở miệng chỗ lõm và 2 góc ở đáy chỗ lõm).",
        "Tổng cộng 4 + 4 = 8 góc vuông."], SVG_NOTCH),
]

S3 = [
    fill("Q21. A mill produces 36 quintals of rice each day. How many kilograms will it produce in 5 days?", ["18000", "18 000"],
         ["5 ngày xay được 36 × 5 = 180 tạ.", "1 tạ = 100 kg, nên 180 tạ = 18 000 kg."]),
    mc("Q22. Fill in the blank: 7 dm² 35 cm² + ..... cm² = 800 cm².", ["35", "65", "75", "135"], "65",
       ["1 dm² = 100 cm², nên 7 dm² 35 cm² = 700 + 35 = 735 cm².", "Số cần điền: 800 − 735 = 65."]),
    mc("Q23. If 6 books cost 54 000 VND, then the cost of 8 books is", ["72 000 VND", "81 000 VND", "45 000 VND", "63 000 VND"], "72 000 VND",
       ["Giá một quyển sách: 54 000 : 6 = 9000 đồng.", "Giá 8 quyển sách: 9000 × 8 = 72 000 đồng.",
        "(Trong đề Violympic, câu này lặp lại y hệt câu 15, nên mình đổi số để con luyện thêm.)"]),
    mc("Q24. In the following figures, which figure has parallel lines?", ["Triangle", "Square", "Circle", "Quadrilateral"], "Square",
       ["Parallel lines là hai đường thẳng song song, không bao giờ cắt nhau.",
        "Hình vuông (square) có hai cặp cạnh đối diện song song. Hình tam giác và hình tròn không có.",
        "Tứ giác (quadrilateral) bất kỳ thì chưa chắc có cạnh song song, nên chọn hình vuông."]),
    mc("Q25. Mia has exactly enough money for 4 identical toys. She needs 42 more dollars to buy 10 of them. How much money does she have?",
       ["28 dollars", "21 dollars", "70 dollars", "42 dollars"], "28 dollars",
       ["Mua 10 món thay vì 4 món là mua thêm 10 − 4 = 6 món, và 6 món đó cần 42 đô-la.",
        "Mỗi món giá 42 : 6 = 7 đô-la.", "Mia có đủ tiền mua 4 món: 4 × 7 = 28 đô-la."]),
    mc("Q26. Two natural numbers have a sum of 729. There are exactly 6 even numbers strictly between them. What is the larger number?",
       ["367", "373", "371", "369"], "371",
       ["\"Strictly between\" là nằm hẳn ở giữa, không tính hai số đầu và cuối.",
        "Tổng 729 là số lẻ, nên một số chẵn và một số lẻ. Cách nhanh nhất: thử từng đáp án.",
        "Số lớn 371 thì số bé là 729 − 371 = 358. Các số chẵn nằm giữa: 360, 362, 364, 366, 368, 370, đúng 6 số.",
        "Thử 369: số bé 360, ở giữa chỉ có 362, 364, 366, 368 là 4 số chẵn, nên sai. Đáp án là 371."]),
    fill("Q27. A shop has 640 pencils and pens. After selling 70 pencils and 30 pens, it has 20 more pencils than pens left. "
         "How many pens did it have at first?", ["290"],
         ["Sau khi bán, bút chì nhiều hơn bút mực 20 cái. Lúc đầu bút chì bán nhiều hơn 70 − 30 = 40 cái, nên lúc đầu bút chì nhiều hơn bút mực 20 + 40 = 60 cái.",
          "Tổng 640, hiệu 60. Số bút mực (số bé) = (640 − 60) : 2 = 290 cái.",
          "Thử lại: bút chì 350, bút mực 290. Bán xong còn 280 và 260, hơn nhau 20. Đúng."]),
    fill("Q28. In a school, 18 students play soccer, 25 students play basketball, 8 students play both sports, "
         "and 6 students play neither sport. Find the total number of students in the school.", ["41"],
         ["Cộng 18 + 25 = 43 thì 8 bạn chơi cả hai môn bị đếm 2 lần, nên số bạn chơi ít nhất một môn là 43 − 8 = 35.",
          "Thêm 6 bạn không chơi môn nào: 35 + 6 = 41 học sinh."]),
    fill("Q29. A stadium has 9 sections of seats. The first section has 48 seats, and starting from the second section, "
         "each section has 4 less seats than the previous one. How many seats does the stadium have in total?", ["288"],
         ["Số ghế các khu: 48, 44, 40, 36, 32, 28, 24, 20, 16 (khu thứ 9 có 48 − 8 × 4 = 16 ghế).",
          "Ghép cặp đầu và cuối: 48 + 16 = 64, có 9 số nên tổng = 64 × 9 : 2 = 288 ghế."]),
    fill("Q30. Given a sequence: 2, 0, 2, 5, 2, 0, 2, 5, 2, 0, 2, 5, ... What is the 1000th number?", ["5"],
         ["Dãy lặp lại nhóm 4 số: 2, 0, 2, 5.",
          "1000 : 4 = 250, không dư. Số thứ 1000 là số cuối của nhóm thứ 250, tức là 5."]),
]


def sec(i, title, vi, items):
    return {"id": i, "title": title, "vi": vi, "time": 10, "type": "fill", "pts": 10,
            "en": "Câu có ô lựa chọn: bấm vào ô đúng. Câu có ô trống: chỉ ghi số hoặc dấu, không ghi đơn vị.",
            "viHint": "Đọc kỹ đơn vị đo trong đề và trong đáp án. Đổi về cùng một đơn vị rồi mới tính.",
            "wide": True, "items": items}


exam = {
    "pageTitle": "Violympic Toan Tieng Anh - Thi thu Cap Truong 2 - An Chi",
    "heading": "Violympic Toán Tiếng Anh · Thi thử Cấp Trường số 2 · An Chi",
    "subtitle": "Đề con đã thi thử tối 07/12/2026 (được 260/300) · 30 câu · 30 phút",
    "key": "anchi_violympic_2_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Kết quả lần thi thật và lời dặn", "collapsed": True, "html": [
        "<div class='rule'>Lần thi thử trên Violympic tối 07/12/2026, con được <b>260/300 điểm</b>. "
        "Con làm sai câu 26 (hai số có tổng 729). Ba câu 28, 29, 30 con chưa kịp làm vì hết giờ.</div>",
        "<div class='rule'><b>Lời dặn:</b> gặp từ tiếng Anh lạ thì đoán nghĩa từ hình vẽ và các lựa chọn, đừng mất thời gian tra từ. "
        "Nhớ sẵn: <i>acute angle</i> = góc nhọn, <i>right angle</i> = góc vuông, <i>parallel</i> = song song, "
        "<i>strictly between</i> = nằm hẳn ở giữa (không tính hai đầu).</div>",
    ]},
    "sections": [
        sec(1, "Numbers and measurement", "Số, hình và đổi đơn vị (câu 1-10)", S1),
        sec(2, "Numbers and word problems", "Giá trị chữ số, toán lời văn (câu 11-20)", S2),
        sec(3, "Challenge", "Câu khó (câu 21-30)", S3),
    ],
}

OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, sum(len(s["items"]) for s in exam["sections"]), "câu")
