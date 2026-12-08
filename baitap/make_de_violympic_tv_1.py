# -*- coding: utf-8 -*-
"""Đề Violympic Tiếng Việt lớp 4, Vòng cấp Trường (đề thật vòng trước, từ file "Lớp 4 - F1. Môn Tiếng Việt.docx").

    python baitap/make_de_violympic_tv_1.py   -> baitap/de_violympic_tv_1.json

File Word là 30 ảnh chụp màn hình, gồm 26 câu (thiếu 4 câu của đề 30 câu).
Câu 21 là bài đọc "Những chiếc áo ấm" có 5 câu hỏi nhỏ.
Làm theo kiểu Violympic: từng câu một (mode "oneByOne").
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình), ('multi' nếu chọn nhiều ô)].
Câu chọn nhiều ô: đáp án là các ô đúng nối bằng " | " theo thứ tự trong danh sách lựa chọn.
Câu kéo thả: phần tử thứ 6 = 'drag', đề có ô [[1]], [[2]]..., đáp án là thẻ đúng của từng ô nối bằng " | ".
"""
import json
import re
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_tv_1.json"
SEP = " | "


def img(name):
    return f'<img src="content/violympic_tv/img/{name}.jpg" alt="">'


def mc(q, opts, right, steps, pic=None):
    assert right in opts, (q, right)
    return [q + " {}", [right], steps, opts, pic or ""]


def multi(q, opts, rights, steps):
    assert all(r in opts for r in rights), q
    ans = SEP.join(o for o in opts if o in rights)
    return [q + " {}", [ans], steps, opts, "", "multi"]


def drag(q, tiles, answer, steps, pic=None):
    """Câu kéo thả: q có các ô [[1]], [[2]]...; answer là danh sách thẻ đúng theo thứ tự ô."""
    n = len(re.findall(r"\[\[\d+\]\]", q))
    assert n == len(answer) and all(a in tiles for a in answer), q
    return [q + " {}", [SEP.join(answer)], steps, tiles, pic or "", "drag"]


def fill(q, ans, steps, pic=None):
    return [q + "\nĐáp án: {}", ans, steps, None, pic or ""]


