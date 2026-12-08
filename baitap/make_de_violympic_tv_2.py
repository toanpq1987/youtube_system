# -*- coding: utf-8 -*-
"""Đề Violympic Tiếng Việt lớp 4 số 2 (file "TV 4 ngay 8.12.26.docx", ngày 08/12/2026).

    python baitap/make_de_violympic_tv_2.py   -> baitap/de_violympic_tv_2.json

File Word là 30 ảnh chụp màn hình, gồm 29 câu (24 câu + 5 câu hỏi bài đọc); file thiếu 1 câu của đề 30 câu.
Câu bài đọc "Ngôi nhà trong cỏ" có 5 câu hỏi nhỏ. Làm theo kiểu Violympic: từng câu một.
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình), ('multi' | 'drag')].
"""
import json
import pathlib
import re

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_tv_2.json"
SEP = " | "


def img(name):
    return f'<img src="content/violympic_tv/img/{name}.jpg" alt="">'


def mc(q, opts, right, steps, pic=None):
    assert right in opts, (q, right)
    return [q + " {}", [right], steps, opts, pic or ""]


def multi(q, opts, rights, steps):
    assert all(r in opts for r in rights), q
    return [q + " {}", [SEP.join(o for o in opts if o in rights)], steps, opts, "", "multi"]


def drag(q, tiles, answer, steps, pic=None):
    """Câu kéo thả: q có các ô [[1]], [[2]]...; answer là danh sách thẻ đúng theo thứ tự ô."""
    n = len(re.findall(r"\[\[\d+\]\]", q))
    assert n == len(answer) and all(a in tiles for a in answer), q
    return [q + " {}", [SEP.join(answer)], steps, tiles, pic or "", "drag"]


def fill(q, ans, steps, pic=None):
    return [q + "\nĐáp án: {}", ans, steps, None, pic or ""]


TAM_CAM = ["Qua bao lần chết đi sống lại, Tấm vẫn kiên cường vươn lên và cuối cùng giành lại hạnh phúc cho mình.",
           "Câu chuyện kể về hành trình của cô Tấm hiền lành, chăm chỉ nhưng luôn bị mẹ con Cám hãm hại.",
           "Chính sự đấu tranh không ngừng nghỉ ấy đã thể hiện rõ ước mơ ngàn đời của nhân dân ta: ở hiền gặp lành, người tốt dù trải qua gian truân vẫn được đền đáp xứng đáng.",
           "Nhờ đó, truyện không chỉ là một câu chuyện giải trí mà còn là bài học quý giá về lòng kiên trì và niềm tin vào công lí."]
SON_TINH = ["Hằng năm, Thủy Tinh vẫn dâng nước đánh Sơn Tinh nhưng đều thất bại.",
            "Vua Hùng đưa ra điều kiện: ai mang lễ vật đến trước thì được rước Mị Nương về.",
            "Thủy Tinh đến sau, tức giận dâng nước đánh Sơn Tinh.",
            "Sơn Tinh và Thủy Tinh cùng đến cầu hôn.",
            "Sơn Tinh đến trước và cưới được Mị Nương.",
            "Vua Hùng tổ chức kén rể cho Mị Nương.",
            "Sơn Tinh chống trả quyết liệt và giành chiến thắng."]
THANH_NGU = ["Sau chuyến tham quan bảo tàng, Minh được học hỏi thêm nhiều điều, đúng là đi một ngày đàng, học một sàng khôn.",
             "Một mình bạn Nam đã đồng tâm hiệp lực dọn dẹp sạch sẽ cả lớp học.",
             "Vì luôn suy nghĩ kĩ trước khi làm nên Nam thường bị các bạn chê là \"nhắm mắt làm liều\".",
             "Bố nhắc Minh nên chọn bạn tốt vì gần mực thì đen, gần đèn thì sáng."]

