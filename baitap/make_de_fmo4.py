# -*- coding: utf-8 -*-
"""Đề FMO khối 4 (Olympic Toán học quốc tế FMO, Vòng Quốc tế tháng 1/2027) cho An Chi.

Khuôn đề theo Thông báo 080926/TB/FE-FMO ngày 04/09/2026 của Ban Tổ chức: 90 phút, đề tiếng Anh, 21 câu, tối đa 100 điểm.
  Khởi động (Warm-up) 10 câu x 3 điểm, Tăng tốc (Speed-up) 5 câu x 5 điểm, Thử thách (Challenge) 5 câu x 7 điểm: trắc nghiệm A-E, sai không trừ.
  Ngôi sao hi vọng (Star of hope) 1 câu điền đáp số: đúng +10, sai hoặc bỏ trống -10, không chọn thì 0.
(Đề mẫu 2023-2024 trên Drive của Ban Tổ chức ghi 3/6/8 điểm; đề ở đây theo thông báo mới.)

Sinh de_fmo4_thu_1..4.json, de_fmo4_luyen_1..2.json và hoctap/skills/fmo4.json. Kho dạng câu: fmo4_cauhoi.py (đổi bộ số là ra câu mới).

    python baitap/make_de_fmo4.py
"""
import json
import pathlib

import fmo4_cauhoi as F
from fmo4_cauhoi import Q

BT = pathlib.Path(__file__).resolve().parent

DANG = {
    "f01": "1. Quy luật dãy số, dãy lặp lại", "f02": "2. Hình thứ mấy: đếm que diêm, đếm ô", "f03": "3. Quy luật hình: xoay, dịch chuyển",
    "f04": "4. Thứ trong tuần, ngày tháng", "f05": "5. Giờ phút: ca làm, tiết học, giờ nghỉ", "f06": "6. Tính ngược từ cuối",
    "f07": "7. Giả thiết tạm: hai loại đồ vật, câu đúng câu sai", "f08": "8. Suy luận: nói thật nói dối, chỗ ngồi",
    "f09": "9. Trung bình cộng và bài toán về tuổi", "f10": "10. Phép toán mới", "f11": "11. Dãy số cách đều, cộng trừ xen kẽ", "f12": "12. Chữ thay chữ số",
    "f13": "13. Tổng – tỉ: gấp mấy lần", "f14": "14. Thay thế: cân thăng bằng, hình thay số",
    "f15": "15. Chia hết: đếm số, tìm chữ số", "f16": "16. Đếm số, lập số theo điều kiện chữ số", "f17": "17. Bốc chắc chắn: nghĩ trường hợp xui nhất",
    "f18": "18. Chắc chắn có hai số có tổng hoặc hiệu cho trước",
    "f19": "19. Đếm hình", "f20": "20. Gấp giấy rồi cắt", "f21": "21. Chu vi, diện tích", "f22": "22. Khối lập phương, xúc xắc",
    "f23": "23. Đọc biểu đồ", "f24": "24. Toán thực tế: mua rẻ nhất, chia nhóm, trồng cây",
}

TIPS = {
    "title": "Trước khi làm: luật thi và chiến thuật 90 phút của đề FMO",
    "collapsed": True,
    "html": [
        "<div class='rule'><b>Đề Vòng Quốc tế FMO:</b> 90 phút, đề hoàn toàn bằng tiếng Anh. Khởi động 10 câu (mỗi câu 3 điểm), Tăng tốc 5 câu (5 điểm), Thử thách 5 câu (7 điểm): chọn A, B, C, D hoặc E. <mark>Sai hay bỏ trống 20 câu này đều không bị trừ điểm, nên câu nào cũng phải chọn một đáp án.</mark></div>",
        "<div class='rule'><b>Câu 21, Ngôi sao hi vọng:</b> con được chọn làm hoặc không. Đã chọn thì đúng được cộng 10 điểm, sai hoặc bỏ trống bị <b>trừ 10 điểm</b>. Không chọn thì không sao cả. Khi thi thật con chỉ nhận đề câu 21 sau khi giơ tay chọn, nên không được xem đề trước.</div>",
        "<div class='rule'><b>Chia thời gian:</b> Khởi động 35 phút, Tăng tốc 20 phút, Thử thách 25 phút, 10 phút cuối soát lại đủ 20 câu. Câu nào quá 4 phút chưa ra thì chọn tạm, đánh dấu, làm câu sau. Chỉ chọn Ngôi sao khi đã làm xong 20 câu và còn ít nhất 10 phút.</div>",
        "<table><tr><th>Từ trong đề</th><th>Nghĩa</th></tr>"
        "<tr><td>at least / at most</td><td>ít nhất / nhiều nhất</td></tr>"
        "<tr><td>to ensure, to make sure</td><td>để chắc chắn: nghĩ trường hợp xui nhất rồi cộng 1</td></tr>"
        "<tr><td>divisible by</td><td>chia hết cho</td></tr>"
        "<tr><td>perimeter / area</td><td>chu vi / diện tích</td></tr>"
        "<tr><td>identical</td><td>giống hệt nhau</td></tr>"
        "<tr><td>consecutive</td><td>liên tiếp, liền nhau</td></tr>"
        "<tr><td>except for the bottom</td><td>trừ mặt đáy</td></tr>"
        "<tr><td>None of the above</td><td>không có đáp án nào ở trên đúng</td></tr></table>",
    ],
}


