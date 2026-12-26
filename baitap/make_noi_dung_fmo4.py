# -*- coding: utf-8 -*-
"""Nội dung ôn thi FMO khối 4 Vòng Quốc tế (1/2027) cho An Chi.

Sinh baitap/noi_dung_fmo4.json (web hoctap đọc phần Kiến thức) và file Word On_tap_FMO4_AnChi_VQT.docx.
Tên các dạng (heading) phải trùng DANG trong make_de_fmo4.py để link "Ôn lại" trên web tìm đúng.

    python baitap/make_noi_dung_fmo4.py      (chạy sau make_de_fmo4.py)
"""
import json
import pathlib
import subprocess
import sys

BT = pathlib.Path(__file__).resolve().parent
ROOT = BT.parent
H = lambda text, level=2: {"type": "heading", "text": text, "level": level}
P = lambda text, bold=False: {"type": "paragraph", "text": text, "bold": bold}
R = lambda *parts: {"type": "rich", "parts": [[t, i % 2 == 0] for i, t in enumerate(parts)]}
B = lambda *items: {"type": "bullets", "items": list(items)}
BOX = lambda title, *lines, fill="EAF3E6": {"type": "box", "title": title, "lines": list(lines), "fill": fill}


def TB(header, rows, widths):
    return {"type": "table", "header": header, "rows": rows, "widths": widths}


def dang(title, tu, cach, vi_du, loi, anchi=None):
    out = [H(title), R("Từ hay gặp trong đề: ", tu), B(*[[f"Bước {i}: ", c] for i, c in enumerate(cach, 1)])]
    for v in vi_du:
        out.append(BOX("Ví dụ", *v))
    out.append(R("Lỗi hay gặp: ", loi))
    if anchi:
        out.append(BOX("An Chi chú ý", anchi, fill="FDECEA"))
    return out


def vd(de, dich, *giai, ds):
    return [["Đề: ", de], ["Nghĩa: ", dich]] + list(giai) + [["Đáp số: ", ds]]


S = []
S.append({"heading": "Phần 1. Thông tin kỳ thi và lịch ôn", "level": 1, "blocks": [
    TB(["Mục", "FMO Vòng Quốc tế 2026-2027, khối 4"], [
        ["Ngày thi", "Thứ Tư 13/01/2027: thi THỬ (vào phòng 17 giờ 30, thi thử 18 giờ đến 19 giờ). Thứ Năm 14/01/2027: thi CHÍNH THỨC (vào phòng 9 giờ, làm bài 9 giờ 30 đến 11 giờ). Thứ Sáu 15/01/2027: lễ trao giải buổi tối"],
        ["Hình thức", "Thi tập trung, làm bài trên giấy"],
        ["Thời gian làm bài", "90 phút"],
        ["Khởi động (Warm-up)", "10 câu chọn đáp án A, B, C, D, E. Mỗi câu đúng 3 điểm"],
        ["Tăng tốc (Speed-up)", "5 câu chọn đáp án. Mỗi câu đúng 5 điểm"],
        ["Thử thách (Challenge)", "5 câu chọn đáp án. Mỗi câu đúng 7 điểm"],
        ["Ngôi sao hi vọng (Star of hope)", "1 câu tự ghi đáp số, con được chọn làm hoặc không. Đúng được cộng 10 điểm. Đã chọn mà sai hoặc bỏ trống thì bị trừ 10 điểm. Không chọn thì không bị trừ"],
        ["Tổng điểm", "Nhiều nhất 100 điểm. Ở 20 câu đầu, sai hoặc bỏ trống đều không bị trừ điểm"],
        ["Ngôn ngữ", "Đề chỉ có tiếng Anh. Được mang một quyển từ điển GIẤY của nhà xuất bản chính thống, không sửa chữa, không viết thêm"],
        ["Được mang vào phòng", "Bút chì, bút bi xanh hoặc đen, thước thẳng, tẩy"],
        ["Không được mang", "Thước đo độ, compa, kéo, máy tính bỏ túi, đồ dùng hỗ trợ tính toán"],
        ["Giải thưởng", "Ba bạn cao điểm nhất mỗi khối được cúp. Vàng: 10 phần trăm bạn điểm cao nhất; Bạc: 20 phần trăm tiếp theo; Đồng: 30 phần trăm tiếp theo; còn lại là giải Khuyến khích. Hai bạn bằng điểm thì bạn nhỏ tuổi hơn xếp trên"],
    ], [4, 13]),
    P("Nguồn: Thông báo số 080926/TB/FE-FMO ngày 04/09/2026 của Ban Tổ chức. Bố mẹ kiểm tra lại giờ thi theo thẻ dự thi hoặc thông báo mới nhất. Đề mẫu năm 2023-2024 ghi 3, 6, 8 điểm mỗi câu; thông báo năm nay là 3, 5, 7 điểm."),
    H("Đề FMO khác đề BBB ở chỗ nào?"),
    TB(["", "BBB con vừa thi", "FMO"], [
        ["Cách trả lời", "Tự ghi đáp số", "Chọn A, B, C, D, E (trừ câu Ngôi sao). Có thể dùng các đáp án để thử ngược lại"],
        ["Hình vẽ", "Ít hình", "Rất nhiều hình: quy luật hình, biểu đồ, gấp giấy, khối lập phương"],
        ["Thời gian", "75 phút cho 25 câu", "90 phút cho 20 hoặc 21 câu: mỗi câu được khoảng 4 phút, đủ để vẽ hình và thử lại"],
        ["Dạng mới cần học", "", "Gấp giấy rồi cắt, đọc biểu đồ, quy luật hình xoay, mua hàng rẻ nhất, giờ làm và giờ nghỉ, Ngôi sao hi vọng"],
    ], [3, 5, 9]),
    H("Muốn được 90 điểm trở lên thì phải làm được gì?"),
    B(["20 câu đầu cộng lại đúng 90 điểm: ", "10 câu Khởi động là 30 điểm, 5 câu Tăng tốc là 25 điểm, 5 câu Thử thách là 35 điểm."],
      ["Cách 1, không chọn Ngôi sao: ", "phải đúng cả 20 câu mới được 90 điểm."],
      ["Cách 2, chọn Ngôi sao và làm đúng: ", "được cộng 10 điểm, nên 20 câu đầu chỉ cần 80 điểm. Con được phép sai một câu Thử thách, hoặc sai ba câu Khởi động, hoặc sai hai câu Tăng tốc."],
      ["Nếu chọn Ngôi sao mà sai: ", "bị trừ 10 điểm, nhiều nhất chỉ còn 80 điểm. Vì vậy phải thử lại đáp số hai lần trước khi ghi."],
      ["Việc quan trọng nhất: ", "không mất điểm ở 10 câu Khởi động vì đọc vội. Mỗi câu gạch chân đề hỏi cái gì, tính xong thì thử lại."]),
    P("Mốc để biết con đang ở đâu khi thi thử: từ 60 điểm là đã chắc các câu dễ; từ 75 điểm là đã làm được câu Thử thách; từ 85 điểm trở lên hai lần liền thì tập chọn Ngôi sao."),
    H("Lịch ôn gợi ý (từ 26/12 đến 12/01, mỗi ngày 45 đến 60 phút)"),
    TB(["Ngày", "Ôn kiến thức", "Làm đề trên web"], [
        ["26/12 đến 27/12", "Phần 2: bài 1 và bài 2 của Fermat (số học, quy luật, thứ ngày)", "Đề theo sát bản gốc FMO, bài 1 và 2: mỗi ngày làm phần bài học của một bài. Bài nào sai từ 3 câu thì làm thêm phần bài về nhà"],
        ["28/12 đến 29/12", "Phần 2: bài 3 và bài 4 (giả thiết tạm, gấp cắt giấy, thay thế, biểu đồ)", "Đề theo sát bản gốc FMO, bài 3 và 4: mỗi ngày làm phần bài học của một bài. Bài nào sai từ 3 câu thì làm thêm phần bài về nhà"],
        ["30/12 đến 31/12", "Phần 2: bài 5 và bài 6 (quan sát, suy luận, tổng tỉ, mặt khối)", "Đề theo sát bản gốc FMO, bài 5 và 6: mỗi ngày làm phần bài học của một bài. Bài nào sai từ 3 câu thì làm thêm phần bài về nhà"],
        ["01/01 đến 02/01", "Phần 2: bài 7 và bài 8 (chu vi, liệt kê, thời gian)", "Đề theo sát bản gốc FMO, bài 7 và 8: mỗi ngày làm phần bài học của một bài. Bài nào sai từ 3 câu thì làm thêm phần bài về nhà"],
        ["03/01", "Đọc chiến thuật 90 phút ở Phần 4", "Thi thử số 5, làm một mạch 90 phút"],
        ["04/01", "Ôn các dạng vừa sai", "Luyện lại câu sai. Đề luyện số 2: câu 1 đến 10 (chia hết, ngày giờ)"],
        ["05/01", "Dạng 17, 18 (bốc chắc chắn), dạng 11 (dãy cách đều)", "Đề luyện số 2: câu 11 đến 20"],
        ["06/01", "", "Thi thử số 1"],
        ["07/01", "Dạng 19, 20 (đếm hình, gấp giấy)", "Luyện lại câu sai. Đề luyện số 1: câu 6 đến 15"],
        ["08/01", "Ôn các dạng sai ở đề thi thử số 1", "Thi thử số 2"],
        ["09/01", "Làm vào buổi sáng, lúc 9 giờ 30, cho giống giờ thi thật", "Thi thử số 6"],
        ["10/01", "Đọc các hộp \"An Chi chú ý\". Luyện lại câu sai", "Thi thử số 3 (nếu còn sức)"],
        ["11/01 đến 12/01", "Hai tờ phiếu cô đọng. Chuẩn bị bút, thước, từ điển giấy. Ngủ sớm", "Luyện lại câu sai, không làm đề mới"],
    ], [4, 7, 6]),
    P("Đề thi thử số 4 để dành: làm khi còn thời gian, hoặc thay cho một đề trên nếu con muốn thử lại điểm. Ngày nào bận thì bỏ đề luyện số 1 và số 2 trước, giữ lại các đề thi thử và phần bài học của đề theo sát bản gốc."),
    P("Nhóm \"Đề theo sát bản gốc FMO\" có 16 đề: mỗi bài của Fermat có một đề bài học và một đề bài về nhà. Câu số mấy trên web cùng dạng với câu số đó trong phiếu của Fermat, nhưng số liệu và hình đều mới. Làm sai câu nào thì con mở phiếu Fermat, xem lại câu cùng số. Không cần làm hết cả 16 đề: ưu tiên những bài con hay sai. Bốn đề Fermat số 1 đến số 4 (mỗi đề gộp hai bài) dùng để ôn lại khi còn thời gian."),
]})

