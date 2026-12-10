# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Lịch sử và Địa lí lớp 4, thi thử vòng Cấp Trường lần 2 (10/12/2026), từ video quay màn hình
2026-12-10_18-14-54.mp4. An Chi làm bài: 210/300 (đúng 21 câu, sai câu 2, 7, 17, 18, 19, 20, 22, 24, 27), 496 giây.

    python baitap/make_de_violympic_ls_2.py   -> baitap/de_violympic_ls_2.json

Câu 5, 20, 21 hỏi về bài đọc "Vị Xuyên - Bản hùng ca bất tử" (dùng chung bài đọc với đề 1).
Câu 25: đề gốc trên Violympic có 2 thẻ cùng chữ "trải nhựa" (lỗi của đề); ở đây thẻ thứ hai sửa thành "vững chắc".
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình HTML), ('multi' | 'drag')].
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from make_de_violympic_ls_1 import BAI_DOC, BANG_HN, DOC, drag, fill, img, mc, multi  # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_ls_2.json"

RONG_TIEN = ('<div class="passage"><p><b><i>Truyền thuyết con Rồng cháu Tiên</i></b></p>'
             "<p>Lạc Long Quân giống Rồng và Âu Cơ giống Tiên kết duyên vợ chồng. Âu Cơ sinh ra bọc trăm trứng, nở trăm con. "
             "Sau đó, năm mươi người con theo Âu Cơ lên núi, năm mươi người con theo Lạc Long Quân xuống biển, chia nhau trị vì các nơi.</p>"
             "<p>Người con cả theo Âu Cơ lên núi được chọn làm vua, lấy hiệu là Hùng Vương, đặt tên nước là Văn Lang, "
             "đóng đô ở Phong Châu (Phú Thọ ngày nay). Các đời vua sau đều gọi là Hùng Vương.</p>"
             "<p><i>(Theo Nguyễn Đổng Chi)</i></p></div>" + img("rong_tien"))

