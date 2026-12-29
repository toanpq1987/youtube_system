# -*- coding: utf-8 -*-
"""8 đề IOE lớp 4 theo tài liệu phụ huynh sưu tầm (thư mục TaiLieuFacebookIOE + các bài viết về bẫy hay sai).

Quy tắc, mẹo và chủ đề lấy từ tài liệu; câu hỏi, lời giải và lời nghe TỰ SOẠN. Dựng bằng make_de_ioe4b.py.
"""
import ioe4_cauhoi as C

EX = {}      # mã đề -> [(tên phần, gợi ý, tiếng Anh, phút, [ {sk, it} ])]
AUDIO = {}   # tên file mp3 -> [(giọng, câu)]
_cur = None
_au = False


def exam(eid):
    global _cur
    _cur = eid
    EX[eid] = []


def part(title, hint, en, time, audio=False):
    global _au
    _au = audio
    C.Q = []
    EX[_cur].append((title, hint, en, time, C.Q))


def player(name):
    return (f'<audio controls preload="none" src="{C.BASE}/audio/{name}.mp3"></audio>'
            '<div class="small muted">Bấm nút ▶ để nghe. Được nghe lại nhiều lần.</div>')


def newname():
    return f"{_cur.replace('ioe4_', 'b_')}_{sum(k.startswith(_cur.replace('ioe4_', 'b_') + '_') for k in AUDIO) + 1:02d}"


def words(q, sk, opts, sol):
    """Câu phát âm: đáp án đúng đứng đầu. Phần có âm thanh thì đọc 4 từ theo đúng thứ tự hiện trên màn hình."""
    C.M("x", sk, q, opts, *sol)
    if _au:
        it = C.Q[-1]["it"]
        n = newname()
        AUDIO[n] = [("W", w.replace("(", "").replace(")", "") + ".") for w in it[3]]
        it[4] = player(n)


def O(sk, opts, *sol):
    words("Which word has the part in brackets pronounced DIFFERENTLY from the others?", sk, opts.split(), sol)


def S(sk, letter, word, opts, *sol):
    words(f"Which part in brackets sounds like '{letter}' in {word}?", sk, opts.split(), sol)


def W(sk, q, opts, *sol):
    words(q, sk, opts.split(), sol)


def M(sk, q, opts, *sol, html=None):
    C.M("x", sk, q, [o.strip() for o in opts.split("|")], *sol, html=html)


def F(sk, q, miss, whole, *sol, html=None):
    C.F(sk, q, miss, whole, *sol)
    if html:
        C.Q[-1]["it"][4] = html


R = C.R


def N(sk, q, opts, talk, why):
    """Câu nghe chọn đáp án."""
    n = newname()
    AUDIO[n] = talk
    C.M("x", sk, q, [o.strip() for o in opts.split("|")], "Lời bài nghe: " + " – ".join(t for _, t in talk), why, html=player(n))


def NF(sk, q, miss, whole, talk, why):
    """Câu nghe điền chữ."""
    n = newname()
    AUDIO[n] = talk
    C.F(sk, q, miss, whole, "Lời bài nghe: " + " – ".join(t for _, t in talk), why)
    C.Q[-1]["it"][4] = player(n)


def big(s):
    return f'<div style="font-size:40px;line-height:1.5">{s}</div>'


def near(e):
    return big(f"👧{e}") + '<div class="small muted">Bạn nhỏ đứng ngay cạnh, chạm tay tới được.</div>'


def far(e):
    return big(f"👧 · · · · · · · · {e}") + '<div class="small muted">Bạn nhỏ đứng ở xa, phải chỉ tay.</div>'


END, PHO, STR = "ioe.ending", "ioe.phonics", "ioe.stress"
THIS, NUM, HOMO = "ioe.this", "ioe.number", "ioe.homo"
G, V, PRE, PAST, PREP, ART, CONJ, QU, KN, READ, LIS = ("ioe." + x for x in "grammar vocab present past prep article conj question know read listen".split())
H_PA = "Bấm ▶ nghe bốn từ, đọc to theo, rồi mới chọn. Chữ trong ngoặc là phần cần so sánh."
H_PA0 = "Phần này không có âm thanh, giống lúc thi. Con đọc to từng từ rồi so sánh phần trong ngoặc."
H_CHON = "Đọc hết câu đến dấu chấm rồi mới chọn."