I = []
I += dang("1. Quy luật dãy số, dãy lặp lại", "pattern (quy luật), sequence (dãy số), repeat (lặp lại), stand in a line (xếp hàng).",
    ["Dãy số: viết khoảng cách giữa hai số cạnh nhau. Khoảng cách lộn xộn thì thử tách thành hai dãy, lấy cách một số.", "Dãy lặp lại: tìm xem một nhóm lặp lại có mấy cái, rồi lấy số cần tìm chia cho số đó.", "Số dư cho biết đứng thứ mấy trong nhóm. Chia hết (dư 0) thì là cái CUỐI CÙNG của nhóm.", "Đề hỏi \"có bao nhiêu\" thì lấy số nhóm nhân với số cái trong một nhóm, rồi cộng phần thừa."],
    [vd("5 students A, B, C, D, E take turns to answer questions. Who answers question 43?", "5 bạn lần lượt trả lời, hết lượt thì quay lại bạn A. Ai trả lời câu 43?", "43 : 5 = 8 dư 3.", "Dư 3 nên là bạn thứ 3: bạn C.", ds="C"),
     vd("Boards 1 to 50 are painted: yellow, white, white, yellow, white, white... How many boards are white?", "50 tấm ván sơn vàng, trắng, trắng rồi lặp lại. Có bao nhiêu tấm trắng?", "Nhóm có 3 tấm, trong đó 2 tấm trắng. 50 : 3 = 16 dư 2.", "16 nhóm có 16 × 2 = 32 tấm trắng. 2 tấm thừa là vàng, trắng: thêm 1 tấm trắng.", "Tất cả 32 + 1 = 33 tấm.", ds="33")],
    "quên phần thừa; đề hỏi số tấm KHÔNG sơn (not painted) mà lại đếm số tấm được sơn.", "Con đã sai đúng dạng ván gỗ này và dạng hai dãy số trộn vào nhau ở đề FMO. Gạch chân chữ \"not\" trong đề trước khi tính.")
I += dang("2. Hình thứ mấy: đếm que diêm, đếm ô", "matchsticks (que diêm), the 20th figure (hình thứ 20), shaded (tô đậm), cells (ô).",
    ["Đếm số que (hoặc số ô) của ba hình đầu, viết ra thành dãy.", "Xem mỗi hình thêm bao nhiêu so với hình trước.", "Tìm cách viết theo số thứ tự. Ví dụ lưới ô vuông: số hàng que nhân với số que mỗi hàng, rồi gấp đôi.", "Thử cách viết đó với hình thứ 3 xem có đúng không, rồi mới tính hình thứ 20."],
    [vd("1 square needs 4 matchsticks, 2 squares in a row need 7, 3 squares need 10. How many matchsticks for 20 squares in a row?", "Xếp dãy ô vuông: 1 ô cần 4 que, 2 ô cần 7 que, 3 ô cần 10 que. 20 ô cần mấy que?", "Mỗi ô thêm vào chỉ cần thêm 3 que vì dùng chung một que.", "Ô đầu 4 que, thêm 19 ô: 4 + 19 × 3 = 4 + 57 = 61 que.", ds="61")],
    "lấy số que của một ô nhân với số ô, quên các que dùng chung.", "Con đã sai câu dãy ngôi nhà que diêm: chọn \"None of the above\" trong khi có đáp án đúng. Trước khi chọn \"None of the above\" phải tính lại một lần nữa.")
I += dang("3. Quy luật hình: xoay, dịch chuyển", "missing figure (hình còn thiếu), rotate (xoay), clockwise (theo chiều kim đồng hồ), replace the question mark (thay dấu hỏi).",
    ["Tách hình thành từng phần: ô tô màu, chấm tròn, vạch kẻ. Mỗi lần chỉ nhìn một phần.", "Với mỗi phần, xem nó đi mấy ô và đi theo chiều nào; hoặc tăng thêm mấy vạch.", "Đoán vị trí phần thứ nhất trong hình cần tìm, gạch bỏ ngay các đáp án không khớp.", "Làm tiếp với phần thứ hai cho đến khi chỉ còn một đáp án."],
    [vd("A dot moves 2 corners clockwise each time around a square. It starts at the top left corner. Where is it after 3 moves?", "Một chấm đi quanh các góc hình vuông, mỗi lần đi 2 góc theo chiều kim đồng hồ, bắt đầu từ góc trên bên trái. Sau 3 lần nó ở đâu?", "Lần 1: góc dưới bên phải. Lần 2: góc trên bên trái. Lần 3: góc dưới bên phải.", ds="góc dưới bên phải")],
    "nhìn cả hình một lúc rồi chọn theo cảm giác.", "Dạng này con sai nhiều lần ở đề FMO. Gạch bỏ dần đáp án sai là cách chắc nhất.")
I += dang("4. Thứ trong tuần, ngày tháng", "started on Sunday (bắt đầu vào Chủ nhật), at the end of today (hết ngày hôm nay), in total (tất cả).",
    ["Loại \"mỗi ngày làm đều nhau\": lấy tổng chia cho số làm mỗi ngày để ra số ngày. Nhớ đổi giờ ra phút nếu cần.", "Lấy số ngày chia cho 7, xem số dư.", "Đếm tiếp theo số dư, trong đó NGÀY BẮT ĐẦU là ngày thứ 1.", "Loại \"từ ngày này đến ngày kia\": đếm số ngày, chia 7, rồi đếm tiến theo số dư, trong đó ngày mai là ngày thứ 1."],
    [vd("Tom started running on Monday. He runs 30 minutes a day. At the end of today he has run 5 hours in total. Which day is it today?", "Tom bắt đầu chạy vào thứ Hai, mỗi ngày 30 phút. Hết hôm nay chạy được 5 giờ. Hôm nay là thứ mấy?", "5 giờ = 300 phút. 300 : 30 = 10 ngày.", "10 : 7 = 1 dư 3. Đếm 3 ngày, thứ Hai là ngày thứ nhất: thứ Hai, thứ Ba, thứ Tư.", ds="Wednesday")],
    "lệch một ngày vì không tính ngày bắt đầu; quên tháng có 30 hay 31 ngày.", "Con sai dạng này ở cả FMO và BBB. Luôn viết ra nháp \"ngày 1 là ...\" rồi đếm bằng ngón tay.")
I += dang("5. Giờ phút: ca làm, tiết học, giờ nghỉ", "shift (ca làm), lesson (tiết học), break (giờ nghỉ), consecutive (liền nhau), last (kéo dài; cuối cùng).",
    ["Tính tổng thời gian làm hoặc học.", "Đếm số lần nghỉ: ít hơn số ca (số tiết) một lần.", "Nếu có giờ nghỉ trưa thì nó thay cho một lần nghỉ ngắn.", "Cộng lại, đổi ra giờ và phút (60 phút là 1 giờ), rồi đếm tiến hoặc đếm lùi trên đồng hồ."],
    [vd("3 lessons of 40 minutes, with 10-minute breaks between them, start at 8:00. When does the last lesson end?", "3 tiết, mỗi tiết 40 phút, giữa hai tiết nghỉ 10 phút, bắt đầu 8 giờ. Tiết cuối kết thúc lúc mấy giờ?", "Giờ học: 3 × 40 = 120 phút. Nghỉ 2 lần: 2 × 10 = 20 phút.", "Tất cả 140 phút = 2 giờ 20 phút. 8 giờ thêm 2 giờ 20 phút là 10 giờ 20 phút.", ds="10:20")],
    "đếm thừa một lần nghỉ; coi 1 giờ là 100 phút.", "Con đã sai câu 5 ca làm và câu 8 tiết học có nghỉ trưa. Vẽ một hàng ô: học, nghỉ, học, nghỉ, học để đếm cho đúng.")