S1 = [
    drag("Câu 1. Kéo từ chỉ mức độ màu sắc phù hợp vào ô trống để hoàn thành đoạn văn.\n"
         "Cơn giông bất ngờ kéo đến, những đám mây [[1]] nhanh chóng che kín bầu trời. Mặt ao vốn trong xanh bỗng trở nên [[2]] "
         "dưới bóng mây. Chú chó có bộ lông [[3]] vội chạy theo chủ vào nhà trú mưa.",
         ["đen sẫm", "đen kịt", "đen mượt"], ["đen kịt", "đen sẫm", "đen mượt"],
         ["Mây giông dày, tối đen kín cả bầu trời: \"đen kịt\".",
          "Mặt ao bị bóng mây che nên tối màu lại: \"đen sẫm\" (đen đậm).",
          "Bộ lông chó óng, mềm: \"đen mượt\"."],
         img("giong")),
    fill("Câu 2. Cho các từ: đang, đã, sẽ. Điền từ phù hợp nhất vào chỗ trống để hoàn thành câu sau:\n"
         "Sáng mai, cả lớp em ___ mang theo bình tưới cây và dụng cụ làm vườn để cùng nhau chăm sóc bồn hoa trước lớp.",
         ["sẽ"],
         ["\"Sáng mai\" là thời gian chưa tới, việc mang bình tưới cây chưa xảy ra.",
          "\"Sẽ\" chỉ việc sắp xảy ra trong tương lai, nên điền \"sẽ\"."],
         img("vuon")),
    multi("Câu 3. Chọn những câu văn dùng thành ngữ hoặc tục ngữ ĐÚNG ngữ cảnh.", THANH_NGU, [THANH_NGU[0], THANH_NGU[3]],
          ["\"Đi một ngày đàng, học một sàng khôn\": đi đây đi đó thì học được nhiều điều. Minh đi bảo tàng, học thêm nhiều điều → đúng.",
           "\"Đồng tâm hiệp lực\" là nhiều người cùng chung sức. \"Một mình\" Nam thì không thể đồng tâm hiệp lực → sai.",
           "\"Nhắm mắt làm liều\" là làm bừa, không suy nghĩ. Nam luôn suy nghĩ kĩ thì không thể bị chê như vậy → sai.",
           "\"Gần mực thì đen, gần đèn thì sáng\": chơi với bạn tốt thì mình tốt lên → đúng.",
           "Vậy chọn 2 câu: câu của Minh đi bảo tàng và câu bố nhắc Minh chọn bạn."]),
    drag("Câu 4. Từ câu chủ đề sau, em hãy sắp xếp các câu văn thành đoạn văn nêu ý kiến.\n"
         "\"Tấm Cám\" là một trong những truyện cổ tích em yêu thích nhất.\n[[1]]\n[[2]]\n[[3]]\n[[4]]",
         TAM_CAM, [TAM_CAM[1], TAM_CAM[0], TAM_CAM[2], TAM_CAM[3]],
         ["Sau câu chủ đề, giới thiệu truyện kể về ai: \"Câu chuyện kể về hành trình của cô Tấm...\".",
          "Tiếp theo kể Tấm đã vượt qua thế nào: \"Qua bao lần chết đi sống lại...\".",
          "Rồi nêu ý nghĩa: \"Chính sự đấu tranh không ngừng nghỉ ấy...\" (chữ \"ấy\" nhắc lại câu ngay trước).",
          "Cuối cùng là kết luận: \"Nhờ đó, truyện không chỉ...\" (chữ \"Nhờ đó\" dùng để kết)."]),
    drag("Câu 5. Khi viết bài văn kể lại câu chuyện \"Sơn Tinh, Thủy Tinh\", Sơn đã liệt kê được các sự việc chính nhưng chưa sắp xếp "
         "đúng trình tự diễn ra trong truyện. Em hãy giúp Sơn sắp xếp lại các sự việc chính theo đúng trình tự.\n"
         "[[1]]\n[[2]]\n[[3]]\n[[4]]\n[[5]]\n[[6]]\n[[7]]",
         SON_TINH, [SON_TINH[5], SON_TINH[3], SON_TINH[1], SON_TINH[4], SON_TINH[2], SON_TINH[6], SON_TINH[0]],
         ["Truyện bắt đầu: Vua Hùng tổ chức kén rể cho Mị Nương → Sơn Tinh và Thủy Tinh cùng đến cầu hôn.",
          "Vua Hùng ra điều kiện ai mang lễ vật đến trước thì được rước Mị Nương → Sơn Tinh đến trước và cưới được Mị Nương.",
          "Thủy Tinh đến sau, tức giận dâng nước → Sơn Tinh chống trả và thắng.",
          "Kết thúc: hằng năm Thủy Tinh vẫn dâng nước đánh Sơn Tinh nhưng đều thua (giải thích lũ lụt hằng năm)."],
         img("son")),
    mc("Câu 6. Tính từ nào dưới đây miêu tả màu đỏ tươi, rực sáng và nổi bật, thường dùng để chỉ màu của hoa phượng hoặc ngọn lửa?",
       ["đo đỏ", "đỏ ối", "đỏ au", "đỏ rực"], "đỏ rực",
       ["\"Đỏ rực\" là đỏ tươi và sáng rực lên, như hoa phượng nở rộ hay ngọn lửa.",
        "\"Đo đỏ\" là hơi đỏ (nhạt). \"Đỏ au\" là đỏ tươi tự nhiên, thường nói về má, da. \"Đỏ ối\" là đỏ chín, thường nói về quả chín hoặc ráng chiều."]),
    mc("Câu 7. Câu \"Trong rạp chiếu phim vắng vẻ, chị Liên vừa ôm hộp bỏng ngô vừa run lên trước cảnh phim kinh dị.\" có bao nhiêu tính từ?",
       ["5 từ", "4 từ", "3 từ", "2 từ"], "2 từ",
       ["Tính từ chỉ đặc điểm: \"vắng vẻ\" (rạp chiếu phim vắng vẻ), \"kinh dị\" (cảnh phim kinh dị).",
        "\"Ôm\", \"run\" là động từ (hoạt động). \"Rạp chiếu phim\", \"hộp\", \"bỏng ngô\", \"cảnh phim\" là danh từ.",
        "Vậy có 2 tính từ."],
       img("rap")),
    mc("Câu 8. Đoạn trích sau có hình ảnh nhân hóa không?\n"
       "\"Em mơ làm gió mát\nXua bao nỗi nhọc nhằn\nBác nông dân cày ruộng\nChú công nhân chuyên cần.\"",
       ["Không", "Có"], "Có",
       ["Nhân hóa là gán cho vật đặc điểm, hoạt động hoặc tình cảm của người.",
        "Sự vật được nhân hóa là \"gió mát\". Từ thể hiện là động từ \"xua\" trong câu \"Xua bao nỗi nhọc nhằn\".",
        "Gió thật chỉ thổi cho mát. Ở đây gió lại biết \"xua\" đi nỗi mệt nhọc của bác nông dân, chú công nhân, giống như một người biết quan tâm, chia sẻ.",
        "Vì vậy đoạn thơ CÓ hình ảnh nhân hóa. Nhân hóa làm ngọn gió sinh động, gần gũi và cho thấy bạn nhỏ yêu thương người lao động.",
        "Chú ý: \"bác nông dân\", \"chú công nhân\" là người thật, nên không phải là nhân hóa. Phải tìm VẬT được tả như người."]),
    mc("Câu 9. Chọn nhận xét đúng về từ \"dò\" trong khổ thơ sau:\n"
       "\"Thuyền ta lái gió với buồm trăng\nLướt giữa mây cao với biển bằng,\nRa đậu dặm xa dò bụng biển,\nDàn đan thế trận lưới vây giăng.\" (Huy Cận)",
       ["Là từ được dùng để so sánh \"thuyền\" với \"biển\".", "Từ trên là động từ.", "Từ trên là tính từ.", "Từ trên là danh từ."],
       "Từ trên là động từ.",
       ["\"Dò\" là tìm hiểu, thăm dò (thuyền dò tìm nơi có cá trong lòng biển). Đó là một hoạt động.",
        "Từ chỉ hoạt động là động từ.",
        "Câu thơ không có từ so sánh (như, tựa, là...), nên \"dò\" không dùng để so sánh."]),
    mc("Câu 10. Chọn tính từ phù hợp nhất với chỗ trống trong câu sau:\nNhờ có đôi chân _____ và sức khỏe bền bỉ, Minh chạy nhanh như gió.",
       ["nhỏ nhắn", "cao", "thô kệch", "dài"], "dài",
       ["Câu nói Minh chạy nhanh nhờ đôi chân, nên cần đặc điểm giúp chạy nhanh.",
        "Ta nói \"đôi chân dài\" (sải chân dài, chạy nhanh). Không nói \"đôi chân cao\".",
        "\"Nhỏ nhắn\", \"thô kệch\" không giúp chạy nhanh. Chọn \"dài\"."],
       img("chay")),
]