def write_exam(eid, heading, subtitle, note, secs, vn):
    """secs: [(tên, nghĩa, điểm, phút, gợi ý, star, [câu])]; vn: hiện nghĩa tiếng Việt ngay dưới đề."""
    sections, smap, no, letters = [], {}, 1, ""
    for sid, (title, vi, pts, mins, hint, star, qs) in enumerate(secs, start=1):
        items = []
        for q in qs:
            txt = f"Q{no}. {q['en']}" + (f"\n({q['vi']})" if vn else "")
            sol = ["Nghĩa: " + q["vi"]] + q["sol"]
            if star:
                it = [txt + " Answer: {}", [str(q["ans"])], sol]
                if q["pic"]:
                    it += [None, q["pic"]]
            else:
                opts, good = F.options(q)
                assert opts.count(good) == 1 and len(set(opts)) == 5, opts
                letters += good[0] if good != "None of the above" else "E"
                if opts[-1] == "None of the above":
                    opts[-1] = "E) None of the above"
                    good = opts[-1] if good == "None of the above" else good
                it = [txt + " {}", [good], sol, opts, q["pic"] or ""]
            items.append(it)
            no += 1
        s = {"id": sid, "title": title, "vi": vi, "time": mins, "type": "fill", "pts": pts,
             "en": "Write the answer only (a number)." if star else "Choose the correct answer.", "viHint": hint, "wide": True, "items": items}
        if star:
            s["star"] = True
        sections.append(s)
        smap[str(sid)] = {"default": sorted({q["code"] for q in qs}), "items": {str(i): [q["code"]] for i, q in enumerate(qs)}}
    tips = dict(TIPS, html=[f"<div class='rule'>{note}</div>"] + TIPS["html"])
    exam = {"pageTitle": f"FMO 4 {eid} - An Chi", "heading": f"{heading} · An Chi", "subtitle": subtitle, "key": f"anchi_{eid}_v1", "minutes": 90, "grade": 4, "tips": tips, "sections": sections}
    (BT / f"de_{eid}.json").write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
    print(eid, "đáp án:", letters)
    return smap


def thu(no, qs):
    assert len(qs) == 21
    return write_exam(f"fmo4_thu_{no}", f"FMO 4 · Thi thử Vòng Quốc tế số {no}", "Giống đề thật: 20 câu trắc nghiệm và 1 câu Ngôi sao hi vọng · 90 phút · 100 điểm · đề tiếng Anh",
                      "<b>Đây là đề THI THỬ Vòng Quốc tế FMO</b>, đúng số câu, số điểm và thời gian của đề thật. Đề chỉ có tiếng Anh; con được dùng một quyển từ điển giấy như khi đi thi. Làm một mạch 90 phút, có giấy nháp, không dùng máy tính. Nộp bài xong sẽ có nghĩa tiếng Việt và cách giải từng câu.",
                      [("Warm-up", "Khởi động · câu 1 đến 10 · mỗi câu 3 điểm", 3, 35, "Mỗi câu khoảng 3 phút. Câu dễ nhưng hay mất điểm vì vội: đọc kỹ đề hỏi cái gì.", False, qs[:10]),
                       ("Speed-up", "Tăng tốc · câu 11 đến 15 · mỗi câu 5 điểm", 5, 20, "Mỗi câu khoảng 4 phút. Vẽ hình, viết các bước ra nháp.", False, qs[10:15]),
                       ("Challenge", "Thử thách · câu 16 đến 20 · mỗi câu 7 điểm", 7, 25, "Mỗi câu khoảng 5 phút. Chưa ra thì chọn tạm một đáp án, không bỏ trống.", False, qs[15:20]),
                       ("Star of hope", "Ngôi sao hi vọng · câu 21 · đúng cộng 10, sai trừ 10", 10, 10, "Chỉ chọn khi đã làm xong 20 câu và còn nhiều thời gian.", True, qs[20:])], False)