S1 = [
    fill("Câu 1. Điền số phù hợp với chỗ chấm để hoàn thành câu trả lời (xem bảng ở dưới).\n"
         "Lượng mưa ở Hà Nội vào tháng 10 là: ... mm (mi-li-mét).",
         ["131"],
         ["Tìm cột \"10\" ở dòng Tháng, rồi nhìn xuống dòng Lượng mưa.",
          "Ô đó ghi 131. Vậy lượng mưa tháng 10 là 131 mi-li-mét.",
          "Chú ý: dòng Nhiệt độ của tháng 10 là 25 (độ C), đừng nhầm hai dòng."],
         BANG_HN),
    fill("Câu 2. Điền từ ngữ phù hợp vào chỗ chấm để trả lời câu hỏi.\nHùng Vương là người lập ra nhà nước nào?\nNhà nước ...",
         ["Văn Lang"],
         ["Theo truyền thuyết, người con cả của Lạc Long Quân và Âu Cơ làm vua, hiệu là Hùng Vương, đặt tên nước là Văn Lang.",
          "Văn Lang là nhà nước đầu tiên của nước ta, kinh đô ở Phong Châu (Phú Thọ).",
          "Lần thi thử con gõ \"Đại Việt\" nên bị sai. Đại Việt là tên nước ta về sau này (thời Lý, Trần, Lê)."]),
    fill("Câu 3. Đọc bài ở dưới và trả lời câu hỏi.\nTheo truyền thuyết, người cha chung của toàn dân cõi Việt là: ... "
         "(Điền câu trả lời vào ô trống, lưu ý viết hoa nếu cần.)",
         ["Lạc Long Quân"],
         ["Bài đọc kể Lạc Long Quân và Âu Cơ sinh ra trăm người con, là tổ tiên của người Việt.",
          "Vì vậy người cha chung của toàn dân là Lạc Long Quân (người mẹ chung là Âu Cơ).",
          "Tên riêng phải viết hoa chữ cái đầu mỗi tiếng: Lạc Long Quân."],
         RONG_TIEN),
    mc("Câu 4. Đọc và trả lời câu hỏi:\n"
       "Tôi là một vùng đất ở phía Bắc của Tổ quốc.\n"
       "Tôi có địa hình chủ yếu là đồi núi, cao dần từ đông sang tây, từ nam lên bắc.\n"
       "Tôi có nhiều dãy núi cao, trong đó có đỉnh núi cao nhất Việt Nam.\n"
       "Tôi nổi tiếng với ruộng bậc thang và các lễ hội của đồng bào dân tộc thiểu số.\nTôi là vùng đất nào?",
       ["Tây Nguyên", "Đồng bằng Bắc Bộ", "Duyên hải miền Trung", "Trung du và miền núi phía Bắc"],
       "Trung du và miền núi phía Bắc",
       ["Các dấu hiệu: ở phía Bắc, chủ yếu là đồi núi, có đỉnh núi cao nhất Việt Nam (Phan-xi-păng), có ruộng bậc thang.",
        "Tất cả đều là đặc điểm của vùng Trung du và miền núi phía Bắc.",
        "Đồng bằng Bắc Bộ cũng ở phía Bắc nhưng là đồng bằng, không có núi cao."]),
    mc("Câu 5. " + DOC + "Quân và dân ta chiến đấu tại mặt trận Vị Xuyên nhằm mục đích gì?",
       ["Sơ tán người dân và khắc phục hậu quả chiến tranh tại các thôn bản biên giới.",
        "Bảo vệ chủ quyền biên giới phía Bắc.",
        "Xây dựng phòng tuyến vững chắc để chi viện cho các chiến trường khác.",
        "Bảo vệ các tuyến giao thông và khôi phục hoạt động sản xuất ở khu vực biên giới."],
       "Bảo vệ chủ quyền biên giới phía Bắc.",
       ["Bài đọc viết: các chiến sĩ chiến đấu, hi sinh \"để giữ lấy từng tấc đất thiêng liêng trong cuộc chiến đấu bảo vệ biên giới phía Bắc\".",
        "Cuối bài cũng viết: \"quyết tâm giữ vững chủ quyền biên giới\". Vậy mục đích là bảo vệ chủ quyền biên giới phía Bắc."],
       BAI_DOC),
    mc("Câu 6. Lễ giỗ Tổ Hùng Vương được tổ chức hằng năm nhằm tưởng nhớ công lao của ai?",
       ["anh hùng liệt sĩ", "Bác Hồ và các anh hùng liệt sĩ", "các Vua Hùng", "các Vua Hùng và Bác Hồ"], "các Vua Hùng",
       ["Giỗ Tổ Hùng Vương (ngày 10 tháng 3 âm lịch) là ngày tưởng nhớ các Vua Hùng đã có công dựng nước Văn Lang.",
        "Ngày tưởng nhớ các anh hùng liệt sĩ là ngày 27 tháng 7, không phải Giỗ Tổ."]),
    mc("Câu 7. Sau khi lên ngôi, Hùng Vương đóng đô ở đâu?",
       ["Phong Châu", "Thăng Long", "Hà Nội", "Huế"], "Phong Châu",
       ["Bài đọc câu 3 có ghi: Hùng Vương \"đóng đô ở Phong Châu (Phú Thọ ngày nay)\".",
        "Thăng Long là kinh đô do vua Lý Công Uẩn dời đến năm 1010, rất lâu sau thời Hùng Vương. Huế là kinh đô thời nhà Nguyễn.",
        "Lần thi thử con chọn Thăng Long nên bị sai. Nhớ: Hùng Vương - nước Văn Lang - kinh đô Phong Châu."]),
    mc("Câu 8. Khí hậu mùa đông vùng Đồng bằng Bắc Bộ tạo điều kiện thuận lợi cho cây trồng nào dưới đây?",
       ["Hồng đỏ", "Sầu riêng", "Bắp cải", "Mít"], "Bắp cải",
       ["Mùa đông ở Đồng bằng Bắc Bộ lạnh, nên trồng được rau vụ đông ưa lạnh như bắp cải, su hào, súp lơ, cà rốt.",
        "Sầu riêng, mít là cây ưa nóng, trồng nhiều ở miền Nam."]),
    mc("Câu 9. Đọc và trả lời câu hỏi:\n"
       "- Tôi nằm ở vùng Trung du và miền núi phía Bắc, thuộc tỉnh Lào Cai.\n"
       "- Người ta gọi tôi bằng biệt danh \"Nóc nhà Đông Dương\".\n"
       "- Ngày nay, du khách có thể lên đến đỉnh của tôi bằng cáp treo.\nTôi là gì?",
       ["Núi Phan-xi-păng", "Núi Ba Vì", "Núi Bà Nà", "Núi Mẫu Sơn"], "Núi Phan-xi-păng",
       ["Đỉnh Phan-xi-păng cao 3143 mét, cao nhất Việt Nam và cao nhất ba nước Đông Dương, nên được gọi là \"Nóc nhà Đông Dương\".",
        "Núi nằm ở tỉnh Lào Cai và có cáp treo lên đỉnh."]),
    mc("Câu 10. Khu vực có địa hình là \"cầu nối\" giữa vùng núi và vùng đồng bằng được gọi là gì?",
       ["Vùng trung du", "Vùng đồi cát", "Vùng đồng bằng", "Vùng núi cao"], "Vùng trung du",
       ["Trung du là vùng đồi thấp, đỉnh tròn, sườn thoải, nằm giữa vùng núi và vùng đồng bằng, nên được gọi là \"cầu nối\"."]),
]