S2 = [
    mc("Câu 11. Từ nào không thuộc nhóm từ loại với các từ còn lại?", ["niềm vui", "ngăn nắp", "niềm nở", "thanh lịch"], "niềm vui",
       ["\"Ngăn nắp\", \"niềm nở\", \"thanh lịch\" là tính từ (chỉ đặc điểm, tính nết): thêm được \"rất\" phía trước.",
        "\"Niềm vui\" là danh từ (chữ \"niềm\" đứng trước biến nó thành tên một sự vật). Không nói \"rất niềm vui\".",
        "Chú ý: \"niềm nở\" là tính từ (vui vẻ, đón tiếp nhiệt tình), dù cũng bắt đầu bằng chữ \"niềm\"."]),
    mc("Câu 12. Chọn câu có hình ảnh nhân hóa.",
       ["Những anh cào cào giương kiếm tập võ.", "Chiều nay, cơn giông ập tới bất ngờ, những đám mây đen kịt che kín bầu trời.",
        "Chó là loài vật trung thành, thường giữ nhà và chơi với trẻ nhỏ.", "Mặt ao vốn trong xanh bỗng đen sẫm dưới bóng mây."],
       "Những anh cào cào giương kiếm tập võ.",
       ["Cào cào được gọi là \"anh\" (từ chỉ người) và \"tập võ\" là hoạt động của người.",
        "Ba câu còn lại tả đặc điểm thật của sự vật, không có nhân hóa."]),
    mc("Câu 13. Cho các từ: nấu, rửa, thái, thơm ngon, gọn gàng, bày biện, sạch sẽ, thưởng thức.\nCó tất cả bao nhiêu tính từ?",
       ["5 từ", "4 từ", "3 từ", "2 từ"], "3 từ",
       ["Tính từ (chỉ đặc điểm, tính chất): thơm ngon, gọn gàng, sạch sẽ. Có 3 từ.",
        "Động từ (chỉ hoạt động): nấu, rửa, thái, bày biện, thưởng thức."]),
    drag("Câu 14. Kéo từ ngữ viết hoa đúng vào chỗ trống để hoàn thành tên cơ quan, tổ chức sau:\nTập đoàn Công nghiệp – [[1]]",
         ["Năng lượng Quốc gia Việt Nam", "năng lượng quốc gia Việt Nam", "Năng lượng quốc gia Việt Nam"], ["Năng lượng Quốc gia Việt Nam"],
         ["Tên cơ quan, tổ chức viết hoa chữ cái đầu của mỗi bộ phận tạo thành tên.",
          "Các bộ phận: Tập đoàn / Công nghiệp / Năng lượng / Quốc gia / Việt Nam.",
          "Vì vậy viết \"Năng lượng\" (hoa chữ N), \"Quốc gia\" (hoa chữ Q), \"Việt Nam\" (hoa cả hai)."]),
    drag("Câu 15. Hãy kéo thả để sắp xếp các chữ cái sau thành từ chỉ cảm xúc.\n[[1]][[2]][[3]][[4]][[5]][[6]][[7]]",
         ["V", "g", "n", "ừ", "u", "m", "i"], ["V", "u", "i", "m", "ừ", "n", "g"],
         ["Chữ \"V\" viết hoa nên đứng đầu. Ghép V + u + i = \"Vui\".",
          "Còn lại m + ừ + n + g = \"mừng\". Từ chỉ cảm xúc là \"Vui mừng\"."]),
    mc("Câu 16. Tính từ nào dưới đây miêu tả màu xanh đậm, đều và trải rộng, thường dùng để chỉ màu của cây cối hoặc đồng cỏ?",
       ["xanh rì", "xanh non", "xanh biếc", "xanh xao"], "xanh rì",
       ["\"Xanh rì\" là xanh đậm và đều khắp, ví dụ: cỏ mọc xanh rì.",
        "\"Xanh non\" là xanh nhạt của lá non. \"Xanh biếc\" là xanh trong, thường nói về nước, bầu trời. \"Xanh xao\" là da người ốm, nhợt nhạt."]),
    mc("Câu 17. Những động từ có trong khổ thơ sau là:\n\"Tre, trúc nổi nhạc sáo\nKhe suối gảy nhạc đàn\nCây rủ nhau thay áo\nKhoác bao màu tươi non.\" (Vương Trọng)",
       ["nổi, gảy, nhạc đàn, rủ, thay, khoác", "nổi, gảy, rủ nhau, khoác, bao", "nổi, gảy, rủ, thay, khoác", "nổi, gảy, rủ, thay, tươi"],
       "nổi, gảy, rủ, thay, khoác",
       ["Tìm từ chỉ hoạt động: tre trúc \"nổi\" (nhạc), khe suối \"gảy\" (đàn), cây \"rủ\" nhau, \"thay\" áo, \"khoác\" màu.",
        "\"Nhạc đàn\" là danh từ, \"tươi\" là tính từ, \"bao\" không phải động từ.",
        "Vậy các động từ là: nổi, gảy, rủ, thay, khoác."]),
    drag("Câu 18. Câu tục ngữ \"Cả bè hơn cây nứa.\" nói về truyền thống quý báu của dân tộc Việt Nam. "
         "Hãy kéo thả để sắp xếp các chữ cái sau thành tên gọi truyền thống ấy.\n[[1]][[2]][[3]][[4]][[5]][[6]][[7]]",
         ["k", "ế", "o", "à", "đ", "t", "n"], ["đ", "o", "à", "n", "k", "ế", "t"],
         ["\"Cả bè hơn cây nứa\": nhiều cây nứa buộc lại thành bè thì vững hơn một cây nứa. Nhiều người cùng nhau thì mạnh hơn một người.",
          "Truyền thống đó là \"đoàn kết\": đ + o + à + n = \"đoàn\", k + ế + t = \"kết\"."]),
    mc("Câu 19. Tất cả động từ có trong khổ thơ sau là:\n\"Bên thềm gió mát,\nBé nặn đồ chơi.\nMèo nằm vẫy đuôi,\nTròn xoe đôi mắt.\" (Nguyễn Ngọc Ký)",
       ["thềm, nặn, nằm", "nặn, nằm, vẫy", "thềm, mát, nặn, nằm, vẫy", "bên, nặn, nằm, vẫy, tròn xoe"], "nặn, nằm, vẫy",
       ["Hoạt động trong khổ thơ: bé \"nặn\" đồ chơi, mèo \"nằm\", \"vẫy\" đuôi.",
        "\"Thềm\" là danh từ. \"Mát\", \"tròn xoe\" là tính từ. \"Bên\" chỉ vị trí.",
        "Vậy các động từ là: nặn, nằm, vẫy."]),
    drag("Câu 20. Kéo từ chỉ mức độ màu sắc phù hợp vào ô trống để hoàn thành đoạn văn.\n"
         "Chiều nay, khi mặt trời lặn, chân trời phía Tây [[1]]. Bầu trời chiếu xuống mặt sông, khiến dòng sông cũng ánh lên một màu [[2]] dịu dàng.",
         ["đỏ hồng", "đỏ rực"], ["đỏ rực", "đỏ hồng"],
         ["Chân trời lúc hoàng hôn sáng rực lên: \"đỏ rực\".",
          "Dòng sông chỉ ánh lên màu nhẹ, \"dịu dàng\": \"đỏ hồng\" (đỏ nhạt, pha hồng)."],
         img("hoanghon")),
]