def luyen(no, ten, areas, note):
    qs = [q for _, _, g in areas for q in g]
    assert len(qs) == 20 and all(len(g) == 5 for _, _, g in areas)
    return write_exam(f"fmo4_luyen_{no}", f"FMO 4 · Đề luyện số {no}: {ten}", "20 câu theo dạng con hay sai · có nghĩa tiếng Việt · mỗi câu 5 điểm", note,
                      [(t, f"{v} (câu {i * 5 + 1} đến {i * 5 + 5})", 5, 20, "Làm xong mỗi câu thì thử lại. Câu sai thì mở cách giải và làm lại theo từng bước.", False, g) for i, (t, v, g) in enumerate(areas)], True)


# ------------------------------------------------------------------ bộ số dùng lại
COIN = ("A piggy bank has {n} coins. They are ${lo} coins and ${hi} coins, and their total value is ${total}. How many ${hi} coins are there?", "Lợn đất có {n} đồng xu loại {lo} đô la và {hi} đô la, tất cả {total} đô la. Có mấy đồng {hi} đô la?")
TICK = ("A cinema sells {n} tickets and gets ${total} in total. A child ticket costs ${lo} and an adult ticket costs ${hi}. How many child tickets are sold?", "Rạp phim bán {n} vé được {total} đô la. Vé trẻ em {lo} đô la, vé người lớn {hi} đô la. Bán được mấy vé trẻ em?")
SHOP = ("In a sale, every T-shirt costs ${lo} and every dress costs ${hi}. A shop sells {n} items and gets ${total}. How many dresses does it sell?", "Cửa hàng bán áo phông {lo} đô la một chiếc, váy {hi} đô la một chiếc. Bán {n} chiếc được {total} đô la. Bán được mấy chiếc váy?")
BOXK = ("There are {n} boxes. A small box weighs {lo} kg and a large box weighs {hi} kg. The total weight is {total} kg. How many small boxes are there?", "Có {n} hộp. Hộp nhỏ nặng {lo} kg, hộp to nặng {hi} kg. Tất cả nặng {total} kg. Có mấy hộp nhỏ?")

HOUSE = (6, 6, [[(0, 3), (3, 0), (6, 3)], [(1, 3), (5, 3), (5, 6), (1, 6)]], lambda a: ["Chia hình thành mái nhà (tam giác) và thân nhà (hình chữ nhật).", "Mái nhà: tam giác đáy 6 cm, cao 3 cm bằng một nửa hình chữ nhật 6 × 3: 18 : 2 = 9 cm².", "Thân nhà: 4 × 3 = 12 cm².", f"Tất cả: 9 + 12 = {a} cm²."], "a house", "một ngôi nhà")
BOAT = (7, 6, [[(0, 4), (7, 4), (6, 6), (1, 6)], [(3, 0), (3, 4), (6, 4)]], lambda a: ["Chia hình thành cánh buồm và thân thuyền.", "Cánh buồm: tam giác vuông bằng một nửa hình chữ nhật 3 × 4: 12 : 2 = 6 cm².", "Thân thuyền nằm trong hình chữ nhật 7 × 2 = 14 cm². Ở hai góc dưới thiếu hai tam giác, mỗi tam giác bằng một nửa hình chữ nhật 1 × 2, là 1 cm². Thân thuyền: 14 − 2 = 12 cm².", f"Tất cả: 6 + 12 = {a} cm²."], "a boat", "một chiếc thuyền")
ARROW = (7, 6, [[(0, 2), (4, 2), (4, 4), (0, 4)], [(4, 0), (7, 3), (4, 6)]], lambda a: ["Chia hình thành thân mũi tên và đầu mũi tên.", "Thân: hình chữ nhật 4 × 2 = 8 cm².", "Đầu: tam giác có cạnh đứng 6 cm, rộng 3 cm, bằng một nửa hình chữ nhật 6 × 3: 18 : 2 = 9 cm².", f"Tất cả: 8 + 9 = {a} cm²."], "an arrow", "một mũi tên")
FISH = (8, 4, [[(0, 2), (3, 0), (6, 2), (3, 4)], [(6, 2), (8, 0), (8, 4)]], lambda a: ["Chia hình thành thân cá và đuôi cá.", "Thân cá nằm vừa khít trong hình chữ nhật 6 × 4 và chiếm đúng một nửa: 24 : 2 = 12 cm².", "Đuôi cá: tam giác bằng một nửa hình chữ nhật 2 × 4: 8 : 2 = 4 cm².", f"Tất cả: 12 + 4 = {a} cm²."], "a fish", "một con cá")
TREE = (6, 6, [[(3, 0), (1, 2), (5, 2)], [(3, 2), (0, 5), (6, 5)], [(2, 5), (4, 5), (4, 6), (2, 6)]], lambda a: ["Chia cây thành 3 phần.", "Tán trên: một nửa hình chữ nhật 4 × 2: 8 : 2 = 4 cm².", "Tán dưới: một nửa hình chữ nhật 6 × 3: 18 : 2 = 9 cm².", "Thân cây: 2 × 1 = 2 cm².", f"Tất cả: 4 + 9 + 2 = {a} cm²."], "a tree", "một cái cây")