I += dang("6. Tính ngược từ cuối", "at first (lúc đầu), half of (một nửa của), and 3 more (và thêm 3 cái), left (còn lại).",
    ["Bắt đầu từ số còn lại cuối cùng.", "Đi ngược: cộng thành trừ, trừ thành cộng, nhân thành chia, chia thành nhân.", "\"Lấy một nửa và thêm 3\" thì số còn lại ít hơn một nửa 3 cái. Cộng 3 để được một nửa, rồi nhân 2.", "Thử lại bằng cách làm xuôi từ đầu."],
    [vd("Ann eats half of her sweets and 2 more. 8 sweets are left. How many sweets did she have?", "Ann ăn một nửa số kẹo và thêm 2 cái, còn 8 cái. Lúc đầu có mấy cái?", "Một nửa là 8 + 2 = 10 cái. Lúc đầu có 10 × 2 = 20 cái.", "Thử lại: một nửa của 20 là 10, ăn 10 + 2 = 12, còn 8. Đúng.", ds="20")],
    "trừ 3 thay vì cộng 3 khi đi ngược.")
I += dang("7. Giả thiết tạm: hai loại đồ vật, câu đúng câu sai", "coins (đồng xu), tickets (vé), total value (tổng giá trị), each wrong answer loses 1 point (mỗi câu sai bị trừ 1 điểm).",
    ["Đề hỏi loại nào thì giả sử TẤT CẢ là loại kia.", "Tính tổng theo giả sử, so với tổng thật xem thừa hay thiếu bao nhiêu.", "Chia phần thừa (thiếu) cho phần chênh của một cái.", "Câu đúng câu sai: mỗi câu sai chênh bằng điểm được CỘNG VỚI điểm bị trừ."],
    [vd("20 coins are worth $64. They are $2 coins and $5 coins. How many $5 coins are there?", "20 đồng xu gồm loại 2 đô la và 5 đô la, tất cả 64 đô la. Có mấy đồng 5 đô la?", "Giả sử tất cả là đồng 2 đô la: 20 × 2 = 40 đô la. Thiếu 64 − 40 = 24 đô la.", "Mỗi đồng 5 đô la hơn đồng 2 đô la 3 đô la. Số đồng 5 đô la: 24 : 3 = 8.", "Thử lại: 8 × 5 + 12 × 2 = 64. Đúng.", ds="8")],
    "tính ra loại này nhưng chọn số của loại kia. Trong 5 đáp án thường có sẵn số của loại kia để bẫy.", "Dạng này con làm ở BBB rất tốt. Ở đề FMO con từng sai câu bán váy và áo, nên nhớ đọc lại câu hỏi cuối cùng trước khi chọn.")
I += dang("8. Suy luận: nói thật nói dối, chỗ ngồi", "tells the truth (nói thật), tells lies, is lying (nói dối), opposite (đối diện), next to, neighbour (bên cạnh), clockwise (theo chiều kim đồng hồ).",
    ["Nói thật nói dối: nếu một bạn nói bạn kia nói dối thì trong hai bạn đó có đúng một bạn nói thật.", "Nhiều bạn nói nhiều số khác nhau về cùng một thứ: nhiều nhất chỉ một bạn nói thật.", "Chỗ ngồi: vẽ bàn, đánh số ghế, đặt một bạn vào ghế số 1 trước. Dùng câu chắc chắn nhất (đối diện) rồi đến câu còn lại.", "Xếp xong đọc lại từng câu của đề để kiểm tra."],
    [vd("Anna: \"The number is 5.\" Bill: \"The number is 7.\" Cole: \"The number is 9.\" Only one of them is right and the number is greater than 8. What is the number?", "Anna nói số đó là 5, Bill nói 7, Cole nói 9. Chỉ một bạn đúng và số đó lớn hơn 8. Số đó là số nào?", "5 và 7 đều không lớn hơn 8, nên Anna và Bill sai.", "Vậy Cole đúng.", ds="9")],
    "tin luôn câu nói đầu tiên; không thử trường hợp ngược lại.", "Con từng sai câu xếp 6 bạn quanh bàn tròn và câu mặt nạ ở bữa tiệc. Nhớ: người nhìn thấy các bạn khác thì KHÔNG nhìn thấy chính mình.")
I += dang("9. Trung bình cộng và bài toán về tuổi", "average (trung bình), per day (mỗi ngày), the sum of the ages (tổng số tuổi), years ago (năm trước), years later, years from now (năm sau).",
    ["Thấy chữ average thì đổi ngay ra TỔNG: trung bình nhân với số lượng.", "Bớt hoặc thêm một người thì lấy hai tổng trừ nhau.", "Bài tuổi: mỗi năm ai cũng thêm 1 tuổi. Đổi tổng sang đúng thời điểm đề nói rồi vẽ sơ đồ phần.", "Tính ra rồi nhớ đổi lại về tuổi BÂY GIỜ nếu đề hỏi now."],
    [vd("The average age of 3 people is 20. The average age of two of them is 14. How old is the third person?", "Trung bình tuổi 3 người là 20. Trung bình tuổi 2 người trong đó là 14. Người thứ ba mấy tuổi?", "Tổng 3 người: 20 × 3 = 60. Tổng 2 người: 14 × 2 = 28.", "Người thứ ba: 60 − 28 = 32 tuổi.", ds="32")],
    "lấy hai số trung bình trừ nhau; nhớ nhầm số ngày của tháng.", "Con từng sai câu số bước chân trung bình trong tháng 9. Tháng 4, 6, 9, 11 có 30 ngày.")
I += dang("10. Phép toán mới", "given that (cho biết), the operation is defined by (phép toán được quy định là), find the value of (tính giá trị).",
    ["Nhìn ví dụ xem số đứng trước làm gì, số đứng sau làm gì.", "Chép lại quy luật bằng lời rồi thay số vào đúng chỗ.", "Có ngoặc thì làm trong ngoặc trước."],
    [vd("Given that 2 ◆ 4 = 2 + 3 + 4, find 10 ◆ 14.", "Cho 2 ◆ 4 là cộng các số từ 2 đến 4. Tính 10 ◆ 14.", "10 ◆ 14 = 10 + 11 + 12 + 13 + 14 = 60.", ds="60")],
    "đổi chỗ số trước và số sau; đếm thiếu một số khi cộng dãy.")
I += dang("11. Dãy số cách đều, cộng trừ xen kẽ", "find the value of (tính), the sum of (tổng của).",
    ["Tìm khoảng cách giữa hai số liền nhau.", "Số các số = (số cuối − số đầu) : khoảng cách + 1.", "Tổng = (số đầu + số cuối) × số các số : 2.", "Cộng trừ xen kẽ: ghép từng cặp, mỗi cặp bằng nhau, rồi đếm số cặp."],
    [vd("Find 4 + 7 + 10 + ... + 31.", "Tính tổng các số từ 4 đến 31, cách nhau 3.", "Số các số: (31 − 4) : 3 + 1 = 9 + 1 = 10.", "Tổng: (4 + 31) × 10 : 2 = 175.", ds="175")],
    "quên cộng 1 khi đếm số các số.", "Ba đề BBB gần đây con đều sai dạng này. Trước khi tính, viết công thức \"số các số\" ra nháp và khoanh tròn chữ \"+ 1\".")
I += dang("12. Chữ thay chữ số", "digits are replaced by letters (chữ số được thay bằng chữ cái), puzzle (câu đố).",
    ["Làm từng cột, từ hàng đơn vị sang trái, giống như đặt tính bình thường.", "Mỗi cột: tổng phải có chữ số cuối đúng bằng chữ số ở dòng kết quả. Từ đó tìm chữ cái.", "Ghi số nhớ sang cột bên cạnh.", "Thay số vào, cộng lại để kiểm tra."],
    [vd("3A + B6 = 85 (3A and B6 are 2-digit numbers). Find A + B.", "3A và B6 là hai số có 2 chữ số, tổng là 85. Tìm A + B.", "Cột đơn vị: A + 6 có chữ số cuối là 5, nên A + 6 = 15, A = 9, nhớ 1.", "Cột chục: 3 + B + 1 = 8, nên B = 4.", "Thử lại: 39 + 46 = 85. Đúng. A + B = 13.", ds="13")],
    "quên số nhớ; đề hỏi TỔNG các chữ số nhưng lại chọn một chữ số.")
I += dang("13. Tổng – tỉ: gấp mấy lần", "5 times the number of (gấp 5 lần số), are left (còn lại), joined (thêm vào).",
    ["Tính tổng ở đúng thời điểm có chữ \"gấp mấy lần\" (sau khi lấy ra hoặc thêm vào).", "Số bé là 1 phần, số lớn là mấy phần. Cộng số phần.", "Một phần bằng tổng chia cho tổng số phần.", "Đọc lại xem đề hỏi lúc đầu (at first) hay lúc sau."],
    [vd("There are 26 red and blue pens. After 2 are lost, the number of red pens is 3 times the number of blue pens. How many blue pens are left?", "Có 26 bút đỏ và xanh. Mất 2 cái thì số bút đỏ gấp 3 lần số bút xanh. Còn mấy bút xanh?", "Còn 26 − 2 = 24 cái. Tổng số phần: 3 + 1 = 4.", "Bút xanh: 24 : 4 = 6 cái.", ds="6")],
    "chia cho 3 thay vì 4; nhầm lúc đầu với lúc sau.", "Con từng chọn 36 trong khi đáp án là 34: 36 là số bạn nữ LÚC SAU, còn đề hỏi lúc đầu.")
