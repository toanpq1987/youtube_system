# -*- coding: utf-8 -*-
"""Nội dung ôn thi BBB khối 4 Vòng Quốc gia (20/12/2026) cho An Chi.

Sinh baitap/noi_dung_bbb4.json (web hoctap đọc phần Kiến thức) rồi dựng file Word On_tap_BBB4_AnChi_VQG.docx
bằng script của skill tong-hop-on-tap. Tên các dạng (heading) phải trùng DANG trong make_de_bbb4.py để link "Ôn lại" trên web tìm đúng.

    python baitap/make_noi_dung_bbb4.py
"""
import json
import pathlib
import subprocess
import sys

BT = pathlib.Path(__file__).resolve().parent
ROOT = BT.parent


def H(text, level=2):
    return {"type": "heading", "text": text, "level": level}


def P(text, bold=False):
    return {"type": "paragraph", "text": text, "bold": bold}


def R(*parts):
    return {"type": "rich", "parts": [[t, i % 2 == 0] for i, t in enumerate(parts)]}


def B(*items):
    return {"type": "bullets", "items": list(items)}


def BOX(title, *lines, fill="EAF3E6"):
    return {"type": "box", "title": title, "lines": list(lines), "fill": fill}


def TB(header, rows, widths=None):
    t = {"type": "table", "header": header, "rows": rows}
    if widths:
        t["widths"] = widths
    return t


def dang(title, nhan_biet, cach, vi_du, loi, anchi=None):
    """Một dạng: Nhận biết, Cách làm, Ví dụ (một hay nhiều hộp), Lỗi hay gặp, ghi chú riêng cho An Chi."""
    out = [H(title), R("Nhận biết: ", nhan_biet), B(*cach)]
    for v in vi_du:
        out.append(BOX("Ví dụ", *v))
    out.append(R("Lỗi hay gặp: ", loi))
    if anchi:
        out.append(BOX("An Chi chú ý", anchi, fill="FDECEA"))
    return out


def vd(de, dich, *giai, dap_so):
    return [["Đề: ", de], ["Nghĩa: ", dich]] + list(giai) + [["Đáp số: ", dap_so]]


S = []

# ------------------------------------------------------------------ Phần 1
S.append({"heading": "Phần 1. Thông tin kỳ thi và lịch ôn 11 ngày", "level": 1, "blocks": [
    TB(["Mục", "BBB Vòng Quốc gia, khối 4"], [
        ["Ngày thi", "Chủ nhật 20/12/2026 (theo thông báo của Ban tổ chức)"],
        ["Số câu, thời gian", "25 câu điền đáp án, làm trong 75 phút"],
        ["Cấu trúc và điểm", "Phần A: câu 1 đến 10, mỗi câu 4 điểm. Phần B: câu 11 đến 20, mỗi câu 5 điểm. Phần C: câu 21 đến 25, mỗi câu 7 điểm. Tổng 125 điểm"],
        ["Trừ điểm", "Trả lời sai hoặc bỏ trống KHÔNG bị trừ điểm, nên câu nào cũng phải ghi một đáp án"],
        ["Ngôn ngữ", "Đề tiếng Anh, có ghi kèm nghĩa tiếng Việt của các từ khóa"],
        ["Hình thức", "Theo Sổ tay BBB: thi online tại nhà, có giám thị trông qua Zoom, bật camera và micro suốt giờ thi. Học sinh lớp 4 tự đăng nhập và tự đọc đề, giám thị không đọc hay dịch đề giúp"],
        ["Được dùng", "Giấy nháp trắng (hủy sau giờ thi trước giám thị). Không dùng máy tính bỏ túi, không chụp ảnh đề"],
        ["Giải thưởng", "Vàng: 8% thí sinh điểm cao nhất; Bạc: 16% tiếp theo; Đồng: 24% tiếp theo; Khuyến khích: từ 20 điểm. Đạt giải thì được thi Vòng Quốc tế (30 câu, 90 phút, 150 điểm)"],
    ], [4, 13]),
    H("Đề BBB khác đề TIMO con vừa thi ở chỗ nào?"),
    TB(["", "TIMO (06/12)", "BBB (20/12)"], [
        ["Số câu, thời gian", "25 câu, 90 phút", "25 câu, 75 phút: ít thời gian hơn, khoảng 3 phút mỗi câu"],
        ["Thứ tự câu", "Chia theo mảng: câu 1 đến 5 logic, 6 đến 10 số học...", "TRỘN các mảng, xếp từ dễ đến khó: Phần A dễ, Phần B vừa, Phần C khó"],
        ["Điểm", "Câu nào cũng 4 điểm", "Câu khó nhiều điểm hơn: 4, 5 rồi 7 điểm"],
        ["Dạng hay có thêm", "", "Ước chung lớn nhất, bội chung nhỏ nhất; chia có dư; số nguyên tố; trung bình khi bỏ bớt người; kim đồng hồ trùng nhau; tách số thành tổng; đôi tất"],
    ], [4, 6, 7]),
    P("Phần lớn các dạng giống hệt TIMO, nên con đã có nền. Tài liệu này đi theo 23 dạng của đề BBB (Phần 2). Dạng nào có hộp đỏ \"An Chi chú ý\" là dạng con đã sai ở các đề TIMO trên web, cần ôn kỹ."),
    H("Lịch ôn gợi ý (mỗi ngày 45 đến 60 phút)"),
    TB(["Ngày", "Ôn gì", "Làm đề trên web"], [
        ["Thứ Tư 09/12", "Phần 1, Phần 3. Dạng 12, 13 (bội chung, ước chung, chia hết: phần mới so với TIMO)", "Đề luyện 1: câu 11 đến 15"],
        ["Thứ Năm 10/12", "Dạng 1 đến 6 (tư duy logic)", "Đề luyện 1: làm hết, xem cách giải câu sai"],
        ["Thứ Sáu 11/12", "Dạng 16, 17, 22, 23 (đếm hình, chu vi, đồng hồ, tách số)", ""],
        ["Thứ Bảy 12/12", "Đọc lại Phần 3 (chiến thuật 75 phút)", "Thi thử Vòng Quốc gia số 1 (làm một mạch 75 phút)"],
        ["Chủ nhật 13/12", "Dạng 2, 6, 10, 15 (dạng con hay sai)", "Đề luyện 2"],
        ["Thứ Hai 14/12", "Dạng 18 đến 21 (tổ hợp)", "Đề luyện 3"],
        ["Thứ Ba 15/12", "", "Thi thử Vòng Quốc gia số 2"],
        ["Thứ Tư 16/12", "Đọc lại các hộp \"An Chi chú ý\"", "Luyện lại câu sai"],
        ["Thứ Năm 17/12", "", "Thi thử Vòng Quốc gia số 3"],
        ["Thứ Sáu 18/12", "Phiếu cô đọng BBB (2 mặt)", "Luyện lại câu sai"],
        ["Thứ Bảy 19/12", "Đọc phiếu cô đọng, Phần 4 (từ khóa). Thử máy: camera, micro, Zoom, mạng. Ngủ sớm", ""],
    ], [3, 8, 6]),
]})