# đường cắt trên miếng giấy đã gấp: góc (0,0) là tâm tờ giấy
CUT_C = ((.45, 0), (0, .45))      # cắt góc tâm: 1 mảnh thoi ở giữa
CUT_O = ((1, .55), (.55, 1))      # cắt góc ngoài: 4 mảnh tam giác
CUT_R = ((.55, 0), (1, .45))      # cắt góc trên phải: 2 mảnh
CUT_D = ((0, .55), (.45, 1))      # cắt góc dưới trái: 2 mảnh
CC = "Góc trên bên trái là tâm giấy: cắt rời ra 1 mảnh ở giữa (bốn phần dính nhau)."
CO = "Góc dưới bên phải là 4 góc ngoài của tờ giấy, không dính nhau: được 4 mảnh."
CR = "Góc trên bên phải nằm trên chỗ gấp ngang: hai nửa trên dưới dính nhau, được 2 mảnh (một bên phải, một bên trái)."
CD = "Góc dưới bên trái nằm trên chỗ gấp dọc: hai nửa trái phải dính nhau, được 2 mảnh (một ở trên, một ở dưới)."

seat1 = ([f"{x}" for x in ("Amy", "Ben", "Carl", "Dan", "Emma", "Finn")],
         [("Going clockwise, Ben sits right after Amy.", "Theo chiều kim đồng hồ, Ben ngồi ngay sau Amy.", lambda p: (p["Ben"] - p["Amy"]) % 6 == 1),
          ("Carl sits opposite Amy.", "Carl ngồi đối diện Amy.", lambda p: (p["Carl"] - p["Amy"]) % 6 == 3),
          ("Dan sits between Carl and Emma.", "Dan ngồi giữa Carl và Emma.", lambda p: (p["Dan"] - p["Carl"]) % 6 in (1, 5) and (p["Dan"] - p["Emma"]) % 6 in (1, 5) and p["Carl"] != p["Emma"])], "Emma",
         ["Vẽ bàn tròn 6 ghế. Đặt Amy vào ghế số 1, rồi đi theo chiều kim đồng hồ là ghế 2, 3, 4, 5, 6.", "Ben ngay sau Amy: ghế 2. Carl đối diện Amy: ghế 4.", "Dan ngồi cạnh Carl nên ở ghế 3 hoặc ghế 5. Nếu Dan ở ghế 3 thì Emma phải ở ghế 2, nhưng ghế đó của Ben rồi. Vậy Dan ở ghế 5, Emma ở ghế 6.", "Ghế còn lại là ghế 3, của Finn. Đối diện ghế 6 là ghế 3: Finn."])