S2 = [
    multi("Câu 11. Ruộng bậc thang đem lại những lợi ích gì cho người dân vùng Trung du và miền núi Bắc Bộ? (Chọn nhiều đáp án.)",
          ["Giảm thiểu tình trạng xói mòn, sạt lở đất và tạo cảnh quan thu hút du lịch.",
           "Khai thác khoáng sản và xây dựng nhà máy thuỷ điện.",
           "Cung cấp nguồn sản lượng cao su, cà phê chất lượng cao cho vùng.",
           "Cung cấp gạo cho người dân trong vùng.",
           "Hạn chế tình trạng phá rừng làm nương rẫy."],
          ["Giảm thiểu tình trạng xói mòn, sạt lở đất và tạo cảnh quan thu hút du lịch.",
           "Cung cấp gạo cho người dân trong vùng.", "Hạn chế tình trạng phá rừng làm nương rẫy."],
          ["Ruộng bậc thang là ruộng làm thành từng bậc trên sườn đồi, sườn núi để trồng lúa.",
           "Lợi ích 1: trồng được lúa, cung cấp gạo cho người dân trong vùng.",
           "Lợi ích 2: có ruộng cố định để trồng lúa, người dân không phải đốt rừng làm nương rẫy nữa, nên hạn chế phá rừng.",
           "Lợi ích 3: giữ đất, giữ nước, giảm xói mòn, sạt lở; cảnh đẹp thu hút khách du lịch.",
           "Đề tính đúng cả 3 ý trên (con đã chọn đủ 3 ô). Khoáng sản, thủy điện, cao su, cà phê không liên quan đến ruộng bậc thang."],
          img("ruong_bac_thang")),
    mc("Câu 12. Nhà nước đầu tiên của nước ta có tên là gì?",
       ["Văn Lang", "Âu Lạc", "Đại Cồ Việt", "Việt Nam"], "Văn Lang",
       ["Nhà nước đầu tiên là Văn Lang, do các Vua Hùng lập ra.",
        "Âu Lạc là nhà nước thứ hai (thời An Dương Vương). Đại Cồ Việt là tên nước thời Đinh Tiên Hoàng."]),
    mc("Câu 13. Hình ảnh sau gợi cho em nhớ đến truyền thuyết nào của Việt Nam ta?",
       ["Thánh Gióng", "Bánh chưng, bánh giầy", "Sự tích dưa hấu", "Sự tích trầu cau"], "Bánh chưng, bánh giầy",
       ["Trong ảnh, mọi người đang gói bánh chưng (bánh vuông, lá xanh) và làm bánh giầy (bánh tròn, trắng).",
        "Đó là truyền thuyết Bánh chưng, bánh giầy: Lang Liêu làm hai loại bánh dâng vua Hùng, bánh chưng tượng trưng cho đất, bánh giầy tượng trưng cho trời."],
       img("banh_chung")),
    mc("Câu 14. Ai là người đã lãnh đạo quân và dân ta chiến đấu bảo vệ thành Hà Nội khi thực dân Pháp tiến đánh Bắc Kì lần thứ hai?",
       ["Tôn Đức Thắng", "Tôn Thất Thuyết", "Nguyễn Trường Tộ", "Hoàng Diệu"], "Hoàng Diệu",
       ["Năm 1882, thực dân Pháp đánh thành Hà Nội lần thứ hai. Tổng đốc Hoàng Diệu chỉ huy quân dân giữ thành.",
        "Thành mất, ông không chịu đầu hàng và đã hi sinh. Hà Nội có phố Hoàng Diệu để ghi nhớ công ơn ông."]),
    mc("Câu 15. Loại đất chủ yếu ở vùng Đồng bằng Bắc Bộ là gì?",
       ["Đất bazan màu đỏ", "Đất cát khô hạn", "Đất phù sa màu mỡ"], "Đất phù sa màu mỡ",
       ["Đồng bằng Bắc Bộ do phù sa của sông Hồng và sông Thái Bình bồi đắp, nên đất là đất phù sa màu mỡ, rất hợp trồng lúa.",
        "Đất bazan màu đỏ có nhiều ở Tây Nguyên (trồng cà phê). Đề gốc câu này chỉ có 3 lựa chọn."]),
    mc("Câu 16. Hiện tượng băng giá ở vùng Trung du và miền núi phía Bắc gây ảnh hưởng như thế nào đến hoa màu?",
       ["Giúp hoa màu sinh trưởng nhanh và cho năng suất cao hơn.", "Làm đất trở nên màu mỡ, thuận lợi cho việc gieo trồng.",
        "Cung cấp thêm nước tưới cho hoa màu trong mùa khô.", "Làm hoa màu bị hư hại, chậm phát triển hoặc chết, dẫn đến giảm năng suất."],
       "Làm hoa màu bị hư hại, chậm phát triển hoặc chết, dẫn đến giảm năng suất.",
       ["Băng giá là khi trời quá lạnh, nước đóng thành băng trên cây cỏ.",
        "Cây trồng bị lạnh cóng nên hư hại, chậm lớn hoặc chết, làm giảm năng suất. Băng giá là thiên tai, không có lợi."],
       img("bang_gia", "(Ảnh: Báo điện tử Lao động)")),
    mc("Câu 17. Khởi nghĩa của Hai Bà Trưng diễn ra vào năm nào?",
       ["Năm 938", "Năm 60", "Năm 179 TCN", "Năm 40"], "Năm 40",
       ["Hai Bà Trưng (Trưng Trắc, Trưng Nhị) khởi nghĩa chống quân Hán vào năm 40.",
        "Năm 938 là năm Ngô Quyền đánh thắng quân Nam Hán trên sông Bạch Đằng.",
        "Lần thi thử con chọn Năm 938 nên bị sai. Mẹo nhớ: Hai Bà Trưng - năm 40; Ngô Quyền - Bạch Đằng - năm 938."]),
    mc("Câu 18. Lễ hội chùa Hương được tổ chức ở đâu?",
       ["Địa bàn xã Cổ Loa, huyện Đông Anh, Hà Nội", "Địa bàn xã Hương Sơn, huyện Mỹ Đức, Hà Nội",
        "Địa bàn xã Hương Sơn, huyện Gia Lâm, Hà Nội", "Địa bàn xã Việt Hùng, huyện Chương Mỹ, Hà Nội"],
       "Địa bàn xã Hương Sơn, huyện Mỹ Đức, Hà Nội",
       ["Chùa Hương nằm ở xã Hương Sơn, huyện Mỹ Đức, Hà Nội. Lễ hội chùa Hương bắt đầu từ mùng 6 tháng Giêng.",
        "Chú ý có hai đáp án cùng chữ \"Hương Sơn\": đáp án đúng là huyện Mỹ Đức, không phải Gia Lâm.",
        "Cổ Loa (Đông Anh) có thành Cổ Loa và lễ hội đền Cổ Loa. Lần thi thử con chọn Việt Hùng, Chương Mỹ nên bị sai."]),
    mc("Câu 19. Ngôi đền nào không nằm trong công trình \"Thăng Long tứ trấn\"?",
       ["đền Voi Phục", "đền Gióng", "đền Kim Liên", "đền Bạch Mã"], "đền Gióng",
       ["\"Thăng Long tứ trấn\" là bốn ngôi đền trấn giữ bốn hướng của kinh thành Thăng Long:",
        "đền Bạch Mã (phía đông), đền Voi Phục (phía tây), đền Kim Liên (phía nam), đền Quán Thánh (phía bắc).",
        "Đền Gióng (thờ Thánh Gióng, ở Phù Đổng và Sóc Sơn) không thuộc tứ trấn. Đề hỏi đền KHÔNG nằm trong, nên chọn đền Gióng.",
        "Lần thi thử con chọn đền Voi Phục, đó là một trong bốn trấn nên bị sai."]),
    multi("Câu 20. " + DOC + "Dựa vào tư liệu, những thông tin nào cho thấy mức độ ác liệt của cuộc chiến đấu bảo vệ biên giới phía Bắc "
          "tại mặt trận Vị Xuyên? (Chọn nhiều đáp án.)",
          ["Hàng chục nghìn dân công hỏa tuyến tham gia đào hào, làm đường và chi viện lương thực.",
           "Cuộc chiến đấu tại mặt trận Vị Xuyên diễn ra trong giai đoạn 1979-1989.",
           "Hàng nghìn chiến sĩ đã ngã xuống hoặc bị thương.",
           "Quân ta phải bám trụ từng điểm cao, từng mỏm đá."],
          ["Hàng nghìn chiến sĩ đã ngã xuống hoặc bị thương.", "Quân ta phải bám trụ từng điểm cao, từng mỏm đá."],
          ["\"Ác liệt\" nghĩa là trận đánh rất dữ dội, gian khổ, có rất nhiều hi sinh, mất mát.",
           "Đúng: \"Quân ta phải bám trụ từng điểm cao, từng mỏm đá\" và \"Hàng nghìn chiến sĩ đã ngã xuống hoặc bị thương\".",
           "Sai: dân công đào hào, chi viện lương thực nói về sự đoàn kết; \"giai đoạn 1979-1989\" chỉ nói về thời gian.",
           "Lần thi thử con chỉ chọn ô \"Hàng nghìn chiến sĩ...\" mà thiếu ô \"bám trụ\" nên bị sai. Câu chọn nhiều đáp án phải chọn đủ."],
          BAI_DOC),
]