# ------------------------------------------------------------------ Phần 2: các dạng
I = []
I += dang("1. Tìm quy luật dãy số", "sequence, pattern, term, the number to represent \"?\", square numbers (số chính phương: 1, 4, 9, 16...).",
          [["Bước 1: ", "Tính khoảng cách giữa hai số liền nhau (lấy số sau trừ số trước) và viết ra dưới dãy."],
           ["Bước 2: ", "Khoảng cách bằng nhau thì cộng đều. Khoảng cách tăng đều (3, 6, 9...) thì khoảng cách tiếp theo cũng tăng như vậy."],
           ["Bước 3: ", "Không thấy quy luật cộng thì thử: gấp đôi, số sau bằng tổng hai số trước, số = số thứ tự × số thứ tự."],
           ["Nhớ: ", "Tổng các số lẻ liên tiếp bắt đầu từ 1: có bao nhiêu số lẻ thì tổng bằng số đó nhân với chính nó. Ví dụ 1 + 3 + 5 + 7 = 4 × 4 = 16."],
           ["Thử lại: ", "Tìm được số \"?\" rồi phải thử với số đứng SAU nó trong dãy."],
           ["Dãy hình lặp lại: ", "tìm nhóm lặp (▲ ▲ ● ■ ■ có 5 hình), chia số hình cho số hình một nhóm; số dư cho biết thêm mấy hình đầu của nhóm."],
           ["Quy luật phép nhân: ", "11 × 11 = 121; 111 × 111 = 12321; 1111 × 1111 = 1234321. 1 + 2 + ... + 30 + ... + 2 + 1 = 30 × 30."]],
          [vd("2, 5, 11, 20, 32, ?, 65", "Tìm số thay cho dấu \"?\".", "Khoảng cách: 5 − 2 = 3; 11 − 5 = 6; 20 − 11 = 9; 32 − 20 = 12. Khoảng cách tăng thêm 3 mỗi lần, tiếp theo là 15 rồi 18.",
              "? = 32 + 15 = 47. Thử lại: 47 + 18 = 65. Đúng.", dap_so="47"),
           vd("Find 1 + 3 + 5 + ... + 17 + 19.", "Tính tổng các số lẻ từ 1 đến 19.", "Số các số lẻ: (19 − 1) : 2 + 1 = 10.", "Tổng = 10 × 10 = 100.", dap_so="100")],
          "chỉ nhìn hai số đầu đã đoán; quên thử lại với số đứng sau dấu \"?\".",
          "Ở TIMO con mới đúng khoảng 1 phần 4 số câu quy luật. Luôn viết khoảng cách ra dưới dãy, đừng nhẩm.")
I += dang("2. Thứ trong tuần, ngày tháng", "today, yesterday, the day before yesterday (hôm kia), tomorrow, the day after tomorrow (ngày kia), days later (sau), days ago (trước), which day of the week.",
          [["Bước 1: ", "Tìm thứ của HÔM NAY trước. Hôm kia là thứ Sáu thì hôm nay là Chủ nhật; ngày kia là thứ Hai thì hôm nay là thứ Bảy."],
           ["Bước 2: ", "Chia số ngày cho 7. Số tuần tròn không làm đổi thứ; chỉ cần số dư."],
           ["Bước 3: ", "\"later\" (sau) thì đếm TIẾN số ngày dư; \"ago\" (trước) thì đếm LÙI số ngày dư."],
           ["Qua tháng: ", "Cộng số ngày từng tháng. Tháng 4, 6, 9, 11 có 30 ngày; tháng 2 có 28 ngày (năm 2028 có 29 ngày); các tháng còn lại 31 ngày."],
           ["Ghi đáp án: ", "bằng tiếng Anh, viết hoa chữ đầu: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday."]],
          [vd("The day after tomorrow is Monday. Which day of the week was it 100 days ago?", "Ngày kia là thứ Hai. 100 ngày trước là thứ mấy?",
              "Ngày kia là thứ Hai, nên hôm nay là thứ Bảy.", "100 = 7 × 14 + 2. Lùi 14 tuần vẫn là thứ Bảy, lùi tiếp 2 ngày: thứ Sáu, thứ Năm.", dap_so="Thursday"),
           vd("1 January 2027 is a Friday. Which day of the week is 1 April 2027?", "1 tháng 1 năm 2027 là thứ Sáu. 1 tháng 4 năm 2027 là thứ mấy?",
              "Từ 1 tháng 1 đến 1 tháng 4 là cả tháng 1, 2, 3: 31 + 28 + 31 = 90 ngày.", "90 = 7 × 12 + 6. Từ thứ Sáu đếm tiến 6 ngày: thứ Bảy, Chủ nhật, thứ Hai, Ba, Tư, Năm.", dap_so="Thursday")],
          "\"ago\" mà vẫn đếm tiến; nhầm \"ngày kia\" với \"ngày mai\"; đếm số ngày giữa hai ngày bị thừa hoặc thiếu 1.",
          "Ở TIMO con sai 2 câu ngày tháng (ghi Wednesday thay vì Monday, Monday thay vì Thursday). Mỗi lần làm, viết rõ phép chia cho 7 và đếm từng ngày ra nháp.")
I += dang("3. Tính ngược từ cuối, xếp hàng, cưa gỗ, năng suất, đoán số", "finally ... left, originally, one half ... more / less; in front of, behind, on the left, rectangle formation; cut into ... sections, trees at both ends; workers ... days; guessed the number, digits are correct, right place.",
          [["Tính ngược: ", "Đi từ kết quả cuối lên. Cộng thành trừ, trừ thành cộng, nhân thành chia, chia thành nhân."],
           ["Một nửa thêm, bớt: ", "Ăn \"một nửa thêm 5\" thì phần còn lại là \"một nửa bớt 5\". Ăn \"một nửa bớt 3\" thì phần còn lại là \"một nửa thêm 3\". Tìm một nửa rồi nhân 2."],
           ["Xếp hàng: ", "Số bạn trong một hàng = số bạn phía trước + số bạn phía sau + 1 (chính bạn đó). Đội hình chữ nhật: số bạn một hàng ngang × số hàng."],
           ["Cưa gỗ: ", "Số lần cưa = số đoạn − 1. Thời gian tính theo số lần cưa."],
           ["Trồng cây: ", "Trồng cả hai đầu: số cây = số khoảng + 1. Hai bên đường thì nhân 2."],
           ["Năng suất (người – ngày): ", "đổi ra số \"ngày công\": 6 người làm 10 ngày là 60 ngày công; 15 người làm thì mất 60 : 15 = 4 ngày. Nhiều người hơn thì ít ngày hơn."],
           ["Đoán số: ", "bỏ hết các chữ số trong lần đoán \"không chữ số nào đúng\"; xét lần đoán có nhiều chữ số đúng; chia trường hợp, mỗi trường hợp thử lại với TẤT CẢ các lần đoán."]],
          [vd("It takes 24 minutes to cut a pipe into 5 sections. How many minutes to cut it into 9 sections?", "Cưa ống thành 5 đoạn mất 24 phút. Cưa thành 9 đoạn mất bao lâu?",
              "5 đoạn thì cưa 4 lần, mỗi lần 24 : 4 = 6 phút.", "9 đoạn thì cưa 8 lần: 8 × 6 = 48 phút.", dap_so="48"),
           vd("18 children stand in a line. 7 children are in front of An. How many children are behind An?", "18 bạn xếp một hàng, có 7 bạn đứng trước An. Có bao nhiêu bạn đứng sau An?",
              "Bớt 7 bạn phía trước và chính An: 18 − 7 − 1 = 10.", dap_so="10")],
          "quên cộng 1 (chính bạn được nhắc tên) hoặc quên trừ 1 khi cưa; tính ngược mà giữ nguyên \"thêm\", \"bớt\".",
          "Ở TIMO con ghi 25 cho câu trồng cây hai bên đường (đúng là 26): một bên có 13 cây, phải nhân 2 sau khi đã cộng 1.")