# ================================================================= PHÁT ÂM 1: nguyên âm, đuôi -s/-es, -ed (có nghe)
exam("ioe4_pa1")
part("Nguyên âm ngắn, nguyên âm dài và chữ e câm", H_PA, "Listen, read aloud and choose.", 8, True)
O(PHO, "h(a)t c(a)ke n(a)me l(a)ke", "Ba từ cake, name, lake có chữ e câm ở cuối nên chữ a đọc là \"ây\".", "Từ hat không có e ở cuối nên chữ a đọc ngắn. Vậy hat khác ba từ còn lại.")
O(PHO, "k(i)te f(i)sh s(i)x m(i)lk", "Từ kite có chữ e câm ở cuối nên chữ i đọc là \"ai\".", "Trong fish, six, milk, chữ i đọc ngắn là \"i\".")
O(PHO, "h(o)t n(o)se h(o)me r(o)pe", "Từ nose, home, rope có chữ e câm ở cuối nên chữ o đọc là \"âu\".", "Trong hot, chữ o đọc ngắn, gần giống \"o\".")
O(PHO, "c(o)me b(o)ne st(o)ne ph(o)ne", "Từ bone, stone, phone đọc theo quy tắc e câm: chữ o đọc là \"âu\".", "Dễ sai: come cũng có e ở cuối nhưng là từ ngoại lệ, chữ o đọc ngắn gần giống \"ă\".")
O(PHO, "h(a)ve g(a)me pl(a)ne sk(a)te", "Từ game, plane, skate có chữ a đọc là \"ây\".", "Dễ sai: have là từ ngoại lệ, chữ a đọc ngắn như trong cat.")
O(PHO, "t(o) g(o) n(o) s(o)", "Trong go, no, so, chữ o đọc là \"âu\", đúng tên chữ cái.", "Dễ sai: to là từ ngoại lệ, chữ o đọc là \"u\".")
part("Cặp chữ cái ea, oo, ow, ou, ai", H_PA, "Listen, read aloud and choose.", 7, True)
O(PHO, "h(ea)d cl(ea)n sp(ea)k dr(ea)m", "Phần lớn từ có ea đọc là \"i\" dài: clean, speak, dream.", "Từ head là ngoại lệ, ea đọc ngắn là \"e\". Ba từ ngoại lệ hay gặp là bread, head, weather.")
O(PHO, "c(oo)k m(oo)n f(oo)d z(oo)", "Trong moon, food, zoo, cặp oo đọc là \"u\" dài.", "Trong cook, cặp oo đứng trước chữ k nên đọc là \"u\" ngắn.")
O(PHO, "sn(ow) c(ow) br(ow)n d(ow)n", "Trong cow, brown, down, cặp ow đọc là \"ao\".", "Trong snow, cặp ow đọc là \"âu\".")
O(PHO, "c(ou)ntry m(ou)se cl(ou)d sh(ou)t", "Trong mouse, cloud, shout, cặp ou đọc là \"ao\".", "Trong country, cặp ou đọc ngắn gần giống \"ă\".")
O(PHO, "h(ai)r r(ai)n tr(ai)n w(ai)t", "Trong rain, train, wait, cặp ai đọc là \"ây\".", "Trong hair, sau ai có chữ r nên âm đổi thành \"e-ơ\".")
S(PHO, "E", "PEN", "s(e)ven b(e)gin broth(e)r cak(e)", "Chữ e trong pen và seven đọc là \"e\".", "Trong begin, chữ e đọc là \"i\". Trong brother, chữ e đọc nhẹ là \"ơ\". Trong cake, chữ e không đọc.")
part("Đuôi -s, -es", H_PA, "Listen, read aloud and choose.", 6, True)
O(END, "cat(s) dog(s) bird(s) pen(s)", "Từ cat kết thúc bằng âm \"t\", nên đuôi s đọc nhẹ là \"x\".", "Ba từ dogs, birds, pens có đuôi s đọc rung là \"z\".")
O(END, "bag(s) book(s) lamp(s) hat(s)", "Các âm cuối k, p, t làm đuôi s đọc nhẹ là \"x\": books, lamps, hats.", "Từ bag kết thúc bằng âm \"g\" nên đuôi s đọc rung là \"z\".")
O(END, "box(es) apple(s) banana(s) lemon(s)", "Từ box kết thúc bằng âm gió nên đuôi es đọc tách thành một tiếng \"iz\": bóc-xiz.", "Ba từ còn lại có đuôi s đọc là \"z\".")
S(END, "ES", "WATCHES", "brush(es) go(es) like(s) make(s)", "Đuôi es trong watches đọc là \"iz\".", "brush kết thúc bằng sh (âm gió) nên brushes cũng đọc là \"iz\".", "Dễ sai: goes cũng viết es nhưng chỉ đọc là \"z\". Con phải nhìn âm cuối, không nhìn chữ viết.")
S(END, "S", "CATS", "clock(s) chair(s) table(s) window(s)", "Đuôi s trong cats đọc nhẹ là \"x\".", "clock kết thúc bằng âm \"k\" nên clocks cũng đọc là \"x\". Ba từ kia đọc là \"z\".")
part("Đuôi -ed", H_PA, "Listen, read aloud and choose.", 5, True)
O(END, "want(ed) play(ed) clean(ed) listen(ed)", "Từ want kết thúc bằng âm \"t\", nên đuôi ed đọc thành một tiếng \"iđ\": wanted có hai tiếng.", "Ba từ còn lại có đuôi ed đọc là \"đ\".")
O(END, "watch(ed) open(ed) stay(ed) call(ed)", "Từ watch kết thúc bằng ch, nên đuôi ed đọc nhẹ là \"t\".", "Ba từ còn lại có đuôi ed đọc là \"đ\".")
S(END, "ED", "WANTED", "visit(ed) help(ed) cook(ed) enjoy(ed)", "Đuôi ed trong wanted đọc là \"iđ\".", "Chỉ khi từ gốc kết thúc bằng âm \"t\" hoặc \"đ\" thì ed mới đọc là \"iđ\": visit có âm cuối \"t\" nên chọn visited.")
O(END, "paint(ed) walk(ed) wash(ed) jump(ed)", "Từ paint kết thúc bằng âm \"t\" nên painted đọc là \"iđ\".", "walked, washed, jumped có đuôi ed đọc nhẹ là \"t\".")
O(END, "lov(ed) look(ed) danc(ed) lik(ed)", "Từ love kết thúc bằng âm \"v\" nên loved đọc là \"đ\".", "looked, danced, liked có đuôi ed đọc nhẹ là \"t\".")