S3 = [
    mc("Câu 21. " + DOC + "Chi tiết \"không một hòn đá, không một mét đất nào ở Vị Xuyên không thấm máu của người lính Việt Nam\" muốn nhấn mạnh điều gì?",
       ["Sự khốc liệt của cuộc chiến và những hi sinh, mất mát vô cùng to lớn của người lính Việt Nam để bảo vệ từng tấc đất biên cương.",
        "Đất đai ở Vị Xuyên bị bom đạn cày xới nên không thể tiếp tục sản xuất.",
        "Các trận đánh ở Vị Xuyên chỉ diễn ra trên những điểm cao và mỏm đá.",
        "Địa hình Vị Xuyên có nhiều núi đá, gây khó khăn cho việc đi lại và chiến đấu."],
       "Sự khốc liệt của cuộc chiến và những hi sinh, mất mát vô cùng to lớn của người lính Việt Nam để bảo vệ từng tấc đất biên cương.",
       ["Câu văn nói: ở Vị Xuyên, hòn đá nào, mét đất nào cũng thấm máu của người lính. Nghĩa là ở đâu cũng có người hi sinh.",
        "Tác giả muốn nhấn mạnh cuộc chiến rất khốc liệt và sự hi sinh rất to lớn của người lính để giữ đất biên cương.",
        "Câu này không nói về sản xuất hay về địa hình."],
       BAI_DOC),
    mc("Câu 22. Biểu tượng về công tác trị thủy của vùng Đồng bằng Bắc Bộ là:",
       ["Khu đô thị", "Đập thủy điện", "Đê sông Hồng", "Hồ Gươm"], "Đê sông Hồng",
       ["\"Trị thủy\" là trị nước: đắp đê, đào kênh để chống lũ lụt và lấy nước tưới ruộng.",
        "Người dân Đồng bằng Bắc Bộ đã đắp hệ thống đê sông Hồng dài hàng nghìn ki-lô-mét để chống lũ. Đó là biểu tượng của công tác trị thủy.",
        "Lần thi thử con chọn Đập thủy điện nên bị sai. Đập thủy điện dùng để làm ra điện, có nhiều ở vùng núi (như thủy điện Sơn La, Hòa Bình)."]),
    drag("Câu 23. Hãy sắp xếp các chữ cái cho sẵn sau thành từ chỉ đặc điểm địa hình của vùng Trung du và miền núi phía Bắc.\n"
         "[[1]] [[2]] [[3]] [[4]] [[5]] [[6]]",
         ["i", "ồ", "ú", "i", "n", "Đ"], ["Đ", "ồ", "i", "n", "ú", "i"],
         ["Chữ \"Đ\" viết hoa nên đứng đầu. Ghép lại được từ \"Đồi núi\": Đ - ồ - i - n - ú - i.",
          "Địa hình chủ yếu của vùng Trung du và miền núi phía Bắc là đồi núi."]),
    mc("Câu 24. Nền văn minh sông Hồng còn có tên gọi là gì?",
       ["Văn minh Văn Lang – Âu Lạc", "Văn minh Văn Lang – Hùng Vương", "Văn minh Âu Lạc – Lý Trần", "Tất cả các đáp án đều đúng"],
       "Văn minh Văn Lang – Âu Lạc",
       ["Nền văn minh sông Hồng ra đời cùng hai nhà nước đầu tiên của nước ta: Văn Lang (các Vua Hùng) và Âu Lạc (An Dương Vương).",
        "Vì vậy nền văn minh sông Hồng còn gọi là văn minh Văn Lang – Âu Lạc.",
        "Lần thi thử con chọn \"Văn Lang – Hùng Vương\" nên bị sai. Hùng Vương là tên vua, không phải tên nhà nước. Nhớ: hai NHÀ NƯỚC Văn Lang và Âu Lạc."]),
    drag("Câu 25. Kéo từ ngữ phù hợp vào chỗ trống để hoàn thành đoạn thông tin sau:\n"
         "[[1]] là hệ thống đê [[2]] nước ta với chiều dài hàng nghìn ki-lô-mét. Đê được đắp bằng đất thành những đường cao, to dọc "
         "hai bên bờ sông. Ngày nay, phần lớn mặt đê đã được [[3]] hoặc bê tông và nâng cấp để [[4]] hơn.",
         ["lớn thứ hai", "trải nhựa", "vững chắc", "Đê sông Hồng", "lớn nhất"],
         ["Đê sông Hồng", "lớn nhất", "trải nhựa", "vững chắc"],
         ["[1] Đê sông Hồng (viết hoa, đứng đầu câu). [2] Đê sông Hồng là hệ thống đê lớn nhất nước ta.",
          "[3] Mặt đê được trải nhựa hoặc đổ bê tông. [4] Nâng cấp để đê vững chắc hơn, chống được lũ.",
          "Thẻ \"lớn thứ hai\" là thẻ thừa.",
          "Ghi chú: đề gốc trên Violympic bị lỗi, có hai thẻ cùng chữ \"trải nhựa\". Ở đây thẻ thứ hai được sửa thành \"vững chắc\" cho đúng nghĩa."]),
    mc("Câu 26. Tên nào là một trong những tên gọi khác của sông Hồng trong các tên gọi sau đây?",
       ["Sông Đà", "Sông Lam", "Sông Nhị Hà", "Sông Chảy"], "Sông Nhị Hà",
       ["Sông Hồng xưa còn có tên là sông Nhị Hà (hay sông Cái), vì nước sông có nhiều phù sa màu đỏ.",
        "Sông Đà, sông Chảy là các sông nhánh của sông Hồng. Sông Lam ở Nghệ An, Hà Tĩnh."]),
    mc("Câu 27. Cho đoạn trích sau:\n"
       "\"Bến Đục qua rồi... suối Yến trong\nLong lanh núi gấm, nước mây lồng\nMái chèo đưa khách lên tiên giới\n"
       "Lặng lẽ thuyền trôi giữa sắc, không...\n\nAi biết ngàn xưa... thuở Lạc Hồng\nHùng vương bộ tướng ngắm non Bồng\n"
       "Dừng cương... xây nếp Thiên Trù ấy\nCho mai sau con cháu ấm lòng!\n\nVà một hôm nào... sáng tháng năm\n"
       "Rừng mơ ríu rít, Bác về thăm\nDấu hương Người quyện sương Hương Tích\nNgân tiếng chuông đồng, vọng tiếng Tâm...\"\n(Tố Hữu)\n"
       "Các khổ thơ trên nhắc tới địa điểm nào dưới đây?",
       ["Chùa Hương", "Lăng Bác", "Đền Hùng", "Tất cả các đáp án đều đúng"], "Chùa Hương",
       ["Tìm tên địa điểm trong bài: Bến Đục, suối Yến, chùa Thiên Trù, động Hương Tích, rừng mơ.",
        "Tất cả đều nằm trong khu danh thắng chùa Hương (Mỹ Đức, Hà Nội). Khách đi thuyền từ bến Đục theo suối Yến lên chùa.",
        "Câu \"Bác về thăm\" là kể Bác Hồ về thăm chùa Hương, không nói về Lăng Bác. Câu có \"Hùng vương\" là kể chuyện xưa ở đây, không phải Đền Hùng.",
        "Lần thi thử con chọn Đền Hùng nên bị sai."]),
    mc("Câu 28. Đây là dụng cụ đặc trưng của làng nghề nào?",
       ["Làng chạm bạc Đồng Xâm", "Làng cói Kim Sơn", "Làng thêu ren Văn Lâm", "Làng lụa Vạn Phúc"], "Làng lụa Vạn Phúc",
       ["Trong ảnh là khung dệt (máy dệt) với tấm vải trắng đang được dệt.",
        "Khung dệt là dụng cụ của nghề dệt lụa. Làng lụa Vạn Phúc (Hà Đông, Hà Nội) nổi tiếng với nghề dệt lụa."],
       img("khung_det")),
    mc("Câu 29. Khi tham quan Khu di tích lịch sử Đền Hùng, nhóm của Nam muốn chụp ảnh lưu niệm ở khu vực dâng hương. "
       "Nam nên đề nghị các bạn chụp ảnh như thế nào để giữ được sự trang nghiêm của khu di tích?",
       ["Giữ trật tự, đứng đúng khu vực cho phép và không chạm vào hiện vật.", "Hái một cành cây mang về làm kỉ niệm.",
        "Nói chuyện thật to để mọi người chú ý đến nhóm.", "Tự ý trèo lên công trình để có bức ảnh đẹp hơn."],
       "Giữ trật tự, đứng đúng khu vực cho phép và không chạm vào hiện vật.",
       ["Khu di tích là nơi linh thiêng, cần giữ trang nghiêm và bảo vệ. Nói to, trèo lên công trình, hái cây đều là việc làm sai."]),
    mc("Câu 30. Đập thủy điện Sơn La được xây dựng trên dòng sông nào?",
       ["sông Đà", "sông Hồng", "sông Thác Bà", "sông Kinh Thầy"], "sông Đà",
       ["Nhà máy thủy điện Sơn La và thủy điện Hòa Bình đều xây trên sông Đà, con sông có nhiều thác ghềnh ở vùng Tây Bắc.",
        "Thác Bà là tên một hồ thủy điện ở Yên Bái, không phải tên sông."],
       img("dap_son_la", "(Ảnh: Trường Sơn, Báo Lao Động)")),
]