S1 = [
    mc("Câu 1. Tính từ nào dưới đây miêu tả màu vàng tươi, có ánh sáng bóng, thường dùng để chỉ màu của lúa chín hoặc tơ lụa?",
       ["vàng khè", "vàng úa", "vàng vọt", "vàng óng"], "vàng óng",
       ["\"Vàng óng\" là vàng tươi và bóng đẹp, ví dụ: lúa chín vàng óng, tơ lụa vàng óng.",
        "\"Vàng khè\" là vàng xỉn, trông bẩn. \"Vàng úa\" là vàng của lá sắp héo. \"Vàng vọt\" là vàng nhợt, trông yếu ớt.",
        "Chỉ có \"vàng óng\" vừa tươi vừa có ánh bóng."]),
    drag("Câu 2. Kéo từ ngữ viết hoa đúng vào chỗ trống để hoàn thành tên cơ quan, tổ chức sau:\nNhà xuất bản [[1]]",
         ["Giáo dục Việt Nam", "giáo dục Việt Nam", "Giáo Dục Việt Nam"], ["Giáo dục Việt Nam"],
         ["Quy tắc: tên cơ quan, tổ chức viết hoa chữ cái đầu của mỗi bộ phận tạo thành tên.",
          "\"Nhà xuất bản Giáo dục Việt Nam\" có các bộ phận: Nhà xuất bản / Giáo dục / Việt Nam.",
          "Bộ phận \"Giáo dục\" chỉ viết hoa chữ G, không viết hoa chữ d. \"Việt Nam\" là tên riêng nên viết hoa cả hai chữ."]),
    multi("Câu 3. Chọn tất cả nhận xét đúng về từ \"nhớ\" trong đoạn thơ sau:\n"
          "\"Con sóng dưới lòng sâu\nCon sóng trên mặt nước\nÔi con sóng nhớ bờ\nNgày đêm không ngủ được\" (Xuân Quỳnh)",
          ["Là từ được dùng để nhân hóa sự vật \"sóng\".", "Là tính từ.", "Là động từ.", "Là từ được dùng để nhân hóa sự vật \"bờ\"."],
          ["Là từ được dùng để nhân hóa sự vật \"sóng\".", "Là động từ."],
          ["\"Nhớ\" là hoạt động của suy nghĩ, tình cảm, nên \"nhớ\" là động từ (không phải tính từ).",
           "Ai nhớ? Con sóng nhớ. \"Nhớ\" vốn là việc của con người, ở đây gán cho con sóng, nên \"nhớ\" nhân hóa con sóng.",
           "\"Bờ\" là cái được nhớ tới, bờ không làm việc gì như người, nên không phải \"bờ\" được nhân hóa.",
           "Vậy chọn 2 ô: nhân hóa sự vật \"sóng\" và là động từ."]),
    drag("Câu 4. Kéo từ ngữ phù hợp vào ô trống để hoàn thành câu có hình ảnh nhân hóa.\nMột dải mây mỏng [[1]]",
       ["thong thả dạo chơi giữa bầu trời xanh", "như dải lụa mềm", "ở phía chân trời xa", "lững lờ trôi trên bầu trời cao"],
       ["thong thả dạo chơi giữa bầu trời xanh"],
       ["Nhân hóa là gán cho vật hoạt động, tính nết của con người.",
        "\"Dạo chơi\" là việc con người làm, nên \"mây thong thả dạo chơi\" là nhân hóa.",
        "\"Như dải lụa mềm\" là so sánh (có từ \"như\"). \"Ở phía chân trời xa\" chỉ nơi chốn. \"Lững lờ trôi\" là hoạt động bình thường của mây."],
       img("may")),
    mc("Câu 5. Cho các từ: chăm chỉ, quét, lau, sạch sẽ, sắp xếp, trang trí, gọn gàng, tưới.\nCó tất cả bao nhiêu động từ?",
       ["6", "4", "7", "5"], "5",
       ["Động từ là từ chỉ hoạt động, trạng thái. Tính từ là từ chỉ đặc điểm, tính chất.",
        "Động từ: quét, lau, sắp xếp, trang trí, tưới (5 từ).",
        "Tính từ: chăm chỉ, sạch sẽ, gọn gàng (3 từ).",
        "Mẹo: thêm \"hãy\" phía trước. \"Hãy quét\", \"hãy tưới\" là hoạt động; \"rất sạch sẽ\", \"rất gọn gàng\" là đặc điểm."]),
    multi("Câu 6. Cho ba ngôi sao chứa từ ngữ: (1) năng nổ, (2) củ năng, (3) kĩ năng.\nNhững nhận xét nào dưới đây KHÔNG đúng?",
          ["Ngôi sao (1) chứa tính từ.", "Ngôi sao (2) chứa động từ.", "Ngôi sao (3) chứa động từ.", "Ngôi sao (2) chứa danh từ."],
          ["Ngôi sao (2) chứa động từ.", "Ngôi sao (3) chứa động từ."],
          ["\"Năng nổ\" là tính từ (chỉ tính nết hăng hái), nên nhận xét (1) đúng.",
           "\"Củ năng\" là tên một loại củ, là danh từ. Nhận xét \"(2) chứa danh từ\" đúng, nhận xét \"(2) chứa động từ\" sai.",
           "\"Kĩ năng\" là danh từ (khả năng làm được một việc), không phải động từ, nên nhận xét \"(3) chứa động từ\" sai.",
           "Đề hỏi nhận xét KHÔNG đúng, nên chọn 2 ô: (2) chứa động từ và (3) chứa động từ."]),
    mc("Câu 7. Tính từ được sử dụng để nhân hóa sự vật trong câu \"Những chiếc lá tinh nghịch đang nhảy múa theo làn gió xuân.\" là:",
       ["làn", "nhảy múa", "tinh nghịch", "không có tính từ được sử dụng để nhân hóa sự vật"], "tinh nghịch",
       ["\"Tinh nghịch\" chỉ tính nết của trẻ con, là tính từ. Gán cho chiếc lá nên là nhân hóa.",
        "\"Nhảy múa\" cũng nhân hóa nhưng là động từ, không phải tính từ.",
        "\"Làn\" (làn gió) không phải tính từ."],
       img("la")),
    mc("Câu 8. Chọn câu có hình ảnh nhân hóa.",
       ["Bánh ngọt của em rất thơm.", "Mặt trời nấp sau bụi tre.", "Bầu trời trong xanh, cao vút.", "Cây cà phê sai trĩu quả."],
       "Mặt trời nấp sau bụi tre.",
       ["\"Nấp\" là hoạt động của người (trốn đi cho người khác không thấy).",
        "Mặt trời được tả như đang chơi trốn tìm, nên đây là nhân hóa.",
        "Ba câu còn lại chỉ tả đặc điểm thật của sự vật."]),
    mc("Câu 9. Cho các từ: dịu dàng, hát, múa, xinh xắn, biểu diễn, vỗ tay, vui vẻ, chào hỏi.\nCó tất cả bao nhiêu tính từ?",
       ["4", "5", "3", "2"], "3",
       ["Tính từ (chỉ đặc điểm, tính chất): dịu dàng, xinh xắn, vui vẻ. Có 3 từ.",
        "Động từ (chỉ hoạt động): hát, múa, biểu diễn, vỗ tay, chào hỏi."]),
    drag("Câu 10. Kéo từ ngữ viết hoa đúng vào chỗ trống để hoàn thành tên cơ quan, tổ chức sau:\nỦy ban Trung ương [[1]]",
       ["Mặt trận tổ quốc Việt Nam", "mặt trận Tổ quốc Việt Nam", "Mặt trận Tổ quốc Việt Nam"], ["Mặt trận Tổ quốc Việt Nam"],
       ["Viết hoa chữ cái đầu của mỗi bộ phận tạo thành tên: Mặt trận / Tổ quốc / Việt Nam.",
        "Vì vậy viết \"Mặt trận\" (hoa chữ M), \"Tổ quốc\" (hoa chữ T), \"Việt Nam\" (hoa cả hai).",
        "Tên đầy đủ: Ủy ban Trung ương Mặt trận Tổ quốc Việt Nam."]),
]