seat2 = (["Gary", "Hana", "Ivy", "Jack", "Kim", "Leo"],
         [("Hana sits opposite Gary.", "Hana ngồi đối diện Gary.", lambda p: (p["Hana"] - p["Gary"]) % 6 == 3),
          ("Going clockwise, Ivy sits right after Hana.", "Theo chiều kim đồng hồ, Ivy ngồi ngay sau Hana.", lambda p: (p["Ivy"] - p["Hana"]) % 6 == 1),
          ("Jack does not sit next to Gary.", "Jack không ngồi cạnh Gary.", lambda p: (p["Jack"] - p["Gary"]) % 6 not in (1, 5)),
          ("Kim sits next to Ivy.", "Kim ngồi cạnh Ivy.", lambda p: (p["Kim"] - p["Ivy"]) % 6 in (1, 5))], "Jack",
         ["Đặt Gary vào ghế 1, đi theo chiều kim đồng hồ. Hana đối diện: ghế 4. Ivy ngay sau Hana: ghế 5.", "Jack không cạnh Gary nên không ở ghế 2, ghế 6. Còn ghế 3: Jack ở ghế 3.", "Kim ngồi cạnh Ivy (ghế 5) nên Kim ở ghế 6. Leo ở ghế 2.", "Đối diện ghế 3 là ghế 6: Kim."])
liars = ({"Amy": ("Ben is lying.", "Ben nói dối.", lambda w: not w["Ben"]), "Ben": ("Amy is lying.", "Amy nói dối.", lambda w: not w["Amy"]),
          "Carl": ("Amy and Ben are both telling the truth.", "Amy và Ben đều nói thật.", lambda w: w["Amy"] and w["Ben"]), "Dan": ("Carl is lying.", "Carl nói dối.", lambda w: not w["Carl"]),
          "Emma": ("Dan is lying.", "Dan nói dối.", lambda w: not w["Dan"])},
         ["Nhìn Amy và Ben trước vì hai bạn nói về nhau. Nếu Amy nói thật thì Ben nói dối; nếu Amy nói dối thì Ben nói thật. Vậy hai bạn có đúng 1 người nói thật.", "Carl nói cả Amy và Ben đều nói thật: sai, nên Carl nói dối.", "Dan nói Carl nói dối: đúng, nên Dan nói thật.", "Emma nói Dan nói dối: sai, nên Emma nói dối.", "Số người nói thật: 1 người trong Amy và Ben, thêm Dan, là 2 người."])

nine = lambda s: (lambda a: [f"Số chia hết cho 9 khi tổng các chữ số chia hết cho 9.", f"Tổng các chữ số đã biết: {s}.", f"Cần thêm {a} để được {s + a}, là số chia hết cho 9. Chữ số thiếu là {a}."])
cards1 = lambda n: ["Số lớn hơn 5000 nên hàng nghìn là 5, 6 hoặc 8. Số chẵn nên hàng đơn vị là 2, 6 hoặc 8.", "Hàng nghìn là 5: hàng đơn vị có 3 cách (2, 6, 8), hai thẻ còn lại đổi chỗ 2 cách: 3 × 2 = 6 số.", "Hàng nghìn là 6: hàng đơn vị là 2 hoặc 8: 2 × 2 = 4 số.", "Hàng nghìn là 8: hàng đơn vị là 2 hoặc 6: 2 × 2 = 4 số.", f"Tất cả: 6 + 4 + 4 = {n} số.", "Dễ sai: nếu hàng nghìn đã dùng thẻ chẵn thì hàng đơn vị bớt đi một cách chọn."]
cards2 = lambda n: ["Số lớn hơn 4000 nên hàng nghìn là 4 hoặc 7 (thẻ 0 và 1 không được). Số chẵn nên hàng đơn vị là 0 hoặc 4.", "Hàng nghìn là 4: hàng đơn vị chỉ còn 0, hai thẻ còn lại đổi chỗ 2 cách: 2 số (4170 và 4710).", "Hàng nghìn là 7: hàng đơn vị là 0 hoặc 4: 2 × 2 = 4 số.", f"Tất cả: 2 + 4 = {n} số."]

# ------------------------------------------------------------------ bốn câu Ngôi sao
star1 = F.g_totals((7, 8, 9), 8, (30, 32, 33, 35), "stickers", "nhãn dán", ("Amy", "Ben", "Carl", "Dan"))
n_2f = sum(1 for p in __import__("itertools").product(range(5), repeat=3) if sum(x in (0, 4) for x in p) == 2)
star2 = Q("f22", "A big wooden cube of side 5 cm is painted red on all its 6 faces. Then it is cut into small cubes of side 1 cm. How many small cubes have exactly 2 red faces?",
          "Khối lập phương gỗ cạnh 5 cm được sơn đỏ cả 6 mặt, rồi cắt thành các khối nhỏ cạnh 1 cm. Có bao nhiêu khối nhỏ có đúng 2 mặt đỏ?", n_2f, [],
          ["Khối nhỏ có đúng 2 mặt đỏ nằm trên các cạnh của khối lớn, nhưng không nằm ở góc (ở góc có 3 mặt đỏ).", "Mỗi cạnh của khối lớn có 5 khối nhỏ. Bỏ 2 khối ở hai đầu (góc), còn 5 − 2 = 3 khối.", "Khối lập phương có 12 cạnh.", f"Số khối có đúng 2 mặt đỏ: 12 × 3 = {n_2f}.", "Dễ sai: quên bỏ các khối ở góc, hoặc nhớ nhầm hình lập phương có 8 cạnh (8 là số đỉnh)."])