I += dang("4. Giả thiết tạm, thừa – thiếu: gà thỏ, tiền xu, chia đồ", "chickens and rabbits, heads, legs; $2 coins and $5 coins, worth ... in total; motorbikes and cars, wheels; if each gets 7, 4 are left; if each gets 9, 6 are short; marks are deducted for a wrong answer.",
          [["Bước 1: ", "Đề hỏi loại nào thì giả sử TẤT CẢ là loại kia."],
           ["Bước 2: ", "Tính tổng (chân, tiền, ki-lô-gam) khi giả sử, so với thực tế để thấy thừa hay thiếu bao nhiêu."],
           ["Bước 3: ", "Lấy phần thừa (hoặc thiếu) chia cho chênh lệch của MỘT con (một đồng xu, một hộp). Kết quả là số của loại đề hỏi."],
           ["Bước 4: ", "Thử lại cả tổng số con và tổng số chân (số tiền)."],
           ["Thừa – thiếu (chia đồ): ", "mỗi bạn 7 cái thì thừa 4, mỗi bạn 9 cái thì thiếu 6. Mỗi bạn thêm 2 cái cần thêm 4 + 6 = 10 cái, nên có 10 : 2 = 5 bạn, số đồ là 5 × 7 + 4 = 39. Cả hai lần đều thừa (hoặc đều thiếu) thì lấy hiệu thay vì tổng."],
           ["Thi có trừ điểm: ", "giả sử đúng hết; mỗi câu sai mất cả điểm được cộng lẫn điểm bị trừ (đúng 5, sai trừ 2 thì mỗi câu sai mất 7 điểm)."]],
          [vd("Lan has 20 coins of $2 and $5 worth $64 in total. How many $5 coins does she have?", "Lan có 20 đồng xu loại 2 đô-la và 5 đô-la, tổng 64 đô-la. Có bao nhiêu đồng 5 đô-la?",
              "Đề hỏi xu 5 đô-la, nên giả sử cả 20 xu là xu 2 đô-la: 20 × 2 = 40 đô-la.", "Còn thiếu 64 − 40 = 24 đô-la. Mỗi xu 5 đô-la hơn xu 2 đô-la 3 đô-la, nên có 24 : 3 = 8 xu 5 đô-la.",
              "Thử lại: 8 × 5 + 12 × 2 = 40 + 24 = 64. Đúng.", dap_so="8")],
          "giả sử nhầm loại nên ra số con của loại kia; đề hỏi loại còn lại mà quên lấy tổng trừ đi.",
          "Câu tiền xu ở TIMO con làm sai. Tiền xu làm y hệt gà thỏ: \"chân\" đổi thành \"đô-la\".")
I += dang("5. Bài toán về tuổi", "years ago, years later, this year, the sum of their ages; father's age ... is equal to mother's age ....",
          [["Nhớ: ", "Hiệu số tuổi của hai người không bao giờ đổi."],
           ["Tuổi A mấy năm trước bằng tuổi B mấy năm sau: ", "A hơn B (số năm trước + số năm sau) tuổi."],
           ["Biết tổng và hiệu: ", "số lớn = (tổng + hiệu) : 2; số bé = tổng − số lớn."],
           ["Mấy năm nữa: ", "tổng tuổi hai người tăng thêm 2 lần số năm (mỗi người thêm bấy nhiêu tuổi)."]],
          [vd("Mother is 26 years older than her son. In 4 years, the sum of their ages will be 50. How old is the son now?", "Mẹ hơn con 26 tuổi. 4 năm nữa, tổng tuổi hai mẹ con là 50. Hiện nay con bao nhiêu tuổi?",
              "4 năm nữa: tổng 50, hiệu vẫn là 26. Tuổi con lúc đó: (50 − 26) : 2 = 12.", "Hiện nay con: 12 − 4 = 8 tuổi.", dap_so="8")],
          "lấy hiệu hai số năm thay vì cộng khi một mốc ở trước, một mốc ở sau; tìm ra tuổi năm sau mà quên đổi về năm nay.")
I += dang("6. Trung bình cộng", "average, on average, the average mark, not counting, at most how many students can get 100 marks.",
          [["Nhớ: ", "Đổi trung bình ra TỔNG ngay: tổng = trung bình × số lượng."],
           ["Tìm số còn lại: ", "lấy tổng trừ các số đã biết."],
           ["Bỏ bớt người được 0 điểm: ", "tổng không đổi, chỉ bớt số người, rồi chia lại."],
           ["Hai nhóm: ", "KHÔNG lấy trung bình của hai trung bình. Tính tổng điểm từng nhóm, cộng lại, chia cho tổng số người."],
           ["Chọn 3 trong 4 số: ", "cộng các tổng của mọi bộ 3 số; mỗi số có mặt 3 lần, nên chia 3 được tổng 4 số."],
           ["Nhiều nhất bao nhiêu bạn được 100 điểm: ", "giả sử cả lớp được điểm thấp nhất; mỗi bạn đổi lên 100 điểm thì tổng tăng (100 − điểm thấp nhất); chia, lấy phần nguyên."]],
          [vd("The average weight of 3 children is 35 kg. With their teacher, the average weight of the 4 people is 40 kg. How heavy is the teacher?", "Trung bình 3 bạn nặng 35 kg. Thêm cô giáo, trung bình 4 người là 40 kg. Cô nặng bao nhiêu?",
              "Tổng 4 người: 4 × 40 = 160 kg. Tổng 3 bạn: 3 × 35 = 105 kg.", "Cô nặng: 160 − 105 = 55 kg.", dap_so="55"),
           vd("The average mark of 25 students is 72. If we do not count 5 students with 0 marks, what is the average?", "Trung bình 25 bạn là 72 điểm. Không tính 5 bạn 0 điểm thì trung bình là bao nhiêu?",
              "Tổng điểm: 25 × 72 = 1800. Bỏ 5 bạn 0 điểm, tổng vẫn 1800, còn 20 bạn.", "Trung bình: 1800 : 20 = 90.", dap_so="90")],
          "lấy trung bình của các trung bình; chia có dư mà làm tròn lên.")
S.append({"heading": "Phần 2. Các dạng toán · I. Tư duy logic", "level": 1, "blocks": [
    P("Mỗi dạng gồm: Nhận biết (cụm tiếng Anh hay gặp trong đề), Cách làm từng bước, Ví dụ có lời giải, Lỗi hay gặp. Con che lời giải, tự làm Ví dụ ra nháp rồi mới so.")] + I})

II = []
II += dang("7. Tính nhanh: thừa số chung, gộp phép chia", "Find the value of ... có nhiều tích chung một thừa số, hoặc nhiều phép chia cùng số chia.",
           [["Thừa số chung: ", "7 × 23 + 7 × 77 = 7 × (23 + 77) = 7 × 100. Số đứng một mình thì viết thành số đó × 1 (48 = 48 × 1)."],
            ["Tách cho lộ thừa số chung: ", "12 × 24 = 6 × 48 (vì 12 = 6 × 2); 75 × 52 = 25 × 156 (vì 75 = 25 × 3)."],
            ["Cùng số chia: ", "45 : 9 + 18 : 9 − 9 : 9 = (45 + 18 − 9) : 9 = 54 : 9 = 6."],
            ["Khác số chia: ", "nhân (hoặc chia) cả số bị chia và số chia với cùng một số cho giống nhau: 15 : 4 = 30 : 8."],
            ["Số tròn: ", "25 × 4 = 100; 125 × 8 = 1000. Tách thừa số để ghép ra số tròn."]],
           [vd("48 × 13 − 48 + 24 × 8", "Tính nhanh.", "48 = 48 × 1; 24 × 8 = 24 × 2 × 4 = 48 × 4.", "48 × 13 − 48 × 1 + 48 × 4 = 48 × (13 − 1 + 4) = 48 × 16 = 768.", dap_so="768"),
            vd("15 : 4 + 21 : 8 − 3 : 8", "Tính nhanh.", "Đưa về cùng chia cho 8: 15 : 4 = 30 : 8.", "(30 + 21 − 3) : 8 = 48 : 8 = 6.", dap_so="6")],
           "quên số đứng một mình là \"số × 1\"; nhân số bị chia mà quên nhân số chia; 120 : 2 + 120 : 4 KHÔNG bằng 120 : (2 + 4).",
           "Ở TIMO con sai câu 25 × 47 − 25 + 50 × 27 (ghi 1900, đúng là 2500) và câu chia 21 : 14 + 25 : 2 − ... (ghi 651). Viết ra đủ từng bước tách thừa số.")