PASSAGE = [
    "Ngôi nhà trong cỏ",
    "Sáng sớm, cào cào và nhái bén đang tập nhảy xa thì chợt một tràng \"re re re\" vang lên. Hai bạn nghển đầu nghe:",
    "– Hay quá, ai hát đó?",
    "Chuồn chuồn vừa bay đến, đậu trên nhánh cỏ may, đôi cánh mỏng run nhè nhẹ khi điệu nhạc vút cao:",
    "– Có phải cào cào hát không? Hay nhái bén?",
    "Cào cào lắc đầu, nhái bén cũng xua tay:",
    "– Tớ à? Tớ hát thì ai nghe?",
    "Thế là cào cào, nhái bén, chuồn chuồn rủ nhau đi tìm tiếng hát.",
    "Dưới lớp cỏ xanh rì, mặt đất đen ẩm ướt, dế than đang xây nhà. Chốc chốc cậu dừng lại, cất tiếng hát say sưa. "
    "Khi dứt bài hát, dế than giật mình nghe thấy một tràng pháo tay lộp bộp. Cào cào từ trên nhánh cỏ nhảy xuống:",
    "– Tớ là cào cào. Tiếng hát của bạn hay quá!",
    "Chuồn chuồn khẽ đập đôi cánh:",
    "– Tớ là chuồn chuồn. Bạn thật là một tài năng âm nhạc.",
    "Dế than ngượng ngùng:",
    "– Ôi, tớ chỉ là thợ đào đất thôi. Tớ là dế than.",
    "Nhái bén mừng rỡ:",
    "– A, từ nay tớ có thêm một láng giềng hát hay, làm giỏi là dế than. Để chúng tớ giúp bạn dựng nhà.",
    "Cào cào, nhái bén, chuồn chuồn cùng xúm vào giúp dế than. Chỉ chốc lát, ngôi nhà xinh xắn bằng đất đã được xây xong "
    "dưới ô nấm giữa vùng cỏ xanh tươi.",
    "(Theo Lý Lan)",
]