DOAN_VE_SINH = ("Giữ gìn vệ sinh trường lớp là trách nhiệm của mỗi học sinh chúng em. Mỗi buổi sáng, chúng em đến sớm để cùng nhau "
                "quét dọn lớp, lau bàn ghế trước giờ vào học. Trong giờ ra chơi, chúng em nhắc nhở nhau không vứt rác bừa bãi ra sân "
                "trường mà phải bỏ vào thùng rác. Sau mỗi buổi học, các bạn trực nhật còn quét lớp, kê lại bàn ghế ngay ngắn để chuẩn bị "
                "cho buổi học hôm sau. Nhờ mọi người cùng có ý thức giữ gìn, lớp học và sân trường lúc nào cũng sạch đẹp, thoáng mát. "
                "Em cảm thấy rất vui và tự hào khi được góp một phần nhỏ vào việc giữ gìn ngôi trường thân yêu của mình.")

S2 = [
    mc("Câu 11. Chọn câu chủ đề của đoạn văn sau:\n" + DOAN_VE_SINH,
       ["Mỗi buổi sáng, chúng em đến sớm để cùng nhau quét dọn lớp, lau bàn ghế trước giờ vào học.",
        "Giữ gìn vệ sinh trường lớp là trách nhiệm của mỗi học sinh chúng em.",
        "Em cảm thấy rất vui và tự hào khi được góp một phần nhỏ vào việc giữ gìn ngôi trường thân yêu của mình.",
        "Nhờ mọi người cùng có ý thức giữ gìn, lớp học và sân trường lúc nào cũng sạch đẹp, thoáng mát."],
       "Giữ gìn vệ sinh trường lớp là trách nhiệm của mỗi học sinh chúng em.",
       ["Câu chủ đề nêu ý chính của cả đoạn, thường đứng ở đầu đoạn.",
        "Các câu sau đều kể việc làm để giữ vệ sinh trường lớp, nên ý chính là: giữ gìn vệ sinh trường lớp là trách nhiệm của học sinh.",
        "Các câu còn lại chỉ là một việc nhỏ hoặc cảm xúc, không bao quát cả đoạn."],
       img("donlop")),
    mc("Câu 12. Chọn đáp án chứa từ không hợp nghĩa trong câu và từ thay thế phù hợp.\nLan luôn tự ti giơ tay phát biểu ý kiến trước lớp.",
       ["tự ti → kiêu hãnh", "tự ti → tự tin", "phát biểu → kể chuyện", "giơ tay → đưa tay"], "tự ti → tự tin",
       ["\"Tự ti\" là nghĩ mình kém, ngại, không dám làm. Người tự ti thì không hay giơ tay phát biểu.",
        "Bạn Lan luôn giơ tay phát biểu, vậy bạn \"tự tin\" (tin vào bản thân).",
        "\"Kiêu hãnh\" là tự hào, có khi coi thường người khác, không hợp ở đây."],
       img("lan")),
    mc("Câu 13. Chọn đáp án chứa từ không hợp nghĩa trong câu và từ thay thế phù hợp.\nBuổi lễ khai giảng diễn ra trong không khí vô cùng nghiêm trọng.",
       ["nghiêm trọng → nghiêm khắc", "diễn ra → trôi qua", "nghiêm trọng → trang trọng", "khai giảng → khai mạc"],
       "nghiêm trọng → trang trọng",
       ["\"Nghiêm trọng\" dùng cho việc xấu, nguy hiểm (ví dụ: tai nạn nghiêm trọng). Dùng cho buổi lễ là sai.",
        "\"Trang trọng\" là long trọng, lịch sự, hợp với buổi lễ khai giảng.",
        "\"Nghiêm khắc\" dùng cho người (thầy cô nghiêm khắc), không dùng cho không khí buổi lễ."]),
    drag("Câu 14. Kéo thả để sắp xếp các chữ cái sau thành từ ngữ tả vẻ đẹp của thiên nhiên.\n[[1]][[2]][[3]][[4]][[5]][[6]]",
         ["n", "ĩ", "h", "ù", "v", "g"], ["h", "ù", "n", "g", "v", "ĩ"],
         ["Có chữ \"ù\" và \"ĩ\". Ghép h + ù + n + g = \"hùng\", còn lại v + ĩ = \"vĩ\".",
          "Từ \"hùng vĩ\" tả cảnh thiên nhiên to lớn, đẹp, ví dụ: núi non hùng vĩ."]),
    mc("Câu 15. Linh viết câu chủ đề như sau: \"Giữ gìn vệ sinh trường lớp là trách nhiệm của mỗi học sinh chúng em.\"\n"
       "Câu chủ đề trên cho biết đoạn văn viết về vấn đề gì?",
       ["Trách nhiệm tham gia những hoạt động ngoại khóa của học sinh trong trường.",
        "Vai trò của bác lao công trong trường học.",
        "Trách nhiệm và hành động phải làm để giữ gìn vệ sinh trường lớp của mỗi học sinh.",
        "Vẻ đẹp của lớp học, trường học sau khi được học sinh dọn dẹp."],
       "Trách nhiệm và hành động phải làm để giữ gìn vệ sinh trường lớp của mỗi học sinh.",
       ["Câu chủ đề nói tới \"giữ gìn vệ sinh trường lớp\" và \"trách nhiệm của mỗi học sinh\".",
        "Đáp án đúng phải có cả hai ý đó: trách nhiệm của học sinh và việc giữ vệ sinh trường lớp.",
        "Các đáp án khác nói sang chuyện khác (ngoại khóa, bác lao công, vẻ đẹp của lớp)."]),
    drag("Câu 16. Cho câu chủ đề sau:\nTập thể dục hằng ngày giúp em khỏe mạnh hơn. [[1]] [[2]] [[3]]\n"
         "Em hãy sắp xếp những câu văn phù hợp để hoàn thành đoạn văn.",
         ["Trong lúc tập, em chú ý hít thở đều và vận động vừa sức.",
          "Nhờ vận động thường xuyên, cơ thể em trở nên khỏe khoắn và tinh thần cũng vui vẻ hơn.",
          "Mỗi buổi sáng, em thường chạy bộ và thực hiện một vài động tác khởi động."],
         ["Mỗi buổi sáng, em thường chạy bộ và thực hiện một vài động tác khởi động.",
          "Trong lúc tập, em chú ý hít thở đều và vận động vừa sức.",
          "Nhờ vận động thường xuyên, cơ thể em trở nên khỏe khoắn và tinh thần cũng vui vẻ hơn."],
         ["Sau câu chủ đề, kể việc làm trước: em tập gì, lúc nào → \"Mỗi buổi sáng, em thường chạy bộ...\".",
          "Tiếp theo là cách tập → \"Trong lúc tập, em chú ý hít thở đều...\".",
          "Cuối cùng là kết quả → \"Nhờ vận động thường xuyên...\"."]),
    drag("Câu 17. Câu tục ngữ \"Uống nước nhớ nguồn\" nói về truyền thống quý báu của dân tộc Việt Nam. "
         "Hãy sắp xếp các chữ cái sau thành tên gọi truyền thống ấy.\n[[1]][[2]][[3]][[4]][[5]][[6]]",
         ["i", "b", "ế", "n", "t", "ơ"], ["b", "i", "ế", "t", "ơ", "n"],
         ["\"Uống nước nhớ nguồn\" nghĩa là khi hưởng thành quả thì phải nhớ ơn người làm ra nó.",
          "Ghép b + i + ế + t = \"biết\", ơ + n = \"ơn\". Truyền thống đó là \"biết ơn\"."]),
    mc("Câu 18. Tất cả động từ có trong khổ thơ sau là:\n"
       "\"Công dẫn đầu đội múa\nKhướu lĩnh xướng dàn ca\nKì nhông diễn ảo thuật\nThay đổi hoài màu da.\" (Vương Trọng)",
       ["dẫn, lĩnh xướng, diễn, ảo thuật, thay đổi", "dẫn, lĩnh xướng, diễn, thay đổi",
        "dẫn, khướu, lĩnh xướng, diễn, thay đổi", "dẫn đầu, lĩnh xướng, diễn, thay đổi, hoài"],
       "dẫn, lĩnh xướng, diễn, thay đổi",
       ["Tìm từ chỉ hoạt động của từng con vật: công \"dẫn\" (đầu đội múa), khướu \"lĩnh xướng\", kì nhông \"diễn\", \"thay đổi\" màu da.",
        "\"Khướu\" là tên con chim (danh từ). \"Ảo thuật\" ở đây là tên trò diễn (danh từ). \"Hoài\" chỉ sự lặp lại mãi, không phải động từ.",
        "Vậy các động từ là: dẫn, lĩnh xướng, diễn, thay đổi."]),
    fill("Câu 19. Điền từ được dùng để nhân hóa sự vật theo cách trò chuyện, xưng hô với vật, hiện tượng tự nhiên như với người trong khổ thơ sau:\n"
         "\"Trăng ơi... từ đâu đến?\nTrăng đi khắp mọi miền\nTrăng ơi có nơi nào\nSáng hơn đất nước em...\" (Trần Đăng Khoa)",
         ["ơi"],
         ["Khi gọi người, ta nói \"Mẹ ơi\", \"Bạn ơi\". Bạn nhỏ gọi \"Trăng ơi\" như gọi một người bạn.",
          "Từ dùng để trò chuyện, xưng hô với trăng là \"ơi\"."]),
    mc("Câu 20. Những từ ngữ dùng để nhân hóa sự vật theo cách gọi vật, hiện tượng tự nhiên bằng những từ ngữ chỉ người là:\n"
       "\"Này chú gà nâu\nCãi nhau gì thế\nNày chị vịt bầu\nChớ gào ầm ĩ\" (Quang Huy)",
       ["cãi nhau, chớ", "chú, cãi nhau, chị, chớ", "chú, chị, gào", "chú, chị"], "chú, chị",
       ["Từ ngữ chỉ người dùng để gọi: \"chú\" (chú gà nâu), \"chị\" (chị vịt bầu).",
        "\"Cãi nhau\" là hoạt động (nhân hóa theo cách khác: tả vật bằng hoạt động của người), không phải từ gọi.",
        "Đề chỉ hỏi cách gọi vật bằng từ chỉ người, nên đáp án là: chú, chị."]),
]