# ================================================================= PHÁT ÂM 2: phụ âm, chữ câm, âm tiết, trọng âm (có nghe)
exam("ioe4_pa2")
part("Phụ âm: c, g, s, ch, th", H_PA, "Listen, read aloud and choose.", 8, True)
O(PHO, "(c)ity (c)at (c)ow (c)up", "Chữ c đứng trước i, e, y thì đọc là \"x\": city.", "Chữ c đứng trước a, o, u thì đọc là \"k\": cat, cow, cup.")
O(PHO, "(g)iraffe (g)oat (g)ame (g)arden", "Trong goat, game, garden, chữ g đọc là \"g\".", "Trong giraffe, chữ g đứng trước i nên đọc gần giống \"ch\" có rung cổ họng, như chữ j trong jump.")
O(PHO, "(s)ugar (s)un (s)ing (s)even", "Chữ s đứng đầu từ thường đọc là \"x\": sun, sing, seven.", "Dễ sai: sugar là từ ngoại lệ, chữ s đọc cong môi như sh.")
O(PHO, "s(ch)ool (ch)air lun(ch) tea(ch)er", "Trong chair, lunch, teacher, cặp ch đọc bật hơi là \"ch\".", "Trong school, cặp ch đọc là \"k\". Từ stomach cũng vậy.")
S(PHO, "TH", "THIS", "mo(th)er ba(th) (th)ank mou(th)", "Trong this và mother, cặp th đọc rung cổ họng.", "Trong bath, thank, mouth, cặp th chỉ thổi hơi, không rung. Con đặt tay lên cổ để kiểm tra.")
S(PHO, "TH", "THREE", "bir(th)day (th)at wea(th)er bro(th)er", "Trong three và birthday, cặp th chỉ thổi hơi, không rung cổ họng.", "Trong that, weather, brother, cặp th đọc rung.")
O(PHO, "mu(s)ic (s)alad (s)ister (s)oup", "Trong music, chữ s nằm giữa hai nguyên âm u và i nên đọc rung là \"z\".", "Ba từ còn lại có chữ s đứng đầu, đọc là \"x\".")
part("Chữ câm: viết mà không đọc", "Bấm ▶ nghe bốn từ. Chữ câm là chữ có viết nhưng không đọc lên.", "Listen and choose.", 4, True)
W(PHO, "In which word is the letter K silent (chữ K câm)?", "knife kite milk kitchen", "Khi từ bắt đầu bằng kn thì chữ k câm, chỉ đọc \"n\": knife, knee, know.")
W(PHO, "In which word is the letter H silent (chữ H câm)?", "hour house hat happy", "Từ hour đọc giống our, chữ h không đọc.", "Vì vậy ta nói an hour, không nói a hour.")
W(PHO, "In which word is the letter W silent (chữ W câm)?", "write window water winter", "Khi từ bắt đầu bằng wr thì chữ w câm, chỉ đọc \"r\": write, wrong.")
W(PHO, "In which word is the letter S silent (chữ S câm)?", "island sister desk star", "Từ island (hòn đảo) đọc là \"ai-lừn\", chữ s không đọc. Đây là từ hay ra ở câu điền chữ.")
W(PHO, "In which word is the letter T silent (chữ T câm)?", "listen winter sister water", "Từ listen đọc là \"li-xừn\", chữ t không đọc.")
part("Đếm số âm tiết", "Âm tiết là một tiếng đọc lên. Con vỗ tay theo từng tiếng rồi đếm.", "Listen, clap and count.", 5, True)
W(PHO, "Which word has a different number of syllables (số âm tiết khác)?", "banana tiger rabbit monkey", "banana có ba âm tiết: ba-na-na.", "tiger, rabbit, monkey đều có hai âm tiết.")
W(PHO, "Choose the word with ONE syllable (một âm tiết).", "played wanted visit open", "Từ played đọc một tiếng, vì đuôi ed chỉ đọc là \"đ\".", "Dễ sai: wanted có hai tiếng vì đuôi ed đọc là \"iđ\".")
W(PHO, "Choose the word with THREE syllables (ba âm tiết).", "potato watermelon chicken bread", "potato có ba âm tiết: po-ta-to.", "watermelon có bốn, chicken có hai, bread có một.")
W(PHO, "Which word has a different number of syllables (số âm tiết khác)?", "computer teacher pencil ruler", "computer có ba âm tiết: com-pu-ter.", "Ba từ còn lại có hai âm tiết.")
C.M("x", PHO, 'How many syllables does the word "Wednesday" have?', ["two", "three", "four", "one"], "Từ Wednesday viết dài nhưng chỉ đọc hai tiếng: \"Wenz-đây\".", "Chữ d đầu tiên và chữ e sau chữ n không đọc.")
part("Trọng âm: tiếng nào đọc mạnh nhất?", "Nghe xem tiếng thứ nhất hay tiếng thứ hai được đọc to và rõ hơn.", "Listen and choose.", 6, True)
O2 = "Which word has a different stress pattern (trọng âm khác)?"
W(STR, O2, "begin teacher flower water", "begin là động từ hai âm tiết, nhấn tiếng thứ hai: be-GIN.", "teacher, flower, water là danh từ, nhấn tiếng thứ nhất.")
W(STR, O2, "hotel table sister doctor", "Danh từ hai âm tiết thường nhấn tiếng thứ nhất: table, sister, doctor.", "Dễ sai: hotel là ngoại lệ, nhấn tiếng thứ hai: ho-TEL.")
W(STR, O2, "listen enjoy relax forget", "Động từ hai âm tiết thường nhấn tiếng thứ hai: enjoy, relax, forget.", "Dễ sai: listen là ngoại lệ, nhấn tiếng thứ nhất: LIS-ten.")
W(STR, O2, "Japan England China London", "Ja-PAN nhấn tiếng thứ hai.", "ENG-land, CHI-na, LON-don nhấn tiếng thứ nhất.")
W(STR, "Which word has the stress on the FIRST syllable (nhấn âm thứ nhất)?", "beautiful banana tomato computer", "BEAU-ti-ful nhấn tiếng thứ nhất.", "ba-NA-na, to-MA-to, com-PU-ter nhấn tiếng thứ hai.")

# ================================================================= PHÁT ÂM 3: tổng hợp như lúc thi + nghe từ dễ lẫn
exam("ioe4_pa3")
part("Phát âm như lúc thi", H_PA0, "Read aloud and choose.", 12)
O(PHO, "b(ea)r y(ea)r n(ea)r h(ea)r", "Trong year, near, hear, cụm ear đọc là \"i-ơ\".", "Trong bear (con gấu), cụm ear đọc là \"e-ơ\", giống chair.")
O(PHO, "g(oo)d n(oo)n t(oo)th sp(oo)n", "Trong noon, tooth, spoon, cặp oo đọc là \"u\" dài.", "Trong good, cặp oo đọc là \"u\" ngắn.")
O(PHO, "m(u)sic b(u)s s(u)n l(u)nch", "Trong music, chữ u đọc là \"iu\".", "Trong bus, sun, lunch, chữ u đọc ngắn gần giống \"ă\".")
O(PHO, "n(i)ne b(i)g s(i)ster w(i)nter", "nine có chữ e câm ở cuối nên chữ i đọc là \"ai\".", "Ba từ còn lại có chữ i đọc ngắn.")
O(PHO, "gr(ow) t(ow)n n(ow) fl(ow)er", "Trong town, now, flower, cặp ow đọc là \"ao\".", "Trong grow, cặp ow đọc là \"âu\", giống snow.")
O(PHO, "(c)inema (c)oat (c)ar (c)ousin", "cinema có chữ c đứng trước i nên đọc là \"x\".", "Ba từ còn lại có chữ c đứng trước o, a nên đọc là \"k\".")
S(PHO, "A", "CAT", "m(a)p c(a)r f(a)ce w(a)ter", "Trong cat và map, chữ a bị kẹp giữa hai phụ âm nên đọc ngắn.", "car đọc là \"a\" dài vì có chữ r. face đọc là \"ây\" vì có e câm. water đọc là \"o\" dài.")
O(END, "danc(es) go(es) do(es) potato(es)", "dance kết thúc bằng âm gió nên dances đọc là \"iz\".", "goes, does, potatoes chỉ đọc là \"z\".")
O(END, "month(s) day(s) year(s) hour(s)", "month kết thúc bằng âm \"th\" thổi hơi nên đuôi s đọc nhẹ là \"x\".", "days, years, hours có đuôi s đọc là \"z\".")
S(END, "S", "DOGS", "train(s) truck(s) ship(s) jeep(s)", "Đuôi s trong dogs đọc rung là \"z\", trains cũng vậy.", "truck kết thúc bằng \"k\", ship và jeep kết thúc bằng \"p\" nên đuôi s đọc là \"x\".")
O(END, "need(ed) rain(ed) answer(ed) show(ed)", "need kết thúc bằng âm \"đ\" nên needed đọc là \"iđ\".", "Ba từ còn lại có đuôi ed đọc là \"đ\".")
S(END, "ED", "COOKED", "brush(ed) climb(ed) start(ed) studi(ed)", "Đuôi ed trong cooked đọc nhẹ là \"t\". brush kết thúc bằng sh nên brushed cũng đọc là \"t\".", "started đọc là \"iđ\". climbed và studied đọc là \"đ\".")
W(STR, O2, "today Monday morning evening", "to-DAY nhấn tiếng thứ hai.", "MON-day, MOR-ning, EVE-ning nhấn tiếng thứ nhất.")
W(STR, O2, "tomorrow yesterday Saturday holiday", "to-MOR-row nhấn tiếng thứ hai.", "YES-ter-day, SA-tur-day, HO-li-day nhấn tiếng thứ nhất.")
part("Nghe: từ đọc giống nhau hoặc gần giống nhau", "Nghe cả câu rồi dùng nghĩa của câu để chọn chữ viết đúng.", "Listen and choose the correct word.", 10)
N(HOMO, "There is a big ____ on the farm.", "sheep|ship|shop|chip", [("W", "There is a big sheep on the farm.")], "sheep (con cừu) đọc \"i\" dài, ship (con tàu) đọc \"i\" ngắn. Ở nông trại (farm) thì có cừu.")
N(HOMO, "My aunt has a ____. He is five years old.", "son|sun|sing|sea", [("W", "My aunt has a son. He is five years old.")], "son (con trai) và sun (mặt trời) đọc giống hệt nhau. Câu sau nói He is five years old nên là con trai: son.")
N(HOMO, "We can ____ the mountains from here.", "see|sea|say|she", [("M", "We can see the mountains from here.")], "see (nhìn thấy) và sea (biển) đọc giống nhau. Sau can cần một động từ nên chọn see.")
N(HOMO, "I like music and my sister likes music, ____.", "too|two|to|toy", [("G", "I like music and my sister likes music, too.")], "too nghĩa là \"cũng vậy\", hay đứng cuối câu. two là số 2.")
N(HOMO, "The music lesson is one ____ long.", "hour|our|are|her", [("W", "The music lesson is one hour long.")], "hour (tiếng đồng hồ) và our (của chúng tôi) đọc giống nhau. Sau one là hour.")
N(HOMO, "____ house is next to the park.", "Their|There|They|Them", [("M", "Look at Tom and Mary. Their house is next to the park.")], "their nghĩa là \"của họ\", đứng trước danh từ house. there nghĩa là \"ở đó\".")
N(HOMO, "How old is the man?", "70|17|7|60", [("W", "How old is he?"), ("M", "He's seventy years old.")], "seventy (70) nhấn mạnh tiếng đầu: SEV-en-ty. seventeen (17) có đuôi \"tin\" kéo dài.")
N(HOMO, "Please ____ your name on the paper.", "write|right|white|ride", [("W", "Please write your name on the paper.")], "write (viết) và right (đúng, bên phải) đọc giống nhau. Câu này bảo con viết tên nên chọn write.")
N(HOMO, "Ben ____ an apple this morning.", "ate|eight|eat|at", [("W", "Ben ate an apple this morning.")], "ate là quá khứ của eat (ăn), đọc giống eight (số 8).")
NF(HOMO, "Can you _ _ _ _ the birds in the garden?", "hear", "hear", [("G", "Listen! Can you hear the birds in the garden?")], "hear (nghe thấy) và here (ở đây) đọc giống nhau. Mẹo nhớ: trong hear có chữ ear (cái tai).")