S3 = [
    mc("Câu 21. Tiếng hát mà các bạn nghe thấy là của ai?", ["Nhái bén", "Chuồn chuồn", "Cào cào", "Dế than"], "Dế than",
       ["Bài đọc kể: \"dế than đang xây nhà. Chốc chốc cậu dừng lại, cất tiếng hát say sưa\".",
        "Cào cào, nhái bén đều nói không phải mình hát. Vậy người hát là dế than."]),
    mc("Câu 22. Trong câu chuyện, dế than có những \"vẻ đẹp\" riêng nào?",
       ["Vừa có tài năng âm nhạc (hát hay), vừa chăm chỉ lao động (đào đất, xây nhà).",
        "Vừa chăm chỉ lao động (đào đất, xây nhà), vừa nhanh nhẹn, giỏi di chuyển trong tự nhiên.",
        "Vừa có tài năng âm nhạc (hát hay), vừa có tài lãnh đạo, biết tổ chức và phân công công việc cho các bạn."],
       "Vừa có tài năng âm nhạc (hát hay), vừa chăm chỉ lao động (đào đất, xây nhà).",
       ["Các bạn khen dế than \"hát hay\", là \"tài năng âm nhạc\".",
        "Dế than lại đang \"xây nhà\", là \"thợ đào đất\": chăm chỉ lao động.",
        "Bài không nói dế than nhanh nhẹn hay biết lãnh đạo."]),
    mc("Câu 23. Lời đáp \"Ôi, tớ chỉ là thợ đào đất thôi\" cho thấy dế than là người như thế nào?",
       ["Dế than rụt rè, chỉ muốn luyện tập để giọng hát hay hơn.",
        "Dế than khiêm tốn, không khoe khoang về tài ca hát của mình.",
        "Dế than sợ rằng nếu nhận mình hát hay, các bạn sẽ ghen tị và không muốn kết bạn nữa.",
        "Dế than cho rằng ca hát không phải là tài năng đáng quý, chỉ có lao động chân tay như đào đất mới đáng được coi trọng."],
       "Dế than khiêm tốn, không khoe khoang về tài ca hát của mình.",
       ["Được khen hát hay, dế than \"ngượng ngùng\" và chỉ nhận mình là thợ đào đất.",
        "Không nhận lời khen, không khoe tài: đó là khiêm tốn."]),
    mc("Câu 24. Vì sao nhái bén gọi dế than là người \"hát hay, làm giỏi\"?",
       ["Vì dế than vừa có tài ca hát vừa chăm chỉ xây nhà.", "Vì dế than đã xây nhà giúp tất cả các con vật.",
        "Vì dế than có thể làm mọi việc giỏi hơn các bạn.", "Vì dế than thường xuyên biểu diễn cho khu rừng."],
       "Vì dế than vừa có tài ca hát vừa chăm chỉ xây nhà.",
       ["\"Hát hay\": dế than hát say sưa, các bạn vỗ tay khen.",
        "\"Làm giỏi\": dế than đang tự xây nhà, là thợ đào đất.",
        "Bài không nói dế than xây nhà cho các con vật khác, mà các bạn giúp dế than dựng nhà."]),
    mc("Câu 25. Qua câu chuyện, em hiểu \"mỗi người một vẻ\" được thể hiện như thế nào giữa các nhân vật (cào cào, nhái bén, chuồn chuồn, dế than)?",
       ["Mỗi nhân vật có một khả năng và nét đáng quý riêng: dế than hát hay, làm giỏi; cào cào và chuồn chuồn biết trân trọng tài năng; nhái bén thân thiện, nhiệt tình giúp đỡ bạn.",
        "\"Mỗi người một vẻ\" trong câu chuyện có nghĩa là mỗi nhân vật sống độc lập, tự lo cho bản thân mình mà không cần quan tâm hay giúp đỡ lẫn nhau.",
        "Mỗi nhân vật đều có tài năng như nhau, chỉ khác nhau ở hình dáng bên ngoài; chính sự khác biệt về hình dáng đã giúp các bạn dễ dàng nhận ra nhau trong khu vườn."],
       "Mỗi nhân vật có một khả năng và nét đáng quý riêng: dế than hát hay, làm giỏi; cào cào và chuồn chuồn biết trân trọng tài năng; nhái bén thân thiện, nhiệt tình giúp đỡ bạn.",
       ["\"Mỗi người một vẻ\" là mỗi người có một nét hay riêng.",
        "Trong bài: dế than hát hay, làm giỏi; cào cào, chuồn chuồn khen ngợi tài năng của bạn; nhái bén rủ mọi người giúp dế than dựng nhà.",
        "Các bạn còn giúp đỡ nhau, nên đáp án \"sống độc lập, không giúp đỡ\" là sai."]),
]

