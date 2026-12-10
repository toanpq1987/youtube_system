# -*- coding: utf-8 -*-
"""Dựng lại đề Violympic Lịch sử và Địa lí lớp 4, thi thử vòng Cấp Trường (10/12/2026), từ video quay màn hình
2026-12-10_18-03-15.mp4. An Chi làm bài: 240/300 (đúng 24 câu, sai câu 3, 8, 13, 24, 25, 26), 515 giây.

    python baitap/make_de_violympic_ls_1.py   -> baitap/de_violympic_ls_1.json

Câu 11, 13, 18 hỏi về bài đọc "Vị Xuyên - Bản hùng ca bất tử" (bài đọc hiện kèm từng câu như đề gốc).
Câu fill: [đề có {}, đáp án đúng, lời giải, (lựa chọn), (hình HTML), ('multi' | 'drag')].
"""
import json
import pathlib
import re

OUT = pathlib.Path(__file__).resolve().parent / "de_violympic_ls_1.json"
SEP = " | "
BASE = "content/violympic_ls"


def img(name, note=""):
    cap = f'<div class="small muted">{note}</div>' if note else ""
    return f'<img src="{BASE}/img/{name}.jpg" alt="">{cap}'


def mc(q, opts, right, steps, pic=None):
    assert right in opts, (q, right)
    return [q + " {}", [right], steps, opts, pic or ""]


def multi(q, opts, rights, steps, pic=None):
    assert all(r in opts for r in rights), q
    return [q + " {}", [SEP.join(o for o in opts if o in rights)], steps, opts, pic or "", "multi"]


def drag(q, tiles, answer, steps, pic=None):
    n = len(re.findall(r"\[\[\d+\]\]", q))
    assert n == len(answer) and all(a in tiles for a in answer), q
    return [q + " {}", [SEP.join(answer)], steps, tiles, pic or "", "drag"]


def fill(q, ans, steps, pic=None):
    return [q + "\nTrả lời: {}", ans, steps, None, pic or ""]


VI_XUYEN = [
    "Chiến tranh đã lùi xa nhưng ký ức về lịch sử hào hùng, oanh liệt của mặt trận Vị Xuyên - Hà Giang (nay là Tuyên Quang) "
    "trong giai đoạn 1979-1989 vẫn còn lưu mãi. Chính ở mảnh đất này, hàng nghìn anh hùng, liệt sĩ đã chiến đấu, hi sinh để "
    "giữ lấy từng tấc đất thiêng liêng trong cuộc chiến đấu bảo vệ biên giới phía Bắc, tạo nên một “bản hùng ca bất tử” "
    "cho non sông hôm nay và muôn đời sau.",
    "Trên đất mẹ thiêng liêng, quân ta bám trụ từng điểm cao, từng mỏm đá, tấc đất. Có những quả đồi diễn ra hàng chục trận "
    "đánh giành giật giữa ta và địch. Dường như không một hòn đá, không một mét đất nào ở Vị Xuyên không thấm máu của người "
    "lính Việt Nam. Hàng nghìn chiến sĩ đã ngã xuống hoặc bỏ lại một phần cơ thể nơi rừng sâu núi thẳm. [...]",
    "Thắng lợi oanh liệt nhưng tổn thất của chúng ta cũng rất to lớn. Hơn 4.000 cán bộ, chiến sĩ, đồng bào ta đã anh dũng "
    "hi sinh. Hàng ngàn người bị thương, hàng trăm thôn bản bị phá hủy. Hàng ngàn héc ta ruộng vườn, đồi núi bị cày xới, "
    "đầy bom mìn, vật nổ... Đến nay, vẫn còn nhiều liệt sĩ nằm rải rác trên khắp chiến trường Vị Xuyên mà chưa tìm được "
    "hài cốt, nhiều mộ liệt sĩ chưa có tên trong nghĩa trang.",
    "Trong cuộc chiến này, riêng tỉnh Hà Giang đã huy động hàng chục nghìn dân công hỏa tuyến cùng hơn 20 nghìn dân quân "
    "miền xuôi tham gia đào đắp hàng vạn mét hào, đường giao thông, chi viện lương thực, thực phẩm... để xây dựng phòng "
    "tuyến. Đó là chiến thắng của sự đoàn kết, quyết tâm giữ vững chủ quyền biên giới. Lịch sử sẽ không bao giờ quên "
    "những công lao, hi sinh, mất mát của quân và dân ta trong cuộc chiến này.",
]
BAI_DOC = ('<div class="passage"><p><b>Vị Xuyên - Bản hùng ca bất tử</b></p>'
           + "".join(f"<p>{p}</p>" for p in VI_XUYEN)
           + '<p><i>(Theo Báo điện tử Bộ Văn hóa, Thể thao và Du lịch)</i></p></div>')