pages = next(n for n in range(1, 2000) if sum(len(str(i)) for i in range(1, n + 1)) == 642)
star3 = Q("f16", "The pages of a book are numbered 1, 2, 3, ... Altogether, 642 digits are used to number all the pages. How many pages does the book have?", "Các trang sách đánh số 1, 2, 3... Đánh số hết quyển sách cần dùng tất cả 642 chữ số. Quyển sách có bao nhiêu trang?", pages, [],
          ["Trang 1 đến 9: 9 trang, mỗi trang 1 chữ số: 9 chữ số.", "Trang 10 đến 99: 90 trang, mỗi trang 2 chữ số: 180 chữ số.", "Còn lại cho các trang có 3 chữ số: 642 − 9 − 180 = 453 chữ số.", "Số trang có 3 chữ số: 453 : 3 = 151 trang.", f"Tất cả: 9 + 90 + 151 = {pages} trang.", "Dễ sai: quên cộng 99 trang đầu."])
star4 = F.g_totals((15, 20, 25), 20, (70, 75, 80, 90), "marbles", "viên bi", ("Gary", "Hana", "Ivy", "Jack"))

maps = {}
# ================================================================== THI THỬ 1
maps["fmo4_thu_1"] = thu(1, [
    F.g_avg3(24, 18, "Nina", "Ella", "Omar"), F.g_move(0, 1, 5, -1), F.g_count_mult(3, 4), F.g_sum_ratio(45, 3, 6, "lemon candies", "mint candies", "a bag", "kẹo chanh", "kẹo bạc hà"),
    F.g_letter("E", ["###", "#..", "###", "#..", "###"], 3), F.g_rate_day("Emma", "reading", "Wednesday", 15, 255, "pages"), F.g_grid_area(*HOUSE),
    F.g_bar_unit(["4A", "4B", "4C", "4D", "4E"], [6, 4, 9, 7, 5], 1, 3, 24, 2, "bottles", "vỏ chai"), F.g_crypt(["17AB", "C05", "2026"], 4510, None), F.g_queue(["Ann", "Bob", "Cam", "Dot", "Eli", "Fay", "Gus"], 60),
    F.g_op_sum((3, 6), (5, 8), 12, 24), F.g_fold([CUT_C, CUT_O], lambda n: [CC, CO, f"Phần còn lại ở giữa là 1 mảnh. Tất cả: 1 + 4 + 1 = {n} mảnh."]), F.g_coins(48, 159, 2, 5, COIN[0], "hi", COIN[1]), F.g_shapes(7, 0, 0), F.g_cutout(25, 18, 9, 7, 6),
    F.g_paint([[3, 2, 1], [1, 1, 0]], 2), F.g_less(2400), F.g_five_rects(3, (2, 3), None), F.g_pair_diff(2027, 30), F.g_match("grid", 20), star1])
# ================================================================== THI THỬ 2
maps["fmo4_thu_2"] = thu(2, [
    F.g_avg_month("Lan", 115320, "October", 31, "tháng 10"), F.g_move(2, -1, 6, 2), F.g_unit_gt(5), F.g_join(43, 5, 5), F.g_shift(4, 95, 25, 17 * 60 + 15), F.g_date(2027, 1, 14, 2027, 4, 2, "Grandma's birthday"),
    F.g_grid_area(*ARROW), F.g_bar_avg(["Mon", "Tue", "Wed", "Thu", "Fri"], [60, 45, 80, 50, 65], 3, 10, "visitors", "khách"), F.g_crypt(["2A7", "48B"], 750, None), F.g_boards(125, 4, (1, 3, 4)),
    F.g_op(2, 3, 4, 3, 2, 5), F.g_fold([CUT_R, CUT_O], lambda n: [CR, CO, f"Phần còn lại ở giữa là 1 mảnh. Tất cả: 2 + 4 + 1 = {n} mảnh."]), F.g_score(25, 4, 1, 70), F.g_balance(3, 2, 1, 6, 4), F.g_squares(4, 5),
    F.g_paint([[3, 3, 1], [2, 1, 1], [1, 0, 0]], 3), F.g_special("even"), F.g_notch(34, 22, 9, 12, 10), F.g_marbles({"red": 12, "blue": 16, "green": 9, "white": 11}, {"red": 5, "blue": 8}), F.g_match("stairs", 18), star2])