S4 = [
    mc("Câu 26. Từ \"tá\" trong câu sau thuộc nhóm từ loại nào?\nBố mua cho Lan một tá lọ màu mới.",
       ["Tính từ", "Động từ", "Danh từ"], "Danh từ",
       ["\"Tá\" là một đơn vị đếm: một tá = 12 cái.",
        "Từ chỉ đơn vị (cái, con, chiếc, tá, chục...) thuộc nhóm danh từ."],
       img("lan_ve")),
    mc("Câu 27. Chọn đáp án chứa từ không hợp nghĩa trong câu và từ thay thế phù hợp.\nHè năm nay, bố mẹ đưa em đi thăm tổ quốc Cam-pu-chia.",
       ["tổ quốc → quê hương", "tổ quốc → đất nước", "thăm → đi chơi", "đưa em đi → dẫn em đi"], "tổ quốc → đất nước",
       ["\"Tổ quốc\" là đất nước của chính mình (Tổ quốc Việt Nam). Cam-pu-chia không phải Tổ quốc của em.",
        "Khi nói về nước khác, ta dùng \"đất nước\": đi thăm đất nước Cam-pu-chia.",
        "\"Quê hương\" là nơi mình sinh ra, cũng không hợp."],
       img("campuchia")),
    fill("Câu 28. Điền vào ô trống từ được dùng để nhân hóa sự vật theo cách dùng từ ngữ chỉ hoạt động, đặc điểm của người để kể, tả về vật trong câu sau:\n"
         "Mới sáng qua, bụi hồng còn e ấp như cô thiếu nữ, vậy mà sáng nay, nó đã nở bung.",
         ["e ấp"],
         ["\"E ấp\" là dáng vẻ ngại ngùng, rụt rè của người con gái.",
          "Câu dùng \"e ấp\" để tả bụi hồng còn đang khép nụ, như một cô gái. Đó là từ nhân hóa.",
          "\"Nở bung\" là hoạt động thật của hoa, không phải nhân hóa."],
         img("hoahong")),
    drag("Câu 29. Kéo câu tục ngữ hoặc thành ngữ phù hợp với chỗ trống để hoàn thành câu sau:\n"
         "Dù gia đình còn khó khăn, Bình vẫn sống ngay thẳng vì ghi nhớ lời dạy [[1]].",
         ["gần mực thì đen, gần đèn thì sáng", "có công mài sắt, có ngày nên kim", "đói cho sạch, rách cho thơm", "há miệng chờ sung"],
         ["đói cho sạch, rách cho thơm"],
         ["\"Đói cho sạch, rách cho thơm\": dù nghèo khó vẫn phải sống trong sạch, ngay thẳng.",
          "Câu nói Bình nhà khó khăn nhưng vẫn sống ngay thẳng → hợp với câu này.",
          "\"Có công mài sắt\" nói về kiên trì; \"há miệng chờ sung\" nói về lười biếng; \"gần mực thì đen\" nói về chọn bạn."]),
]