II += dang("8. Dãy số cách đều, tổng dãy số", "consecutive numbers (số liên tiếp), consecutive even numbers, arithmetic sequence; 5 + 11 + 17 + ... + 95; using the method S = 2 × S − S.",
           [["Số các số: ", "(số cuối − số đầu) : khoảng cách + 1."],
            ["Tổng: ", "(số đầu + số cuối) × số các số : 2."],
            ["Biết tổng của mấy số liên tiếp (số lẻ các số): ", "số ở giữa = tổng : số các số. Rồi đếm ra hai bên."],
            ["Số chẵn các số: ", "lấy trung bình = tổng : số các số; hai số giữa nằm hai bên số trung bình."],
            ["Dãy cộng trừ xen kẽ: ", "ghép từng cặp hai số liền nhau; đếm số cặp; số lẻ ra thì tính riêng."],
            ["Dãy gấp đôi, gấp ba (S = 2 × S − S): ", "1 + 2 + 4 + ... + 256 = 512 − 1 = 511 (số tiếp theo của dãy trừ số đầu). Dãy gấp ba thì chia thêm cho 2."]],
           [vd("3 + 7 + 11 + ... + 75 + 79", "Tính tổng.", "Số các số: (79 − 3) : 4 + 1 = 20.", "Tổng: (3 + 79) × 20 : 2 = 82 × 10 = 820.", dap_so="820"),
            vd("The sum of 5 consecutive numbers is 115. Find the largest one.", "Tổng của 5 số liên tiếp là 115. Tìm số lớn nhất.",
               "Số ở giữa: 115 : 5 = 23. Năm số là 21, 22, 23, 24, 25.", dap_so="25")],
           "quên cộng 1 khi đếm số các số; số các số lẻ thì quên số đứng một mình khi ghép cặp.",
           "Câu tổng các số liên tiếp ở TIMO con chưa làm đúng câu nào, và câu cộng trừ xen kẽ con ghi 62 (đúng 26). Luôn đếm số các số trước, rồi mới ghép cặp.")
II += dang("9. Phép toán mới", "Define a ⊗ b = ...; If 3 ⊙ 4 = 3 + 5 + 7 + 9 ... find ....",
           [["Cho bằng công thức: ", "thay ĐÚNG số vào đúng chữ: số đứng trước vào chữ đứng trước."],
            ["Có ngoặc: ", "tính trong ngoặc trước, rồi lấy kết quả đó làm số mới."],
            ["Cho bằng ví dụ: ", "nhìn ví dụ tìm vai trò hai số: số thứ nhất thường là số bắt đầu, số thứ hai là có bao nhiêu số; xem các số tăng thêm bao nhiêu."]],
           [vd("Define a ⊗ b = a × 2 + b. Find (3 ⊗ 1) ⊗ 4.", "Tính (3 ⊗ 1) ⊗ 4.", "Trong ngoặc: 3 ⊗ 1 = 3 × 2 + 1 = 7.", "Rồi 7 ⊗ 4 = 7 × 2 + 4 = 18.", dap_so="18"),
            vd("If 2 ▼ 3 = 2 + 3 + 4 and 5 ▼ 2 = 5 + 6, find 4 ▼ 4.", "Tính 4 ▼ 4.", "Số thứ nhất là số bắt đầu, số thứ hai là có mấy số, các số liền nhau.", "4 ▼ 4 = 4 + 5 + 6 + 7 = 22.", dap_so="22")],
           "tính ngoặc ngoài trước; đổi chỗ hai số.")
II += dang("10. Viết nhầm số, chữ thay chữ số", "wrongly writes ... as ...; each letter represents a different digit.",
           [["Viết nhầm số bị chia: ", "số chia không bị nhầm. Số chia = (số bị chia viết nhầm − số dư) : thương nhầm. Rồi chia lại số đúng."],
            ["Viết nhầm một thừa số: ", "thừa số tăng bao nhiêu thì tích tăng bấy nhiêu lần thừa số kia."],
            ["Viết nhầm chữ số khi cộng: ", "chữ số hàng đơn vị nhầm thì lệch bấy nhiêu đơn vị; hàng chục nhầm thì lệch bấy nhiêu CHỤC."],
            ["Chữ thay chữ số: ", "xét hàng đơn vị và hàng cao nhất trước, nhớ số nhớ; chữ khác nhau là chữ số khác nhau; tìm xong thử lại."]],
           [vd("An multiplied a number by 24 but wrote 24 as 42. The result was 360 more than the correct one. What is the correct product?", "An nhân một số với 24 nhưng viết nhầm thành 42, tích tăng 360. Tích đúng?",
               "Thừa số tăng 42 − 24 = 18, nên tích tăng 18 lần số kia: số kia = 360 : 18 = 20.", "Tích đúng: 20 × 24 = 480.", dap_so="480"),
            vd("A5 + 4B = 92. Find A and B.", "Mỗi chữ là một chữ số.", "Hàng đơn vị: 5 + B có tận cùng là 2, nên 5 + B = 12, B = 7, nhớ 1.", "Hàng chục: A + 4 + 1 = 9, nên A = 4. Thử lại: 45 + 47 = 92.", dap_so="A = 4, B = 7")],
           "dùng số bị chia đúng để tìm số chia; quên số nhớ.",
           "Ở TIMO con chưa làm đúng câu viết nhầm chữ số nào; ở Violympic con cũng sai câu chữ thay chữ số. Làm chậm, viết từng hàng ra nháp.")
S.append({"heading": "Phần 2. Các dạng toán · II. Số học", "level": 1, "blocks": II})

III = []
III += dang("11. Tổng – tỉ, hiệu – tỉ", "A is 8 times of B (A gấp 8 lần B), their sum is, the difference between A and B, the product of A and B.",
            [["Bước 1: ", "Coi số bé là 1 phần, số lớn là bấy nhiêu phần (gấp 8 lần thì là 8 phần). Vẽ sơ đồ đoạn thẳng."],
             ["Biết tổng: ", "1 phần = tổng : (số phần của số lớn + 1)."],
             ["Biết hiệu: ", "1 phần = hiệu : (số phần của số lớn − 1)."],
             ["Biết tích: ", "A = 7 × B thì A × B = 7 × B × B; tìm B × B = tích : 7, rồi tìm B."],
             ["Đọc kỹ đề hỏi số nào: ", "tìm được 1 phần (số bé) rồi, đề hỏi số lớn thì nhân thêm."]],
            [vd("The sum of A and B is 255. A is 4 times of B. Find A.", "Tổng 255, A gấp 4 lần B. Tìm A.", "1 phần = 255 : (4 + 1) = 51, đó là B.", "A = 51 × 4 = 204.", dap_so="204"),
             vd("The difference between A and B is 150. A is 6 times of B. Find B.", "Hiệu 150, A gấp 6 lần B. Tìm B.", "1 phần = 150 : (6 − 1) = 30.", dap_so="30")],
            "cộng số phần khi đề cho hiệu; tìm được 1 phần đã trả lời luôn khi đề hỏi số lớn.")
III += dang("12. Bội chung, ước chung, tìm số theo số dư", "highest common factor (ước chung lớn nhất), lowest common multiple hoặc least common multiple (bội chung nhỏ nhất), remainder (số dư), divided by ... to get a remainder of ....",
            [["Ước chung lớn nhất của hai số: ", "số LỚN NHẤT mà cả hai số đều chia hết cho nó. Ví dụ 12 và 18 đều chia hết cho 6, và không có số nào lớn hơn 6 làm được vậy."],
             ["Bội chung nhỏ nhất của hai số: ", "số NHỎ NHẤT (khác 0) chia hết cho cả hai số. Ví dụ 36 chia hết cho cả 12 và 18."],
             ["Cách tìm: ", "tách mỗi số thành tích các số nguyên tố (12 = 2 × 2 × 3; 18 = 2 × 3 × 3). Ước chung lớn nhất lấy phần CHUNG: 2 × 3 = 6. Bội chung nhỏ nhất lấy ĐỦ mọi thừa số, mỗi thừa số lấy số lần nhiều nhất: 2 × 2 × 3 × 3 = 36."],
             ["Cách nhanh cho bội chung nhỏ nhất: ", "viết các số chia hết cho số lớn (18, 36, 54...), số đầu tiên chia hết cho số bé là đáp án."],
             ["Chia cho nhiều số mà cùng số dư: ", "bớt số dư đi thì số đó chia hết cho tất cả, tức là chia hết cho bội chung nhỏ nhất của các số chia. Tìm bội đó rồi cộng số dư."],
             ["Số có 3 chữ số: ", "nhỏ nhất thì tìm bội đầu tiên không nhỏ hơn 100 − số dư; lớn nhất thì tìm bội lớn nhất không quá 999 − số dư."]],
            [vd("Find the highest common factor and the lowest common multiple of 12 and 18.", "Tìm ước chung lớn nhất và bội chung nhỏ nhất của 12 và 18.", "12 = 2 × 2 × 3; 18 = 2 × 3 × 3.",
                "Ước chung lớn nhất: 2 × 3 = 6. Bội chung nhỏ nhất: 2 × 2 × 3 × 3 = 36.", dap_so="6 và 36"),
             vd("A 3-digit number is divided by 4 and by 6 to get a remainder of 3. Find the minimum value.", "Số có 3 chữ số nhỏ nhất chia cho 4 và cho 6 đều dư 3.",
                "Bội chung nhỏ nhất của 4 và 6 là 12. Số cần tìm bớt 3 thì chia hết cho 12 và không nhỏ hơn 100 − 3 = 97.", "Bội của 12 đầu tiên từ 97 trở lên là 108. Số cần tìm: 108 + 3 = 111.",
                "Thử lại: 111 : 4 = 27 dư 3; 111 : 6 = 18 dư 3. Đúng.", dap_so="111")],
            "nhầm ước chung với bội chung; nhân hai số với nhau để ra bội chung (4 × 6 = 24 là SAI, đúng là 12); quên cộng lại số dư.",
            "Dạng này TIMO ít ra nhưng BBB năm nào cũng có ở Phần A. Con học kỹ hai từ: factor (ước) và multiple (bội).")