def sec(i, title, vi, items):
    return {"id": i, "title": title, "vi": vi, "time": 10, "type": "fill", "pts": 10,
            "en": "Câu có ô lựa chọn: bấm vào ô đúng. Câu kéo thả: kéo thẻ vào ô trống. Câu có ô gõ: gõ câu trả lời, nhớ gõ đủ dấu và viết hoa tên riêng.",
            "viHint": "Đọc kĩ chữ KHÔNG, ĐẦU TIÊN, NHIỀU ĐÁP ÁN trong đề. Câu chọn nhiều đáp án phải chọn đủ hết các ô đúng. "
                      "Kéo xuống xem hết các lựa chọn trước khi bấm Xác nhận.",
            "wide": True, "items": items}


exam = {
    "pageTitle": "Violympic Lich su Dia li lop 4 - Thi thu cap Truong so 2 - An Chi",
    "heading": "Violympic Lịch sử và Địa lí lớp 4 · Thi thử cấp Trường lần 2 (10/12/2026) · An Chi",
    "subtitle": "Đề con đã thi thử, dựng lại từ video · 30 câu × 10 điểm = 300 điểm",
    "key": "anchi_violympic_ls_2_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là lần thi thử thứ hai Violympic Lịch sử và Địa lí lớp 4, vòng cấp Trường, ngày 10/12/2026. "
        "Con được 210/300 điểm, sai câu 2, 7, 17, 18, 19, 20, 22, 24, 27.</div>",
        "<div class='rule'>Câu 3 đọc truyện \"Con Rồng cháu Tiên\". Câu 5, 20, 21 hỏi về bài đọc \"Vị Xuyên - Bản hùng ca bất tử\" "
        "(bài đọc hiện dưới mỗi câu).</div>",
        "<div class='rule'><b>Nhớ:</b> Hùng Vương - nước Văn Lang - kinh đô Phong Châu. Hai Bà Trưng - năm 40. "
        "Chùa Hương ở Hương Sơn, Mỹ Đức. Thăng Long tứ trấn: Bạch Mã, Voi Phục, Kim Liên, Quán Thánh.</div>",
    ]},
    "sections": [
        sec(1, "Bảng số liệu, truyền thuyết, vùng Trung du và miền núi", "Câu 1-10", S1),
        sec(2, "Lịch sử dựng nước, Đồng bằng Bắc Bộ, bài đọc Vị Xuyên", "Câu 11-20", S2),
        sec(3, "Bài đọc Vị Xuyên, sông Hồng, chùa Hương, làng nghề", "Câu 21-30", S3),
    ],
}

n = sum(len(s["items"]) for s in exam["sections"])
assert n == 30, n
OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, n, "câu")