def sec(i, title, vi, items, pts=10, passage=None):
    s = {"id": i, "title": title, "vi": vi, "time": 8, "type": "fill", "pts": pts,
         "en": "Câu có ô lựa chọn: bấm vào ô đúng. Câu kéo thả: kéo thẻ vào ô trống. Câu có ô gõ: gõ từ, nhớ gõ đủ dấu.",
         "viHint": "Đọc kỹ chữ KHÔNG, ĐÚNG trong đề. Câu chọn nhiều đáp án phải chọn đủ hết các ô đúng.",
         "wide": True, "items": items}
    if passage:
        s["passage"] = passage
    return s


exam = {
    "pageTitle": "Violympic Tieng Viet lop 4 - De so 2 - An Chi",
    "heading": "Violympic Tiếng Việt lớp 4 · Đề số 2 (08/12/2026) · An Chi",
    "subtitle": "Đề thật để tham khảo · 29 câu (câu 21-25 hỏi về bài đọc) · 30 phút",
    "key": "anchi_violympic_tv_2_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đề từ file \"TV 4 ngay 8.12.26\". File gốc có 29 câu, mỗi câu 10 điểm (thiếu 1 câu của đề 30 câu). "
        "Câu 21-25 là 5 câu hỏi về bài đọc \"Ngôi nhà trong cỏ\".</div>",
        "<div class='rule'>Câu kéo thả: kéo thẻ vào ô trống, hoặc chạm vào thẻ rồi chạm vào ô; chạm vào thẻ đã đặt để lấy ra. "
        "Câu chọn nhiều đáp án: phải chọn đủ tất cả ô đúng và không chọn ô sai thì mới được điểm.</div>",
        "<div class='rule'><b>Mẹo:</b> Từ chỉ đơn vị (tá, chục, cái, con) là danh từ. \"Niềm vui\" là danh từ nhưng \"niềm nở\" là tính từ. "
        "\"Tổ quốc\" chỉ dùng cho đất nước của mình. Sắp xếp sự việc: tìm câu mở đầu, rồi tìm chữ nối như \"ấy\", \"nhờ đó\", \"hằng năm\".</div>",
    ]},
    "sections": [
        sec(1, "Màu sắc, sắp xếp đoạn văn, từ loại", "Câu 1-10", S1),
        sec(2, "Từ loại, nhân hóa, viết hoa, ghép chữ", "Câu 11-20", S2),
        sec(3, "Đọc hiểu: Ngôi nhà trong cỏ", "Câu 21-25 (5 câu hỏi về bài đọc)", S3, pts=10, passage=PASSAGE),
        sec(4, "Từ loại, dùng từ, tục ngữ", "Câu 26-29", S4),
    ],
}

OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, sum(len(s["items"]) for s in exam["sections"]), "lượt trả lời")