III += dang("13. Đếm số chia hết, tìm chữ số theo dấu hiệu chia hết", "how many numbers ... are divisible by 4 or 9 (either ... or), divisible by both 3 and 4, neither ... nor (không chia hết cho cả hai); 2026A2025 is divisible by 45.",
            [["Đếm số chia hết cho m từ 1 đến N: ", "N : m, lấy phần thương (bỏ số dư)."],
             ["Chia hết cho cả a và b (both): ", "là chia hết cho bội chung nhỏ nhất của a và b (cả 4 và 6 là chia hết cho 12, không phải 24)."],
             ["Chia hết cho a hoặc b (either ... or): ", "số chia hết cho a + số chia hết cho b − số chia hết cho cả hai (vì bị đếm hai lần)."],
             ["Không chia hết cho a và không chia hết cho b (neither ... nor): ", "tất cả các số − số chia hết cho a hoặc b."],
             ["Dấu hiệu: ", "cho 2: chữ số cuối chẵn; cho 5: cuối là 0 hoặc 5; cho 4: hai chữ số cuối tạo số chia hết cho 4; cho 8: ba chữ số cuối; cho 3 và 9: tổng các chữ số."],
             ["Tìm chữ số: ", "tách số chia lớn thành hai số dễ: 36 = 4 × 9; 45 = 5 × 9; 72 = 8 × 9; 22 = 2 × 11. Làm dấu hiệu chữ số cuối trước, tổng các chữ số sau."]],
            [vd("How many integers from 1 to 100 are divisible by either 2 or 3?", "Từ 1 đến 100 có bao nhiêu số chia hết cho 2 hoặc 3?",
                "Chia hết cho 2: 50 số. Chia hết cho 3: 100 : 3 = 33 dư 1, có 33 số. Chia hết cho cả 2 và 3 (cho 6): 100 : 6 = 16 dư 4, có 16 số.", "Kết quả: 50 + 33 − 16 = 67.", dap_so="67"),
             vd("5A3B is divisible by 45. Find all such numbers.", "Tìm các số dạng 5A3B chia hết cho 45.", "45 = 5 × 9. Chia hết cho 5: B = 0 hoặc 5.",
                "B = 0: 5 + A + 3 + 0 = 8 + A chia hết cho 9, A = 1, số 5130. B = 5: 13 + A chia hết cho 9, A = 5, số 5535.", dap_so="5130 và 5535")],
            "đếm hai lần các số chia hết cho cả hai; nhân hai số chia (4 × 6) thay vì tìm bội chung nhỏ nhất; chỉ xét một dấu hiệu khi số chia là tích.",
            "Ở TIMO con sai cả 2 câu \"both\" và \"or\" (ghi 41 thay vì 167). Mỗi lần gặp \"or\" thì viết đủ 3 con số: chia hết cho a, cho b, cho cả hai.")
III += dang("14. Ước số, số nguyên tố", "factors, positive factors, prime number, A and B are prime numbers.",
            [["Số nguyên tố: ", "số lớn hơn 1 chỉ chia hết cho 1 và chính nó: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47. Chỉ có 2 là số nguyên tố chẵn."],
             ["Mẹo: ", "Hai số nguyên tố có tổng là số lẻ thì một số phải là 2."],
             ["Đếm số ước: ", "tách số thành tích các số nguyên tố, đếm mỗi số xuất hiện mấy lần, cộng 1 vào từng số lần rồi nhân lại. 60 = 2 × 2 × 3 × 5: (2 + 1) × (1 + 1) × (1 + 1) = 12 ước."],
             ["Kiểm tra: ", "liệt kê theo cặp: 1 × 60, 2 × 30, 3 × 20, 4 × 15, 5 × 12, 6 × 10: 6 cặp, 12 ước. Số bằng một số nhân chính nó (36, 144) thì có số ước lẻ."]],
            [vd("A and B are prime numbers and A × B = 91. Find A + B.", "A, B là số nguyên tố, A × B = 91. Tính A + B.", "Thử chia 91 cho 2, 3, 5, 7: 91 = 7 × 13.", "A + B = 7 + 13 = 20.", dap_so="20")],
            "quên ước 1 và chính số đó; quên cộng 1 vào số lần xuất hiện; nghĩ 1 là số nguyên tố.",
            "Ở TIMO con đếm số ước của 144 ra 16 (đúng là 15). 144 = 12 × 12 nên số ước phải là số lẻ.")
III += dang("15. Chữ số tận cùng", "unit digit, the last digit, last 2 digits of a product.",
            [["Nhớ: ", "chữ số tận cùng của tích chỉ phụ thuộc chữ số tận cùng của các thừa số."],
             ["Nhân nhiều số giống nhau, chữ số cuối lặp lại theo nhóm: ", "số 2: 2, 4, 8, 6. Số 3: 3, 9, 7, 1. Số 4: 4, 6. Số 7: 7, 9, 3, 1. Số 8: 8, 4, 2, 6. Số 9: 9, 1. Số 0, 1, 5, 6 giữ nguyên."],
             ["Cách làm: ", "chia số thừa số cho độ dài nhóm; dư 1 lấy chữ số thứ nhất của nhóm, dư 2 lấy thứ hai...; dư 0 lấy chữ số CUỐI của nhóm."],
             ["Có 5 và số chẵn: ", "tích tận cùng là 0. Có 5 và toàn số lẻ: tích tận cùng là 5."]],
            [vd("Find the unit digit of 7 × 7 × ... × 7 (22 sevens).", "Chữ số hàng đơn vị của tích 22 số 7.", "Nhóm của số 7: 7, 9, 3, 1 (dài 4). 22 : 4 = 5 dư 2.", "Lấy chữ số thứ 2 của nhóm: 9.", dap_so="9")],
            "nhân hết cả tích; dư 0 mà lấy chữ số đầu nhóm.",
            "Ở TIMO con ghi 1 cho tích 25 số 9 (đúng là 9): nhóm của 9 là 9, 1; 25 chia 2 dư 1 nên lấy số đầu là 9.")
S.append({"heading": "Phần 2. Các dạng toán · III. Lý thuyết số", "level": 1, "blocks": III})