PASSAGE = [
    "Những chiếc áo ấm",
    "Mùa đông, thỏ quấn tấm vải lên người cho đỡ rét thì gió thổi tấm vải bay xuống ao. Nhím giúp thỏ khều tấm vải vào bờ và nói:",
    "– Phải may thành áo mới được.",
    "Nhím xù lông, rút một chiếc kim định khâu áo cho thỏ, nhưng không có chỉ. Hai bạn đi tìm chị tằm, xin một ít tơ làm chỉ. "
    "Chị tằm đồng ý ngay. Có chỉ, có kim, nhưng phải tìm người cắt vải. Thấy bọ ngựa vung kiếm cắt cỏ, nhím nói:",
    "– Anh giúp chúng tôi cắt vải may áo. Mọi người cần áo ấm.",
    "Bọ ngựa đồng ý, vung kiếm cắt vải, nhím ngăn:",
    "– Phải cắt đúng theo kích thước.",
    "Tất cả lại đi tìm người biết kẻ đường vạch trên vải. Lúc qua vườn chuối, nhím trông thấy ốc sên bò trên lá, cứ mỗi quãng, "
    "ốc sên lại để lại phía sau một đường vạch. Nhím nói:",
    "– Chúng tôi cần anh kẻ đường vạch để may áo ấm cho mọi người.",
    "Ốc sên nhận lời, bò lên tấm vải, vạch những đường rất rõ. Bây giờ chỉ còn thiếu người luồn kim giỏi. "
    "Tất cả lại đi tìm chim ổ dộc có biệt tài khâu vá.",
    "Xưởng may áo ấm được dựng lên. Thỏ trải vải. Ốc sên kẻ đường vạch. Bọ ngựa cắt vải theo vạch. Tằm xe chỉ. "
    "Nhím chấp vải, dùi lỗ. Đôi chim ổ dộc luồn kim, may áo...",
    "Mùa đông năm ấy, trong rừng ai cũng có áo ấm để mặc.",
    "(Theo Võ Quảng)",
]