I += dang("14. Thay thế: cân thăng bằng, hình thay số", "weigh the same as (nặng bằng), balanced (thăng bằng), each shape stands for a number (mỗi hình thay cho một số).",
    ["Cân thăng bằng: đổi tất cả ra cùng một loại quả nhỏ nhất.", "Hình thay số: tìm dòng có thể thay vào dòng khác để chỉ còn một loại hình.", "Nếu hai dòng giống nhau nhưng đổi vai thì cộng cả hai dòng lại.", "Thay số vào mọi dòng để kiểm tra."],
    [vd("2 apples weigh the same as 3 pears, 1 pear weighs the same as 4 plums. How many plums weigh the same as 1 apple?", "2 quả táo nặng bằng 3 quả lê, 1 quả lê nặng bằng 4 quả mận. 1 quả táo nặng bằng mấy quả mận?", "3 quả lê nặng bằng 3 × 4 = 12 quả mận, nên 2 quả táo nặng bằng 12 quả mận.", "1 quả táo: 12 : 2 = 6 quả mận.", ds="6")],
    "đổi được một nửa rồi dừng, quên chia về 1 quả.")
I += dang("15. Chia hết: đếm số, tìm chữ số", "divisible by (chia hết cho), 3-digit numbers (số có 3 chữ số), or (hoặc), both (cả hai).",
    ["Đếm số chia hết: tìm số nhỏ nhất và số lớn nhất, rồi lấy (lớn nhất − nhỏ nhất) : khoảng cách + 1.", "\"or\" (hoặc): đếm số chia hết cho số thứ nhất, cộng số chia hết cho số thứ hai, trừ số chia hết cho CẢ HAI.", "Chia hết cho 9 hoặc 3: nhìn tổng các chữ số. Chia hết cho 4: nhìn hai chữ số cuối. Chia hết cho 5: chữ số cuối là 0 hoặc 5.", "Chia hết cho cả 4 và 6 là chia hết cho 12 (số nhỏ nhất chia hết cho cả hai), không phải 24."],
    [vd("How many 2-digit numbers are divisible by 7?", "Có bao nhiêu số có 2 chữ số chia hết cho 7?", "Nhỏ nhất là 14, lớn nhất là 98.", "(98 − 14) : 7 + 1 = 12 + 1 = 13 số.", ds="13")],
    "quên cộng 1; quên trừ phần đếm hai lần; tính cả số có 1 chữ số.", "Đây là một trong hai dạng con yếu nhất ở BBB. Làm đề luyện số 2, câu 1 đến 5 cho đến khi đúng hết.")
I += dang("16. Đếm số, lập số theo điều kiện chữ số", "digit (chữ số), unit digit (chữ số hàng đơn vị), different digits (các chữ số khác nhau), odd / even (lẻ / chẵn), greater than (lớn hơn), smaller than (nhỏ hơn).",
    ["Chọn chữ số bị ràng buộc trước: hàng cao nhất (khác 0, hoặc phải lớn hơn một số) và hàng đơn vị (chẵn, lẻ).", "Đếm số cách chọn của từng hàng, các chữ số khác nhau thì hàng sau bớt đi.", "Nhân các số cách chọn. Có chữ số 0 làm khó thì tách thành hai trường hợp.", "Nếu ít số thì viết hết ra theo thứ tự cho chắc."],
    [vd("How many 2-digit odd numbers whose digits differ by 6 are there?", "Có bao nhiêu số lẻ có 2 chữ số mà hai chữ số hơn kém nhau 6?", "Viết theo hàng đơn vị. Là 1: có 71. Là 3: có 93. Là 5: không có. Là 7: có 17. Là 9: có 39.", "Có 4 số: 71, 93, 17, 39.", ds="4")],
    "chỉ viết một chiều (71) mà quên chiều ngược lại (17).", "Con đã sai bốn câu dạng này ở đề FMO, có câu chỉ thiếu 1 số. Viết hết ra nháp theo hàng đơn vị 1, 3, 5, 7, 9.")
I += dang("17. Bốc chắc chắn: nghĩ trường hợp xui nhất", "at least (ít nhất), to make sure, to be sure, to ensure (để chắc chắn), without looking (không nhìn), of the same colour (cùng màu).",
    ["Đọc kỹ: cần các viên CÙNG MỘT màu bất kỳ, hay cần đủ nhiều màu đã nói rõ.", "Cùng màu: xui nhất là mỗi màu đều thiếu đúng 1 viên. Cộng lại rồi thêm 1.", "Cần đủ màu đỏ VÀ màu xanh: xét hai kiểu xui. Thiếu đỏ thì lấy hết các màu khác; thiếu xanh cũng vậy.", "Chọn kiểu xui có số lớn hơn, rồi cộng 1."],
    [vd("A box has 5 red, 8 blue and 6 green balls. At least how many balls must be taken to make sure of getting 2 red balls?", "Hộp có 5 bóng đỏ, 8 xanh dương, 6 xanh lá. Lấy ít nhất mấy quả để chắc chắn có 2 quả đỏ?", "Xui nhất: lấy hết 8 + 6 = 14 quả không đỏ và 1 quả đỏ, là 15 quả.", "Thêm 1 quả nữa: 16 quả.", ds="16")],
    "chỉ lấy đúng số viên cần (2 quả) vì nghĩ mình gặp may.", "Từ \"chắc chắn\" nghĩa là dù xui đến mấy vẫn có. Con hãy tự hỏi: \"Bạn xui nhất thế giới sẽ lấy thế nào?\"")
I += dang("18. Chắc chắn có hai số có tổng hoặc hiệu cho trước", "two numbers whose sum is (hai số có tổng là), differ by (hơn kém nhau), cards numbered from 1 to 100 (thẻ đánh số từ 1 đến 100).",
    ["Tìm cách lấy được NHIỀU số nhất mà vẫn chưa có cặp nào.", "Tổng cho trước: ghép các cặp. Lấy mỗi cặp 1 số và lấy hết các số không có cặp.", "Hiệu cho trước, ví dụ 5: lấy 5 số liền nhau, bỏ 5 số liền nhau, rồi lại lấy 5 số, bỏ 5 số.", "Cộng thêm 1."],
    [vd("There are cards numbered from 1 to 20. At least how many cards must be picked to ensure that two cards differ by 5?", "Thẻ 1 đến 20. Lấy ít nhất mấy thẻ để chắc chắn có hai thẻ hơn kém nhau 5?", "Lấy 1 đến 5, bỏ 6 đến 10, lấy 11 đến 15, bỏ 16 đến 20: lấy được 10 thẻ mà chưa có cặp nào.", "Thêm 1 thẻ: 11.", ds="11")],
    "quên các số không có cặp; quên cộng 1.", "Con chưa làm đúng câu nào dạng này ở BBB. Với số nhỏ (thẻ 1 đến 20), hãy tự làm bằng thẻ giấy thật một lần để hiểu.")
I += dang("19. Đếm hình", "how many squares, rectangles, triangles (có bao nhiêu hình vuông, chữ nhật, tam giác), contain the dot (chứa chấm).",
    ["Hình vuông: đếm theo cỡ 1 × 1, 2 × 2, 3 × 3 rồi cộng.", "Hình chữ nhật chứa chấm: nhân số cách chọn cạnh trái, cạnh phải, cạnh trên, cạnh dưới.", "Tam giác chung đỉnh: chọn 2 điểm trên đáy; nhân với số đường ngang.", "Hình lạ không theo lưới: đánh số từng mảnh nhỏ, đếm hình có 1 mảnh, 2 mảnh, 3 mảnh..."],
    [vd("How many squares are there in a grid with 3 rows and 3 columns?", "Lưới 3 hàng 3 cột có bao nhiêu hình vuông?", "Cỡ 1 × 1: 9 hình. Cỡ 2 × 2: 4 hình. Cỡ 3 × 3: 1 hình.", "Tất cả 9 + 4 + 1 = 14.", ds="14")],
    "chỉ đếm ô nhỏ; đếm không theo thứ tự nên sót hoặc trùng.", "Ở BBB con mới đúng chưa đến một nửa số câu đếm hình. Đếm theo cỡ và ghi từng số ra nháp.")
I += dang("20. Gấp giấy rồi cắt", "folds in half twice (gấp đôi hai lần), cuts along the red lines (cắt theo đường đỏ), pieces (mảnh), unfold (mở ra).",
    ["Đánh dấu góc nào của miếng giấy nhỏ là TÂM tờ giấy, cạnh nào là chỗ gấp, cạnh nào là mép giấy.", "Vẽ tờ giấy mở ra, chia thành 4 phần.", "Vẽ đường cắt vào một phần, rồi vẽ đối xứng sang phần bên cạnh qua chỗ gấp, như soi gương.", "Đếm số mảnh trên hình đã mở. Mảnh ở góc tâm: 1 mảnh. Mảnh ở góc nằm trên một chỗ gấp: 2 mảnh. Mảnh ở góc ngoài: 4 mảnh. Nhớ đếm cả phần còn lại."],
    [vd("A square paper is folded in half twice. The corner at the centre of the paper is cut off. How many pieces are there after unfolding?", "Gấp đôi tờ giấy vuông hai lần, cắt rời góc ở tâm tờ giấy. Mở ra được mấy mảnh?", "Góc tâm mở ra thành 1 mảnh hình thoi ở giữa.", "Phần còn lại là 1 mảnh có lỗ thủng. Tất cả 2 mảnh.", ds="2")],
    "lấy số mảnh của miếng nhỏ nhân với 4.", "Trong sổ lỗi sai FMO có tới bốn câu dạng này. Con hãy lấy giấy thật, gấp và cắt ba, bốn lần ở nhà. Khi đi thi không được mang kéo, nên phải tập vẽ ra nháp.")