IV = []
IV += dang("16. Đếm hình", "how many triangles / rectangles / squares; rectangles with the black dot (chứa chấm đen); line segments.",
           [["Tam giác chung một đỉnh: ", "từ đỉnh có các đường xuống đáy; đáy có bao nhiêu điểm thì số tam giác là số cách chọn 2 điểm. 5 điểm: 4 + 3 + 2 + 1 = 10. Có thêm đường cắt ngang thì nhân với số đường ngang."],
            ["Hình chữ nhật trong lưới: ", "chọn 2 đường ngang và 2 đường dọc. Có 4 đường thì chọn 2 có 3 + 2 + 1 = 6 cách. Số hình = cách chọn ngang × cách chọn dọc. Lưới m hàng thì có m + 1 đường ngang."],
            ["Hình vuông trong lưới: ", "đếm theo cỡ. Lưới 4 hàng 5 cột: cỡ 1 ô: 4 × 5 = 20; cỡ 2: 3 × 4 = 12; cỡ 3: 2 × 3 = 6; cỡ 4: 1 × 2 = 2. Tổng 40."],
            ["Hình chữ nhật chứa ô có dấu: ", "đếm số cách chọn cạnh trái, cạnh phải, cạnh trên, cạnh dưới rồi NHÂN lại."],
            ["Tam giác vuông: ", "đánh số các hình nhỏ, đếm tam giác vuông tạo bởi 1 hình, 2 hình... Hình vuông có 2 đường chéo: 4 tam giác nhỏ và 4 tam giác lớn, tất cả 8 tam giác vuông."],
            ["Đoạn thẳng nối các điểm (không có 3 điểm thẳng hàng): ", "mỗi điểm nối với các điểm còn lại, rồi chia 2 vì mỗi đoạn được đếm hai lần. 12 điểm: 12 × 11 : 2 = 66."]],
           [vd("How many rectangles are there in a grid of 2 rows and 3 columns?", "Lưới 2 hàng, 3 cột có bao nhiêu hình chữ nhật?",
               "3 đường ngang, chọn 2: 3 cách. 4 đường dọc, chọn 2: 6 cách.", "Số hình: 3 × 6 = 18.", dap_so="18")],
           "đếm sót hình ghép từ nhiều hình nhỏ; cộng thay vì nhân số cách chọn cạnh; nhầm số đường với số ô.",
           "Ở TIMO con sai các câu đếm hình vuông, đếm hình chữ nhật (ghi 50 thay vì 40). Đừng đếm mò: luôn đếm theo cỡ hoặc theo cách chọn đường.")
IV += dang("17. Chu vi, diện tích, hình khối", "perimeter (chu vi), area (diện tích), whole numbers / integers (số tự nhiên), all corners are right angles; cube, volume, total surface area.",
           [["Hình vuông: ", "cạnh = chu vi : 4; diện tích = cạnh × cạnh."],
            ["Hình chữ nhật cạnh là số tự nhiên, biết diện tích: ", "viết diện tích thành tích hai số; hai cạnh càng GẦN nhau thì chu vi càng NHỎ, càng xa nhau thì càng lớn."],
            ["Biết chu vi: ", "dài + rộng = chu vi : 2; hai cạnh gần nhau nhất thì diện tích lớn nhất."],
            ["Hình bậc thang, mọi góc vuông: ", "chu vi bằng chu vi hình chữ nhật bao quanh (đẩy các bậc ra ngoài). Có khe lõm thì cộng thêm hai cạnh của khe."],
            ["Hình ghép từ hình vuông, hình chữ nhật: ", "gọi cạnh nhỏ nhất là 1 đoạn, viết các cạnh khác theo đoạn, rồi dùng chu vi hay diện tích để tìm 1 đoạn."],
            ["Tam giác vuông: ", "hai cạnh ngắn 3 và 4 thì cạnh dài nhất 5; 5 và 12 thì 13; nhân cả ba cạnh lên mấy lần cũng được (6, 8, 10)."],
            ["Ghép hình vuông: ", "9 hình vuông xếp 1 hàng thì chu vi lớn nhất, xếp 3 × 3 thì nhỏ nhất."],
            ["Hình lập phương: ", "có 6 mặt. Thể tích = cạnh × cạnh × cạnh. Cắt thành khối nhỏ: số khối nhỏ × diện tích toàn phần một khối."]],
           [vd("A rectangle has an area of 40 cm² and whole-number sides. Find the smallest perimeter.", "Hình chữ nhật diện tích 40 cm², cạnh là số tự nhiên. Chu vi nhỏ nhất?",
               "40 = 1 × 40 = 2 × 20 = 4 × 10 = 5 × 8. Gần nhau nhất là 5 và 8.", "Chu vi: (5 + 8) × 2 = 26 cm.", dap_so="26")],
           "nhầm chu vi với diện tích; quên hình lập phương có 6 mặt; ghi cả đơn vị vào phiếu.",
           "Ở TIMO con sai câu hình chữ nhật cạnh tự nhiên biết diện tích và câu chu vi hình có khe. Liệt kê đủ các cặp cạnh trước khi chọn.")
S.append({"heading": "Phần 2. Các dạng toán · IV. Hình học", "level": 1, "blocks": IV})

V = []
V += dang("18. Lập số, xếp hàng, đường đi trên lưới", "form 3-digit numbers, different digits / without repetition (không lặp), even, odd; arrange in a row, next to each other, at either end; move only right or up; steps.",
          [["Lập số: ", "chọn trước hàng có điều kiện (hàng cao nhất khác 0, chữ số cuối chẵn hay lẻ); nhân số cách chọn của từng hàng."],
           ["Không lặp và có chữ số 0: ", "tách trường hợp chữ số cuối là 0 và khác 0."],
           ["Xếp các bạn thành hàng: ", "4 bạn: 4 × 3 × 2 × 1 = 24 cách; 5 bạn: 5 × 4 × 3 × 2 × 1 = 120 cách."],
           ["Hai bạn đứng cạnh nhau: ", "buộc thành 1 khối, xếp, rồi nhân 2 (đổi chỗ trong khối). Không cạnh nhau: tất cả trừ đi cạnh nhau."],
           ["Chữ cái giống nhau (BOOK, GUESS): ", "số cách khi coi là khác nhau, rồi chia cho số cách đổi chỗ các chữ giống nhau."],
           ["Đường đi chỉ sang phải hoặc lên trên: ", "ghi 1 ở cạnh dưới và cạnh trái; mỗi điểm = số bên trái + số bên dưới; thiếu đoạn nối thì chỉ cộng phía có đoạn nối."],
           ["Bậc thang đi 1 hoặc 2 bậc: ", "1, 2, 3, 5, 8, 13, 21, 34 (mỗi số = tổng hai số trước). Đi 1, 2 hoặc 3 bậc: 1, 2, 4, 7, 13, 24, 44 (tổng ba số trước)."],
           ["Hiệu nhỏ nhất của hai số lập từ các chữ số: ", "hàng cao nhất hơn kém nhau 1; số lớn lấy các chữ số còn lại NHỎ nhất, số bé lấy các chữ số còn lại LỚN nhất; thử vài cặp hàng cao nhất rồi chọn hiệu nhỏ nhất. Từ 1 đến 6: 412 − 365 = 47."],
           ["Nam nữ ngồi xen kẽ: ", "2 kiểu (Nam đầu hoặc Nữ đầu), mỗi kiểu nhân số cách đổi chỗ các bạn nam và các bạn nữ."]],
          [vd("How many 3-digit numbers with different digits can be formed from 0, 2, 5, 7?", "Lập được bao nhiêu số có 3 chữ số khác nhau từ 0, 2, 5, 7?",
              "Hàng trăm khác 0: 3 cách. Hàng chục: còn 3 chữ số: 3 cách. Hàng đơn vị: còn 2 cách.", "3 × 3 × 2 = 18.", dap_so="18")],
          "để chữ số 0 đứng đầu; quên nhân 2 khi đổi chỗ hai bạn trong khối; cộng cả điểm không có đoạn nối.",
          "Ở TIMO con sai câu xếp hàng không đứng cạnh nhau và câu lập số. Viết từng hàng (trăm, chục, đơn vị) ra nháp với số cách bên dưới.")