S3 = [
    mc("Câu 21a. Nhân vật nào là người khởi xướng việc may áo ấm cho muôn loài trong câu chuyện?",
       ["Bọ ngựa", "Tằm", "Nhím", "Thỏ"], "Nhím",
       ["\"Khởi xướng\" là người nghĩ ra và rủ mọi người cùng làm.",
        "Trong bài, nhím nói \"Phải may thành áo mới được\" rồi đi tìm tằm, bọ ngựa, ốc sên, chim ổ dộc. Vậy người khởi xướng là nhím."]),
    mc("Câu 21b. Chọn từ ngữ phù hợp điền vào chỗ trống: \"Qua bài đọc, ta có thể thấy rằng mỗi nhân vật đều có ... riêng. "
       "Tuy khả năng của mỗi bạn khác nhau nhưng ai cũng tài năng và đóng góp cho công việc chung.\"",
       ["ngoại hình", "số phận", "thế mạnh"], "thế mạnh",
       ["Mỗi bạn giỏi một việc: tằm có tơ, bọ ngựa có kiếm cắt, ốc sên kẻ vạch, chim ổ dộc khâu vá.",
        "Điều riêng mà mỗi bạn làm giỏi gọi là \"thế mạnh\"."]),
    mc("Câu 21c. Sự khác biệt về khả năng giữa các nhân vật đã giúp ích như thế nào trong việc may những chiếc áo ấm?",
       ["Sự khác biệt không có vai trò gì quan trọng, vì việc may áo ấm chủ yếu do một mình nhím thực hiện.",
        "Sự khác biệt giúp mỗi nhân vật đảm nhận đúng phần việc phù hợp với khả năng của mình, nhờ đó công việc chung được hoàn thành.",
        "Sự khác biệt khiến các nhân vật khó hợp tác với nhau, phải mất nhiều thời gian mới hoàn thành công việc.",
        "Sự khác biệt khiến mỗi nhân vật chỉ quan tâm đến lợi ích riêng, không nghĩ đến công việc chung."],
       "Sự khác biệt giúp mỗi nhân vật đảm nhận đúng phần việc phù hợp với khả năng của mình, nhờ đó công việc chung được hoàn thành.",
       ["Đoạn cuối: thỏ trải vải, ốc sên kẻ vạch, bọ ngựa cắt, tằm xe chỉ, nhím dùi lỗ, chim ổ dộc may. Mỗi bạn một việc hợp với mình.",
        "Nhờ vậy cả rừng có áo ấm. Chọn đáp án nói mỗi bạn làm đúng phần việc hợp khả năng."]),
    mc("Câu 21d. Nếu chỉ có một mình nhím, liệu chiếc áo ấm có thể hoàn thành được không? Vì sao?",
       ["Có, vì nhím là người đa tài, có khả năng làm được nhiều việc cùng một lúc.",
        "Không, vì nhím tuy có đủ dụng cụ nhưng lại chưa biết cách thực hiện bất cứ công đoạn nào của việc may áo.",
        "Có, vì nhím là người khởi xướng và điều phối may vá, sự tham gia của các nhân vật khác chỉ mang tính hỗ trợ, đẩy nhanh tiến độ công việc.",
        "Không, vì nhím chỉ có lông (gai) làm kim may vá và khả năng chấp vải, dùi lỗ; nhím không làm được các công đoạn còn lại."],
       "Không, vì nhím chỉ có lông (gai) làm kim may vá và khả năng chấp vải, dùi lỗ; nhím không làm được các công đoạn còn lại.",
       ["Nhím có kim nhưng không có chỉ, phải nhờ tằm. Nhím không cắt vải, không kẻ vạch, không luồn kim giỏi.",
        "Nhím chỉ làm được việc chấp vải, dùi lỗ. Vậy một mình nhím không may xong áo.",
        "Đáp án \"nhím chưa biết làm công đoạn nào\" sai, vì nhím vẫn chấp vải, dùi lỗ được."]),
    mc("Câu 21e. Từ câu chuyện, em rút ra bài học gì cho bản thân?",
       ["Cần cố gắng rèn luyện thật nhiều kỹ năng để có thể tự mình làm được mọi việc, không phụ thuộc vào ai.",
        "Nên để người giỏi nhất đảm nhận phần việc quan trọng nhất, những người còn lại chỉ cần hỗ trợ.",
        "Cần biết trân trọng khả năng riêng của bản thân và người khác, chủ động hợp tác để cùng nhau hoàn thành công việc chung.",
        "Muốn thành công thì phải tự mình làm hết mọi việc, không nên nhờ ai giúp đỡ."],
       "Cần biết trân trọng khả năng riêng của bản thân và người khác, chủ động hợp tác để cùng nhau hoàn thành công việc chung.",
       ["Câu chuyện cho thấy mỗi bạn một tài, cùng hợp tác thì làm được việc lớn.",
        "Bài học: trân trọng khả năng của mình và của bạn, biết hợp tác."]),
]