I += dang("21. Chu vi, diện tích", "perimeter (chu vi), area (diện tích), side (cạnh), identical (giống hệt nhau), the remaining part (phần còn lại), right angle (góc vuông).",
    ["Hình ghép từ ô vuông: đếm số cạnh ở viền ngoài để tìm cạnh ô vuông, rồi mới đếm số ô để tính diện tích.", "Hình trên lưới: chia thành hình chữ nhật và tam giác. Tam giác bằng một nửa hình chữ nhật bao quanh nó.", "Ghép các hình chữ nhật giống nhau: tìm cạnh chung xem mấy chiều dài bằng mấy chiều rộng, rồi coi mỗi phần là 1 đoạn.", "Hình có khe lõm: chu vi bằng hình chữ nhật đầy đủ cộng thêm hai cạnh bên của khe."],
    [vd("3 identical rectangles make a square of side 12 cm. Find the perimeter of one rectangle.", "3 hình chữ nhật giống nhau ghép thành hình vuông cạnh 12 cm. Tính chu vi một hình chữ nhật.", "Chiều dài 12 cm, chiều rộng 12 : 3 = 4 cm.", "Chu vi: (12 + 4) × 2 = 32 cm.", ds="32 cm")],
    "nhầm chu vi với diện tích; quên hai cạnh bên của khe lõm.", "Con từng sai câu tính chu vi mảnh đất và câu cửa ghép từ 4 tấm kính. Vẽ lại hình và ghi số lên TẤT CẢ các cạnh.")
I += dang("22. Khối lập phương, xúc xắc", "cubes (khối lập phương), stack (xếp chồng), painted (được sơn), except for the bottom (trừ mặt đáy), surface (mặt), dice, die (xúc xắc), opposite faces (hai mặt đối diện).",
    ["Đếm khối: đếm theo từng cột, nhớ các khối bị che bên dưới.", "Sơn mặt: đếm số mặt nhìn từ trên, từ trước (nhân 2 vì có mặt sau), từ bên phải (nhân 2 vì có bên trái). Không tính mặt đáy.", "Nhân số mặt với diện tích một mặt: cạnh nhân cạnh.", "Xúc xắc: hai mặt đối diện có tổng 7."],
    [vd("3 cubes of side 2 cm are stacked in one column and painted, except for the bottom. Find the painted area.", "3 khối cạnh 2 cm xếp chồng thành một cột, sơn tất cả trừ mặt đáy. Tính diện tích được sơn.", "Nhìn từ trên: 1 mặt. Bốn phía, mỗi phía 3 mặt: 12 mặt. Tất cả 13 mặt.", "Mỗi mặt 2 × 2 = 4 cm². Diện tích: 13 × 4 = 52 cm².", ds="52 cm²")],
    "quên mặt sau và mặt bên trái; chọn số MẶT thay vì diện tích.", "Con từng sai câu sơn 14 khối lập phương. Viết ra nháp: trên, trước, sau, phải, trái rồi điền từng số.")
I += dang("23. Đọc biểu đồ", "bar graph, bar chart (biểu đồ cột), missing (bị thiếu), less than (ít hơn), in total (tất cả).",
    ["Đọc tên biểu đồ, xem mỗi khoảng là bao nhiêu.", "Nếu biểu đồ không ghi số: dùng thông tin hơn kém trong đề để tìm giá trị của một khoảng.", "Cột nằm giữa hai vạch thì lấy số ở giữa.", "Cho trung bình thì đổi ra tổng, rồi trừ đi các cột đã biết."],
    [vd("On a bar graph, bar A is 3 units long and bar B is 8 units long. B is 20 more than A. Find B.", "Cột A dài 3 khoảng, cột B dài 8 khoảng. B hơn A là 20. B là bao nhiêu?", "Chênh nhau 8 − 3 = 5 khoảng là 20, nên 1 khoảng là 20 : 5 = 4.", "B: 8 × 4 = 32.", ds="32")],
    "coi mỗi khoảng là 1; đọc lệch một cột.")
I += dang("24. Toán thực tế: mua rẻ nhất, chia nhóm, trồng cây", "the cheapest price (giá rẻ nhất), at least 600 (ít nhất 600), without a group (không có nhóm), either ... or (hoặc ... hoặc), at both ends (ở cả hai đầu).",
    ["Mua rẻ nhất: thử lần lượt, mỗi lần bớt một hộp to, thay bằng hộp nhỏ. Được phép mua thừa.", "Chia nhóm có cả nam và nữ: tính riêng số nhóm theo nam và theo nữ, lấy số NHỎ hơn.", "Mỗi ngày làm một trong hai việc: tìm số ngày của việc đã biết trước.", "Trồng cây hai đầu: số cây bằng số khoảng cách cộng 1."],
    [vd("A small pack has 4 pens for $3, a big pack has 10 pens for $6. What is the cheapest price for at least 23 pens?", "Gói nhỏ 4 bút giá 3 đô la, gói to 10 bút giá 6 đô la. Mua ít nhất 23 bút, rẻ nhất hết bao nhiêu?", "3 gói to: 30 bút, 18 đô la.", "2 gói to và 1 gói nhỏ: 24 bút, 15 đô la.", "1 gói to và 4 gói nhỏ: 26 bút, 18 đô la. Vậy rẻ nhất là 15 đô la.", ds="15 đô la")],
    "chỉ thử một cách rồi chọn luôn.", "Con từng sai câu mua hộp khăn giấy và câu chia nhóm 4 nam 2 nữ. Kẻ bảng hai cột: số hộp to, số hộp nhỏ.")
I += dang("25. Quan sát hình: loại trừ, chồng hình, đổi chỗ", "replace the question mark (thay dấu hỏi), pattern (quy luật), look at the first two rows (nhìn hai hàng đầu).",
    ["Loại trừ: mỗi hàng có đủ các hình, không hình nào lặp lại. Tìm hình bên ngoài còn thiếu trước, rồi tìm hình bên trong còn thiếu.", "Chồng hình: đặt hai hình lên nhau rồi so từng ô. Thường gặp nhất là ô trùng nhau thì mất, ô chỉ có ở một hình thì giữ.", "Đổi chỗ: so hình trước và hình sau mũi tên. Hình ngoài đứng yên hay hình trong đổi chỗ?", "Quy luật phải đúng với CẢ HAI hàng đầu rồi mới dùng cho hàng có dấu hỏi."],
    [vd("In every row there are a circle, a square and a triangle. The last row has a square and a circle. What is missing?", "Mỗi hàng có một hình tròn, một hình vuông, một hình tam giác. Hàng cuối đã có hình vuông và hình tròn. Còn thiếu hình gì?", "Ba hình cần có là tròn, vuông, tam giác. Đã có vuông và tròn, nên còn thiếu tam giác.", ds="hình tam giác"),
     vd("Two grids are put on top of each other. The cells that are coloured in both grids become white. The first grid has cells 1, 2, 5. The second grid has cells 2, 6. Which cells are coloured?", "Chồng hai lưới. Ô được tô ở cả hai lưới thì thành trắng. Lưới một tô ô 1, 2, 5. Lưới hai tô ô 2, 6. Còn những ô nào được tô?", "Ô 2 trùng nhau nên mất. Giữ lại ô 1, 5 và 6.", ds="ô 1, 5, 6")],
    "mới thử quy luật với một hàng đã chọn đáp án; gộp hết các ô mà không xóa ô trùng.")
I += dang("26. Suy luận từ gợi ý: kẻ bảng rồi loại dần", "exactly one of them is wrong (chỉ đúng một bạn sai), is correct about (nói đúng về), in the right place (đúng vị trí), between (ở giữa).",
    ["Kẻ bảng: hàng là tên, cột là vị trí, ngày hoặc đồ vật.", "Điền gợi ý chắc chắn nhất trước (ví dụ \"the bear is the last toy\").", "Tìm hai câu cãi nhau (hai bạn cùng nói mình đứng đầu): chắc chắn có một câu sai trong hai câu đó.", "Còn hai, ba trường hợp thì thử từng trường hợp. Gặp chỗ vô lý thì gạch bỏ.", "Có đáp số rồi thì đọc lại từng gợi ý để thử."],
    [vd("Tom writes a 2-digit number. Guess 52: one digit is correct but in the wrong place. Guess 82: one digit is correct and in the right place. What is the number?", "Tom viết một số có hai chữ số. Đoán 52: đúng một chữ số nhưng sai vị trí. Đoán 82: đúng một chữ số và đúng vị trí. Tìm số đó.", "Chữ số 2 đứng cùng một chỗ ở hai lần đoán mà câu trả lời khác nhau, nên 2 không phải chữ số đúng.", "Lần 1: 5 đúng nhưng sai chỗ, nên 5 ở hàng đơn vị. Lần 2: 8 đúng chỗ, nên 8 ở hàng chục.", ds="85"),
     vd("Ann, Bill and Cam run a race. Ann says: \"I am first.\" Bill says: \"I am first.\" Cam says: \"Bill is right behind me.\" Exactly one of them is wrong. Who is last?", "Ba bạn chạy thi. Ann: mình về nhất. Bill: mình về nhất. Cam: Bill về ngay sau mình. Đúng một bạn nói sai. Ai về cuối?", "Ann và Bill không thể cùng về nhất, nên một trong hai bạn nói sai. Vậy Cam nói đúng.", "Bill về ngay sau Cam nên Bill không về nhất. Ann về nhất, Cam thứ hai, Bill thứ ba.", ds="Bill")],
    "nghĩ trong đầu mà không kẻ bảng; tìm được một cách rồi không thử lại với mọi gợi ý.")