V += dang("19. Trường hợp xấu nhất: bốc bi, lấy tất, chia vào nhóm", "at least how many ... to ensure (chắc chắn), randomly, without replacement, pairs of socks (đôi tất), of each colour, of the same colour.",
          [["Nghĩ trường hợp XUI NHẤT: ", "lấy được nhiều nhất mà vẫn chưa đạt yêu cầu, rồi cộng thêm 1."],
           ["Cần 3 quả cùng màu: ", "xui nhất mỗi màu có 2 quả (ít hơn 3 một quả), rồi cộng 1."],
           ["Cần có màu X: ", "xui nhất lấy hết các màu khác trước."],
           ["Cần mỗi màu (every colour) có 6 quả: ", "xui nhất lấy hết các màu nhiều, màu ÍT nhất chỉ có 5 quả, rồi cộng 1."],
           ["Đôi tất: ", "1 đôi là 2 chiếc, 3 đôi là 6 chiếc."],
           ["Chia vào nhóm, nhóm đông nhất ít nhất bao nhiêu: ", "chia đều; còn dư thì nhóm đông nhất thêm 1. 69 bạn vào 4 lớp: 69 : 4 = 17 dư 1, lớp đông nhất ít nhất 18 bạn."]],
          [vd("A bag has 5 red, 7 blue and 9 yellow balls. At least how many must be drawn to ensure a red ball? And to ensure 2 balls of the same colour?", "Ít nhất lấy bao nhiêu quả để chắc chắn có quả đỏ? Để chắc chắn có 2 quả cùng màu?",
              "Có quả đỏ: xui nhất lấy hết 7 xanh và 9 vàng: 16 quả, thêm 1: 17.", "2 quả cùng màu: xui nhất mỗi màu 1 quả: 3 quả, thêm 1: 4.", dap_so="17 và 4")],
          "quên cộng thêm 1; chọn nhầm màu khi lấy hết; quên 1 đôi là 2 chiếc.",
          "Ở TIMO con ghi 9 cho câu chắc chắn có 3 chiếc tất cùng màu (đúng là 7: mỗi màu 2 chiếc là 6, thêm 1).")
V += dang("20. Chọn số bảo đảm có hai số có tổng (tích) cho trước", "numbers are drawn ... to ensure that there are two numbers whose sum (product) is ....",
          [["Bước 1: ", "Liệt kê các cặp hai số KHÁC nhau có tổng đề cho; đếm số cặp."],
           ["Bước 2: ", "Đếm các số không có bạn cặp: số mà bạn cặp nằm ngoài dãy, và số bằng một nửa tổng (vì phải là hai số khác nhau)."],
           ["Bước 3: ", "Xui nhất: lấy hết các số không có cặp và mỗi cặp 1 số. Cộng thêm 1 là đáp án."],
           ["Đề hỏi tích: ", "làm y hệt, cặp là hai số nhân với nhau ra số đề cho. Từ 1 đến 20 tích 24: 2 × 12, 3 × 8, 4 × 6 (1 × 24 không được vì 24 lớn hơn 20)."]],
          [vd("Numbers are drawn from 1 to 20. At least how many must be drawn to ensure two numbers whose sum is 25?", "Lấy các số từ 1 đến 20. Ít nhất bao nhiêu số để chắc chắn có hai số tổng 25?",
              "Cặp tổng 25: 5 + 20, 6 + 19, ..., 12 + 13: 8 cặp. Số không có cặp: 1, 2, 3, 4 (bạn cặp lớn hơn 20): 4 số.", "Xui nhất: 4 + 8 = 12 số. Thêm 1: 13.", dap_so="13")],
          "ghép một số với chính nó; quên các số không có cặp.",
          "Ở TIMO con chưa làm đúng câu nào dạng này. Viết cặp đầu và cặp cuối ra nháp để đếm số cặp.")
V += dang("21. Quả cân, bài toán về tiền", "masses (quả cân), give up one of them, cannot measure ... anymore, placed on the same side; change money (đổi tiền).",
          [["Quả cân đặt cùng một bên: ", "khối lượng cân được là tổng của một vài quả."],
           ["Bỏ một quả mà không cân được nữa: ", "liệt kê MỌI cách ghép ra từng khối lượng đề cho; quả có mặt trong tất cả các cách là quả bị bỏ."],
           ["Quả cân đặt được ở hai đĩa: ", "còn cân được cả hiệu của các quả (đặt vật cùng đĩa với một quả cân)."],
           ["Tiền: ", "liệt kê theo tờ tiền lớn trước (số tờ lớn là 0, 1, 2...), mỗi trường hợp tính phần còn lại; thử lại bằng phép cộng."]],
          [vd("Masses of 1 g, 2 g, 5 g and 8 g. After giving up one of them, we cannot measure 7 g and 10 g anymore. Which mass was given up?", "Bỏ quả nào thì không cân được 7 g và 10 g?",
              "7 g chỉ có một cách: 2 + 5. 10 g chỉ có một cách: 2 + 8.", "Quả 2 g có trong mọi cách, nên bỏ quả 2 g.", dap_so="2")],
          "quên một cách ghép; nhầm cân hai đĩa với cân một đĩa.",
          "Ở TIMO con sai một câu quả cân hai đĩa. Đọc kỹ \"same side\" (cùng một bên) hay không.")
V += dang("22. Kim đồng hồ trùng nhau", "the hour hand (kim giờ) and the minute hand (kim phút) overlap; between ... am and ... pm (am: buổi sáng, pm: buổi chiều tối).",
          [["Nhớ: ", "Trong 12 giờ, hai kim trùng nhau 11 lần, vào khoảng: 12:00, 1:05, 2:11, 3:16, 4:22, 5:27, 6:33, 7:38, 8:44, 9:49, 10:55."],
           ["Vì sao chỉ 11 lần: ", "giữa 11 giờ và 1 giờ hai kim chỉ gặp nhau một lần, đúng lúc 12 giờ."],
           ["Cách làm: ", "viết danh sách trên, gạch các lần nằm ngoài khoảng đề cho, rồi đếm. Cả ngày 24 giờ có 22 lần."],
           ["Lúc đúng 3 giờ, 9 giờ: ", "hai kim KHÔNG trùng (kim phút ở số 12)."]],
          [vd("From 8:00 am to 4:00 pm, how many times do the two hands overlap?", "Từ 8 giờ sáng đến 4 giờ chiều, hai kim trùng nhau mấy lần?",
              "Các lần: 8:44, 9:49, 10:55, 12:00, 1:05, 2:11, 3:16.", dap_so="7")],
          "nghĩ mỗi giờ trùng một lần nên đếm thành 12 lần; quên lần 12:00.")
V += dang("23. Tách một số thành tổng", "divide 13 into the sum of 3 different natural numbers (0 is not included); how many ways.",
          [["Cách làm: ", "viết các số theo thứ tự tăng dần để không đếm trùng (1 + 2 + 9 và 9 + 2 + 1 là cùng một cách)."],
           ["Bắt đầu từ số bé nhất: ", "số bé nhất là 1, rồi 2, ...; với mỗi số bé nhất, tăng số thứ hai dần đến khi số thứ ba không còn lớn hơn số thứ hai."]],
          [vd("In how many ways can 10 be written as the sum of 3 different whole numbers greater than 0?", "Tách 10 thành tổng 3 số khác nhau lớn hơn 0.",
              "1 + 2 + 7, 1 + 3 + 6, 1 + 4 + 5, 2 + 3 + 5.", dap_so="4")],
          "đếm cả cách đổi thứ tự; quên điều kiện \"khác nhau\" hay \"lớn hơn 0\".")
S.append({"heading": "Phần 2. Các dạng toán · V. Tổ hợp và dạng mới", "level": 1, "blocks": V})