DOC = "Đọc bài \"Vị Xuyên - Bản hùng ca bất tử\" ở dưới rồi trả lời câu hỏi:\n"

BANG_HN = (
    '<div style="overflow-x:auto"><table style="border-collapse:collapse;text-align:center;font-size:17px;width:100%">'
    '<caption style="font-weight:bold;padding:4px">Nhiệt độ và lượng mưa trung bình tháng của thành phố Hà Nội</caption>'
    + "".join(
        "<tr>" + f'<th style="border:1px solid #888;padding:3px 6px">{name}</th>'
        + "".join(f'<td style="border:1px solid #888;padding:3px 6px">{v}</td>' for v in vals) + "</tr>"
        for name, vals in [("Tháng", range(1, 13)),
                           ("Nhiệt độ (độ C)", [16, 17, 20, 24, 27, 29, 29, 28, 27, 25, 21, 18]),
                           ("Lượng mưa (mi-li-mét)", [19, 26, 44, 90, 189, 240, 288, 318, 265, 131, 43, 23])])
    + "</table></div>")

S1 = [
    fill("Câu 1. Điền \"đúng\" hoặc \"sai\" vào ô trống.\n"
         "Cư dân Việt cổ trong nền văn minh sông Hồng không có tín ngưỡng thờ cúng tổ tiên hay các vị thần Sông, Núi...; đúng hay sai?",
         ["sai"],
         ["Người Việt cổ ở vùng sông Hồng CÓ thờ cúng tổ tiên (ông bà, cha mẹ đã mất) và thờ các vị thần như thần Sông, thần Núi.",
          "Câu trong đề nói \"không có\" nên câu đó sai. Đáp án: sai.",
          "Mẹo: đọc kĩ chữ \"không\" trong đề, vì chữ này làm câu đổi nghĩa ngược lại."]),
    mc("Câu 2. Chọn từ thích hợp điền vào chỗ trống:\n\"Sau khi được tôn lên làm vua, Lý Công Uẩn dời đô ra ............\"",
       ["Đại La", "Mê Linh", "Cổ Loa", "Hoa Lư"], "Đại La",
       ["Năm 1010, vua Lý Công Uẩn (Lý Thái Tổ) dời kinh đô từ Hoa Lư (Ninh Bình) ra thành Đại La.",
        "Sau đó vua đổi tên Đại La thành Thăng Long, nay là Hà Nội.",
        "Hoa Lư là nơi rời đi, không phải nơi dời đến. Cổ Loa là kinh đô thời An Dương Vương. Mê Linh gắn với Hai Bà Trưng."]),
    fill("Câu 3. Điền \"có\" hoặc \"không\" vào ô trống.\nVịnh Bắc Bộ có thuộc vùng Trung du và miền núi phía Bắc không?",
         ["không"],
         ["Vịnh là phần biển ăn sâu vào đất liền. Vịnh Bắc Bộ là một vùng BIỂN.",
          "Vùng Trung du và miền núi phía Bắc là vùng ĐẤT LIỀN có nhiều đồi núi.",
          "Vì vậy vịnh Bắc Bộ không thuộc vùng Trung du và miền núi phía Bắc. Đáp án: không.",
          "Lần thi thử con gõ \"có\" nên bị tính sai."],
         img("vinh_bac_bo")),
    mc("Câu 4. Đọc và trả lời câu hỏi:\n"
       "- Tôi nằm ở vùng Trung du và miền núi phía Bắc, thuộc tỉnh Lào Cai.\n"
       "- Người ta gọi tôi bằng biệt danh \"Nóc nhà Đông Dương\".\n"
       "- Ngày nay, du khách có thể lên đến đỉnh của tôi bằng cáp treo.\nTôi là gì?",
       ["Núi Ba Vì", "Núi Mẫu Sơn", "Núi Phan-xi-păng", "Núi Bà Nà"], "Núi Phan-xi-păng",
       ["Đỉnh núi Phan-xi-păng cao 3143 mét, cao nhất Việt Nam và cao nhất ba nước Đông Dương (Việt Nam, Lào, Cam-pu-chia).",
        "Vì thế Phan-xi-păng được gọi là \"Nóc nhà Đông Dương\". Núi nằm ở tỉnh Lào Cai và có cáp treo lên đỉnh.",
        "Núi Ba Vì ở Hà Nội, núi Mẫu Sơn ở Lạng Sơn, núi Bà Nà ở Đà Nẵng."]),
    mc("Câu 5. Vùng có địa hình cao nhất nước ta là:",
       ["Trung du và miền núi Bắc Bộ", "Duyên hải miền Trung", "Tây Nguyên", "Đồng bằng Bắc Bộ"],
       "Trung du và miền núi Bắc Bộ",
       ["Vùng Trung du và miền núi Bắc Bộ có nhiều dãy núi cao, có dãy Hoàng Liên Sơn với đỉnh Phan-xi-păng cao nhất nước ta.",
        "Vì vậy đây là vùng có địa hình cao nhất nước ta."]),
    multi("Câu 6. Ruộng bậc thang đem lại những lợi ích gì cho người dân vùng Trung du và miền núi Bắc Bộ? (Chọn nhiều đáp án.)",
          ["Khai thác khoáng sản và xây dựng nhà máy thuỷ điện.", "Cung cấp gạo cho người dân trong vùng.",
           "Hạn chế tình trạng phá rừng làm nương rẫy.",
           "Giảm thiểu tình trạng xói mòn, sạt lở đất và tạo cảnh quan thu hút du lịch.",
           "Cung cấp nguồn sản lượng cao su, cà phê chất lượng cao cho vùng."],
          ["Cung cấp gạo cho người dân trong vùng.", "Hạn chế tình trạng phá rừng làm nương rẫy.",
           "Giảm thiểu tình trạng xói mòn, sạt lở đất và tạo cảnh quan thu hút du lịch."],
          ["Ruộng bậc thang là ruộng làm thành từng bậc trên sườn đồi, sườn núi để trồng lúa.",
           "Lợi ích 1: trồng được lúa, cung cấp gạo cho người dân trong vùng.",
           "Lợi ích 2: có ruộng cố định để trồng lúa, người dân không phải đốt rừng làm nương rẫy nữa, nên hạn chế phá rừng.",
           "Lợi ích 3: các bậc ruộng giữ đất và nước, giảm xói mòn, sạt lở; ruộng bậc thang rất đẹp nên thu hút khách du lịch.",
           "Khai thác khoáng sản, thủy điện, cao su, cà phê không liên quan đến ruộng bậc thang.",
           "Đề tính đúng cả 3 ý trên (con đã chọn đủ 3 ô). Câu chọn nhiều đáp án phải chọn đủ tất cả ô đúng."],
          img("ruong_bac_thang")),
    mc("Câu 7. Đọc và trả lời câu hỏi:\n"
       "Tôi là một vùng đất ở phía Bắc của Tổ quốc.\n"
       "Tôi có địa hình chủ yếu là đồi núi, cao dần từ đông sang tây, từ nam lên bắc.\n"
       "Tôi có nhiều dãy núi cao, trong đó có đỉnh núi cao nhất Việt Nam.\n"
       "Tôi nổi tiếng với ruộng bậc thang và các lễ hội của đồng bào dân tộc thiểu số.\nTôi là vùng đất nào?",
       ["Trung du và miền núi phía Bắc", "Duyên hải miền Trung", "Tây Nguyên", "Đồng bằng Bắc Bộ"],
       "Trung du và miền núi phía Bắc",
       ["Các dấu hiệu: ở phía Bắc, chủ yếu là đồi núi, có đỉnh núi cao nhất Việt Nam (Phan-xi-păng), có ruộng bậc thang.",
        "Tất cả đều là đặc điểm của vùng Trung du và miền núi phía Bắc."]),
    mc("Câu 8. Vùng sản xuất lúa lớn thứ hai của nước ta là:",
       ["Duyên hải miền Trung", "Trung du và miền núi Bắc Bộ", "Đồng bằng Bắc Bộ", "Đồng bằng sông Cửu Long"],
       "Đồng bằng Bắc Bộ",
       ["Vùng sản xuất lúa lớn NHẤT nước ta là Đồng bằng sông Cửu Long.",
        "Vùng sản xuất lúa lớn THỨ HAI là Đồng bằng Bắc Bộ.",
        "Lần thi thử con chọn Đồng bằng sông Cửu Long: đó là vùng lớn nhất, không phải thứ hai. Nhớ đọc kĩ chữ \"thứ hai\"."]),
    mc("Câu 9. Ngô Quyền đã dùng kế sách gì để đánh tan quân giặc?",
       ["Cho quân mai phục ở những vùng núi hiểm trở.", "Cho quân công kích giặc để giành thế chủ động.",
        "Dùng kế sách “Vườn không nhà trống”.", "Dùng kế cắm cọc gỗ đầu nhọn xuống nơi hiểm yếu ở sông."],
       "Dùng kế cắm cọc gỗ đầu nhọn xuống nơi hiểm yếu ở sông.",
       ["Năm 938, Ngô Quyền đánh quân Nam Hán trên sông Bạch Đằng.",
        "Ông cho cắm cọc gỗ đầu nhọn xuống lòng sông. Khi nước triều rút, thuyền giặc mắc vào cọc và bị đánh tan.",
        "\"Vườn không nhà trống\" là cách đánh của nhà Trần chống quân Mông - Nguyên, không phải của Ngô Quyền."]),
    mc("Câu 10. Khu vực có địa hình là \"cầu nối\" giữa vùng núi và vùng đồng bằng được gọi là gì?",
       ["Vùng núi cao", "Vùng đồng bằng", "Vùng trung du", "Vùng đồi cát"], "Vùng trung du",
       ["Trung du là vùng đồi thấp, đỉnh tròn, sườn thoải, nằm giữa vùng núi và vùng đồng bằng.",
        "Vì nối vùng núi với vùng đồng bằng nên trung du được gọi là \"cầu nối\"."]),
]