# ================================================================== THI THỬ 3
maps["fmo4_thu_3"] = thu(3, [
    F.g_avg_remove(6, 35, 31), F.g_move(4, 2, 1, 1), F.g_either(2, 4, 6), F.g_groups(34, 25, 5, 3), F.g_letter("H", ["#.#", "#.#", "###", "#.#", "#.#"], 4), F.g_rate_day("Minh", "practising the piano", "Tuesday", 40, 1080, "minutes", 18),
    F.g_grid_area(*FISH), F.g_bar_unit(["4A", "4B", "4C", "4D", "4E"], [5, 8, 3, 10, 6], 2, 1, 60, 3, "old books", "sách cũ"), F.g_two_seq(4, 7, 50, -5), F.g_truth(*liars),
    F.g_arith_sum(9, 6, 135), F.g_fold([CUT_D, CUT_R, CUT_C], lambda n: [CC, CR, CD, f"Phần còn lại là 1 mảnh (giống khung dính nhau). Tất cả: 1 + 2 + 2 + 1 = {n} mảnh."]), F.g_coins(60, 490, 6, 11, TICK[0], "lo", TICK[1]), F.g_backward([4, 3], 12, "cookies", ["Anna", "Ben"]), F.g_rect_dot(4, 5, 1, 2),
    F.g_paint([[4, 2, 1], [2, 1, 0]], 3), F.g_cards([2, 5, 6, 8], 5000, cards1), F.g_five_rects(2, (3, 4), None), F.g_pair_sum(90, 70), F.g_cross(13), star3])
# ================================================================== THI THỬ 4
maps["fmo4_thu_4"] = thu(4, [
    F.g_age(43, 3, 4, 3), F.g_move(7, -2, 3, 1), F.g_digit_diff(4, "odd"), F.g_trees(24, 5, 78), F.g_school(7, 40, 10, 4, 75, 8 * 60), F.g_diff_double(6, 3, 6),
    F.g_grid_area(*BOAT), F.g_bar_avg(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], [120, 90, 150, 60, 130, 110], 4, 20, "ice creams", "que kem"), F.g_crypt(["3A6", "B58", "47"], 651, None), F.g_rate(5, 8, 18, 55),
    F.g_shapes2(9, 5), F.g_fold([CUT_R, CUT_D, CUT_O], lambda n: [CR, CD, CO, f"Phần còn lại ở giữa là 1 mảnh. Tất cả: 2 + 2 + 4 + 1 = {n} mảnh."]), F.g_coins(120, 1785, 13, 18, SHOP[0], "hi", SHOP[1]), F.g_seat(*seat1), F.g_split_square(5, 6),
    F.g_paint([[3, 2, 2], [2, 2, 1], [1, 1, 0]], 2), F.g_less(3200), F.g_cheap(650, 80, 3, 150, 5, "napkins", "khăn giấy"), F.g_pair_diff(700, 45), F.g_match("tri", 20, none="true"), star4])