# ================================================================= BẪY 1
exam("ioe4_bay1")
part("This, that, these, those", "Hỏi hai câu: một hay nhiều? gần hay xa?", "Choose the correct word.", 6)
M(THIS, "____ is my umbrella.", "This|These|Those|They", "Chỉ có một cái ô và động từ là is.", "Bạn nhỏ đứng gần nên dùng This.", html=near("☂️"))
M(THIS, "____ are kites.", "Those|This|That|These", "Có nhiều con diều và động từ là are, nên loại This và That.", "Diều ở xa nên dùng Those.", html=far("🪁🪁🪁"))
M(THIS, "____ are my new pencils.", "These|This|That|Those", "Có nhiều bút chì, động từ là are.", "Bút ở gần nên dùng These.", html=near("✏️✏️✏️"))
M(THIS, "____ is a plane.", "That|This|These|Those", "Chỉ có một chiếc máy bay, động từ là is.", "Máy bay ở xa nên dùng That.", html=far("✈️"))
M(THIS, "What are these? - ____ are notebooks.", "They|It|This|That", "Câu hỏi có are these nên hỏi về nhiều đồ vật.", "Trả lời nhiều đồ vật bằng They are.")
M(THIS, "What's that? - ____ a clock.", "It's|They're|It|These are", "Câu hỏi What's that? hỏi về một đồ vật nên trả lời It's.", "Dễ sai: chỉ viết It thì thiếu động từ is.")
part("Bẫy nửa câu sau", H_CHON, "Read to the end, then choose.", 4)
M(CONJ, "I like oranges, but today I want ____.", "a banana, not an orange|an orange|two oranges|orange juice, because I like oranges", "Từ but nghĩa là \"nhưng\", báo hiệu ý sau trái với ý trước.", "Bạn ấy thích cam, nhưng hôm nay lại muốn thứ khác: một quả chuối.")
M(READ, "Lan usually goes to school by bike, but it is raining today, so she goes by car.\nHow does Lan go to school TODAY?", "By car.|By bike.|On foot.|By bus.", "Câu hỏi có từ TODAY (hôm nay).", "Nửa sau của câu nói hôm nay trời mưa nên bạn ấy đi ô tô: by car. Đi xe đạp là việc thường ngày.")
M(READ, "Nam has two dogs and a cat. His cat is white. His dogs are brown.\nWhat colour is Nam's cat?", "White.|Brown.|Black.|White and brown.", "Câu hỏi về con mèo (cat), không phải chó (dogs).", "His cat is white nên chọn White.")
M(READ, "Hoa can swim and dance, but she can't skate.\nWhat CAN'T Hoa do?", "Skate.|Swim.|Dance.|Swim and dance.", "Câu hỏi có CAN'T, nghĩa là việc bạn ấy không làm được.", "Sau but là she can't skate.")
part("Số ít hay số nhiều?", H_CHON, "Choose the correct answer.", 6)
M(NUM, "What can you see in the picture?", "a dog|dogs|two dogs|a dogs", "Trong hình chỉ có một con chó nên là a dog.", "Dễ sai: a dogs là sai vì đã có a thì không thêm s.", html=big("🐕"))
M(NUM, "How many ____ are there in the zoo?", "monkeys|monkey|a monkey|monkeies", "Sau How many luôn là danh từ số nhiều, có s.", "monkey có chữ e trước y nên chỉ thêm s: monkeys.")
M(NUM, "There ____ one egg in the box.", "is|are|has|have", "one egg là một quả trứng, số ít, nên dùng There is.")
M(NUM, "There are three ____ in the playground.", "children|childs|child|childrens", "Số nhiều của child là children, không thêm s.")
M(NUM, "The baby has two small ____.", "feet|foots|foot|feets", "Số nhiều của foot là feet.")
M(NUM, "I don't have ____ water in my bottle.", "much|many|a|two", "water (nước) là thứ không đếm từng cái được nên đi với much.", "many đi với thứ đếm được: many bottles.")
part("Động từ is, are, does và đuôi -s", "Khoanh chủ ngữ trước, rồi mới chọn động từ.", "Choose the correct answer.", 6)
R("The library / is / next to / the music room.", "Thư viện ở cạnh phòng nhạc.", "Dễ sai: câu tả vị trí phải có is. Thiếu is là sai.")
M(PRE, "What ____ Minh do on Saturday?", "does|is|do|are", "Sau Minh có động từ do, nên cần trợ động từ, không dùng is.", "Minh là một bạn (he) nên dùng does.")
M(PRE, "My brother with his friends ____ football every Sunday.", "plays|play|playing|are play", "Chủ ngữ chính là My brother (một người). Cụm with his friends chỉ là phần thêm vào.", "Vì vậy động từ thêm s: plays.")
M(PRE, "She ____ English on Mondays and Fridays.", "studies|studys|study|studied", "study kết thúc bằng phụ âm và y, nên đổi y thành i rồi thêm es: studies.", "on Mondays and Fridays là việc lặp lại nên không dùng quá khứ.")
M(PRE, "Does your father ____ coffee?", "drink|drinks|drinking|drank", "Đã có Does ở đầu câu thì động từ giữ nguyên: drink.")
M(QU, "Are you a new student? - ____", "Yes, I am.|Yes, I do.|No, I am.|No, I don't.", "Hỏi bằng Are thì trả lời bằng am, nên loại hai câu có do và don't.", "Trả lời No thì phải có not: No, I'm not. Vậy chỉ có Yes, I am. là đúng.")
part("Bẫy quá khứ ở cuối câu", "Nhìn cuối câu tìm yesterday, last, ago.", "Choose the correct answer.", 5)
M(PAST, "Alex and Bill ____ at the zoo yesterday.", "were|are|was|is", "Có yesterday nên dùng quá khứ.", "Alex and Bill là hai người nên dùng were.")
M(PAST, "We ____ to Da Nang last summer.", "went|go|goed|goes", "last summer là mùa hè năm ngoái nên dùng quá khứ.", "Quá khứ của go là went, không có từ goed.")
M(PAST, "My mother ____ a cake two days ago.", "made|makes|make|maked", "two days ago là hai ngày trước. Quá khứ của make là made.")
M(PAST, "Did you ____ your homework last night?", "do|did|does|done", "Đã có Did ở đầu câu thì động từ trở về nguyên mẫu: do.")