S4 = [
    multi("Câu 22. Chọn tất cả câu văn dùng thành ngữ hoặc tục ngữ KHÔNG đúng ngữ cảnh.",
          ["Vì muốn tiết kiệm tiền, Nam thường đứng núi này trông núi nọ.",
           "Thấy bạn gặp khó khăn, Minh sẵn lòng giúp đỡ vì nhớ lời mẹ dạy: lá lành đùm lá rách.",
           "Lan luôn giữ lời hứa vì em biết đi một ngày đàng, học một sàng khôn.",
           "Dù các bài toán đố rất khó, Hà vẫn kiên trì suy nghĩ vì tin rằng thua keo này, bày keo khác."],
          ["Vì muốn tiết kiệm tiền, Nam thường đứng núi này trông núi nọ.",
           "Lan luôn giữ lời hứa vì em biết đi một ngày đàng, học một sàng khôn."],
          ["\"Đứng núi này trông núi nọ\" là không bằng lòng cái mình có, luôn mong cái khác. Không liên quan đến tiết kiệm tiền → dùng sai.",
           "\"Lá lành đùm lá rách\" là giúp đỡ người khó khăn → dùng đúng.",
           "\"Đi một ngày đàng, học một sàng khôn\" là đi nhiều nơi thì học được nhiều điều. Không liên quan đến giữ lời hứa → dùng sai.",
           "\"Thua keo này, bày keo khác\" là thất bại thì tìm cách làm lại, không bỏ cuộc → hợp với việc kiên trì giải toán.",
           "Vậy chọn 2 câu: câu của Nam và câu của Lan."]),
    fill("Câu 23. Cho các từ: đã, đang, sẽ. Điền từ phù hợp nhất vào chỗ trống:\n"
         "Chiều qua, Minh cùng bố trồng một cây xoài trước sân. Hai bố con ___ tưới nước cho cây ngay sau khi trồng.",
         ["đã"],
         ["\"Chiều qua\" là thời gian đã qua, việc tưới nước xảy ra trong quá khứ.",
          "\"Đã\" chỉ việc xảy ra rồi, \"đang\" là đang xảy ra, \"sẽ\" là chưa xảy ra. Chọn \"đã\"."],
         img("tuoicay")),
    drag("Câu 24. Kéo từ chỉ mức độ màu sắc phù hợp vào ô trống để hoàn thành đoạn văn.\n"
         "Mùa xuân, bầu trời [[1]] soi bóng xuống mặt hồ trong veo. Ven hồ, những chồi non vừa nhú [[2]] đang vươn mình đón nắng. "
         "Dưới chân hàng cây, thảm cỏ mọc dày, mượt mà, phủ một màu [[3]] trải dài như tấm nhung êm ái.",
         ["xanh non", "trong xanh", "xanh mượt"], ["trong xanh", "xanh non", "xanh mượt"],
         ["Bầu trời trong, không gợn mây: \"trong xanh\".",
          "Chồi cây vừa mới nhú: màu xanh của lá non, \"xanh non\".",
          "Thảm cỏ mượt mà như tấm nhung: \"xanh mượt\"."],
         img("canhxuan")),
    drag("Câu 25. Em hãy kéo thả để sắp xếp các từ ngữ sau thành câu tục ngữ hoàn chỉnh.\n[[1]] [[2]] [[3]] [[4]] [[5]] [[6]]",
         ["ba đời.", "giàu", "không ai", "khó", "ba họ,", "Không ai"],
         ["Không ai", "giàu", "ba họ,", "không ai", "khó", "ba đời."],
         ["\"Không ai\" viết hoa nên đứng đầu câu. \"ba đời.\" có dấu chấm nên đứng cuối câu. \"ba họ,\" có dấu phẩy nên đứng giữa câu.",
          "Ghép: Không ai giàu ba họ, không ai khó ba đời.",
          "Nghĩa: giàu hay nghèo đều không mãi mãi, ai chăm chỉ cố gắng thì sẽ đổi đời."]),
    drag("Câu 26. Kéo câu phù hợp vào chỗ trống để hoàn thành đoạn mở bài sau:\n"
       "Tuần vừa qua, em đã có một trải nghiệm thật đáng nhớ khi được bố mẹ đưa đến tham dự chương trình \"Dạo chợ xưa nghe chuyện Xẩm\" "
       "tại Văn Miếu – Quốc Tử Giám. [[1]] Đây là một chuyến đi thú vị, giúp em hiểu thêm về những nét đẹp trong văn hóa truyền thống của dân tộc.",
       ["Ngay từ khi bước qua cánh cổng cổ kính của một ngôi làng cổ ở ngoại thành Hà Nội, em đã vô cùng thích thú trước khung cảnh thanh bình với cây đa cổ thụ, giếng nước và những mái nhà rêu phong.",
        "Ngay từ khi bước qua cánh cổng cổ kính, em đã vô cùng háo hức trước không gian chợ xưa nhộn nhịp và tiếng hát cổ truyền mộc mạc, ngân vang.",
        "Ngay từ khi bước qua cửa rạp Nhà hát Lớn, em đã choáng ngợp trước vẻ đẹp lộng lẫy, xa hoa của chương trình."],
       ["Ngay từ khi bước qua cánh cổng cổ kính, em đã vô cùng háo hức trước không gian chợ xưa nhộn nhịp và tiếng hát cổ truyền mộc mạc, ngân vang."],
       ["Chương trình là \"Dạo chợ xưa nghe chuyện Xẩm\" ở Văn Miếu – Quốc Tử Giám.",
        "Câu đúng phải hợp với chợ xưa và hát Xẩm (một lối hát cổ truyền): \"không gian chợ xưa nhộn nhịp và tiếng hát cổ truyền\".",
        "Câu \"làng cổ ngoại thành\" và câu \"Nhà hát Lớn\" sai địa điểm."]),
]