# ================================================================== LUYỆN 1: hình
maps["fmo4_luyen_1"] = luyen(1, "hình, gấp giấy, khối lập phương", [
    ("Patterns", "Quy luật hình", [F.g_move(6, 1, 2, 2), F.g_match("rowdiag", 24), F.g_cross(9), F.g_match("grid", 12), F.g_boards(203, 5, (2, 3))]),
    ("Folding and cutting", "Gấp giấy rồi cắt", [F.g_fold([CUT_O], lambda n: [CO, f"Phần còn lại là 1 mảnh. Tất cả: 4 + 1 = {n} mảnh."]), F.g_fold([((.5, 0), (.5, 1))], lambda n: ["Đường cắt thẳng từ chỗ gấp ngang xuống mép dưới. Mở ra thành hai đường dọc cắt suốt tờ giấy.", f"Hai đường dọc chia tờ giấy thành {n} dải: một dải ở giữa, hai dải hai bên."]),
                                                      F.g_fold([CUT_C, CUT_R], lambda n: [CC, CR, f"Phần còn lại là 1 mảnh. Tất cả: 1 + 2 + 1 = {n} mảnh."]), F.g_fold([((.5, 0), (.5, 1)), ((0, .5), (1, .5))], lambda n: ["Đường dọc mở ra thành hai đường dọc, đường ngang mở ra thành hai đường ngang.", f"Hai đường dọc chia thành 3 cột, hai đường ngang chia thành 3 hàng: 3 × 3 = {n} mảnh."]),
                                                      F.g_fold([CUT_C, CUT_D, CUT_O], lambda n: [CC, CD, CO, f"Phần còn lại là 1 mảnh. Tất cả: 1 + 2 + 4 + 1 = {n} mảnh."])]),
    ("Cubes and counting", "Khối lập phương, đếm hình", [F.g_paint([[2, 1], [1, 0]], 1), F.g_fill_box([[3, 2, 1], [2, 1, 1]]), F.g_dice(4, 5), F.g_squares(3, 6), F.g_fan(5, 2)]),
    ("Perimeter and area", "Chu vi, diện tích", [F.g_letter("T", ["###", ".#.", ".#.", ".#."], 5), F.g_grid_area(*TREE), F.g_split_square(4, 7), F.g_notch(28, 15, 6, 9, 8), F.g_five_rects(4, (2, 3), None)])],
    "<b>Đề luyện theo dạng:</b> các dạng hình mà con hay sai ở đề FMO trên CodeMath: quy luật hình, gấp giấy rồi cắt, sơn khối lập phương, chu vi. Có nghĩa tiếng Việt dưới mỗi câu. Không cần làm một mạch, mỗi lần làm một phần 5 câu cũng được.")
# ================================================================== LUYỆN 2: số, ngày giờ, chắc chắn
maps["fmo4_luyen_2"] = luyen(2, "chia hết, ngày giờ, bốc chắc chắn", [
    ("Divisibility and digits", "Chia hết, đếm số", [F.g_count_mult(3, 7), F.g_either(3, 6, 8), F.g_missing_digit("72", "41", 9, nine(14)), F.g_digit_diff(5, "even"), F.g_cards([0, 1, 4, 7], 4000, cards2)]),
    ("Dates and time", "Ngày tháng, giờ phút", [F.g_rate_day("Nam", "doing Maths exercises", "Saturday", 6, 198, "exercises"), F.g_date(2026, 12, 25, 2027, 3, 8, "Women's Day"), F.g_shift(5, 70, 20, 16 * 60 + 30), F.g_school(6, 45, 15, 3, 60, 7 * 60 + 45), F.g_rate_day("Ella", "swimming", "Friday", 25, 750, "minutes")]),
    ("To be sure", "Bốc chắc chắn: trường hợp xui nhất", [F.g_same({"red": 9, "blue": 12, "yellow": 7, "black": 3}, 5), F.g_marbles({"red": 10, "blue": 14, "yellow": 8}, {"red": 3, "yellow": 4}), F.g_pair_diff(100, 8), F.g_pair_sum(50, 40), F.g_same({"red": 20, "green": 20, "white": 20}, 8)]),
    ("Sequences and word problems", "Dãy số, toán có lời văn", [F.g_arith_sum(7, 4, 99), F.g_alt(80), F.g_coins(36, 172, 3, 7, BOXK[0], "lo", BOXK[1]), F.g_seat(*seat2), F.g_books(128, 4, 3, 9, 7)])],
    "<b>Đề luyện theo dạng:</b> các dạng con còn sai nhiều ở đề BBB và FMO: chia hết, dãy số cách đều, thứ trong tuần, \"at least ... to ensure\". Có nghĩa tiếng Việt dưới mỗi câu. Có thể làm từng phần 5 câu.")

# ------------------------------------------------------------------ bảng kỹ năng
sk = {"defs": {k: {"name": v, "doc": v} for k, v in DANG.items()}, "map": maps}
used = {s for m in maps.values() for sec in m.values() for v in sec["items"].values() for s in v}
assert used == set(DANG), set(DANG) ^ used
(BT.parent / "hoctap" / "skills" / "fmo4.json").write_text(json.dumps(sk, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", len(maps), "đề FMO 4, dùng đủ", len(used), "dạng")