# ================================================================= BẪY 2
exam("ioe4_bay2")
part("Từ đọc giống, viết khác", "Đọc cả câu để biết từ nào hợp nghĩa.", "Choose the correct word.", 5)
M(HOMO, "The ____ is very hot in summer.", "sun|son|see|sea", "sun là mặt trời. son đọc giống nhưng nghĩa là con trai.")
M(HOMO, "We swim in the ____ in summer.", "sea|see|sun|she", "sea là biển. see đọc giống nhưng nghĩa là nhìn thấy.")
M(HOMO, "____ are five people in my family.", "There|Their|They|These's", "Câu nói \"có năm người\" dùng There are.", "Their nghĩa là \"của họ\", phải đứng trước danh từ.")
M(HOMO, "This is ____ classroom. We love it.", "our|hour|are|we", "our nghĩa là \"của chúng tôi\". hour đọc giống nhưng nghĩa là tiếng đồng hồ.")
M(HOMO, "Turn ____ at the post office.", "right|write|white|light", "Turn right nghĩa là rẽ phải. write đọc giống nhưng nghĩa là viết.")
part("A, an, the", "Nghe âm đầu tiên, không nhìn chữ cái đầu tiên.", "Choose the correct answer.", 4)
M(ART, "The film is ____ long.", "an hour|a hour|hour|an hours", "Chữ h trong hour câm, từ bắt đầu bằng âm \"ao\" là nguyên âm, nên dùng an.")
M(ART, "My sister wears ____ to school.", "a uniform|an uniform|uniform a|an uniforms", "uniform (đồng phục) viết bằng chữ u nhưng đọc là \"iu\", bắt đầu bằng âm giống chữ y, nên dùng a.")
M(ART, "Linh can play ____ and badminton.", "the violin|violin the|a violins|an violin", "Trước tên nhạc cụ ta dùng the: play the violin.", "Trước tên môn thể thao thì không dùng the: play badminton.")
M(ART, "There is ____ elephant and a monkey in the picture.", "an|a|the an|two", "elephant bắt đầu bằng nguyên âm \"e\" nên dùng an.")
part("Thêm -ing cho đúng", "Nhìn ba chữ cái cuối của động từ.", "Write the missing letters.", 5)
F(G, "The children are ski _ _ _ _ _ in the playground. (skip)", "pping", "skipping", "skip kết thúc bằng một nguyên âm i và một phụ âm p, nên gấp đôi chữ p rồi thêm ing.")
F(G, "My dad is swi _ _ _ _ _ in the pool. (swim)", "mming", "swimming", "swim kết thúc bằng một nguyên âm và một phụ âm nên gấp đôi chữ m: swimming.")
F(G, "Hoa is da _ _ _ _ _ with her friends. (dance)", "ncing", "dancing", "dance kết thúc bằng chữ e câm, nên bỏ e rồi thêm ing: dancing.")
M(G, "Look! The boy is ____ to school.", "running|runing|runs|run", "Có is và Look! nên dùng động từ thêm ing.", "run gấp đôi chữ n: running.")
M(G, "They are ____ TV now.", "watching|watchhing|watch|watches", "watch kết thúc bằng hai phụ âm nên chỉ thêm ing, không gấp đôi.")
part("Giới từ và cụm từ quen thuộc", H_CHON, "Choose the correct answer.", 6)
M(PREP, "The book is ____ the table.", "on|over|above|in", "Quyển sách nằm trên bàn và chạm vào mặt bàn nên dùng on.", "over và above dùng khi vật ở phía trên mà không chạm.", html=big("📕") + '<div class="small muted">Quyển sách nằm trên mặt bàn, chạm vào bàn.</div>')
M(PREP, "The plane is flying ____ the city.", "over|on|in|at", "Máy bay bay ngang qua phía trên thành phố, không chạm, nên dùng over.")
M(PREP, "My birthday party is ____ 7 o'clock ____ Sunday.", "at - on|on - at|in - on|at - in", "Trước giờ dùng at: at 7 o'clock.", "Trước thứ trong tuần dùng on: on Sunday.")
M(PREP, "We do morning exercise ____ the morning.", "in|on|at|of", "Buổi sáng, chiều, tối đi với in: in the morning.", "Riêng ban đêm nói at night.")
M(PREP, "The park is ____ the school and the post office.", "between|next|near to|opposite of", "Ở giữa hai nơi thì dùng between ... and ...")
F(V, "My mother wants a car _ _ _ of milk.", "ton", "carton", "a carton of milk là một hộp sữa.")
part("Tìm câu SAI", "Đọc từng câu, hỏi: động từ đúng chưa, số nhiều đúng chưa, giới từ đúng chưa?", "Choose the INCORRECT sentence.", 6)
INC = "Choose the INCORRECT sentence (chọn câu SAI)."
M(NUM, INC, "Lan doesn't have many milk.|Lan has a lot of friends.|Lan doesn't have much milk.|Lan has many books.", "milk (sữa) không đếm từng cái được nên phải dùng much: Lan doesn't have much milk.")
M(NUM, INC, "There are a pen on the desk.|There is a ruler and a pen on the desk.|There are two rulers on the desk.|There is a pen on the desk.", "a pen là một cái bút nên phải dùng There is a pen.", "Dễ sai: câu There is a ruler and a pen là đúng, vì vật đứng ngay sau is là số ít.")
M(G, INC, "Her brother is skate in the park.|Her brother can skate well.|Her brother is skating now.|Her brother likes skating.", "Sau is, động từ phải thêm ing: is skating.")
M(G, INC, "My bedroom next to the kitchen.|My bedroom is next to the kitchen.|The kitchen is big.|There is a kitchen in my house.", "Câu này thiếu động từ is. Câu đúng: My bedroom is next to the kitchen.")
M(QU, INC, "What do your sister like?|What does your sister like?|What do your sisters like?|What do you like?", "your sister là một người nên phải dùng does: What does your sister like?")
M(PRE, INC, "Tom don't like carrots.|Tom doesn't like carrots.|Tom and Ann don't like carrots.|Does Tom like carrots?", "Tom là một người (he) nên phải dùng doesn't.")