# ------------------------------------------------------------------ Phần 3-7
S.append({"heading": "Phần 3. Chiến thuật làm bài 75 phút", "level": 1, "blocks": [
    TB(["Phần", "Số câu, điểm", "Thời gian nên dùng", "Cách làm"], [
        ["A (câu 1 đến 10)", "10 câu × 4 điểm = 40", "khoảng 20 phút", "Câu dễ: làm chắc, thử lại ngay. Không để mất điểm ở đây"],
        ["B (câu 11 đến 20)", "10 câu × 5 điểm = 50", "khoảng 30 phút", "Viết các bước ra nháp; câu có hình thì vẽ lại hình"],
        ["C (câu 21 đến 25)", "5 câu × 7 điểm = 35", "khoảng 20 phút", "Câu khó nhất nhưng nhiều điểm nhất. Câu nào quen (đồng hồ, tất, đường đi) làm trước"],
        ["Soát lại", "", "5 phút cuối", "Đủ 25 ô; mỗi ô chỉ có số (hoặc một từ tiếng Anh), không có đơn vị"],
    ], [3, 4, 3, 7]),
    B(["Quá 4 phút chưa ra: ", "ghi tạm một đáp án đoán, đánh dấu câu đó, làm câu sau rồi quay lại. Sai không bị trừ điểm."],
      ["Đọc câu hỏi cuối trước: ", "đề hỏi A hay B, hỏi số lớn hay số bé, hỏi \"ago\" hay \"later\"."],
      ["Thử lại: ", "thay đáp án vào đề xem có đúng mọi điều kiện không (tổng, hiệu, số dư)."],
      ["Thi online: ", "gõ đáp án xong nhìn lại ô xem có gõ nhầm số không trước khi chuyển câu."]),
]})
S.append({"heading": "Phần 4. Từ khóa tiếng Anh trong đề BBB", "level": 1, "blocks": [
    TB(["Tiếng Anh", "Nghĩa", "Tiếng Anh", "Nghĩa"], [
        ["sum", "tổng", "difference", "hiệu"],
        ["product", "tích", "quotient", "thương"],
        ["remainder", "số dư", "dividend / divisor", "số bị chia / số chia"],
        ["multiplier", "thừa số (số nhân)", "average", "trung bình cộng"],
        ["factor", "ước", "multiple", "bội"],
        ["highest common factor", "ước chung lớn nhất", "lowest common multiple", "bội chung nhỏ nhất"],
        ["prime number", "số nguyên tố", "digit", "chữ số"],
        ["unit digit", "chữ số hàng đơn vị", "3-digit number", "số có 3 chữ số"],
        ["consecutive", "liên tiếp", "even / odd", "chẵn / lẻ"],
        ["divisible by", "chia hết cho", "either ... or", "hoặc ... hoặc"],
        ["both ... and", "cả ... và", "neither ... nor", "không ... cũng không"],
        ["A is 5 times of B", "A gấp 5 lần B", "wrongly writes", "viết nhầm"],
        ["minimum / maximum", "nhỏ nhất / lớn nhất", "at least / at most", "ít nhất / nhiều nhất"],
        ["perimeter / area", "chu vi / diện tích", "rectangle / square / triangle", "hình chữ nhật / vuông / tam giác"],
        ["cube / surface area", "hình lập phương / diện tích toàn phần", "line segment", "đoạn thẳng"],
        ["ensure", "chắc chắn", "pairs of socks", "đôi tất"],
        ["overlap", "trùng nhau", "hour hand / minute hand", "kim giờ / kim phút"],
        ["ago / later", "trước / sau", "the day after tomorrow", "ngày kia"],
        ["arrange in a row", "xếp thành hàng", "next to each other / together", "cạnh nhau"],
    ], [4, 4, 4, 5]),
]})
S.append({"heading": "Phần 5. Điểm yếu của An Chi (từ các đề TIMO trên web)", "level": 1, "blocks": [
    P("Kết quả TIMO trên web: Đề luyện 1 được 76/100; Thi thử Vòng Quốc gia số 1 được 52/100; số 2 được 64/100. Các dạng dưới đây con còn sai, cũng hay có trong đề BBB:"),
    TB(["Dạng trong tài liệu này", "Con đã sai ở TIMO"], [
        ["4. Giả thiết tạm (tiền xu)", "câu tiền xu"],
        ["8. Dãy số cách đều", "tổng các số liên tiếp; cộng trừ xen kẽ (ghi 62, đúng 26)"],
        ["10. Viết nhầm số, chữ thay chữ số", "câu viết nhầm chữ số; câu chữ thay chữ số (Violympic)"],
        ["13. Đếm số chia hết", "\"both\" và \"or\" (ghi 41, đúng 167)"],
        ["14 và 15. Ước số, chữ số tận cùng", "số ước của 144 (ghi 16, đúng 15); tích 25 số 9 (ghi 1, đúng 9)"],
        ["16. Đếm hình", "đếm hình vuông, hình chữ nhật trong lưới (ghi 50, đúng 40)"],
        ["17. Chu vi, diện tích", "hình chữ nhật cạnh tự nhiên; hình có khe"],
        ["18. Lập số, xếp hàng", "xếp hàng không đứng cạnh nhau; lập số"],
        ["19 và 20. Trường hợp xấu nhất", "tất cùng màu (ghi 9, đúng 7); tổng hai số"],
        ["1 và 2. Quy luật, ngày tháng", "quy luật hình số; thứ trong tuần qua nhiều tháng"],
    ], [6, 11]),
    P("Trên web, sau mỗi đề bấm \"Luyện lại câu sai\" để làm lại đúng những câu này cho đến khi đúng."),
]})
S.append({"heading": "Phần 6. Checklist ngày thi 20/12", "level": 1, "blocks": [
    B(["Tối hôm trước: ", "sạc máy, thử camera, micro, Zoom, mạng; để sẵn giấy nháp trắng, 2 bút; ngủ sớm."],
      ["Trước giờ thi 30 phút: ", "vào phòng yên tĩnh, đủ sáng; tắt các cửa sổ khác; mở sẵn đường link Zoom và trang thi."],
      ["Đăng nhập: ", "lớp 4 tự đăng nhập, tự điền thông tin; kiểm tra lại họ tên, khối 4."],
      ["Trong giờ thi: ", "bật camera, micro suốt giờ; không nói chuyện, không nhờ người đọc đề; không dùng máy tính bỏ túi."],
      ["Làm bài: ", "Phần A làm chắc; quá 4 phút thì đoán tạm, đánh dấu; 5 phút cuối soát đủ 25 ô."],
      ["Nộp bài: ", "nộp đúng giờ; chỉ rời Zoom khi giám thị cho phép; hủy giấy nháp trước camera."]),
]})
S.append({"heading": "Phần 7. Nguồn tài liệu", "level": 1, "blocks": [
    P("Sổ tay BBB khối 4 (CodeMath, 21 dạng toán); đề mẫu BBB 2022 khối 4 (75 phút, 3 phần); đề chung kết BBB 2021 và đề vòng loại BBB 2021-2022; bộ đề và các dạng toán điển hình TIMO (Fermat) có trong khóa BBB; các phiếu luyện tập trong khóa \"Luyện thi Toán BBB khối 4\" trên codemath.vn; kết quả các đề TIMO An Chi đã làm trên web học tập. Ví dụ trong tài liệu này viết mới với số liệu khác đề gốc."),
]})

doc = {"title": "ÔN THI BBB KHỐI 4 - VÒNG QUỐC GIA",
       "subtitle": "An Chi - Thi ngày Chủ nhật 20/12/2026 - 25 câu điền đáp án, 75 phút, 125 điểm",
       "note": "Bản 08/12/2026. Đi kèm: 3 đề thi thử Vòng Quốc gia, 3 đề luyện theo dạng (mỗi câu có cách giải) và phiếu cô đọng 2 mặt trên web học tập.",
       "sections": S}
out = BT / "noi_dung_bbb4.json"
out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")

# kiểm tra: mỗi dạng trong bảng kỹ năng có heading trùng tên
sk = json.loads((ROOT / "hoctap" / "skills" / "bbb4.json").read_text(encoding="utf-8"))
heads = {b["text"] for s in S for b in s["blocks"] if b["type"] == "heading"}
miss = [d["doc"] for d in sk["defs"].values() if d["doc"] not in heads]
assert not miss, miss

docx = ROOT / "On_tap_BBB4_AnChi_VQG.docx"
subprocess.run([sys.executable, str(ROOT / ".claude" / "skills" / "tong-hop-on-tap" / "scripts" / "build_docx.py"), str(out), str(docx)], check=True)
print("OK", out.name, docx.name, sum(len(s["blocks"]) for s in S), "khối")