S2 = [
    mc("Câu 11. " + DOC + "Quân và dân ta chiến đấu tại mặt trận Vị Xuyên nhằm mục đích gì?",
       ["Sơ tán người dân và khắc phục hậu quả chiến tranh tại các thôn bản biên giới.",
        "Xây dựng phòng tuyến vững chắc để chi viện cho các chiến trường khác.",
        "Bảo vệ chủ quyền biên giới phía Bắc.",
        "Bảo vệ các tuyến giao thông và khôi phục hoạt động sản xuất ở khu vực biên giới."],
       "Bảo vệ chủ quyền biên giới phía Bắc.",
       ["Bài đọc viết: các chiến sĩ chiến đấu, hi sinh \"để giữ lấy từng tấc đất thiêng liêng trong cuộc chiến đấu bảo vệ biên giới phía Bắc\".",
        "Cuối bài cũng viết: \"quyết tâm giữ vững chủ quyền biên giới\".",
        "Vậy mục đích là bảo vệ chủ quyền biên giới phía Bắc."],
       BAI_DOC),
    fill("Câu 12. Điền \"có\" hoặc \"không\" vào chỗ trống để trả lời câu hỏi.\nDãy núi Tam Đảo có thuộc vùng Đồng bằng Bắc Bộ không?",
         ["có"],
         ["Vùng Đồng bằng Bắc Bộ chủ yếu là đồng bằng, nhưng ở rìa vùng vẫn có một số đồi núi, ví dụ núi Ba Vì và dãy núi Tam Đảo.",
          "Dãy Tam Đảo nằm ở tỉnh Vĩnh Phúc, ở rìa phía bắc của vùng Đồng bằng Bắc Bộ.",
          "Đề tính đáp án đúng là \"có\" (con đã trả lời đúng)."],
         img("tam_dao")),
    multi("Câu 13. " + DOC + "Dựa vào tư liệu, những thông tin nào cho thấy mức độ ác liệt của cuộc chiến đấu bảo vệ biên giới phía Bắc "
          "tại mặt trận Vị Xuyên? (Chọn nhiều đáp án.)",
          ["Quân ta phải bám trụ từng điểm cao, từng mỏm đá.",
           "Hàng chục nghìn dân công hỏa tuyến tham gia đào hào, làm đường và chi viện lương thực.",
           "Hàng nghìn chiến sĩ đã ngã xuống hoặc bị thương.",
           "Cuộc chiến đấu tại mặt trận Vị Xuyên diễn ra trong giai đoạn 1979-1989."],
          ["Quân ta phải bám trụ từng điểm cao, từng mỏm đá.",
           "Hàng nghìn chiến sĩ đã ngã xuống hoặc bị thương."],
          ["\"Ác liệt\" nghĩa là trận đánh rất dữ dội, gian khổ, có rất nhiều hi sinh, mất mát.",
           "Ý 1 đúng: bài viết \"quân ta bám trụ từng điểm cao, từng mỏm đá, tấc đất\". Phải giữ từng chút đất, chiến đấu rất gian khổ.",
           "Ý 3 đúng: bài viết \"Hàng nghìn chiến sĩ đã ngã xuống hoặc bỏ lại một phần cơ thể nơi rừng sâu núi thẳm\". Hi sinh, mất mát rất lớn.",
           "Ý 2 sai: dân công đào hào, chi viện lương thực nói về sự đoàn kết, giúp đỡ của nhân dân, không nói lên mức độ ác liệt.",
           "Ý 4 sai: \"giai đoạn 1979-1989\" chỉ cho biết THỜI GIAN diễn ra cuộc chiến, không nói lên mức độ ác liệt.",
           "Câu chọn nhiều đáp án: phải chọn ĐỦ tất cả ô đúng. Lần thi thử con chỉ chọn ô \"bám trụ\" mà thiếu ô \"hàng nghìn chiến sĩ đã ngã xuống\" nên bị tính sai."],
          BAI_DOC),
    drag("Câu 14. Hãy sắp xếp các chữ cái cho sẵn sau thành từ chỉ đặc điểm địa hình của vùng Trung du và miền núi phía Bắc.\n"
         "[[1]] [[2]] [[3]] [[4]] [[5]] [[6]]",
         ["i", "i", "n", "ú", "Đ", "ồ"], ["Đ", "ồ", "i", "n", "ú", "i"],
         ["Chữ \"Đ\" viết hoa nên đứng đầu. Có \"ồ\" và \"ú\" mang dấu.",
          "Ghép lại được từ \"Đồi núi\": Đ - ồ - i - n - ú - i.",
          "Địa hình chủ yếu của vùng Trung du và miền núi phía Bắc là đồi núi."]),
    mc("Câu 15. Dưới đây là loại hình dân ca tiêu biểu nào của vùng châu thổ sông Hồng?",
       ["Hát Then", "Nhã nhạc cung đình", "Ca trù", "Quan họ"], "Quan họ",
       ["Trong ảnh: các liền anh mặc áo the, liền chị đội nón quai thao, đang hát đối đáp. Đó là hát Quan họ Bắc Ninh.",
        "Hát Then là của người Tày, Nùng ở miền núi phía Bắc. Nhã nhạc cung đình là của triều Nguyễn ở Huế."],
       img("quan_ho")),
    fill("Câu 16. Cho các chữ cái sau: n, S, ơ, m, K, i.\nEm hãy sắp xếp các chữ cái trên thành tên một làng nghề làm chiếu cói ở Ninh Bình.",
         ["Kim Sơn"],
         ["Hai chữ viết hoa là K và S, vậy tên có hai tiếng bắt đầu bằng K và S.",
          "K + i + m = Kim; S + ơ + n = Sơn. Tên làng nghề là Kim Sơn.",
          "Kim Sơn (Ninh Bình) nổi tiếng với nghề làm chiếu cói."],
         img("hoa_chu_cai")),
    mc("Câu 17. Trong cuộc kháng chiến chống quân Minh vào thế kỉ XV, Lê Lợi được đức Long Quân cho mượn vũ khí nào?",
       ["Đèn thần", "Búa thần", "Gươm thần", "Rìu thần"], "Gươm thần",
       ["Truyền thuyết Sự tích Hồ Gươm: Long Quân cho Lê Lợi mượn gươm thần để đánh giặc Minh.",
        "Đánh thắng giặc, vua Lê Lợi trả gươm cho Rùa Vàng ở hồ Lục Thủy, từ đó hồ có tên Hồ Gươm (Hồ Hoàn Kiếm)."]),
    mc("Câu 18. " + DOC + "Những từ ngữ \"điểm cao\", \"mỏm đá\", \"rừng sâu núi thẳm\" giúp em hình dung như thế nào về địa hình mặt trận Vị Xuyên?",
       ["Địa hình chủ yếu là đồng bằng bằng phẳng", "Địa hình chủ yếu là đồi núi cao, hiểm trở",
        "Địa hình chủ yếu là vùng ven biển", "Địa hình chủ yếu là các cồn cát rộng lớn"],
       "Địa hình chủ yếu là đồi núi cao, hiểm trở",
       ["\"Điểm cao\", \"mỏm đá\", \"rừng sâu núi thẳm\" đều là những từ tả vùng núi.",
        "Vậy mặt trận Vị Xuyên có địa hình đồi núi cao, hiểm trở (khó đi lại)."],
       BAI_DOC),
    mc("Câu 19. Làng nghề Bát Tràng ở vùng Đồng bằng Bắc Bộ nổi tiếng với sản phẩm thủ công truyền thống nào dưới đây?",
       ["Đồ thổ cẩm", "Đồ gốm, sứ", "Sản phẩm từ dừa", "Đồ đá mỹ nghệ"], "Đồ gốm, sứ",
       ["Làng Bát Tràng (Hà Nội) nổi tiếng làm gốm, sứ: bát, đĩa, lọ hoa, ấm chén...",
        "Thổ cẩm là của đồng bào miền núi; sản phẩm từ dừa nổi tiếng ở Bến Tre."]),
    mc("Câu 20. Ngôi đền nằm trong Hồ Gươm có tên gọi là gì?",
       ["đền Voi Phục", "đền Ngọc Sơn", "đền Quán Thánh", "đền Bạch Mã"], "đền Ngọc Sơn",
       ["Đền Ngọc Sơn nằm trên đảo Ngọc trong Hồ Gươm, đi vào bằng cầu Thê Húc sơn màu đỏ như trong ảnh.",
        "Đền Voi Phục, đền Quán Thánh, đền Bạch Mã cũng ở Hà Nội nhưng không nằm trong Hồ Gươm."],
       img("den_ngoc_son")),
]