# ================================================================= KIẾN THỨC MỞ RỘNG
exam("ioe4_kt")
part("Địa lí (Geography)", H_CHON, "Choose the correct answer.", 6)
M(KN, "What is the capital of Australia?", "Canberra|Sydney|Melbourne|London", "Thủ đô (capital) của Úc là Canberra.", "Dễ sai: Sydney nổi tiếng hơn nhưng không phải thủ đô.")
M(KN, "Which is the largest ocean in the world?", "The Pacific Ocean|The Atlantic Ocean|The Indian Ocean|The Arctic Ocean", "Đại dương (ocean) lớn nhất thế giới là Thái Bình Dương: the Pacific Ocean.")
M(KN, "Viet Nam is in ____.", "Asia|Europe|Africa|America", "Việt Nam nằm ở châu Á: Asia. Europe là châu Âu, Africa là châu Phi, America là châu Mĩ.")
M(KN, "Akiko is from Japan. She is ____.", "Japanese|Japan|Japanish|Chinese", "Japan là tên nước. Người Nhật là Japanese.")
F(KN, "Phu Quoc is a big i _ l _ nd in Viet Nam.", "sa", "island", "island là hòn đảo. Chữ s câm nên nhiều bạn quên viết.")
M(KN, "Which is the highest mountain in Viet Nam?", "Fansipan|Ba Den|Everest|Ba Vi", "Fansipan là ngọn núi cao nhất Việt Nam. Everest cao nhất thế giới nhưng không ở Việt Nam.")
part("Lịch sử và văn hoá (History and culture)", H_CHON, "Choose the correct answer.", 6)
M(KN, "When is Viet Nam's National Day?", "On the second of September|On the first of June|On the twentieth of November|On the first of January", "Quốc khánh Việt Nam là ngày 2 tháng 9, vì ngày 2/9/1945 Bác Hồ đọc Tuyên ngôn Độc lập.")
M(KN, "When is Vietnamese Teachers' Day?", "On November 20th|On October 20th|On March 8th|On June 1st", "Ngày Nhà giáo Việt Nam là 20 tháng 11 (November).", "October 20th là ngày Phụ nữ Việt Nam.")
M(KN, "Which festival has lanterns and moon cakes?", "Mid-Autumn Festival|Christmas|Halloween|Easter", "Đèn lồng (lanterns) và bánh trung thu (moon cakes) có trong Tết Trung thu: Mid-Autumn Festival.")
M(KN, "People eat ____ at Tet in Viet Nam.", "banh chung|moon cakes|birthday cakes|pizza", "Tết Nguyên đán ở Việt Nam có bánh chưng.")
F(KN, "We can see many old things in a mus _ _ _ .", "eum", "museum", "museum là bảo tàng, nơi giữ các đồ vật cổ.")
M(KN, "In Viet Nam, women often wear ____ on special days.", "ao dai|kimono|hanbok|sari", "Áo dài là trang phục truyền thống của Việt Nam. Kimono là của Nhật, hanbok là của Hàn Quốc, sari là của Ấn Độ.")
part("Thể thao và âm nhạc (Sports and music)", H_CHON, "Choose the correct answer.", 6)
M(KN, "In which sport do you use a racket?", "Badminton|Football|Swimming|Basketball", "racket là cây vợt. Cầu lông (badminton) dùng vợt.")
M(KN, "How many players are there in a football team on the field?", "eleven|ten|nine|twelve", "Một đội bóng đá trên sân có 11 người: eleven.")
M(KN, "How many strings does a guitar usually have?", "six|four|five|ten", "strings là dây đàn. Đàn ghi ta thường có 6 dây.")
M(KN, "Which of these is NOT a sport?", "violin|cycling|table tennis|swimming", "violin là đàn vi-ô-lông, một nhạc cụ. Ba từ còn lại là môn thể thao.")
M(KN, "The Summer Olympic Games are every ____ years.", "four|two|three|five", "Thế vận hội mùa hè tổ chức 4 năm một lần.")
F(KN, "She plays the v _ _ l _ n in the school band.", "ioi", "violin", "violin là đàn vi-ô-lông. Thứ tự chữ cái: v-i-o-l-i-n.")
part("Đời sống và khoa học (Life and science)", H_CHON, "Choose the correct answer.", 6)
M(KN, "The traffic light is red. What do you do?", "Stop|Go|Run|Turn left", "Đèn đỏ thì dừng lại: Stop. Đèn xanh (green) mới được đi.")
M(KN, "Which number do you call when there is a fire in Viet Nam?", "114|113|115|111", "114 là số gọi cứu hoả. 113 là công an, 115 là cấp cứu, 111 là bảo vệ trẻ em.")
M(KN, "Which month has 28 or 29 days?", "February|January|April|December", "Chỉ có tháng Hai (February) có 28 hoặc 29 ngày.", "Chú ý chính tả: February có chữ r sau chữ b.")
M(KN, "Which planet do we live on?", "Earth|Mars|The Moon|The Sun", "planet là hành tinh. Chúng ta sống trên Trái Đất: Earth.")
M(KN, "Where do polar bears live?", "In cold places|In the desert|In the rainforest|In hot places", "polar bear là gấu trắng Bắc Cực, sống ở nơi lạnh: cold places.")
M(KN, "Reduce, reuse and ____: this helps the Earth.", "recycle|return|repeat|relax", "Ba việc bảo vệ môi trường là giảm bớt (reduce), dùng lại (reuse) và tái chế (recycle).")