I += dang("27. Đồng hồ nhanh chậm, lịch trình, xe buýt", "ahead of / behind the real time (nhanh hơn / chậm hơn giờ thật), timetable (bảng giờ), every 25 minutes (cứ 25 phút một lần), on the next day (ngày hôm sau), late / early (muộn / sớm).",
    ["Vẽ một đường thẳng, ghi các mốc giờ từ trái sang phải.", "Cứ mấy phút một lần: xe thứ 7 cách xe thứ 1 là 6 khoảng, không phải 7.", "Đồng hồ nhanh: số giờ trên đồng hồ LỚN hơn giờ thật. Đồng hồ chậm: số giờ trên đồng hồ NHỎ hơn giờ thật.", "Qua nửa đêm: tính từ giờ đi đến 24 giờ, rồi cộng thêm phần sau nửa đêm.", "Đổi giờ ra phút: nhân 60."],
    [vd("The first bus comes at 7:15. A bus comes every 20 minutes. What time does the 5th bus come?", "Xe đầu tiên đến lúc 7:15, cứ 20 phút có một xe. Xe thứ 5 đến lúc mấy giờ?", "Từ xe thứ 1 đến xe thứ 5 có 4 khoảng: 4 × 20 = 80 phút, là 1 giờ 20 phút.", "7 giờ 15 phút thêm 1 giờ 20 phút là 8 giờ 35 phút.", ds="8:35"),
     vd("A train leaves at 22:30 and arrives at 6:10 on the next day. How long is the trip?", "Tàu đi lúc 22:30, đến lúc 6:10 hôm sau. Chuyến đi dài bao lâu?", "Từ 22:30 đến 24 giờ là 1 giờ 30 phút. Từ nửa đêm đến 6:10 là 6 giờ 10 phút.", "Tất cả: 7 giờ 40 phút, bằng 7 × 60 + 40 = 460 phút.", ds="7 giờ 40 phút"),
     vd("A watch is correct at 8:00. Every hour it falls 3 minutes behind. What time does it show when the real time is 14:00?", "Đồng hồ đúng lúc 8:00, mỗi giờ chậm 3 phút. Khi giờ thật là 14:00, đồng hồ chỉ mấy giờ?", "Từ 8:00 đến 14:00 là 6 giờ. Đồng hồ chậm 6 × 3 = 18 phút.", "14 giờ bớt 18 phút là 13 giờ 42 phút.", ds="13:42")],
    "lấy số xe nhân với số phút (thừa một khoảng); trừ giờ như trừ số thường, quên rằng 1 giờ là 60 phút.", "Con hay sai câu ngày và giờ. Câu nào có giờ cũng vẽ đường thẳng rồi mới tính.")