S3 = [
    mc("Câu 21. Hiện tượng băng giá ở vùng Trung du và miền núi phía Bắc gây ảnh hưởng như thế nào đến hoa màu?",
       ["Giúp hoa màu sinh trưởng nhanh và cho năng suất cao hơn.", "Làm đất trở nên màu mỡ, thuận lợi cho việc gieo trồng.",
        "Làm hoa màu bị hư hại, chậm phát triển hoặc chết, dẫn đến giảm năng suất.", "Cung cấp thêm nước tưới cho hoa màu trong mùa khô."],
       "Làm hoa màu bị hư hại, chậm phát triển hoặc chết, dẫn đến giảm năng suất.",
       ["Băng giá là khi trời quá lạnh, nước đóng thành băng trên cây cỏ (như trong ảnh).",
        "Cây trồng bị lạnh cóng nên hư hại, chậm lớn hoặc chết, làm giảm năng suất.",
        "Băng giá là thiên tai, gây hại chứ không có lợi cho hoa màu."],
       img("bang_gia", "(Ảnh: Báo điện tử Lao động)")),
    mc("Câu 22. Cho bảng sau. Chọn nhận xét đúng về lượng mưa vào mùa đông ở Hà Nội.",
       ["Lượng mưa vào mùa đông cao hơn vào mùa hè và mùa thu.", "Lượng mưa vào mùa đông cao hơn vào mùa hè và mùa xuân.",
        "Lượng mưa vào mùa đông thấp hơn vào mùa hè và mùa thu.", "Lượng mưa vào mùa đông thấp hơn vào mùa hè và mùa xuân."],
       "Lượng mưa vào mùa đông thấp hơn vào mùa hè và mùa thu.",
       ["Mùa đông ở Hà Nội là các tháng 11, 12, 1: lượng mưa chỉ 43, 23, 19 mi-li-mét (rất ít).",
        "Mùa hè (tháng 6, 7, 8): 240, 288, 318 mi-li-mét. Mùa thu (tháng 9, 10): 265, 131 mi-li-mét. Đây là các tháng mưa nhiều nhất.",
        "Vậy mùa đông mưa ít hơn hẳn mùa hè và mùa thu. Hai ý \"cao hơn\" chắc chắn sai.",
        "Đề chỉ cho chọn 1 đáp án, và đáp án được chấm đúng là \"thấp hơn vào mùa hè và mùa thu\" (con đã chọn đúng)."],
       BANG_HN),
    mc("Câu 23. Khí hậu của vùng Trung du và miền núi Bắc Bộ bị ảnh hưởng sâu sắc bởi yếu tố nào dưới đây?",
       ["Độ cao địa hình", "Vị trí gần đường xích đạo", "Ảnh hưởng thường xuyên của gió mùa Tây Nam", "Hoạt động khai thác ở Biển Đông"],
       "Độ cao địa hình",
       ["Càng lên cao trời càng lạnh. Vùng này có nhiều núi cao nên mùa đông rất lạnh, có nơi có băng giá, có năm có tuyết rơi.",
        "Vì vậy khí hậu của vùng chịu ảnh hưởng lớn của độ cao địa hình.",
        "Vùng này ở phía Bắc, xa đường xích đạo, nên ý \"gần xích đạo\" sai."]),
    mc("Câu 24. Hồ Gươm còn được gọi là:",
       ["Hồ Văn", "Hồ Bán Nguyệt", "Hồ Tả Vọng", "Hồ Trúc Bạch"], "Hồ Tả Vọng",
       ["Hồ Gươm (Hồ Hoàn Kiếm) ngày xưa còn có tên là hồ Lục Thủy, hồ Thủy Quân và hồ Tả Vọng.",
        "Hồ Trúc Bạch là một hồ khác, nằm cạnh Hồ Tây. Hồ Văn ở trước Văn Miếu.",
        "Lần thi thử con chọn Hồ Trúc Bạch nên bị sai. Nhớ: Hồ Gươm = Hồ Hoàn Kiếm = Hồ Tả Vọng."],
       img("ho_guom")),
    mc("Câu 25. Chọn đáp án chứa từ ngữ phù hợp với chỗ chấm để hoàn thành đoạn văn nêu nhận xét về nhà ở của vùng Đồng bằng Bắc Bộ.\n"
       "\"Trước đây, người dân vùng Đồng bằng Bắc Bộ thường ở trong những ngôi nhà được đắp bằng ... hoặc xây bằng gạch, mái lợp ... "
       "hoặc ... . Nhà thường có ... . Gian chính là nơi thờ cúng và ... . Những gian bên gọi là ..., dùng làm phòng ngủ hoặc chứa thóc, gạo, đồ dùng, ... .\"",
       ["bùn – tôn – ngói – bốn gian – tiếp khách – phòng", "đất – tôn – lá – ba gian – tiếp khách – buồng",
        "bùn – tôn – lá – bốn gian – tiếp khách – phòng", "đất – lá – ngói – ba gian – tiếp khách – buồng"],
       "đất – lá – ngói – ba gian – tiếp khách – buồng",
       ["Nhà truyền thống ở Đồng bằng Bắc Bộ: tường đắp bằng ĐẤT hoặc xây gạch; mái lợp LÁ (hoặc rơm, rạ) hoặc NGÓI.",
        "Nhà thường có BA GIAN. Gian giữa để thờ cúng và TIẾP KHÁCH. Hai gian bên gọi là BUỒNG.",
        "Ngày xưa chưa có mái tôn, nên mọi đáp án có chữ \"tôn\" đều sai. Chỉ còn đáp án: đất – lá – ngói – ba gian – tiếp khách – buồng.",
        "Lần thi thử con chọn đáp án đầu tiên (có \"bùn\", \"tôn\") nên bị sai. Mẹo: loại dần đáp án có từ sai rõ ràng."]),
    mc("Câu 26. Ở vườn quốc gia Tam Đảo, loài vật quý hiếm nào được đưa vào Sách đỏ Việt Nam?",
       ["Cá cóc", "Chó", "Hổ vằn", "Mèo"], "Cá cóc",
       ["Cá cóc Tam Đảo là loài vật nhỏ sống ở suối trên núi Tam Đảo, mang luôn tên của núi.",
        "Đây là loài quý hiếm, có trong Sách đỏ Việt Nam (sách ghi tên các loài cần được bảo vệ).",
        "Chó, mèo là vật nuôi. Lần thi thử con chọn \"Hổ vằn\" nên bị sai. Nhớ: Tam Đảo nổi tiếng với cá cóc Tam Đảo."]),
    mc("Câu 27. Địa điểm sau có tên gọi là:",
       ["Quảng trường Cách mạng tháng Tám", "Quảng trường Đông Kinh Nghĩa Thục", "Tất cả các đáp án đều sai", "Quảng trường Ba Đình"],
       "Quảng trường Đông Kinh Nghĩa Thục",
       ["Ảnh chụp quảng trường có đài phun nước tròn, bên cạnh Hồ Gươm, phía sau là các tòa nhà phố cổ.",
        "Đó là Quảng trường Đông Kinh Nghĩa Thục (Hà Nội).",
        "Quảng trường Ba Đình là nơi có Lăng Chủ tịch Hồ Chí Minh, rất rộng và có thảm cỏ xanh."],
       img("quang_truong")),
    mc("Câu 28. Khi tham quan Khu di tích lịch sử Đền Hùng, nhóm của Nam muốn chụp ảnh lưu niệm ở khu vực dâng hương. "
       "Nam nên đề nghị các bạn chụp ảnh như thế nào để giữ được sự trang nghiêm của khu di tích?",
       ["Nói chuyện thật to để mọi người chú ý đến nhóm.", "Tự ý trèo lên công trình để có bức ảnh đẹp hơn.",
        "Hái một cành cây mang về làm kỉ niệm.", "Giữ trật tự, đứng đúng khu vực cho phép và không chạm vào hiện vật."],
       "Giữ trật tự, đứng đúng khu vực cho phép và không chạm vào hiện vật.",
       ["Khu di tích là nơi linh thiêng, cần giữ trang nghiêm và bảo vệ.",
        "Nói to, trèo lên công trình, hái cây đều là việc làm sai.",
        "Cách đúng: giữ trật tự, đứng đúng chỗ được phép, không chạm vào hiện vật."]),
    mc("Câu 29. Đập thủy điện Sơn La được xây dựng trên dòng sông nào?",
       ["sông Thác Bà", "sông Kinh Thầy", "sông Đà", "sông Hồng"], "sông Đà",
       ["Nhà máy thủy điện Sơn La và nhà máy thủy điện Hòa Bình đều được xây trên sông Đà.",
        "Sông Đà chảy qua vùng núi Tây Bắc, có nhiều thác ghềnh nên làm được thủy điện lớn.",
        "Thác Bà là tên một hồ thủy điện ở Yên Bái, không phải tên sông."],
       img("dap_son_la", "(Ảnh: Trường Sơn, Báo Lao Động)")),
    mc("Câu 30. Nhân dịp Giỗ Tổ Hùng Vương, trường của Nam phát động phong trào \"Uống nước nhớ nguồn\". Nam được giao lựa chọn "
       "thông điệp cho áp phích tuyên truyền nhằm giúp các bạn hiểu đúng ý nghĩa của ngày lễ. Theo em, Nam nên chọn thông điệp nào dưới đây?",
       ["Giữ gìn cảnh quan – cùng xây dựng lễ hội xanh, sạch, đẹp.", "Tôn trọng nội quy – tham gia lễ hội an toàn, văn minh.",
        "Nhớ về cội nguồn – tri ân công lao dựng nước của các Vua Hùng.", "Khám phá đất Tổ – tìm hiểu những địa điểm tham quan hấp dẫn."],
       "Nhớ về cội nguồn – tri ân công lao dựng nước của các Vua Hùng.",
       ["Giỗ Tổ Hùng Vương (ngày 10 tháng 3 âm lịch) là ngày tưởng nhớ các Vua Hùng đã có công dựng nước.",
        "\"Uống nước nhớ nguồn\" là nhớ ơn người đi trước. Thông điệp đúng ý nghĩa ngày lễ nhất là \"Nhớ về cội nguồn – tri ân công lao dựng nước của các Vua Hùng\".",
        "Các thông điệp còn lại cũng tốt nhưng nói về giữ vệ sinh, an toàn, du lịch, không nói lên ý nghĩa của ngày lễ."]),
]