# ================================================================= TỔNG HỢP 1, 2
T_D = ("Điền chữ còn thiếu", "Mỗi dấu _ là một chữ cái. Con gõ các chữ còn thiếu, hoặc gõ cả từ, đều được tính đúng.", "Fill in the missing letters.", 6)
T_C = ("Chọn đáp án đúng", "Đọc hết câu và hết các lựa chọn rồi bấm vào ô đúng.", "Choose the correct answer.", 6)
T_S = ("Sắp xếp thành câu", "Kéo thẻ vào ô trống theo đúng thứ tự. Thẻ có dấu chấm hoặc dấu hỏi thường đứng ở cuối câu.", "Make a correct sentence.", 5)
T_L = ("Tìm lỗi sai, chọn câu đúng", "Đọc kỹ đề: CORRECT là câu đúng, INCORRECT là câu sai.", "Find the mistake or the correct sentence.", 4)
T_P = ("Phát âm", H_PA0, "Read aloud and choose.", 2)
T_N = ("Nghe", "Đọc câu hỏi và các lựa chọn trước, rồi bấm ▶ để nghe.", "Listen and answer.", 4)
T_R = ("Đọc hiểu", "Đọc câu hỏi trước, rồi tìm câu trả lời trong bài đọc.", "Read and answer.", 3)
COR = "Choose the CORRECT sentence (chọn câu ĐÚNG)."
FIX = "Choose the part that needs correction (chọn phần bị sai):\n"

exam("ioe4_th1")
part(*T_D)
F(V, "Today is Wed _ _ _ day.", "nes", "Wednesday", "Wednesday là thứ Tư. Chữ d ở giữa không đọc nhưng phải viết.")
F(V, "We go sho _ _ ing at the weekend.", "pp", "shopping", "go shopping là đi mua sắm. shop gấp đôi chữ p khi thêm ing.")
F(V, "Can you take a ph _ _ o of us?", "ot", "photo", "take a photo là chụp ảnh. Âm \"ph\" ở đây viết bằng hai chữ p và h.")
F(PRE, "My sister wat _ _ _ _ TV after dinner.", "ches", "watches", "My sister là một người (she) nên động từ thêm es: watches.")
F(PREP, "The bank is oppo _ _ _ _ the post office.", "site", "opposite", "opposite nghĩa là đối diện.")
F(PAST, "They _ _ _ _ at the campsite last weekend.", "were", "were", "last weekend là cuối tuần trước. They đi với were.")
F(NUM, "There are four chi _ _ _ _ _ in the room.", "ldren", "children", "Số nhiều của child là children.")
part(*T_C)
M(THIS, "____ shoes are my father's.", "Those|That|This|It", "shoes là đôi giày, số nhiều, nên chọn Those.", "This, That và It chỉ dùng cho một đồ vật.")
M(QU, "____ is your birthday? - It's in June.", "When|Where|What|Who", "Câu trả lời nói về thời gian (in June) nên hỏi When.")
M(CONJ, "He is tired ____ he goes to bed early.", "so|but|because|or", "Mệt là lí do, đi ngủ sớm là kết quả. so nghĩa là \"nên\".")
M(G, "Let's ____ badminton in the park.", "play|plays|playing|to play", "Sau Let's là động từ nguyên mẫu: play.")
M(G, "An is ____ than Ben.", "taller|tall|tallest|more tall", "Có từ than nên là so sánh hơn: tall thêm er thành taller.")
M(ART, "I need ____ eraser and a ruler.", "an|a|two|some", "eraser bắt đầu bằng nguyên âm nên dùng an.")
M(NUM, "Are there ____ eggs in the fridge?", "any|a|much|an", "Trong câu hỏi với danh từ số nhiều (eggs), ta dùng any.")
M(QU, "May I open the window? - Yes, you ____.", "can|can't|don't|are", "Đồng ý thì nói Yes, you can.", "Dễ sai: đã nói Yes thì không đi với can't.")
part(*T_S)
R("What does / your brother / want / to eat?", "Anh trai bạn muốn ăn gì?", "Đã có does nên want không thêm s.")
R("My friends / are / skipping / in the schoolyard.", "Các bạn của tôi đang nhảy dây ở sân trường.")
R("There is / a park / between / the school / and the bank.", "Có một công viên ở giữa trường học và ngân hàng.")
R("Were you / at home / last / Sunday?", "Chủ nhật tuần trước bạn có ở nhà không?")
part(*T_L)
M(PRE, COR, "Mary and Alice walk to school.|Mary and Alice walks to school.|Mary walk to school.|Mary is walk to school.", "Mary and Alice là hai người nên động từ không thêm s.")
M(PREP, INC, "We have English in Monday.|We have English on Monday.|We were on the beach yesterday.|He gets up at six.", "Trước thứ trong tuần phải dùng on: on Monday.")
M(PAST, FIX + "(She) (goes) to (the zoo) (yesterday).", "goes|She|the zoo|yesterday", "Có yesterday nên phải dùng quá khứ: went.")
M(NUM, FIX + "(How many) (book) (do) you (have)?", "book|How many|do|have", "Sau How many là danh từ số nhiều: books.")
part(*T_P)
O(PHO, "br(ea)d t(ea) m(ea)t s(ea)t", "tea, meat, seat đọc \"i\" dài. bread là ngoại lệ, đọc ngắn là \"e\".")
O(END, "wash(es) play(s) read(s) run(s)", "wash kết thúc bằng sh (âm gió) nên washes đọc là \"iz\". Ba từ kia đọc là \"z\".")
part(*T_N)
N(LIS, "What does Tim want to drink?", "Milk.|Orange juice.|Water.|Tea.", [("W", "Do you want some orange juice, Tim?"), ("B", "No, thank you. I like orange juice, but today I want some milk.")], "Dễ sai: nghe thấy orange juice đã vội chọn. Sau but là điều bạn ấy muốn hôm nay: milk.")
N(LIS, "What time does the film start?", "7:15|7:50|7:30|6:15", [("M", "What time does the film start?"), ("W", "It starts at seven fifteen.")], "seven fifteen là 7 giờ 15 phút. fifty mới là 50.")
N(LIS, "Where was Mai yesterday?", "At the library.|At the zoo.|At home.|At the park.", [("M", "Were you at the park yesterday, Mai?"), ("G", "No, I wasn't. I was at the library with my sister.")], "Mai trả lời No, rồi nói nơi đúng: at the library.")
NF(LIS, "Her uncle is a po _ _ _ _ man.", "lice", "policeman", [("G", "My uncle is a policeman. He works in the city.")], "policeman là chú công an.")
part(*T_R)
P1 = C.passage("My name is Phong. I live near the sea in Nha Trang. My father is a cook and my mother is a nurse. I usually go swimming on Sundays, but last Sunday it was rainy. I was at home with my family. We made a big cake together. It was great fun!")
M(READ, "Where does Phong live?", "Near the sea.|In the mountains.|In Ha Noi.|Near the zoo.", "Trong bài có câu: I live near the sea in Nha Trang.", html=P1)
M(READ, "What does Phong's mother do?", "She's a nurse.|She's a cook.|She's a teacher.|She's a swimmer.", "Trong bài có my mother is a nurse. Người làm đầu bếp (cook) là bố.", html=P1)
M(READ, "What did Phong do last Sunday?", "He made a cake.|He went swimming.|He went to school.|He played in the rain.", "Dễ sai: Phong thường đi bơi vào Chủ nhật, nhưng Chủ nhật tuần trước trời mưa.", "Bạn ấy ở nhà làm bánh: We made a big cake together.", html=P1)