# ------------------------------------------------------------------ 8 bài của Fermat
bai = lambda no, ten, de, rows: [H(f"Bài {no}. {ten}"), P(de), TB(["Dạng", "Cách làm nhanh", "Ví dụ (số mới)"], rows, [3.6, 7, 6.4])]
FM = [P("Đây là 8 bài trong khóa ôn riêng cho Vòng Quốc tế mà An Chi học với Fermat, đơn vị tổ chức kỳ thi. Các dạng ở đây được ưu tiên ôn trước. Mỗi bài có cách làm ngắn và ví dụ mới; muốn đọc kỹ hơn thì mở 27 dạng ở Phần 3.")]
FM += bai(1, "Số học", "Luyện ở: đề theo sát bản gốc FMO bài 1 (bài học và bài về nhà); đề Fermat số 1, câu 1 đến 10.", [
    ["Máy tính ngược", "Đi từ số cuối về số đầu. Cộng đổi thành trừ, nhân đổi thành chia. Gặp \"multiplied by itself\" (nhân với chính nó) thì hỏi: số nào nhân với chính nó ra số này?", "? × 2, + 6, : 5 được 4. Đi ngược: 4 × 5 = 20; 20 − 6 = 14; 14 : 2 = 7"],
    ["Tháp số", "Số trên bằng tổng hai số ngay dưới. Muốn tìm số dưới thì lấy số trên trừ số bên cạnh", "Số trên 15, một số dưới 6, số kia là 9"],
    ["3 ô liền nhau cùng tổng", "Cứ sau 3 ô thì số lặp lại. Số thứ ba bằng tổng trừ hai số đã biết", "Tổng 30, có 8 và 12, số còn lại là 10"],
    ["Giấy che số", "Tờ dưới cùng là tờ đặt đầu tiên. Lấy tổng trừ số nhìn thấy đủ, rồi đặt tính dọc", "24?? + ??17 = 6000: hai số cuối là 83, vì 83 + 17 = 100"],
    ["Đếm số trong dãy", "Số các số = (số cuối − số đầu) : khoảng cách + 1. Nhà số lẻ và nhà số chẵn tính riêng", "Nhà số lẻ từ 3 đến 41: (41 − 3) : 2 + 1 = 20 nhà"],
    ["Trang có số tận cùng là 3", "Dãy 3, 13, 23... cách đều 10", "Sách 200 trang: 3 đến 193, có 20 trang"],
    ["Phép toán mới", "Đoán xem số trước và số sau nghĩa là gì, thử với TẤT CẢ ví dụ trong đề", "2 ⊙ 3 = 2 + 4 + 6: bắt đầu từ 2, cách 2, có 3 số"],
    ["Trung bình hai nhóm", "Tính tổng điểm từng nhóm, cộng lại, chia cho tổng số người", "10 bạn được 6 điểm, 30 bạn được 10 điểm: (60 + 300) : 40 = 9; không phải 8"],
])
FM += bai(2, "Quy luật, lặp lại, thứ ngày", "Luyện ở: đề theo sát bản gốc FMO bài 2 (bài học và bài về nhà); đề Fermat số 1, câu 11 đến 20.", [
    ["Số ở hình thứ mấy", "Số ở hình thứ nhất + (số thứ tự − 1) × số thêm mỗi lần", "3, 7, 11...: hình thứ 20 là 3 + 19 × 4 = 79"],
    ["Que diêm xếp nhà, xếp lưới", "Que dùng chung chỉ đếm một lần. Lưới thì đếm riêng que ngang, que đứng, que chéo", "Lưới 4 × 4 có chéo: 20 + 20 + 16 = 56 que"],
    ["Dải hình bắt đầu ở chỗ khác", "Viết lại một nhóm bắt đầu từ hình ĐỀ BÀI nói, rồi mới chia lấy số dư", "Nhóm bắt đầu từ trái tim, không phải từ hình đầu tiên nhìn thấy"],
    ["Chồng sách chuyển xuống dưới", "7 quyển thì sau 7 lần trở lại như cũ. Chia lấy số dư rồi làm thử", "30 lần, 7 quyển: 30 : 7 dư 2, chỉ cần chuyển 2 lần"],
    ["Hình vuông xoay", "Xoay 4 lần thì trở lại như cũ. Chia cho 4 lấy số dư", "Xoay 22 lần giống xoay 2 lần"],
    ["Buổi học có ngày nghỉ", "Nghỉ 3 ngày ở giữa thì hai buổi cách nhau 4 ngày. 20 buổi có 19 khoảng", "19 × 4 = 76 ngày; 76 : 7 dư 6"],
    ["Ngày cuối tháng", "Lấy ngày cuối trừ ngày hôm nay, chia 7 lấy số dư, đếm tiến", "Thứ Hai ngày 5, tháng có 31 ngày: 26 : 7 dư 5, là thứ Bảy"],
])
FM += bai(3, "Giả thiết tạm, gấp và cắt giấy", "Luyện ở: đề theo sát bản gốc FMO bài 3 (bài học và bài về nhà); đề Fermat số 2, câu 1 đến 10.", [
    ["Giả thiết tạm, 5 bước", "Hỏi loại này thì giả sử tất cả là loại KIA. Tính tổng giả sử. Tìm chênh lệch với tổng thật. Tìm chênh lệch của một cái. Chia", "20 con gà và thỏ, 56 chân, hỏi thỏ: giả sử toàn gà 40 chân, thiếu 16, mỗi con thiếu 2, có 8 con thỏ"],
    ["Đục lỗ rồi mở ra", "Mở từng bước, vẽ lỗ đối xứng qua chỗ gấp như soi gương. Gấp 2 lần thì 1 lỗ thành 4 lỗ", "Miếng gấp có 3 lỗ, mở ra có 12 lỗ"],
    ["Đếm mảnh", "Mảnh ở góc tâm: 1. Mảnh ở góc nằm trên một chỗ gấp: 2. Mảnh ở góc ngoài: 4. Rồi cộng phần còn lại", "Cắt góc tâm và góc ngoài: 1 + 4 + 1 = 6 mảnh"],
    ["Hình tròn gấp 2 lần, cắt từ tâm", "Mỗi đường cắt mở ra thành 4 đường. Có bao nhiêu đường thì có bấy nhiêu mảnh", "Cắt 2 đường: 8 mảnh"],
])
FM += bai(4, "Thay thế và biểu đồ", "Luyện ở: đề theo sát bản gốc FMO bài 4 (bài học và bài về nhà); đề Fermat số 2, câu 11 đến 20.", [
    ["Hình thay số", "Tìm dòng chỉ có một loại hình để tính trước, rồi thay vào các dòng khác", "3 quả táo là 24 thì 1 quả là 8"],
    ["Cân thăng bằng", "Bỏ vật giống nhau ở hai bên. Thay một vật bằng những vật nặng bằng nó", "Nho = dâu + chanh; chanh = 2 dâu, vậy nho = 3 dâu"],
    ["Biểu đồ không ghi số", "Đếm số khoảng của mỗi cột. Tìm xem 1 khoảng là bao nhiêu", "Hơn nhau 3 khoảng là 45, vậy 1 khoảng là 15"],
    ["Tổng gấp mấy lần cột bị thiếu", "Tổng gấp 4 lần cột thiếu thì các cột còn lại gấp 3 lần cột thiếu", "Các cột còn lại 90, cột thiếu 90 : 3 = 30"],
    ["Chỉ được một phần quà", "\"Only a pen\": đủ điểm được bút nhưng CHƯA đủ điểm được sách", "Từ 10 điểm được bút, từ 20 điểm thêm sách: đếm các bạn 10 đến 19 điểm"],
    ["Cột dừng ở giữa hai vạch", "Lấy số ở chính giữa hai vạch", "Giữa 20 và 30 là 25"],
])
FM += bai(5, "Quan sát và suy luận", "Luyện ở: đề theo sát bản gốc FMO bài 5 (bài học và bài về nhà); đề Fermat số 3, câu 1 đến 10.", [
    ["Loại trừ", "Mỗi hàng đủ các hình, không lặp lại. Tìm phần ngoài, rồi phần trong", "Xem dạng 25 ở Phần 3"],
    ["Chồng hình", "Ô trùng nhau thì mất, ô riêng thì giữ. Thử với hai hàng đầu", "Xem dạng 25 ở Phần 3"],
    ["Kim quay, hình xoay", "Theo dõi từng kim: mỗi lần quay mấy nấc, chiều nào", "Kim đỏ quay 3 nấc theo chiều kim đồng hồ, kim xanh quay 1 nấc ngược chiều"],
    ["Ai đúng, ai sai", "Hai câu cãi nhau thì có một câu sai. Các câu còn lại xét theo số người đúng đề cho", "Xem dạng 26 ở Phần 3"],
    ["Mỗi bạn chỉ đúng một điều", "Chọn câu của một bạn, giả sử đúng điều thứ nhất, các điều khác của bạn đó sai. Gặp vô lý thì đổi sang điều thứ hai", "Kẻ bảng 3 bạn, 3 loại đồ vật"],
    ["Hôm nay thứ mấy", "Kẻ bảng 7 ngày, đánh dấu ngày làm cho từng câu nói đúng, rồi đếm dấu ở mỗi cột", "\"Yesterday was Sunday\" nghĩa là hôm nay thứ Hai"],
    ["Va li xếp chồng", "Va li ở dưới là của người đến trước", "Loại những người có va li nằm dưới người đã đến"],
])
FM += bai(6, "Tổng và tỉ số, mặt khối lập phương", "Luyện ở: đề theo sát bản gốc FMO bài 6 (bài học và bài về nhà); đề Fermat số 3, câu 11 đến 20.", [
    ["Tổng và gấp mấy lần", "Gấp 4 lần thì tất cả có 5 phần. Tính 1 phần, rồi xem đề hỏi số bé hay số lớn", "Tổng 60, gấp 4 lần: 60 : 5 = 12 và 48"],
    ["Có đến, có đi", "Tính tổng LÚC SAU trước, chia phần, rồi quay lại lúc đầu", "Đề hỏi \"at first\" thì nhớ cộng lại số đã đi"],
    ["Tuổi nhiều năm trước", "Hai người cùng bớt đi số năm đó, nên tổng bớt HAI lần", "Tổng 50, 5 năm trước tổng là 40"],
    ["Dây cắt hai lần", "Tính từng đoạn rồi so sánh, vì đoạn ngắn nhất có thể là đoạn mới cắt", "Đoạn 20 cm và các đoạn 15 cm: ngắn nhất 15 cm"],
    ["Đếm mặt khối", "(Mặt trước + mặt bên + mặt trên) × 2 là tất cả các mặt, kể cả đáy. Trừ đáy thì bớt số mặt trên", "2 khối dính nhau: (2 + 1 + 2) × 2 = 10 mặt"],
])
FM += bai(7, "Chu vi, diện tích", "Luyện ở: đề theo sát bản gốc FMO bài 7 (bài học và bài về nhà); đề Fermat số 4, câu 1 đến 10.", [
    ["Hình ghép ô vuông", "Từ diện tích hoặc chu vi một ô tìm ra cạnh, rồi đếm số cạnh ở viền ngoài", "Ô có diện tích 25 cm² thì cạnh 5 cm"],
    ["Hai hình vuông trong hình vuông lớn", "Cạnh hình lớn bằng tổng hai cạnh nhỏ. Đi một vòng quanh phần trắng, cộng từng đoạn", "Đừng quên đoạn bậc ngang"],
    ["Khung ảnh", "Khung rộng 3 cm thì mỗi chiều dài thêm 3 + 3 = 6 cm", "Ảnh 10 × 8, khung 3 cm: 16 × 14 − 80 = 144 cm²"],
    ["Giấy chồng lên nhau", "Phần chồng chỉ tính một lần", "Hai tờ rộng 10 cm chồng 2 cm: dài 18 cm"],
    ["Ghép và xếp lại", "Coi cạnh ngắn nhất là 1 phần, viết mọi cạnh theo số phần. Chu vi giảm mấy phần ứng với mấy cm", "Giảm 4 phần là 20 cm, 1 phần là 5 cm"],
    ["Hình có góc vuông, thiếu số", "Các đoạn ngang phía trên cộng lại bằng đáy. Có khe lõm thì cộng thêm 2 lần độ sâu", "Hình 20 × 10 có khe sâu 3: 60 + 6 = 66"],
])
FM += bai(8, "Liệt kê và thời gian", "Luyện ở: đề theo sát bản gốc FMO bài 8 (bài học và bài về nhà); đề Fermat số 4, câu 11 đến 20.", [
    ["Lập số theo điều kiện", "Hàng đầu khác 0. Viết theo thứ tự hàng trăm từ bé đến lớn để không sót", "Tổng chữ số là 3, có 3 chữ số: 102, 111, 120, 201, 210, 300: 6 số"],
    ["Tích các chữ số", "Tìm các bộ chữ số trước, rồi đổi chỗ", "Tích 4: bộ 1, 1, 4 có 3 số; bộ 1, 2, 2 có 3 số"],
    ["Ghép thẻ số", "Mỗi thẻ dùng một lần, nên chữ số phải khác nhau", "Thẻ 1, 2, 3: ghép được 6 số có 3 chữ số"],
    ["Ít hơn, sớm hơn", "\"Less\" là chạy ít phút hơn. \"Earlier\" là xong sớm hơn", "Tính giờ xong trước, rồi lùi lại số phút đã chạy"],
    ["Đồng hồ nhanh, chậm, chết", "Tính giờ thật trước, rồi so với giờ trên đồng hồ", "Xem dạng 27 ở Phần 3"],
    ["Nến thắp lần lượt", "Cây thắp trước thì ngắn hơn. Xếp từ ngắn đến cao là ra thứ tự thắp", "Cây cao nhất được thắp cuối cùng"],
    ["Đèn đỏ, xe buýt", "Đếm số lần thì cộng 1 cho lần đầu tiên. Đổi phút ra giây: nhân 60", "Từ 8:00 đến 8:10, cứ 60 giây một lần: 11 lần"],
    ["Chạy quanh sân", "Tìm thời gian một vòng và giờ tới cờ lần đầu. Lần thứ 5 là thêm 4 vòng", "Lần đầu 9:10, một vòng 12 phút, lần thứ 3 là 9:34"],
])
S.append({"heading": "Phần 2. Tám bài ôn Vòng Quốc tế của Fermat", "level": 1, "blocks": FM})

S.append({"heading": "Phần 3. 27 dạng toán của đề FMO", "level": 1, "blocks": I})