def sec(i, title, vi, items):
    return {"id": i, "title": title, "vi": vi, "time": 10, "type": "fill", "pts": 10,
            "en": "Câu có ô lựa chọn: bấm vào ô đúng. Câu kéo thả: kéo thẻ vào ô trống. Câu có ô gõ: gõ câu trả lời, nhớ gõ đủ dấu.",
            "viHint": "Đọc kĩ chữ KHÔNG, THỨ HAI, NHIỀU ĐÁP ÁN trong đề. Câu chọn nhiều đáp án phải chọn đủ hết các ô đúng. "
                      "Nếu thấy ít lựa chọn, kéo xuống xem còn ô nào ở dưới không.",
            "wide": True, "items": items}


exam = {
    "pageTitle": "Violympic Lich su Dia li lop 4 - Thi thu cap Truong - An Chi",
    "heading": "Violympic Lịch sử và Địa lí lớp 4 · Thi thử cấp Trường (10/12/2026) · An Chi",
    "subtitle": "Đề con đã thi thử, dựng lại từ video · 30 câu × 10 điểm = 300 điểm",
    "key": "anchi_violympic_ls_1_v1",
    "minutes": 30,
    "mode": "oneByOne",
    "grade": 4,
    "tips": {"title": "Lưu ý về đề này", "collapsed": True, "html": [
        "<div class='rule'>Đây là đề thi thử Violympic Lịch sử và Địa lí lớp 4, vòng cấp Trường. Lần thi thử ngày 10/12/2026 "
        "con được 240/300 điểm, sai câu 3, 8, 13, 24, 25, 26.</div>",
        "<div class='rule'>Câu 11, 13 và 18 hỏi về bài đọc \"Vị Xuyên - Bản hùng ca bất tử\". Bài đọc hiện dưới mỗi câu.</div>",
        "<div class='rule'><b>Nhớ:</b> đọc kĩ chữ \"không\", \"thứ hai\"; câu \"chọn nhiều đáp án\" phải chọn đủ các ô đúng "
        "và kéo xuống xem hết các lựa chọn trước khi bấm Xác nhận.</div>",
    ]},
    "sections": [
        sec(1, "Vùng Trung du và miền núi Bắc Bộ, lịch sử dựng nước", "Câu 1-10", S1),
        sec(2, "Bài đọc Vị Xuyên, Đồng bằng Bắc Bộ, Hà Nội", "Câu 11-20", S2),
        sec(3, "Khí hậu, Hà Nội, nhà ở, di tích", "Câu 21-30", S3),
    ],
}

n = sum(len(s["items"]) for s in exam["sections"])
assert n == 30, n
OUT.write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK", OUT, n, "câu")