exam("ioe4_th2")
part(*T_D)
F(V, "The second month of the year is Feb _ _ ary.", "ru", "February", "February là tháng Hai. Nhiều bạn quên chữ r sau chữ b.")
F(V, "These two pictures are diff _ _ _ _ t.", "eren", "different", "different nghĩa là khác nhau. Từ này có hai chữ f.")
F(V, "I br _ _ _ my teeth every morning.", "ush", "brush", "brush my teeth là đánh răng. Chủ ngữ I nên động từ không thêm es.")
F(KN, "We decorate the h _ _ _ e for Tet.", "ous", "house", "decorate là trang trí. decorate the house là trang trí nhà cửa.")
F(PAST, "He _ _ _ _ to the cinema last night.", "went", "went", "last night là tối qua. Quá khứ của go là went.")
F(G, "Look! The cat is si _ _ ing on the sofa.", "tt", "sitting", "sit kết thúc bằng một nguyên âm và một phụ âm nên gấp đôi chữ t: sitting.")
F(PREP, "It is dark at ni _ _ t.", "gh", "night", "at night là vào ban đêm. Hai chữ gh trong night không đọc.")
part(*T_C)
M(THIS, "What are ____? - They're stars.", "those|that|this|it", "Có are và They're nên hỏi về nhiều vật. Các ngôi sao ở xa: those.")
M(QU, "____ does your aunt go to work? - By bus.", "How|Where|When|What", "By bus nói về cách đi nên hỏi How.")
M(CONJ, "I like cats, ____ my brother likes dogs.", "but|because|so|or", "Hai ý khác nhau nên nối bằng but (nhưng).")
M(G, "My sister wants ____ a doctor.", "to be|be|is|being", "Sau want là to và động từ nguyên mẫu: wants to be.")
M(G, "Can your grandfather ____ a car?", "drive|drives|driving|to drive", "Sau Can ... là động từ nguyên mẫu: drive.")
M(PRE, "Nga always ____ her teeth before bed.", "brushes|brush|brushs|brushing", "Nga là một bạn (she). brush kết thúc bằng sh nên thêm es: brushes.")
M(NUM, "There is some ____ on the table.", "bread|apples|eggs|bananas", "Có There is nên cần danh từ không đếm được: bread.", "apples, eggs, bananas là số nhiều, phải đi với There are.")
M(QU, "Were they at school this morning? - No, they ____.", "weren't|were|aren't|don't", "Hỏi bằng Were thì trả lời bằng were hoặc weren't. Trả lời No nên chọn weren't.")
part(*T_S)
R("The bookshop / is / near / the bus stop.", "Hiệu sách ở gần trạm xe buýt.", "Dễ sai: nhớ có is trong câu tả vị trí.")
R("How many / rooms / are there / in your house?", "Nhà bạn có bao nhiêu phòng?")
R("She / doesn't / like / playing chess.", "Bạn ấy không thích chơi cờ.", "Đã có doesn't nên like không thêm s.")
R("We / went / to the museum / last month.", "Tháng trước chúng tôi đã đi bảo tàng.")
part(*T_L)
M(G, COR, "The girls are swimming now.|The girls is swimming now.|The girls are swiming now.|The girls swimming now.", "The girls là số nhiều nên dùng are. swim gấp đôi chữ m: swimming.", "Câu cuối thiếu are.")
M(ART, INC, "He plays the football after school.|He plays the guitar after school.|He plays football after school.|He has an umbrella.", "Trước tên môn thể thao không dùng the: plays football.")
M(PRE, FIX + "(What time) (does) your mother (gets) (up)?", "gets|What time|does|up", "Đã có does nên động từ phải là nguyên mẫu: get up.")
M(THIS, FIX + "(These) (is) my (new) (friends).", "is|These|new|friends", "These và friends là số nhiều nên động từ phải là are.")
part(*T_P)
O(PHO, "(g)ym (g)oose (g)reen (g)ood", "gym có chữ g đứng trước y nên đọc như chữ j. Ba từ còn lại chữ g đọc là \"g\".")
W(STR, O2, "relax happy pretty clever", "re-LAX là động từ, nhấn tiếng thứ hai.", "HAP-py, PRET-ty, CLE-ver là tính từ, nhấn tiếng thứ nhất.")
part(*T_N)
N(LIS, "How does Lisa go to school today?", "On foot.|By bike.|By bus.|By car.", [("M", "Do you go to school by bike, Lisa?"), ("G", "I often go by bike, but today I'm walking.")], "Sau but là việc hôm nay: I'm walking, tức là đi bộ (on foot).")
N(LIS, "How much is the T-shirt?", "30,000 dong|13,000 dong|3,000 dong|33,000 dong", [("G", "How much is this T-shirt?"), ("W", "It's thirty thousand dong.")], "thirty là 30, thirteen là 13. Nghe thirty nhấn tiếng đầu và kết thúc ngắn.")
N(LIS, "What are the children doing?", "Playing hide and seek.|Skipping.|Playing football.|Reading.", [("W", "Are the children skipping in the yard?"), ("M", "No, they aren't. They're playing hide and seek.")], "Người trả lời nói No, rồi nói việc đúng: playing hide and seek (chơi trốn tìm).")
NF(LIS, "Peter is from Aus _ _ _ _ _ a.", "trali", "Australia", [("W", "Where is Peter from?"), ("B", "He's from Australia. He's Australian.")], "Australia là nước Úc. Australian là người Úc.")
part(*T_R)
P2 = C.passage("Hoi An is a small old town in Viet Nam. It is not far from Da Nang. Many tourists visit it every year. In the evening, there are colourful lanterns in the streets. Visitors can take a boat on the river and eat delicious noodles. You can't drive a car in the old streets, but you can walk or ride a bike.")
M(READ, "Hoi An is a ____.", "small old town|big city|new town|small island", "Trong bài có câu: Hoi An is a small old town in Viet Nam.", html=P2)
M(READ, "When can you see the lanterns in the streets?", "In the evening.|In the morning.|At noon.|In the afternoon.", "Trong bài có câu: In the evening, there are colourful lanterns in the streets.", html=P2)
M(READ, "What CAN'T you do in the old streets?", "Drive a car.|Walk.|Ride a bike.|Eat noodles.", "Câu hỏi có CAN'T. Trong bài: You can't drive a car in the old streets.", html=P2)