S.append({"heading": "Phần 4. Chiến thuật 90 phút và từ khóa tiếng Anh", "level": 1, "blocks": [
    H("Chiến thuật 90 phút"),
    B(["Khởi động, 35 phút: ", "10 câu, mỗi câu khoảng 3 phút. Đây là 30 điểm dễ lấy nhất, phải làm thật chắc."],
      ["Tăng tốc, 20 phút: ", "5 câu, mỗi câu 4 phút. Vẽ hình và viết các bước ra nháp."],
      ["Thử thách, 25 phút: ", "5 câu, mỗi câu 5 phút. Câu nào quen thì làm trước."],
      ["Soát bài, 10 phút: ", "đủ 20 câu đã chọn đáp án chưa, có ghi lệch câu nào không."],
      ["Quá 4 phút chưa ra: ", "chọn tạm một đáp án, đánh dấu, làm câu sau. Không bao giờ bỏ trống vì sai không bị trừ điểm."],
      ["Dùng 5 đáp án để giúp mình: ", "thay ngược từng đáp án vào đề; gạch bỏ các đáp án quá lớn, quá nhỏ."]),
    H("Có nên chọn Ngôi sao hi vọng không?"),
    B(["Nên chọn khi: ", "đã làm xong 20 câu, đã soát lại, còn ít nhất 10 phút, và con đang thấy bình tĩnh."],
      ["Không nên chọn khi: ", "còn câu Thử thách chưa làm. Một câu Thử thách đúng được 7 điểm mà không sợ bị trừ."],
      ["Đã chọn thì: ", "phải ghi đáp số và thử lại hai lần. Bỏ trống cũng bị trừ 10 điểm."],
      ["Tập trước ở nhà: ", "sáu đề thi thử trên web có câu Ngôi sao chấm đúng như thi thật. Ghi lại xem con chọn mấy lần, đúng mấy lần, để biết khi đi thi có nên chọn không."]),
    H("Từ khóa tiếng Anh cần thuộc"),
    TB(["Tiếng Anh", "Nghĩa", "Tiếng Anh", "Nghĩa"], [
        ["pattern", "quy luật", "figure", "hình"],
        ["missing", "còn thiếu", "below / above", "bên dưới / bên trên"],
        ["divisible by", "chia hết cho", "remainder", "số dư"],
        ["digit", "chữ số", "different digits", "các chữ số khác nhau"],
        ["at least / at most", "ít nhất / nhiều nhất", "to ensure, to make sure", "để chắc chắn"],
        ["randomly", "lấy bất kỳ, không chọn trước", "without looking", "không nhìn"],
        ["perimeter", "chu vi", "area", "diện tích"],
        ["identical", "giống hệt nhau", "combine", "ghép lại"],
        ["fold / unfold", "gấp / mở ra", "cut along", "cắt theo"],
        ["stack", "xếp chồng", "surface", "bề mặt"],
        ["except for", "trừ, không tính", "bottom", "mặt đáy"],
        ["in half twice", "gấp đôi, hai lần", "pieces", "mảnh"],
        ["bar graph", "biểu đồ cột", "average", "trung bình"],
        ["shift", "ca làm việc", "break", "giờ nghỉ"],
        ["consecutive", "liền nhau, liên tiếp", "respectively", "theo thứ tự lần lượt"],
        ["tells the truth", "nói thật", "tells lies", "nói dối"],
        ["opposite", "đối diện", "neighbour, next to", "bên cạnh"],
        ["clockwise", "theo chiều kim đồng hồ", "at first", "lúc đầu"],
        ["ahead of / behind", "nhanh hơn / chậm hơn", "timetable", "bảng giờ"],
        ["exactly one", "đúng một", "in the right place", "đúng vị trí"],
        ["overlap", "chồng lên nhau", "frame", "khung"],
        ["scales are balanced", "cân thăng bằng", "weigh the same as", "nặng bằng"],
        ["remaining, left", "còn lại", "None of the above", "không đáp án nào ở trên đúng"],
    ], [4, 4.5, 4, 4.5]),
]})
S.append({"heading": "Phần 5. Điểm yếu của An Chi cần ôn trước", "level": 1, "blocks": [
    P("Lấy từ sổ lỗi sai khóa FMO khối 4 trên CodeMath (tháng 8 và 9/2026) và các đề BBB trên web này (tháng 12/2026). Làm từ trên xuống, dòng nào xong thì đánh dấu."),
    TB(["Dạng", "Con đã sai thế nào", "Luyện ở đâu"], [
        ["20. Gấp giấy rồi cắt", "Sai bốn câu ở đề FMO", "Đề luyện số 1, câu 6 đến 10"],
        ["15. Chia hết", "Ba đề BBB gần đây chưa đúng câu nào", "Đề luyện số 2, câu 1 đến 3"],
        ["18. Hai số có tổng hoặc hiệu cho trước", "Sai cả ba câu ở BBB", "Đề luyện số 2, câu 13 và 14"],
        ["11. Dãy số cách đều", "Ba đề BBB gần đây đều sai", "Đề luyện số 2, câu 16 và 17"],
        ["17. Bốc chắc chắn", "Thiếu hoặc thừa vài chiếc tất, vài viên bi", "Đề luyện số 2, câu 11, 12 và 15"],
        ["4 và 5. Ngày tháng, giờ phút", "Tìm sai thứ trong tuần; sai câu có nhiều lần nghỉ", "Đề luyện số 2, câu 6 đến 10"],
        ["2 và 3. Quy luật hình", "Chọn nhầm hình; chọn \"None of the above\" khi có đáp án đúng", "Đề luyện số 1, câu 1 đến 5"],
        ["16. Đếm số theo chữ số", "Sai bốn câu ở đề FMO, có câu chỉ thiếu 1 số", "Đề luyện số 2, câu 4 và 5"],
        ["19. Đếm hình", "Đúng chưa đến một nửa số câu ở BBB", "Đề luyện số 1, câu 14 và 15"],
        ["21 và 22. Chu vi, khối lập phương", "Sai câu chu vi mảnh đất, câu sơn 14 khối", "Đề luyện số 1, câu 11 đến 13 và 16 đến 20"],
    ], [5, 7, 5]),
    P("Về thời gian: bốn đề BBB trên web con đều làm từ 87 đến 97 phút. Đề FMO có đúng 90 phút, nên khi thi thử phải tập dừng ở 90 phút và tập chọn tạm đáp án khi quá 4 phút."),
]})
S.append({"heading": "Phần 6. Việc cần nhớ trước ngày thi", "level": 1, "blocks": [
    B(["Đồ dùng: ", "2 bút chì, 2 bút bi xanh hoặc đen, thước thẳng, tẩy, từ điển Anh - Việt bằng giấy (không viết gì thêm vào)."],
      ["Từ điển: ", "tập tra trước ở nhà. Thuộc bảng từ khóa ở Phần 4 thì gần như không phải tra."],
      ["Trang phục: ", "mặc áo phông kỳ thi và đeo thẻ dự thi mới được vào phòng. Áo và thẻ nhận lúc báo danh ngày 13/01 (16 giờ đến 17 giờ 30)."],
      ["Buổi thi thử 13/01: ", "dùng để làm quen phòng thi, cách ghi đáp án và cách giơ tay xin câu Ngôi sao."],
      ["Tối 13/01: ", "ngủ sớm. Sáng 14/01 ăn sáng đủ, có mặt trước 9 giờ."],
      ["Lễ trao giải 15/01: ", "Ban Tổ chức đề nghị thí sinh mặc trang phục truyền thống; có thể mang quà nhỏ để đổi với bạn quốc tế."]),
]})
S.append({"heading": "Phần 7. Nguồn tài liệu", "level": 1, "blocks": [
    P("Thông báo tổ chức Vòng quốc tế FMO 2026-2027, khung chương trình, kế hoạch ôn tập và đề mẫu Vòng quốc tế khối 4 (2023-2024) trong thư mục của Ban Tổ chức FMO; lộ trình 61 dạng bài, đề FMO 2021 và sổ lỗi sai của An Chi trong khóa \"Luyện thi Toán FMO khối 4\" trên codemath.vn; kết quả các đề BBB trên web này. Phần 2 tổng hợp từ 16 tài liệu (bài chữa và bài tập về nhà) của 8 buổi học ôn Vòng Quốc tế với Fermat mà An Chi đang theo. Câu hỏi và ví dụ ở đây viết mới với số liệu khác, không chép đề gốc."),
]})

doc = {"title": "ÔN THI FMO KHỐI 4 - VÒNG QUỐC TẾ", "subtitle": "An Chi - Thi chính thức thứ Năm 14/01/2027 - 20 câu chọn đáp án và câu Ngôi sao hi vọng, 90 phút, 100 điểm",
       "note": "Bản 26/12/2026. Đi kèm: 16 đề theo sát bản gốc FMO, 4 đề theo 8 bài học của Fermat, 6 đề thi thử, 2 đề luyện theo dạng con hay sai (mỗi câu có cách giải) và hai tờ phiếu cô đọng.", "sections": S}
out = BT / "noi_dung_fmo4.json"
out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
sk = json.loads((ROOT / "hoctap" / "skills" / "fmo4.json").read_text(encoding="utf-8"))
heads = {b["text"] for s in S for b in s["blocks"] if b["type"] == "heading"}
miss = [d["doc"] for d in sk["defs"].values() if d["doc"] not in heads]
assert not miss, miss
subprocess.run([sys.executable, str(ROOT / ".claude" / "skills" / "tong-hop-on-tap" / "scripts" / "build_docx.py"), str(out), str(ROOT / "On_tap_FMO4_AnChi_VQT.docx")], check=True)
print("OK", sum(len(s["blocks"]) for s in S), "khối")