def sec(i, title, vi, items, pts=10, passage=None):
    s = {"id": i, "title": title, "vi": vi, "time": 8, "type": "fill", "pts": pts,
         "en": "Câu có ô lựa chọn: bấm vào ô đúng. Câu kéo thả: kéo thẻ vào ô trống. Câu có ô gõ: gõ từ, nhớ gõ đủ dấu.",
         "viHint": "Đọc kỹ chữ KHÔNG trong đề. Câu chọn nhiều đáp án phải chọn đủ hết các ô đúng.",
         "wide": True, "items": items}
    if passage:
        s["passage"] = passage
    return s


exam = {
    "pageTitle": "Violympic Tieng Viet lop 4 - Vong cap Truong - An Chi",
    "heading": "Violympic Tiếng Việt lớp 4 · Đề thật vòng cấp Trường · An Chi",
    "subtitle": "Đề thật vòng trước, để tham khảo · 26 câu (câu 21 là bài đọc có 5 câu hỏi nhỏ) · 30 phút",
    "key": "anchi_violympic_tv_1_v2",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là đề thật Violympic Tiếng Việt lớp 4 vòng cấp Trường, chụp lại từ bài làm của một bạn khác. "
        "File gốc có 26 câu (thiếu 4 câu của đề 30 câu). Câu 21 là bài đọc \"Những chiếc áo ấm\" có 5 câu hỏi nhỏ, mỗi câu nhỏ 2 điểm.</div>",
        "<div class='rule'>Câu kéo thả: kéo thẻ vào ô trống, hoặc chạm vào thẻ rồi chạm vào ô; chạm vào thẻ đã đặt để lấy ra. "
        "Câu chọn nhiều đáp án: phải chọn đủ tất cả ô đúng và không chọn ô sai thì mới được điểm.</div>",
        "<div class='rule'><b>Mẹo:</b> Động từ thêm được \"hãy\" phía trước (hãy quét). Tính từ thêm được \"rất\" phía trước (rất gọn gàng). "
        "Nhân hóa: gọi vật bằng từ chỉ người (chú, chị), tả vật bằng hoạt động, tính nết của người (nấp, dạo chơi, tinh nghịch), "
        "hoặc trò chuyện với vật như với người (Trăng ơi).</div>",
    ]},
    "sections": [
        sec(1, "Từ loại, nhân hóa, viết hoa", "Câu 1-10", S1),
        sec(2, "Dùng từ, câu chủ đề, đoạn văn", "Câu 11-20", S2),
        sec(3, "Đọc hiểu: Những chiếc áo ấm", "Câu 21 (5 câu hỏi nhỏ, mỗi câu 2 điểm)", S3, pts=2, passage=PASSAGE),
        sec(4, "Thành ngữ, tục ngữ, viết mở bài", "Câu 22-26", S4),
    ],
}

OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, sum(len(s["items"]) for s in exam["sections"]), "câu")
