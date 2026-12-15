# -*- coding: utf-8 -*-
"""Kho câu hỏi IOE lớp 4 cấp Xã/Phường 2025-2026 (Ca 1), chép từ file PDF "IOE K4 CHINH THUC CAP PHUONG XA 2025-2026 CA1A".

File PDF có 35 đề x 200 câu nhưng chỉ là khoảng 330 câu gốc xáo lại; ở đây mỗi câu gốc chỉ chép một lần.
PDF không kèm đáp án: đáp án và lời giải do mình soạn. Câu nghe trong PDF mất đường dẫn âm thanh, xem ioe4_nghe.py.
Đã bỏ 1 câu nhìn tranh (cô bé cầm hai quả bóng bay) vì tranh quá nhỏ, không xác định chắc được đáp án.

Mỗi câu: dict(sec = phần trong đề, sk = kỹ năng, it = câu theo định dạng engine hoctap).
"""
import random
import re

SEP = " | "
BASE = "content/ioe4"
Q = []


def img(name):
    return f'<img src="{BASE}/img/{name}.jpg" alt="">'


def strip4(name):
    """Dải 4 tranh A, B, C, D: cho rộng hết khung (mặc định web thu tranh về 250px)."""
    return f'<img src="{BASE}/img/{name}.jpg" alt="" style="width:100%;max-width:870px;max-height:none;height:auto">'


def passage(*lines):
    return '<div class="passage">' + "".join(f"<p>{x}</p>" for x in lines) + "</div>"


def rnd(key):
    return random.Random(key)


def add(sec, sk, it):
    Q.append({"sec": sec, "sk": sk, "it": it})


def F(sk, q, miss, whole, *sol, pic=None):
    """Điền chữ cái / từ còn thiếu. Nhận cả phần chữ thiếu lẫn cả từ."""
    n = q.count("_")
    assert n == len(miss.replace(" ", "")), (q, miss, n)
    ans = [miss] + ([whole] if whole.lower() != miss.lower() else [])
    add("dien", sk, [q + "\nAnswer: {}", ans, [f"Đáp án: {whole}."] + list(sol), None, img(pic) if pic else ""])


def M(sec, sk, q, opts, *sol, pic=None, html=None, keep=False):
    """Trắc nghiệm. Lựa chọn đầu tiên trong danh sách là đáp án đúng, sau đó được xáo."""
    right = opts[0]
    o = list(opts)
    if not keep:
        rnd(q + right).shuffle(o)
    assert len(set(o)) == len(o), q
    add(sec, sk, [q + " {}", [right], list(sol), o, html or (img(pic) if pic else "")])


def V(sk, q, right, strip, *sol):
    """Chọn tranh A, B, C, D."""
    add("tranh", sk, [q + " {}", [right], list(sol), ["A", "B", "C", "D"], strip4(strip)])


def TF(sec, sk, q, right, *sol, pic=None, html=None):
    add(sec, sk, [q + " {}", ["True (Đúng)" if right else "False (Sai)"], list(sol), ["True (Đúng)", "False (Sai)"], html or (img(pic) if pic else "")])


def R(parts, vi, *sol):
    """Sắp xếp các cụm từ thành câu. parts theo đúng thứ tự, ngăn bằng dấu /."""
    p = [x.strip() for x in parts.split("/")]
    t = list(p)
    k = 0
    while t == p:
        rnd(parts + str(k)).shuffle(t)
        k += 1
    add("sapxep", "ioe.order",
        ["Make a correct sentence:\n" + " ".join(f"[[{i}]]" for i in range(1, len(p) + 1)) + " {}", [SEP.join(p)],
         ["Câu đúng: " + " ".join(p), "Nghĩa: " + vi] + list(sol), t, "", "drag"])


# ============================================================ 1. ĐIỀN CHỮ CÁI / TỪ CÒN THIẾU
F("ioe.prep", "Lisa always goes to school _ _ _ _ her friend Linda.", "with", "with", "\"with\" nghĩa là cùng với: Lisa luôn đi học cùng với bạn Linda.")
F("ioe.vocab", "We learn to paint and draw in _ _ t lessons.", "ar", "art", "paint là tô màu, draw là vẽ. Học tô và vẽ là ở giờ Mĩ thuật: art lessons.")
F("ioe.vocab", "Let's play the _ _ _ tar.", "gui", "guitar", "Tranh vẽ hai bạn chơi đàn ghi ta: guitar.", "Trước tên nhạc cụ ta dùng \"the\": play the guitar.", pic="guitar")
F("ioe.vocab", "We need to wash our h _ _ _ s before having meals.", "and", "hands", "Trước bữa ăn ta cần rửa tay. Hai bàn tay là hands.")
F("ioe.vocab", "This is my new g _ _ tar.", "ui", "guitar", "Từ này là guitar (đàn ghi ta). Chú ý có chữ u đứng trước chữ i: g-u-i-t-a-r.")
F("ioe.know", "There are 120 seconds in _ _ _ minutes.", "two", "two", "Một phút (minute) có 60 giây (second). 120 chia cho 60 bằng 2, nên là two minutes.")
F("ioe.vocab", "Her grandma lives in the vill _ _ e.", "ag", "village", "village nghĩa là ngôi làng: Bà của bạn ấy sống ở làng quê.")
F("ioe.past", "Lisa _ _ _ at home yesterday.", "was", "was", "Có \"yesterday\" (hôm qua) nên dùng quá khứ của is/am/are.", "Lisa là một người (she) nên dùng was.")
F("ioe.vocab", "A young cat is called a _ _ _ _ _ n.", "kitte", "kitten", "Con mèo con tiếng Anh là kitten.")
F("ioe.vocab", "Do you have any p _ _ _ r?", "ape", "paper", "Tranh vẽ một xấp giấy: paper.", pic="paper")
F("ioe.past", "_ _ _ _ you on the beach last Sunday?", "Were", "Were", "\"last Sunday\" là Chủ nhật tuần trước, nên dùng quá khứ.", "\"you\" đi với were. Đầu câu viết hoa: Were you ...?")
F("ioe.vocab", "Look at the _ _ _ _ _ ! It's big.", "shark", "shark", "Tranh vẽ con cá mập: shark.", pic="shark")
F("ioe.vocab", "My favourite subject is g _ _ _ raphy.", "eog", "geography", "Môn Địa lí tiếng Anh là geography. Thứ tự chữ cái: g-e-o-g-r-a-p-h-y.")
F("ioe.vocab", "My favourite subject is _ _ .", "IT", "IT", "Tranh vẽ giờ học với máy tính và màn hình, đó là môn Tin học: IT.", pic="it")
F("ioe.vocab", "_ _ _ py birthday to you, Lan!", "Hap", "Happy", "Lời chúc mừng sinh nhật là: Happy birthday!")
F("ioe.grammar", "Does she like swim _ _ _ _ every day?", "ming", "swimming", "Sau like ta thêm -ing vào động từ.", "swim gấp đôi chữ m rồi mới thêm -ing: swimming.")
F("ioe.vocab", "They're in the play _ _ _ _ _ _ now.", "ground", "playground", "Tranh vẽ sân chơi có cầu trượt và xích đu: playground.", pic="playground")
F("ioe.present", "She g _ _ s to bed early every day.", "oe", "goes", "\"every day\" là việc hằng ngày, dùng thì hiện tại đơn.", "Chủ ngữ She nên go thêm -es: goes.")
F("ioe.vocab", "Can you r _ _ _ a bike, Nam? - Yes, I can.", "ide", "ride", "Đi xe đạp là ride a bike. Sau can thì động từ giữ nguyên mẫu.")
F("ioe.article", "His father is _ _ art teacher.", "an", "an", "\"art\" bắt đầu bằng nguyên âm a, nên dùng \"an\": an art teacher.")
F("ioe.present", "Nam does _ _ _ have any crayons.", "not", "not", "Câu phủ định: does not + động từ nguyên mẫu. \"any\" cũng thường đi với câu phủ định.")
F("ioe.prep", "Our new teacher is _ _ _ m Hung Yen Province.", "fro", "from", "\"be from\" nghĩa là đến từ: Thầy cô giáo mới của chúng tôi đến từ tỉnh Hưng Yên.")
F("ioe.vocab", "Linh enjoys listening to _ _ _ ic every day.", "mus", "music", "\"listen to music\" nghĩa là nghe nhạc.")
F("ioe.prep", "My parents were _ _ the village yesterday.", "in", "in", "Ở trong làng là \"in the village\".")
F("ioe.time", "She gets up at _ _ _ _ _ fifteen in the morning.", "seven", "seven", "Đồng hồ trong tranh: kim ngắn vừa qua số 7, kim dài chỉ số 3 nên là 7 giờ 15 phút: seven fifteen.", pic="getup715")
F("ioe.know", "two minutes and _ _ _ seconds = 130 seconds", "ten", "ten", "Hai phút là 60 + 60 = 120 giây. 130 trừ 120 còn 10 giây: ten.")
F("ioe.grammar", "Music is my favourite subject. I have _ _ every Tuesday.", "it", "it", "\"it\" thay cho \"music\" đã nói ở câu trước: Tôi có môn đó vào mỗi thứ Ba.")
F("ioe.grammar", "Ben is my brother. _ _ _ hobby is cooking.", "His", "His", "Ben là con trai (he) nên \"của bạn ấy\" là His. Đầu câu viết hoa.")
F("ioe.vocab", "They're having breakfast in the d _ _ _ _ _ room.", "ining", "dining", "Phòng ăn là dining room. Tranh vẽ cả nhà đang ngồi ăn quanh bàn.", pic="dining")
F("ioe.know", "The library has sixty storybooks and twenty notebooks. Some students borrow fifteen storybooks. There are _ _ _ _ _ -five storybooks and twenty notebooks now.", "forty", "forty", "Thư viện có 60 quyển truyện, các bạn mượn 15 quyển. 60 trừ 15 còn 45: forty-five.", "Chú ý forty không có chữ u.")
F("ioe.question", "What _ _ _ _ is it, Mary? - It's seven o'clock.", "time", "time", "Câu trả lời là giờ (seven o'clock) nên câu hỏi là What time is it?")
F("ioe.vocab", "It's December now. Lan's birthday is next m _ _ _ h.", "ont", "month", "December là tháng Mười Hai. \"next month\" nghĩa là tháng sau.")
F("ioe.vocab", "It's _ _ _ _ _ . Let's have a picnic today.", "sunny", "sunny", "Tranh vẽ mặt trời: trời nắng là sunny. Chú ý sunny có hai chữ n.", pic="sunny")
F("ioe.vocab", "Annie likes music. Her hobby is singing English s _ _ _ s.", "ong", "songs", "\"sing songs\" nghĩa là hát các bài hát.")
F("ioe.vocab", "We have an IT lesson now. Let's go to the _ _ _ _ _ _ _ _ room.", "computer", "computer", "Giờ Tin học (IT) thì đến phòng máy tính: computer room.")
F("ioe.vocab", "How many s _ _ _ _ _ _ _ does she have today? - She has three: PE, IT and maths.", "ubjects", "subjects", "PE, IT, maths là các môn học: subjects.", "Sau How many dùng danh từ số nhiều nên có -s ở cuối.")
F("ioe.past", "_ _ _ _ your parents in Paris last month?", "Were", "Were", "\"last month\" là tháng trước, dùng quá khứ.", "\"your parents\" là hai người (they) nên dùng Were.")
F("ioe.vocab", "To keep our teeth healthy, we need to see the _ _ _ _ _ _ _ twice a year.", "dentist", "dentist", "Muốn răng khỏe, ta đi khám nha sĩ hai lần một năm. Nha sĩ là dentist.")
F("ioe.question", "How many people are _ _ _ _ _ in your family?", "there", "there", "Câu hỏi về số lượng: How many ... are there ...?")
F("ioe.vocab", "I always do my _ _ _ _ _ _ rk in the evening.", "homewo", "homework", "Tranh vẽ bạn nhỏ làm bài tập về nhà: homework.", pic="homework")
F("ioe.question", "_ _ _ works at the bank? - My brother.", "Who", "Who", "Câu trả lời là một người (My brother) nên câu hỏi dùng Who (ai).")
F("ioe.vocab", "People in my village are very frien _ _ _ .", "dly", "friendly", "friendly nghĩa là thân thiện.")
F("ioe.question", "_ _ _ _ _ were you yesterday? - I was at home.", "Where", "Where", "Câu trả lời là nơi chốn (at home) nên câu hỏi dùng Where (ở đâu).")
F("ioe.past", "We pl _ _ _ _ basketball in the schoolyard yesterday.", "ayed", "played", "\"yesterday\" là hôm qua nên động từ ở quá khứ: play thêm -ed thành played.")
F("ioe.conj", "Nam is running fast to school _ _ _ _ _ _ _ he is late for the first lesson.", "because", "because", "Nam chạy nhanh vì bạn ấy muộn giờ học đầu tiên. \"vì\" là because.")
F("ioe.conj", "Huong can play the guitar, _ _ _ she can't play the piano.", "but", "but", "Một việc làm được, một việc không làm được: hai ý trái nhau nên dùng but (nhưng).")
F("ioe.vocab", "I need some _ _ _ _ _ because we want to write on the board.", "chalk", "chalk", "Để viết lên bảng ta cần phấn: chalk. Chú ý chữ l không đọc lên nhưng vẫn phải viết.")
F("ioe.vocab", "Come to my house! You can see a bookshelf, a round _ _ _ _ _ _ and some beautiful pictures.", "mirror", "mirror", "Trong tranh có một chiếc gương tròn treo trên tường: a round mirror.", pic="room")
F("ioe.know", "In the story \"Bầu trời mùa thu\", the teacher and his students go to the _ _ _ _ _ on an autumn morning.", "field", "field", "Trong bài đọc Tiếng Việt lớp 4 \"Bầu trời mùa thu\", thầy giáo cùng cả lớp đi ra cánh đồng. Cánh đồng là field.")
F("ioe.vocab", "Please get _ _ _ _ _ _ _ _ _ and put your dirty clothes in the basket.", "undressed", "undressed", "\"get undressed\" nghĩa là thay quần áo đang mặc ra.", "Cả câu: Con hãy thay quần áo ra và bỏ quần áo bẩn vào giỏ nhé.")
F("ioe.vocab", "Is your sp _ _ ts day in October?", "or", "sports", "Ngày hội thể thao là sports day.")
F("ioe.know", "There are four boxes of pencils. Each box has three pencils. There are _ _ _ _ ve pencils in total.", "twel", "twelve", "Có 4 hộp, mỗi hộp 3 bút chì: 4 nhân 3 bằng 12, là twelve.")
F("ioe.vocab", "Elephants use their t _ _ _ ks to drink water and eat food.", "run", "trunks", "Con voi dùng vòi để uống nước và ăn. Cái vòi voi là trunk, nhiều con voi thì là trunks.")
F("ioe.grammar", "_ _ _ re are two computer rooms at my school.", "The", "There", "\"There are\" nghĩa là có (nhiều thứ): Có hai phòng máy tính ở trường tôi.")
F("ioe.grammar", "My favourite drink _ _ orange juice.", "is", "is", "\"My favourite drink\" là một thứ (số ít) nên dùng is.")
F("ioe.prep", "The computer room is _ _ _ _ _ _ n the library and the music room.", "betwee", "between", "\"between ... and ...\" nghĩa là ở giữa hai nơi.")
F("ioe.vocab", "Laura is good at sports. She can roller _ _ _ _ _ well.", "skate", "skate", "Trượt pa-tanh là roller skate. Sau can dùng động từ nguyên mẫu.")
F("ioe.vocab", "_ _ _ _ _ _ _ _ ll is not my favourite sport. I like volleyball.", "Basketba", "Basketball", "Trong tranh, hình bóng rổ có dấu không thích, nên từ cần điền là Basketball.", pic="volley")
F("ioe.know", "The Hung Kings' Temple Festival is from 8th to 11th of the _ _ _ _ _ lunar month every year.", "third", "third", "Lễ hội Đền Hùng diễn ra vào tháng Ba âm lịch: the third lunar month (tháng thứ ba âm lịch).")
F("ioe.prep", "My desk is _ _ _ t to the window in my bedroom.", "nex", "next", "\"next to\" nghĩa là bên cạnh.")
F("ioe.past", "He w _ _ _ _ _ _ TV with his brother last Sunday.", "atched", "watched", "\"last Sunday\" là Chủ nhật tuần trước nên động từ ở quá khứ: watch thêm -ed thành watched.")
F("ioe.vocab", "Children are in the playground. A boy is riding a _ _ _ _ _ _ _ now.", "scooter", "scooter", "Trong tranh có một bạn trai đang đi xe trượt đứng: scooter.", pic="playride")
F("ioe.vocab", "My aunt wants to visit Japan because it is a beautiful _ _ _ _ _ _ _ .", "country", "country", "Japan (Nhật Bản) là một đất nước: country.")
F("ioe.know", "President Ho Chi Minh read the Declaration of Ind _ _ _ _ _ _ _ _ _ in 1945.", "ependence", "Independence", "Bác Hồ đọc bản Tuyên ngôn Độc lập năm 1945. Độc lập là Independence.")
F("ioe.conj", "Nam likes pasta, _ _ t he doesn't like rice.", "bu", "but", "Thích mì Ý nhưng không thích cơm: hai ý trái nhau nên dùng but (nhưng).")
F("ioe.vocab", "Lily comes from S _ _ _ _ _ _ re.", "ingapo", "Singapore", "Lá cờ trong tranh có nửa đỏ, nửa trắng, trăng khuyết và năm ngôi sao: đó là cờ Singapore.", pic="singapore")
F("ioe.know", "There are twenty-four red apples and twenty-six green apples in a basket. We have f _ _ _ _ apples in total.", "ifty", "fifty", "24 cộng 26 bằng 50, là fifty.")
F("ioe.prep", "What do you do _ _ Wednesdays?", "on", "on", "Trước các thứ trong tuần ta dùng \"on\": on Wednesdays.")
F("ioe.vocab", "Lisa is my friend. She's from B _ _ _ ain.", "rit", "Britain", "Nước Anh là Britain. Thứ tự chữ cái: B-r-i-t-a-i-n.")
F("ioe.present", "Linh _ _ _ _ her homework after school every day.", "does", "does", "\"do homework\" là làm bài tập về nhà. Chủ ngữ Linh (she) nên do đổi thành does.")
F("ioe.vocab", "Is milk your favourite _ _ _ _ _ ? - Yes, it is.", "drink", "drink", "milk (sữa) là một loại đồ uống: drink.")
F("ioe.vocab", "Nam is a hard- _ _ _ _ _ _ _ student because he always does his homework.", "working", "working", "\"hard-working\" nghĩa là chăm chỉ.")
F("ioe.vocab", "A circular boat is made from b _ _ _ _ _ .", "amboo", "bamboo", "Trong tranh là chiếc thuyền thúng, đan bằng tre. Cây tre là bamboo.", pic="basketboat")
F("ioe.vocab", "There's a girl in Class 4A. Her _ _ _ _ is Anna.", "name", "name", "Anna là tên của bạn ấy: Her name is Anna.")
F("ioe.vocab", "Max often takes a _ _ _ after lunch. Then he goes to school in the afternoon.", "nap", "nap", "\"take a nap\" nghĩa là ngủ trưa, chợp mắt một lúc.", pic="nap")
F("ioe.know", "My grandfather is _ _ _ _ y-five years old.", "sixt", "sixty", "Trong tranh có số 65: sixty-five.", pic="grandpa")
F("ioe.know", "Lucas has thirty-six candies and ten cookies. He eats six candies. There are _ _ _ _ _ _ candies and ten cookies now.", "thirty", "thirty", "Lucas có 36 cái kẹo, ăn 6 cái: 36 trừ 6 còn 30, là thirty.")
F("ioe.grammar", "Mai always sings English songs _ _ _ _ because she practices every day.", "well", "well", "Bạn Mai hát hay vì ngày nào cũng tập. \"hát hay\" là sing well (well đi với động từ, không dùng good).")
F("ioe.vocab", "Look! There are some books, toys and a _ _ _ _ _ on the shelf.", "globe", "globe", "Trên giá có sách, đồ chơi và một quả địa cầu: globe.", pic="shelf")
F("ioe.know", "Dak Lak is a beautiful province in the Central Highlands of Viet Nam. It's famous for _ _ _ _ _ _ .", "coffee", "coffee", "Đắk Lắk ở Tây Nguyên nổi tiếng với cà phê: coffee. Từ này có hai chữ f và hai chữ e.")

# ============================================================ 2. CHỌN ĐÁP ÁN ĐÚNG
C = "chon"
M(C, "ioe.know", "Which city/province is in the north of Viet Nam?", ["Thai Nguyen Province", "Da Nang City", "Vinh Long Province", "Quang Ngai Province"],
  "north là phía bắc. Thái Nguyên ở phía bắc nước ta.", "Đà Nẵng và Quảng Ngãi ở miền Trung, Vĩnh Long ở miền Nam.")
M(C, "ioe.grammar", "Mary ____ from Malaysia.", ["is", "are", "am", "were"], "Mary là một người (she) nên dùng is.")
M(C, "ioe.question", "Which ____ are you in? - 4C.", ["class", "country", "city", "grade"], "4C là tên một lớp, nên hỏi Which class are you in? (Bạn học lớp nào?)", "grade là khối: khối 4 thì trả lời \"Grade 4\".")
M(C, "ioe.grammar", "Can your sister ____ badminton?", ["play", "is playing", "plays", "played"], "Sau Can (có thể) động từ giữ nguyên mẫu: play.")
M(C, "ioe.prep", "Is your sports day ____ November?", ["in", "on", "of", "at"], "Trước tên tháng dùng \"in\": in November.")
M(C, "ioe.know", "What shape has four equal sides?", ["a square", "a rectangle", "a triangle", "a circle"], "four equal sides là bốn cạnh bằng nhau. Hình có bốn cạnh bằng nhau là hình vuông: a square.", "rectangle là hình chữ nhật, triangle là hình tam giác, circle là hình tròn.")
M(C, "ioe.vocab", "I like drinking ____. It's my favourite drink.", ["lemonade", "bread", "burgers", "pasta"], "Đồ uống là lemonade (nước chanh). Ba từ còn lại là đồ ăn.")
M(C, "ioe.know", "How many legs do fifteen elephants have?", ["sixty", "nineteen", "fifty", "thirty"], "Một con voi có 4 chân. 15 con voi có 15 nhân 4 bằng 60 chân: sixty.")
M(C, "ioe.vocab", "Can you ____ a kite, Mary? - Yes, I can.", ["fly", "brush", "ride", "drive"], "Thả diều là fly a kite.")
M(C, "ioe.grammar", "I want ____ water. I'm very thirsty now.", ["to drink", "drink", "drinking", "drinks"], "Sau want là \"to\" và động từ nguyên mẫu: want to drink.")
M(C, "ioe.present", "What ____ Laura do on Sunday?", ["does", "was", "is", "do"], "Câu hỏi thì hiện tại đơn, Laura là một người (she) nên dùng does: What does Laura do?")
M(C, "ioe.vocab", "My sister can ____ a bike.", ["ride", "skate", "skip", "fly"], "Đi xe đạp là ride a bike.")
M(C, "ioe.know", "A pet shop has 55 goldfish. They sell 15 goldfish in the morning. How many goldfish are left?", ["forty goldfish", "twenty goldfish", "ten goldfish", "thirty goldfish"],
  "Cửa hàng có 55 con cá vàng, bán 15 con. 55 trừ 15 còn 40: forty goldfish.")
M(C, "ioe.past", "She ____ on the beach yesterday.", ["wasn't", "weren't", "isn't", "aren't"], "\"yesterday\" là hôm qua nên dùng quá khứ. She đi với wasn't (was not).")
M(C, "ioe.past", "Linh and Chi ____ in the park last Sunday.", ["were", "was", "is", "are"], "\"last Sunday\" là quá khứ. Linh và Chi là hai người (they) nên dùng were.")
M(C, "ioe.grammar", "____ two computer rooms at his school.", ["There are", "These is", "There is", "There"], "Hai phòng là số nhiều nên dùng There are.")
M(C, "ioe.know", "five kilograms = ____", ["5000 grams", "50,000 grams", "50 grams", "500 grams"], "1 kilogram bằng 1000 gram. 5 kilogram bằng 5 nhân 1000 bằng 5000 gram.")
M(C, "ioe.prep", "She goes to work ____ half past four.", ["at", "for", "on", "in"], "Trước giờ dùng \"at\": at half past four (lúc 4 giờ rưỡi).")
M(C, "ioe.article", "We want ____ glass of apple juice, please.", ["a", "the", "no article", "an"], "Một cốc là a glass. \"glass\" bắt đầu bằng phụ âm g nên dùng a, không dùng an.")
M(C, "ioe.prep", "When is your ____? - It's ____ May.", ["brother's birthday - in", "brother birthday - in", "brother's birthday - on", "birthday's brother - in"],
  "\"sinh nhật của anh trai\" là brother's birthday (có 's).", "Trước tên tháng dùng in: in May.")
M(C, "ioe.present", "Laura ____ lunch at eleven thirty, then she ____ a nap at twelve.", ["has - takes", "had - takes", "is having - take", "has - take"],
  "Đây là việc hằng ngày, dùng thì hiện tại đơn. Chủ ngữ Laura và she nên have đổi thành has, take thêm -s thành takes.")
M(C, "ioe.vocab", "Alice enjoys ____ because she wants to be a ____.", ["science - scientist", "science - singer", "art - singer", "art - scientist"],
  "Thích môn Khoa học (science) vì muốn làm nhà khoa học (scientist). Hai từ phải hợp nghĩa với nhau.")
M(C, "ioe.grammar", "Is that Ben? - Yes, ____. He ____ my new friend.", ["it is - is", "it is - are", "that is - were", "that is - is"],
  "Câu hỏi Is that ...? trả lời là Yes, it is.", "He đi với is: He is my new friend.")
M(C, "ioe.grammar", "My sister ____ playing ____ violin now.", ["is - the", "is - a", "are - the", "was - no article"], "\"now\" là đang diễn ra: My sister is playing.", "Trước tên nhạc cụ dùng the: play the violin.")
M(C, "ioe.know", "Where is Hoang Sa Islands?", ["in Da Nang", "in Quang Ngai", "in Khanh Hoa", "in Quang Tri"], "Quần đảo Hoàng Sa của Việt Nam thuộc thành phố Đà Nẵng.", "Con nhớ phân biệt: quần đảo Trường Sa thuộc tỉnh Khánh Hòa.")
M(C, "ioe.know", "Peter has thirty crayons and twelve pencils. David has fifteen crayons and seventeen pencils. Peter and David have ____.", ["twenty-nine pencils", "seventy-four pencils", "thirty-two pencils", "forty-five pencils"],
  "Các lựa chọn chỉ hỏi bút chì (pencils). Peter có 12, David có 17. 12 cộng 17 bằng 29: twenty-nine pencils.")
M(C, "ioe.vocab", "____ and ____ are his favourite subjects.", ["IT - PE", "Science - teacher", "English - chicken", "Pasta - lemonade"], "subjects là các môn học. Chỉ IT (Tin học) và PE (Thể dục) đều là môn học.")
M(C, "ioe.past", "Alex and Bill ____ ____ the campsite yesterday.", ["were - at", "was - at", "were - on", "are - at"], "\"yesterday\" là quá khứ, hai người nên dùng were.", "Ở khu cắm trại là at the campsite.")
M(C, "ioe.present", "We usually ____ music ____ the music room.", ["study - in", "studies - at", "studies - in", "study - on"], "Chủ ngữ We nên động từ giữ nguyên: study. Ở trong phòng là in the music room.")
M(C, "ioe.vocab", "Are you ____, Mai? - Yes. I want some noodles.", ["hungry", "thirsty", "strong", "full"], "Mai muốn ăn mì nên bạn ấy đang đói: hungry. thirsty là khát, full là no.")
M(C, "ioe.article", "Minh wants to be ____ singer because he likes ____.", ["a - singing", "a - sing", "no article - to sing", "an - singing"], "Một ca sĩ là a singer (singer bắt đầu bằng phụ âm s).", "Sau like dùng động từ thêm -ing: likes singing.")
M(C, "ioe.grammar", "Let's ____ some fish and chips for the party.", ["buy", "to buy", "buying", "buys"], "Sau Let's động từ giữ nguyên mẫu: Let's buy.")
M(C, "ioe.know", "Ludwig van Beethoven is a famous ____ in the world.", ["composer", "violinist", "scientist", "singer"], "Beethoven là nhà soạn nhạc nổi tiếng người Đức: composer.")
M(C, "ioe.grammar", "Linh ____ nine years old. Today is ____ birthday.", ["is - her", "is - she", "was - she", "is - him"], "Nói tuổi dùng be: Linh is nine years old.", "\"sinh nhật của bạn ấy\" (bạn gái) là her birthday.")
M(C, "ioe.past", "Hung and Phong ____ in the park yesterday. They ____ badminton together.", ["were - played", "are - played", "were - are playing", "were - play"],
  "\"yesterday\" là hôm qua nên cả hai chỗ đều dùng quá khứ: were và played.")
M(C, "ioe.vocab", "My mum enjoys ____ aerobics. She doesn't like ____ swimming.", ["doing - going", "making - having", "taking - having", "playing - going"], "Tập thể dục nhịp điệu là do aerobics, đi bơi là go swimming. Sau enjoy và like thì thêm -ing.")
M(C, "ioe.know", "How many months in a year have thirty-one days?", ["seven months", "five months", "eight months", "six months"], "Các tháng có 31 ngày là tháng 1, 3, 5, 7, 8, 10, 12. Tất cả có 7 tháng: seven months.")
M(C, "ioe.prep", "Don't eat too ____ chocolate. It's not good ____ you.", ["much - for", "many - with", "much - with", "many - for"], "chocolate không đếm được nên dùng much.", "\"good for you\" nghĩa là tốt cho bạn.")
M(C, "ioe.present", "Bill always ____ his teeth before he ____ breakfast in the morning.", ["brushes - has", "brushes - is having", "is brushing - has", "is brushing - is having"],
  "\"always\" (luôn luôn) là dấu hiệu của thì hiện tại đơn. Bill, he là một người nên dùng brushes và has.")
M(C, "ioe.know", "What animal gives us eggs?", ["a duck", "a tiger", "a dolphin", "a shark"], "Con vịt (duck) đẻ trứng cho chúng ta ăn.")
M(C, "ioe.question", "Choose the correct response:\nWere you at the campsite yesterday?", ["Yes, I was.", "Yes, I were.", "No, I am not.", "No, I weren't."], "Hỏi Were you ...? thì trả lời với I: Yes, I was. hoặc No, I wasn't.")
M(C, "ioe.question", "____ is Linh? - She's in the garden.", ["Where", "When", "Which", "Why"], "Câu trả lời là nơi chốn (in the garden) nên hỏi Where (ở đâu).")
M(C, "ioe.question", "____ rooms are there at your house? - Three.", ["How many", "How much", "How old", "How far"], "Hỏi số lượng của thứ đếm được (rooms) dùng How many.")
M(C, "ioe.question", "____ flowers can you see? - Ten flowers.", ["How many", "How much", "How long", "How far"], "Câu trả lời là số lượng (ten) và flowers đếm được nên dùng How many.")
M(C, "ioe.vocab", "Lisa wants to be a ____ in the future.", ["singer", "singing", "song", "sing"], "Chỗ trống cần một nghề nghiệp. Ca sĩ là singer. sing là hát, song là bài hát.")
M(C, "ioe.question", "Choose the correct response:\nWhat day is it today?", ["It's Sunday.", "I study at school today.", "It's a great day.", "Today is my birthday."], "What day is it today? hỏi hôm nay là thứ mấy, nên trả lời tên một thứ: It's Sunday.")
M(C, "ioe.know", "____ has two colours: white and black.", ["A panda", "A parrot", "A giraffe", "A peacock"], "Con gấu trúc (panda) có hai màu trắng và đen.")
M(C, "ioe.question", "Choose the correct response:\nHow many computer rooms are there at your school?", ["There are four computer rooms.", "Computer rooms at my school are big.", "They are on the second floor.", "There are two music rooms."],
  "Câu hỏi hỏi có bao nhiêu phòng máy tính, nên trả lời số lượng phòng máy tính: There are four computer rooms.")
M(C, "ioe.vocab", "I think Vietnamese is an interesting ____.", ["language", "sport", "food", "season"], "Vietnamese ở đây là tiếng Việt, một ngôn ngữ: language.")
M(C, "ioe.question", "Choose the correct response:\nWhat does Nam do on Sundays?", ["He watches cartoons with Ben.", "Nam's hobby is riding a bike.", "He often goes fishing on Saturdays.", "He's tall and thin."],
  "Câu hỏi: Nam làm gì vào Chủ nhật? Trả lời một việc bạn ấy làm: He watches cartoons with Ben.", "Câu \"goes fishing on Saturdays\" sai vì nói về thứ Bảy.")
M(C, "ioe.present", "What subjects ____ you like? - I ____ English and science.", ["do - like", "are - like", "do - likes", "are - liking"], "Câu hỏi với you dùng do. Câu trả lời với I thì động từ giữ nguyên: like.")
M(C, "ioe.know", "In 1010, King ____ moved the capital from Hoa Lu to Thang Long.", ["Ly Thai To", "Ly Nhan Tong", "Ly Anh Tong", "Ly Thai Tong"], "Năm 1010, vua Lý Thái Tổ dời đô từ Hoa Lư ra Thăng Long.")
M(C, "ioe.grammar", "Why do you like ____? - Because I think ____ interesting.", ["dancing - it's", "to dance - they're", "dance - it's", "dancing - they're"], "Sau like dùng động từ thêm -ing: like dancing.", "\"dancing\" là một việc nên thay bằng it: it's interesting.")
M(C, "ioe.question", "Choose the correct response:\nWhat is the time?", ["It's seven thirty-five.", "It's Wednesday.", "It's December.", "I'm at home at three."], "What is the time? hỏi mấy giờ, nên trả lời giờ: It's seven thirty-five (7 giờ 35 phút).")
M(C, "ioe.grammar", "Can you cook, Laura? - Yes, I ____.", ["can", "does", "do", "am"], "Hỏi Can you ...? thì trả lời Yes, I can.")
M(C, "ioe.vocab", "What does Mai want to ____? - Some bread.", ["eat", "play", "drink", "hear"], "bread là bánh mì, nên hỏi Mai muốn ăn gì: eat.")
M(C, "ioe.present", "____ Mai do her homework in the evening? - Yes, ____.", ["Does - she does", "Is - she is", "Does - she is", "Does - she do"], "Câu hỏi hiện tại đơn với Mai (she) dùng Does.", "Hỏi bằng Does thì trả lời Yes, she does.")
M(C, "ioe.question", "Choose the correct response:\nWhat does Lily want to drink after lunch?", ["She wants some milkshake or juice.", "He wants to drink a glass of milk.", "She wants to listen to music after lunch.", "She wants to eat rice and chicken."],
  "Lily là con gái nên trả lời bằng She, và câu hỏi hỏi về đồ uống (drink): milkshake là sữa lắc, juice là nước ép.")
M(C, "ioe.question", "Choose the correct response:\nWhat does your brother want to eat?", ["He wants some burgers or noodles.", "He wants some lemonade or iced tea.", "She wants to eat some noodles and eggs.", "He wants to buy some bananas and oranges."],
  "brother là anh hoặc em trai nên dùng He. Câu hỏi hỏi muốn ăn gì nên chọn đồ ăn: burgers or noodles.", "lemonade và iced tea là đồ uống.")
M(C, "ioe.know", "What musical instrument is in the story \"Thanh âm của núi\"?", ["Khen (panpipe)", "drums", "bamboo flute", "horn"], "Bài đọc \"Thanh âm của núi\" trong sách Tiếng Việt lớp 4 kể về cây khèn của người Mông: Khen (panpipe).")
M(C, "ioe.past", "Nam's friend ____ on the beach ____ his family yesterday.", ["was - with", "was - for", "were - with", "is - with"], "\"yesterday\" là quá khứ. \"Nam's friend\" là một người bạn nên dùng was.", "Cùng với gia đình là with his family.")
M(C, "ioe.know", "In the story \"Bay cùng ước mơ\", in the beginning, Tuyet wants to be ____ and Thanh wants to be ____.", ["a teacher - a pilot", "a driver - a soldier", "a nurse - a pilot", "a soldier - a doctor"],
  "Trong bài đọc \"Bay cùng ước mơ\" (sách Tiếng Việt lớp 4), bạn Tuyết ước làm cô giáo: a teacher. Chỉ có một lựa chọn bắt đầu bằng a teacher.")
M(C, "ioe.vocab", "What are your favourite drinks, Mai? - I like ____ and ____.", ["iced tea - milkshake", "burgers - milk", "milk - cupcakes", "coffee - pasta"], "Cả hai từ phải là đồ uống: iced tea (trà đá) và milkshake (sữa lắc).")
M(C, "ioe.know", "Which planet is called the \"red planet\" in the solar system?", ["Mars", "Jupiter", "Earth", "Neptune"], "Hành tinh đỏ trong hệ Mặt Trời là Sao Hỏa: Mars.")
M(C, "ioe.question", "Choose the correct response:\nWhat can your brother do?", ["He can ride a bike and run fast.", "He enjoys riding a bike and running.", "He can't play basketball and badminton.", "She can play the violin well."],
  "Câu hỏi: Anh trai bạn có thể làm gì? Trả lời bằng He can ... : He can ride a bike and run fast.")
M(C, "ioe.vocab", "My father goes to work from Mondays to Sundays. He's always ____.", ["busy", "lazy", "free", "tall"], "Bố đi làm từ thứ Hai đến Chủ nhật nên bố luôn bận rộn: busy. free là rảnh rỗi, lazy là lười.")
M(C, "ioe.vocab", "It's too late. Let's ____ because we need to go to school early tomorrow.", ["go to bed", "watch cartoons", "take a test", "have breakfast"], "Đã muộn rồi và mai phải đi học sớm, nên hãy đi ngủ: go to bed.")
M(C, "ioe.vocab", "I am small. I love to eat cheese and I am scared of cats. Who am I?", ["a mouse", "a snake", "a turtle", "a kitten"], "Nhỏ bé, thích ăn phô mai và sợ mèo: đó là con chuột, a mouse.")

# câu hỏi cho phần gạch chân (phần gạch chân để trong ngoặc)
W = "Choose the correct question for the part in brackets:\n"
M(C, "ioe.question", W + "Hoa's favourite subjects are (music and art).", ["What subjects does Hoa like?", "When does Hoa have music and art?", "Why does Hoa like art and music?", "What subjects does Hoa have today?"],
  "Phần trong ngoặc là các môn Hoa thích, nên câu hỏi là What subjects does Hoa like? (Hoa thích những môn nào?)")
M(C, "ioe.question", W + "My favourite subjects are English and PE. I have them (every Monday).", ["When do you have English and PE?", "What are your favourite subjects?", "What do you have every Monday?", "Why do you like English and PE?"],
  "\"every Monday\" là thời gian nên câu hỏi dùng When (khi nào).")
M(C, "ioe.question", W + "Hung often has lunch (at eleven).", ["What time does Hung have lunch?", "What does Hung have for lunch?", "What does Hung like to eat for lunch?", "Where does Hung have lunch?"], "\"at eleven\" là giờ nên câu hỏi dùng What time (mấy giờ).")
M(C, "ioe.question", W + "I like music. I can play (the piano) well.", ["What instrument can you play?", "How can you play the piano?", "Why do you like music and play the piano?", "What do you like?"],
  "\"the piano\" là một nhạc cụ (instrument), nên câu hỏi là What instrument can you play? (Bạn chơi được nhạc cụ gì?)")
M(C, "ioe.question", W + "Their sports day is (in November).", ["When is their sports day?", "How is their sports day?", "What do they do on sports day?", "Where is their sports day?"], "\"in November\" là thời gian nên câu hỏi dùng When (khi nào).")
M(C, "ioe.question", W + "We have (noodles and milk) for breakfast.", ["What's for breakfast?", "What time do you have breakfast?", "What is your favourite drink?", "What is your favourite food?"],
  "Phần trong ngoặc là món ăn sáng, nên câu hỏi là What's for breakfast? (Bữa sáng có gì?)")
M(C, "ioe.question", W + "Laura was at the campsite (with her family) yesterday.", ["Who was Laura at the campsite with yesterday?", "Where was Laura yesterday?", "How was Laura yesterday?", "When was Laura at the campsite with her family?"],
  "\"with her family\" là với ai, nên câu hỏi dùng Who ... with? (Laura ở khu cắm trại với ai?)")
M(C, "ioe.question", W + "Mia was at home yesterday afternoon (because she was tired).", ["Why was Mia at home yesterday afternoon?", "Why was Mia tired yesterday afternoon?", "When was Mia at home?", "Where was Mia yesterday afternoon?"],
  "\"because ...\" là lí do nên câu hỏi dùng Why (tại sao): Tại sao chiều qua Mia ở nhà?")

# viết câu từ gợi ý
K = "Make a correct sentence from the words:\n"
M(C, "ioe.grammar", K + "music room / next / library", ["The music room is next to the library.", "The music room next to the library.", "The music room is next the library.", "The music room is next for the library."],
  "Câu cần có động từ is, và \"bên cạnh\" là next to (phải có to).")
M(C, "ioe.grammar", K + "Emma / birthday / September", ["Emma's birthday is in September.", "Emma's birthday in September.", "Emma's birthday is on September.", "Emma birthday is in September."],
  "Cần đủ ba điều: Emma's (có 's, sinh nhật của Emma), động từ is, và in trước tên tháng.")
M(C, "ioe.grammar", K + "There / big / market / street", ["There is a big market on the street.", "There is an big market on the street.", "There is a big market at the street.", "There are a big market on the street."],
  "Một cái chợ nên dùng There is. \"big\" bắt đầu bằng phụ âm b nên dùng a. Trên đường phố là on the street.")
M(C, "ioe.grammar", K + "Huong / cook / kitchen / her mum", ["Huong is cooking in the kitchen with her mum.", "Huong cooks at the kitchen with her mum.", "Huong is cooking on the kitchen with her mum.", "Huong cook in the kitchen with her mum."],
  "Ở trong bếp là in the kitchen. Câu \"Huong cook\" sai vì thiếu -s.")
M(C, "ioe.conj", K + "Lan's brother / play / guitar / good / he / not / play / drums",
  ["Lan's brother plays the guitar well, but he can't play the drums.", "Lan's brother plays the guitar well, so he can't play the drums.", "Lan's brother plays the guitar well, but he can't play drums.", "Lan's brother plays a guitar well, but he can't play the drums."],
  "Hai ý trái nhau nên dùng but (nhưng).", "Trước tên nhạc cụ dùng the: the guitar, the drums.")
M(C, "ioe.prep", K + "We / science / nine / fifteen", ["We have science at nine fifteen.", "We have science in nine fifteen.", "We have science on nine fifteen.", "We are science at nine fifteen."], "Có môn học là have science. Trước giờ dùng at: at nine fifteen.")
M(C, "ioe.grammar", K + "Her children / skip / schoolyard / present",
  ["Her children are skipping in the schoolyard at present.", "Her children are skiping in the schoolyard at present.", "Her children are skipping in the schoolyard on present.", "Her children skip in the schoolyard at present."],
  "\"at present\" nghĩa là lúc này, nên dùng thì hiện tại tiếp diễn: are skipping.", "skip gấp đôi chữ p rồi thêm -ing: skipping.")
M(C, "ioe.article", K + "There / eraser / two / pencil / his school bag",
  ["There is an eraser and two pencils in his school bag.", "There is a eraser and two pencils in his school bag.", "There are an eraser and two pencils in his school bag.", "There is an eraser and two pencils at his school bag."],
  "Thứ đứng ngay sau There là một cục tẩy nên dùng There is.", "eraser bắt đầu bằng nguyên âm e nên dùng an. Trong cặp là in his school bag.")
M(C, "ioe.grammar", K + "Let's / go / music room / and / play / guitar",
  ["Let's go to the music room and play the guitar.", "Let's go to the music room and playing the guitar.", "Let's go to the music room and play guitar.", "Let's going to the music room and play the guitar."],
  "Sau Let's động từ giữ nguyên mẫu: go và play. Trước tên nhạc cụ dùng the: the guitar.")
M(C, "ioe.grammar", K + "Look! / Some / children / sing / and / dance / happy",
  ["Look! Some children are singing and dancing happily.", "Look! Some children are singing and dance happily.", "Look! Some children are singing and dancing happy.", "Look! Some children sing and dance happily."],
  "\"Look!\" (Nhìn kìa!) cho biết việc đang diễn ra: are singing and dancing.", "Nói cách làm một việc thì dùng happily (một cách vui vẻ), không dùng happy.")
M(C, "ioe.conj", K + "Mary's sister / like / English / she / not / speak / good",
  ["Mary's sister likes English, but she can't speak it well.", "Mary's sister likes English, so she can't speak it well.", "Mary's sister likes English, but he can't speak it well.", "Mary's sister likes English, but she can't speak it good."],
  "Thích nhưng chưa nói tốt: hai ý trái nhau nên dùng but. sister là she. Sau động từ speak dùng well, không dùng good.")
M(C, "ioe.article", K + "Laura / make / gift / her brother",
  ["Laura is making a gift for her brother.", "Laura make a gift for her brother.", "Laura is making gift with her brother.", "Laura is making an gift for her brother."],
  "Một món quà là a gift. Làm quà cho ai là make a gift for. \"Laura make\" sai vì thiếu -s.")

# ============================================================ 3. TÌM LỖI SAI, CÂU ĐÚNG, CÂU SAI
E = "loi"
OK = "Choose the CORRECT sentence."
NO = "Choose the INCORRECT sentence (chọn câu SAI)."
U = "Choose the part that needs correction (chọn phần bị sai):\n"
M(E, "ioe.prep", OK, ["Mai plays badminton at five thirty every day.", "Nam goes to school on seven o'clock.", "Hoa gets up in six forty-five.", "Hung plays football on the afternoon."],
  "Trước giờ dùng at: at five thirty, at seven o'clock, at six forty-five.", "Vào buổi chiều là in the afternoon, không dùng on.")
M(E, "ioe.past", OK, ["They were at Linh's house yesterday.", "They was at Linh's house yesterday.", "They are at Linh's house yesterday.", "They were at Linh house yesterday."],
  "\"yesterday\" là quá khứ và They đi với were. \"Nhà của Linh\" là Linh's house (có 's).")
M(E, "ioe.grammar", OK, ["Can Josh play badminton today?", "Can Josh play the badminton today?", "Can Josh plays badminton today?", "Can Josh playing badminton today?"],
  "Sau Can động từ giữ nguyên mẫu: play. Trước tên môn thể thao không dùng the: play badminton.")
M(E, "ioe.grammar", OK, ["Ben is in Class 4D.", "Alex is tenth years old.", "Anna are very tall.", "Lucy is from Australian."],
  "Tuổi dùng số đếm: ten years old. Anna là một người nên dùng is.", "Nước Úc là Australia, còn Australian là người Úc.")
M(E, "ioe.grammar", NO, ["Minh plays the table tennis with his brother.", "Hung wants to buy a new T-shirt and a cap.", "Linh does her homework at eight thirty.", "Nam likes playing tug of war in the playground."],
  "Trước tên môn thể thao không dùng the. Câu đúng: Minh plays table tennis with his brother.")
M(E, "ioe.prep", NO, ["Her children were in the countryside on last weekend.", "Hung enjoys doing projects with his close friends.", "He goes skating once a week - on Tuesdays.", "My mum is watering flowers in the garden."],
  "Trước \"last weekend\" không dùng on. Câu đúng: Her children were in the countryside last weekend.")
M(E, "ioe.vocab", NO, ["Alice is washing her teeth in the bathroom.", "Mary was in the playground yesterday morning.", "Josh and Ben have science and art on Tuesdays.", "Josh plays basketball on sports day every year."],
  "Đánh răng là brush teeth, không nói wash teeth. Câu đúng: Alice is brushing her teeth in the bathroom.")
M(E, "ioe.grammar", NO, ["Sue doesn't have many chocolate or water now.", "There is a notebook, a glue stick and a school bag.", "Alex goes fishing with his dad every Friday morning.", "Lucy had a big birthday party yesterday evening."],
  "chocolate và water không đếm được nên dùng much, không dùng many. Câu đúng: Sue doesn't have much chocolate or water now.")
M(E, "ioe.vocab", NO, ["Mai often makes projects with her classmates.", "Mai's mother always reads a bedtime story at nine.", "Huong enjoys playing the drums with her friends.", "Huong takes her dog for a walk every day."],
  "Làm dự án là do projects, không nói make projects. Câu đúng: Mai often does projects with her classmates.")
M(E, "ioe.prep", NO, ["Ben was in the beach with Ben last Monday.", "Let's make a Christmas invitation.", "There are some glue sticks and notebooks.", "She wants to buy a new skateboard."],
  "Ở bãi biển là on the beach, không dùng in. Câu đúng: Ben was on the beach.")
M(E, "ioe.article", NO, ["Linda wants to be singer because she enjoys singing.", "Julie does the housework with her sister in the evening.", "Ben was at the campsite and had a lot of fun.", "Mary can sing many songs, but she can't dance."],
  "Trước tên nghề nghiệp của một người phải có a hoặc an. Câu đúng: Linda wants to be a singer.")
M(E, "ioe.article", NO, ["She often plays piano in the morning.", "He plays table tennis in the afternoon.", "Let's go to school by bus today.", "She does her homework every day."],
  "Trước tên nhạc cụ phải có the. Câu đúng: She often plays the piano in the morning.")

M(E, "ioe.vocab", U + "Can you (see) the girl (in) green? (She) is from (Japanese).", ["Japanese", "She", "see", "in"], "Đến từ một nước thì dùng tên nước: Japan (Nhật Bản). Japanese là người Nhật, tiếng Nhật.", "Câu đúng: She is from Japan.")
M(E, "ioe.vocab", U + "Her (children) are (making) (their) homework (in) the living room.", ["making", "children", "their", "in"], "Làm bài tập về nhà là do homework, không dùng make.", "Câu đúng: Her children are doing their homework.")
M(E, "ioe.prep", U + "Our (sports) day is (on) July. We (play) basketball and (volleyball).", ["on", "sports", "play", "volleyball"], "Trước tên tháng dùng in: in July.")
M(E, "ioe.prep", U + "Mai (enjoys) swimming. She goes (swimming) with her (mum) (in) Wednesdays.", ["in", "enjoys", "swimming", "mum"], "Trước các thứ trong tuần dùng on: on Wednesdays.")
M(E, "ioe.prep", U + "Linh is good (for) (English). She can (sing) English songs (well).", ["for", "English", "sing", "well"], "Giỏi môn gì là good at: Linh is good at English.")
M(E, "ioe.conj", U + "Alex likes music (but) he wants (to be) a (famous) (singer).", ["but", "to be", "famous", "singer"], "Thích âm nhạc nên muốn làm ca sĩ: hai ý cùng chiều, dùng so (vì vậy) hoặc and, không dùng but (nhưng).")
M(E, "ioe.vocab", U + "What (is) your (favourite) (week)? - I (like) December.", ["week", "is", "favourite", "like"], "December là tháng Mười Hai, nên câu hỏi phải là What is your favourite month? week là tuần.")
M(E, "ioe.conj", U + "(My) brother likes (cooking), (so) he doesn't like washing the (dishes).", ["so", "My", "cooking", "dishes"], "Thích nấu ăn nhưng không thích rửa bát: hai ý trái nhau nên dùng but, không dùng so (vì vậy).")
M(E, "ioe.grammar", U + "Hoa (likes) music. She can (play) the piano (and) (singing) English songs.", ["singing", "likes", "play", "and"], "Sau can động từ giữ nguyên mẫu: She can play the piano and sing English songs.")
M(E, "ioe.past", U + "(Was) you (at) the campsite last (weekend)? - No, I (wasn't).", ["Was", "at", "weekend", "wasn't"], "you đi với were: Were you at the campsite last weekend?")
M(E, "ioe.vocab", U + "(What's) your favourite (sport), Alex? - (It's) (the) violin.", ["sport", "What's", "It's", "the"], "Đàn vi-ô-lông (violin) là nhạc cụ, không phải môn thể thao.", "Câu hỏi đúng: What's your favourite instrument?")
M(E, "ioe.prep", U + "There (is) a television (in) the living room. (It's) near (to) the table.", ["to", "is", "in", "It's"], "near (gần) đi thẳng với danh từ, không cần to: It's near the table.", "Chú ý next thì cần to: next to the table.")

# ============================================================ 4. PHÁT ÂM
P = "phatam"
PH = "Which part in brackets sounds like {} in {}?"
M(P, "ioe.phonics", PH.replace("{}", "'A'", 1).replace("{}", "HAPPY"), ["f(a)t", "p(a)rty", "sk(a)te", "f(a)ther"], "Chữ a trong happy và fat đọc là /æ/ (miệng mở rộng, gần giống \"a\" lẫn \"e\").", "party và father đọc là /ɑː/ (giống \"a\" kéo dài). skate đọc là /eɪ/ (giống \"ây\").")
M(P, "ioe.phonics", PH.replace("{}", "'TH'", 1).replace("{}", "THEY"), ["(th)ese", "(th)anks", "(th)ree", "(th)in"], "th trong they và these đọc là /ð/ (rung cổ họng).", "th trong thanks, three, thin đọc là /θ/ (chỉ thổi hơi, không rung cổ họng).")
M(P, "ioe.phonics", PH.replace("{}", "'E'", 1).replace("{}", "BED"), ["l(e)mon", "grap(e)", "paint(e)r", "b(e)hind"], "Chữ e trong bed và lemon đọc là /e/ (giống \"e\" tiếng Việt).", "Chữ e cuối từ grape không đọc lên; trong painter đọc là /ə/ (giống \"ơ\"); trong behind đọc là /ɪ/ (giống \"i\").")
M(P, "ioe.phonics", PH.replace("{}", "'I'", 1).replace("{}", "MUSIC"), ["un(i)t", "m(i)ce", "sp(i)der", "camps(i)te"], "Chữ i trong music và unit đọc là /ɪ/ (giống \"i\" ngắn).", "Chữ i trong mice, spider, campsite đọc là /aɪ/ (giống \"ai\").")
M(P, "ioe.phonics", "Choose the word with two syllables.", ["friendly", "coconut", "brown", "afternoon"], "syllable là âm tiết (số tiếng khi đọc lên).", "friend-ly có 2 âm tiết. brown có 1. co-co-nut và af-ter-noon có 3.")
M(P, "ioe.phonics", "Which word has a different number of syllables?", ["smile", "unit", "sunny", "flower"], "syllable là âm tiết. u-nit, sun-ny, flow-er có 2 âm tiết.", "smile chỉ có 1 âm tiết nên khác ba từ còn lại.")
M(P, "ioe.phonics", "Which day has a different number of syllables?", ["Saturday", "Thursday", "Friday", "Monday"], "Thurs-day, Fri-day, Mon-day có 2 âm tiết.", "Sat-ur-day có 3 âm tiết nên khác ba từ còn lại.")
M(P, "ioe.phonics", "How many syllables does the word \"Singapore\" have?", ["three", "one", "two", "four"], "Đọc chậm: Sin-ga-pore. Có 3 âm tiết: three.")

# ============================================================ 5. NHÌN TRANH
T = "tranh"
LK = "Look at the picture and choose the correct answer."
M(T, "ioe.picture", LK, ["a painter", "a worker", "a musician", "a teacher"], "Người trong tranh đang vẽ tranh nên là họa sĩ: a painter.", pic="painter")
M(T, "ioe.picture", LK, ["a clock", "a fridge", "a glass", "a bell"], "Tranh vẽ chiếc đồng hồ: a clock.", pic="clock")
M(T, "ioe.picture", LK, ["a taxi", "a motorbike", "a train", "a plane"], "Xe màu vàng có biển trên nóc là xe tắc-xi: a taxi.", pic="taxi")
M(T, "ioe.picture", LK, ["thirty-nine", "thirty-eight", "thirty-five", "thirty-six"], "Số trong tranh là 39: thirty-nine.", pic="so39")
M(T, "ioe.picture", LK, ["popcorn", "candy", "pizza", "chips"], "Tranh vẽ bắp rang bơ: popcorn.", pic="popcorn")
M(T, "ioe.picture", LK, ["chips", "candies", "sandwiches", "cookies"], "Tranh vẽ khoai tây chiên: chips.", pic="chips")
M(T, "ioe.picture", LK, ["a giraffe", "a cow", "a kangaroo", "an ox"], "Con vật cổ dài có đốm là hươu cao cổ: a giraffe.", pic="giraffe")
M(T, "ioe.picture", LK, ["a pencil case", "an eraser", "a chalk", "a school bag"], "Tranh vẽ hộp bút có bút chì và thước: a pencil case.", pic="pencilcase")
TF(T, "ioe.picture", "She's a maths teacher.", True, "Trong tranh, cô giáo chỉ các hình và dấu phép tính trên bảng, đó là giờ Toán. Câu này đúng.", pic="teacher")
TF(T, "ioe.picture", "I need soup and salad for lunch today.", True, "Tranh có chữ Lunch (bữa trưa), một bát súp và một bát sa lát. Câu này đúng.", pic="lunch")
TF(T, "ioe.picture", "I'm thirsty. I want to drink a glass of lemonade now.", True, "Bạn trong tranh đang khát nước và nghĩ đến một cốc nước chanh (lemonade). Câu này đúng.", pic="thirsty")
TF(T, "ioe.picture", "I'm thirsty. I want to drink a glass of milk now.", False, "Bạn trong tranh nghĩ đến cốc nước chanh (lemonade), không phải cốc sữa (milk). Câu này sai.", pic="thirsty")
TF(T, "ioe.picture", "They're in the supermarket.", True, "Tranh vẽ mọi người mua hàng bên các kệ hàng: siêu thị (supermarket). Câu này đúng.", pic="supermarket")
TF(T, "ioe.picture", "My younger sister likes dolls and teddy bears.", False, "Trong tranh là búp bê (dolls) và ô tô đồ chơi (cars), không có gấu bông (teddy bears). Câu này sai.", pic="dolls")
TF(T, "ioe.picture", "The boy with curly hair is throwing a can into the bag.", True, "curly hair là tóc xoăn. Bạn trai tóc xoăn đang bỏ một cái lon (can) vào túi rác. Câu này đúng.", pic="classroom")
TF(T, "ioe.picture", "The boy with curly hair is drinking from a red cup.", False, "Bạn trai tóc xoăn đang bỏ cái lon vào túi rác, không phải đang uống nước. Câu này sai.", pic="classroom")
TF(T, "ioe.picture", "Laura can play volleyball, but she can't play tennis.", False, "Dấu đúng ở hình bóng chuyền (volleyball). Dấu sai ở hình bóng bàn (table tennis), không phải quần vợt (tennis). Câu này sai.", pic="volleytennis")
TF(T, "ioe.picture", "The boy on the swing is wearing glasses.", False, "swing là xích đu. Các bạn đang chơi xích đu ở bên phải tranh không đeo kính. Câu này sai.", pic="swing")
TF(T, "ioe.picture", "Hung is a tall boy. He has black hair and small eyes.", False, "Bạn trong tranh có tóc đen nhưng đôi mắt to (big eyes), không phải mắt nhỏ. Câu này sai.", pic="tallboy")
M(T, "ioe.picture", OK, ["A boy is playing on the slide.", "It's rainy now.", "A boy is holding four balloons.", "There's a cat in the picture."], "Trong tranh có một bạn chơi cầu trượt (slide).", "Trời không mưa, bạn trai cầm ba quả bóng bay, và con vật trong tranh là con chó.", pic="park")
M(T, "ioe.picture", OK, ["Kelly's wearing a purple shirt and shoes.", "Ben has straight hair.", "Ivy has long blonde hair.", "Bill's wearing white shorts and black shoes."],
  "Kelly mặc áo tím và đi giày tím.", "Ben tóc xoăn (curly), Ivy tóc đen, còn Bill mặc quần đỏ.", pic="girls4")
M(T, "ioe.time", LK, ["We have an art lesson at three thirty.", "We have an art lesson at three.", "We have an art lesson at three thirteen.", "We have music and art lessons at three thirty."],
  "Kim dài chỉ số 6 là 30 phút, kim ngắn qua số 3: ba giờ rưỡi, three thirty. Các bạn đang vẽ tranh nên là giờ Mĩ thuật (art).", "Chú ý: thirty là 30, thirteen là 13.", pic="art330")
M(T, "ioe.picture", LK, ["Ben is in the city now.", "Ben is in the forest now.", "Ben is in the mountains now.", "Ben is in the village now."], "Xung quanh Ben là các tòa nhà cao tầng và xe cộ: thành phố, city.", pic="city")
M(T, "ioe.picture", NO, ["A girl is playing the violin behind two children.", "There are many toys in the room.", "A plant pot is next to a lamp.", "Two children are looking at a book on the floor."],
  "Bạn ngồi trên ghế phía sau hai bạn nhỏ đang chơi đàn ghi ta, không phải vi-ô-lông (violin). Vì vậy câu này sai.", pic="toys")
M(T, "ioe.picture", LK, ["I want some pasta and milk for breakfast.", "I want some noodles and tea for breakfast.", "I want some noodles and juice for breakfast.", "I want some pasta and water for breakfast."], "Tranh vẽ đĩa mì Ý (pasta) và cốc sữa trắng (milk).", pic="pasta")
M(T, "ioe.time", LK, ["I get up at six thirty.", "I get up at six fifteen.", "I get up early, then have breakfast at six.", "I have breakfast at six thirty."], "Bạn trong tranh vừa ngủ dậy (get up). Đồng hồ chỉ 6 giờ rưỡi: six thirty.", pic="getup630")
M(T, "ioe.picture", LK, ["He sometimes rides a bike to school.", "He usually rides a bike to school.", "He always rides a bike to school.", "He never rides a bike to school."],
  "Trong tuần chỉ có hai ngày được đánh dấu (thứ Hai và thứ Năm), nên là thỉnh thoảng: sometimes.", "usually là thường xuyên, always là luôn luôn, never là không bao giờ.", pic="bike")
M(T, "ioe.picture", LK, ["My father works at the hospital.", "My father works at a bank.", "My father works on the farm.", "My father works at a restaurant."], "Người trong tranh đeo ống nghe, đứng ở hành lang bệnh viện: hospital.", pic="hospital")
M(T, "ioe.picture", LK, ["Ben always drinks milk in the morning.", "Ben usually drinks milk in the morning.", "Ben sometimes drinks milk in the morning.", "Ben never drinks milk in the morning."], "Cả bảy ngày trong tuần đều được đánh dấu, nên là luôn luôn: always.", pic="milk")
M(T, "ioe.picture", NO, ["Some children are swinging happily.", "A girl is playing on the slide.", "A boy is riding a bike.", "There are eight children in the picture."], "Trong tranh chỉ có một bạn chơi xích đu (swing). \"Some children\" là nhiều bạn nên câu này sai.", pic="playground8")
M(T, "ioe.time", LK, ["It's seven. They have dinner at home.", "It's seven o'clock. They have breakfast with some children.", "It's six. They have dinner at home.", "It's seven. They are outside and talking to each other."],
  "Đồng hồ chỉ 7 giờ (kim ngắn chỉ số 7, kim dài chỉ số 12). Mọi người đang ngồi ăn tối trong nhà.", pic="dinner7")
M(T, "ioe.picture", LK, ["Lucy wears a helmet and Lily wears earrings.", "Lucy wears a bucket hat and Lily wears earrings.", "Lucy wears earrings and Lily wears a helmet.", "Lucy wears a helmet and Lily wears rings."], "Lucy đội mũ bảo hiểm (helmet). Lily đeo hoa tai (earrings). rings là nhẫn.", pic="lucylily")
M(T, "ioe.picture", LK, ["Her doll is near the bookcase in the bedroom.", "Her doll is near the window in the bedroom.", "Her doll is near the bookcase in the dining room.", "Her teddy bear is near the bookcase in the bedroom."],
  "Trong tranh có giường nên là phòng ngủ (bedroom). Búp bê (doll) ở gần tủ sách (bookcase).", pic="doll")
M(T, "ioe.picture", LK, ["Nam is flying a kite with Ben.", "Nam is flying a kite with Anna.", "Nam is riding a bike with Ben.", "Nam is flying a kite with Ben and Anna."], "Trong tranh có hai bạn trai đang chơi thả diều, nên là Nam và Ben (Anna là tên con gái).", pic="kite")
M(T, "ioe.picture", LK, ["Ben's making models and Mary's writing a dictation.", "Ben's writing stories and Mary's writing a dictation.", "Ben's making models and Mary's reading a letter.", "Ben's writing a dictation and Mary's making models."],
  "Ben đang lắp mô hình: making models. Mary đang viết chính tả: writing a dictation.", pic="benmary")
V("ioe.picture", "There are five bikes and two cars over there.\nChoose the correct picture.", "A", "s_bikes", "Đếm trong từng tranh: chỉ tranh A có đủ 5 xe đạp và 2 ô tô.")
V("ioe.picture", "We have some fish and salad for dinner.\nChoose the correct picture.", "C", "s_fish", "fish là cá, salad là món rau trộn. Tranh C có cá và sa lát.")
V("ioe.picture", "Lucy's in the living room. She's doing yoga now.\nChoose the correct picture.", "A", "s_yoga", "doing yoga là tập yoga, living room là phòng khách. Tranh A đúng cả hai. Tranh C là phòng ngủ.")
V("ioe.picture", "My favourite subjects are maths and science. I don't like PE.\nChoose the correct picture.", "A", "s_maths", "Ngón tay chỉ lên là thích: Toán (maths) và Khoa học (science). Ngón tay chỉ xuống là không thích: Thể dục (PE). Đó là tranh A.")
V("ioe.picture", "In the morning, I take the dog for a walk. Then I do the shopping with Mum in the afternoon.\nChoose the correct picture.", "D", "s_dog", "Buổi sáng (morning) dắt chó đi dạo, buổi chiều (afternoon) đi mua sắm với mẹ. Đó là tranh D.")
V("ioe.picture", "In the morning, I go for a walk with Mary. In the afternoon, I go fishing.\nChoose the correct picture.", "B", "s_walk", "Buổi sáng (morning) đi dạo: go for a walk. Buổi chiều (afternoon) đi câu cá: go fishing. Đó là tranh B. Tranh D sai vì hai bạn đang chạy.")
V("ioe.picture", "I want some chicken and salad for lunch.\nChoose the correct picture.", "A", "s_chicken", "chicken là thịt gà, salad là món rau trộn. Tranh A có gà và bát sa lát.")
V("ioe.picture", "Ben often roller skates after school.\nChoose the correct picture.", "B", "s_skate", "roller skate là trượt pa-tanh (giày có bánh xe): tranh B. Tranh C là trượt ván (skateboard).")
V("ioe.picture", "On sports day, Minh plays table tennis and Nam plays football.\nChoose the correct picture.", "B", "s_minhnam1", "Minh chơi bóng bàn (table tennis), Nam chơi bóng đá (football). Đó là tranh B.")
V("ioe.picture", "On sports day, Minh plays tennis and Nam plays basketball.\nChoose the correct picture.", "D", "s_minhnam2", "tennis là quần vợt, basketball là bóng rổ. Minh chơi quần vợt, Nam chơi bóng rổ: tranh D.")
V("ioe.picture", "Ben is my brother. He's wearing a T-shirt and blue shoes. He's playing the guitar.\nChoose the correct picture.", "D", "s_ben", "Tìm bạn vừa chơi đàn ghi ta vừa đi giày màu xanh dương (blue shoes): tranh D.")
V("ioe.picture", "My younger sister Mary can do aerobics, but she can't do yoga.\nChoose the correct picture.", "A", "s_aerobics", "Dấu đúng ở hình thể dục nhịp điệu (aerobics), dấu sai ở hình yoga: tranh A.")

# ============================================================ 6. ĐỌC HIỂU
D = "doc"
RIO = passage("Rio is eight years old. Rio is Mr Rafa's son. They live in a small house in the village. Mr Rafa always takes care of his son. Rafa is a great father.")
LUCY = passage("I'm Lucy. My dad and I are in a shop. We're looking at the bicycles. My dad likes the red bicycle, but I like the blue one. Finally, my dad bought the blue bicycle. I love my new bike.")
LISA = passage("Hi, Anna,", "I want to tell you about my day. I get up at six. Then I brush my teeth before breakfast. In the afternoon, I play badminton. I sometimes roller skate in the park. In the evening, my sister plays the guitar and I play the piano. It's my hobby. What about you?", "Your friend, Lisa")
ALEX = passage("How are you, Lucy? I want to talk about my school day. I have English and maths every day. On Tuesdays, I have music and science. I have IT lessons every Wednesday. I like studying IT, but I'm not good at it. In the future, I would like to be an IT teacher.", "Best, Alex")
TOMAS = passage("Tomas Flores is a farmer. He doesn't have a lot of money. He grows carrots, potatoes and onions. He and his wife, Rosa, work hard every day.")
EMMA = passage("Emma: I am hungry! Let's have lunch at eleven fifteen.", "Liam: What do you want to eat?", "Emma: I want a burger and some chips.", "Liam: I'd like noodles. Do you want a drink?", "Emma: Yes, please. I'd like apple juice, but there isn't any. I think I'll have some milk.", "Liam: OK. Let's order!")
HANOI = passage("Emma: Where were you yesterday, Liam?", "Liam: I was in Ha Noi with my parents.", "Emma: What did you do there?", "Liam: I visited Hoan Kiem Lake, then I went to my uncle's house.", "Emma: Did you have lots of fun?", "Liam: Yes. I was very happy.")
ALICE = passage("Mary: Hi, Alice. Where are you going?", "Alice: I'm going to the supermarket. I need some bread and cheese. I want to buy snacks, but there are many candies and cookies at my house.", "Mary: Oh. I also go to the supermarket. Let's go together!", "Alice: OK.")
RD = "Read and choose the correct answer.\n"
RT = "Read. Is the sentence True or False?\n"
M(D, "ioe.read", RD + "Where do Rio and his dad live?", ["in the village", "in a big flat", "in a big house", "in the town"], "Trong bài có câu: \"They live in a small house in the village.\" Nhà nhỏ (small) nên không chọn in a big house.", html=RIO)
M(D, "ioe.read", RD + "Lucy's dad bought ____ for her.", ["a blue bicycle", "a green bicycle", "a red bicycle", "a pink bicycle"], "Trong bài có câu: \"Finally, my dad bought the blue bicycle.\" Xe đỏ là xe bố thích nhưng không mua.", html=LUCY)
M(D, "ioe.read", "Read and choose the INCORRECT sentence (chọn câu SAI).", ["Lisa enjoys playing the guitar with her sister.", "Lisa plays badminton in the afternoon.", "Lisa brushes her teeth before breakfast.", "Lisa sometimes roller skates in the park."],
  "Trong thư: \"my sister plays the guitar and I play the piano\". Chị (em) gái chơi ghi ta, còn Lisa chơi pi-a-nô. Vì vậy câu này sai.", html=LISA)
M(D, "ioe.read", "Read and choose the CORRECT sentence.", ["Alex enjoys IT, so he wants to be an IT teacher.", "Alex has IT lessons every day.", "Alex has English and maths on Tuesdays only.", "Alex wants to be an IT teacher because he's good at it."],
  "Alex viết: \"I like studying IT\" và \"I would like to be an IT teacher\".", "Bạn ấy chỉ có môn IT vào thứ Tư, có English và maths mỗi ngày, và chưa giỏi IT (\"I'm not good at it\").", html=ALEX)
M(D, "ioe.read", RD + "What does Tomas Flores grow?", ["carrots, potatoes and onions", "beans, potatoes and onions", "carrots, tomatoes and onions", "tomatoes, potatoes and onions"], "Trong bài có câu: \"He grows carrots, potatoes and onions.\" (cà rốt, khoai tây và hành tây).", "Chú ý potatoes là khoai tây, tomatoes là cà chua.", html=TOMAS)
M(D, "ioe.read", RD + "What does Emma want for lunch today?", ["a burger and some chips", "a burger and apple juice", "noodles and milk", "noodles and juice"], "Emma nói: \"I want a burger and some chips.\" Nước táo thì không có, còn mì là món của Liam.", html=EMMA)
M(D, "ioe.read", "Read and choose the INCORRECT sentence (chọn câu SAI).", ["Liam wasn't happy in Ha Noi yesterday.", "Liam visited Hoan Kiem Lake yesterday.", "Liam went to his uncle's house yesterday.", "Liam was in Ha Noi yesterday."], "Liam nói: \"Yes. I was very happy.\" Bạn ấy rất vui, nên câu \"wasn't happy\" là sai.", html=HANOI)
M(D, "ioe.read", "Read and choose the CORRECT sentence.", ["Mary and Alice go to the supermarket together.", "Alice's going to the market.", "Mary needs some bread and cheese at the supermarket.", "Alice buys many candies and cookies at the supermarket."],
  "Mary rủ: \"Let's go together!\" và Alice đồng ý, nên hai bạn cùng đi siêu thị.", "Người cần bánh mì và phô mai là Alice, không phải Mary. Kẹo và bánh quy đã có sẵn ở nhà Alice.", html=ALICE)
TF(D, "ioe.read", RT + "Mai wants to be a teacher in the future.", True, "Trong bài có câu: \"I want to be an English teacher in the future.\" Câu này đúng.",
   html=passage("I am Mai. I want to be an English teacher in the future. I love working with children. I want to teach them how to speak and write in English. I am studying very hard at school to make my dream come true."))
TF(D, "ioe.read", RT + "Tim bought a book about a dragon today.", False, "Bài nói Tim ĐỌC một quyển sách mới về con rồng (reads a new book), không nói bạn ấy MUA sách (bought). Câu này sai.",
   html=passage("Today is a cold day. It is too cold to go outside and play badminton. Tim stays at home and plays chess with his father in the morning. In the afternoon, he reads a new book about a dragon."))
TF(D, "ioe.read", RT + "Mia has breakfast at 6:30 a.m., then she goes to school at 7:00 a.m.", True, "\"half past six\" là 6 giờ rưỡi, và Mia đi học lúc 7 giờ (at seven). Câu này đúng.",
   html=passage("Hello, I am Mia. Every day, I get up at 6 o'clock. I brush my teeth and wash my face. Then, I have breakfast with my family at half past six. I go to school by bike at seven. My classes start at seven thirty and finish at ten fifteen. I love my school day."))
TF(D, "ioe.read", RT + "Lan enjoys IT, science and music.", False, "Lan thích IT và science, nhưng bạn ấy viết: \"I don't enjoy art and music.\" Lan không thích âm nhạc nên câu này sai.",
   html=passage("I am Lan. My school is big and beautiful. There are 40 students in my class. My favourite subjects are IT and science because I think they are interesting. I don't enjoy art and music. In the future, I want to be an IT teacher. I study hard to make my dream come true."))
TF(D, "ioe.read", RT + "Mimi doesn't like sleeping on the sofa.", False, "Trong bài có câu: \"Mimi likes drinking milk and sleeping on the sofa.\" Mimi thích ngủ trên ghế sô-pha nên câu này sai.",
   html=passage("I am Linh. I have a kitten. Her name is Mimi. She is white and grey. Mimi likes drinking milk and sleeping on the sofa. She is very friendly. I love playing with her after school."))
TF(D, "ioe.read", RT + "Laura and Alex are going to the same floor, but they go to different rooms.", True, "Thư viện và phòng máy tính đều ở tầng hai (the second floor). Laura đến thư viện, Alex đến phòng máy tính. Câu này đúng.",
   html=passage("Laura: Excuse me. Where's the library?", "Alex: It's on the second floor, next to the computer room.", "Laura: Are you going to the library?", "Alex: No. I'm going to the computer room. I have an IT lesson at nine thirty. I like IT.", "Laura: I don't have an IT lesson today. Let's go to the second floor together!"))
TF(D, "ioe.read", RT + "Alice's father is a doctor.", True, "Trong bài có câu: \"My father is a doctor and my mother is a teacher.\" Câu này đúng.",
   html=passage("My name is Alice. I live in a small house with my parents and my brother. My father is a doctor and my mother is a teacher. My brother Ben is ten years old. We are a very happy family."))
TF(D, "ioe.read", RT + "Linh and her friends played games before eating some food.", False, "Bài kể: các bạn ăn pizza, hoa quả và bánh trước, \"Then we played some games\" (sau đó mới chơi trò chơi). before là trước, nên câu này sai.",
   html=passage("I am Linh. Yesterday was my birthday. I had a small party at home. My friends came to my house in the evening. We ate pizza, fruit and a birthday cake. Then we played some games together. I got many beautiful gifts. I was very happy."))

# ============================================================ 7. SẮP XẾP CÂU
R("Lucy likes / reading a / book after / dinner.", "Lucy thích đọc sách sau bữa tối.", "Sau like, động từ thêm -ing: likes reading.")
R("There are / four buildings / at / Laura's school.", "Có bốn tòa nhà ở trường của Laura.")
R("Does Max / have any / teddy bears / or trains?", "Max có con gấu bông hay tàu hỏa đồ chơi nào không?", "Câu hỏi bắt đầu bằng Does, sau đó là động từ nguyên mẫu have.")
R("We don't / have any / fish and / chips.", "Chúng tôi không có cá và khoai tây chiên.")
R("My friend / wasn't in / Sa Pa / last weekend.", "Cuối tuần trước bạn tôi không ở Sa Pa.", "Thời gian (last weekend) đứng ở cuối câu.")
R("Do you / have lots / of fun / in the playground?", "Bạn có nhiều niềm vui ở sân chơi không?", "Cụm \"have lots of fun\" nghĩa là rất vui.")
R("Our sports / day is / in / August.", "Ngày hội thể thao của chúng tôi vào tháng Tám.", "Trước tên tháng dùng in.")
R("Science / and art / are his / favourite subjects.", "Khoa học và Mĩ thuật là những môn học yêu thích của bạn ấy.")
R("Is / there / a living room / in Mai's house?", "Có phòng khách trong nhà Mai không?", "Câu hỏi: Is there + thứ cần hỏi + nơi chốn?")
R("She / gets / up early / every day.", "Bạn ấy dậy sớm mỗi ngày.")
R("Where / were / you yesterday, / Laura?", "Hôm qua bạn ở đâu, Laura?", "Từ để hỏi Where đứng đầu, sau đó đến were, rồi đến you.")
R("Was Ms Linh / in London / last / summer?", "Mùa hè năm ngoái cô Linh có ở Luân Đôn không?")
R("Is your / new teacher / from / Malaysia?", "Thầy cô giáo mới của bạn đến từ Malaysia phải không?")
R("On Sundays, / I stay / at home / with my mum.", "Vào các ngày Chủ nhật, tôi ở nhà với mẹ.")
R("Were / you / in the village / last / Sunday?", "Chủ nhật tuần trước bạn có ở làng không?")
R("Hoa likes / music because / she wants / to be / a good singer.", "Hoa thích âm nhạc vì bạn ấy muốn trở thành ca sĩ giỏi.", "Sau want là \"to\" và động từ: wants to be.")
R("Mai wasn't at / school / yesterday. She / was / at Hoa's house.", "Hôm qua Mai không ở trường. Bạn ấy ở nhà Hoa.")
R("I am / Ben. I'm / from / the / United States.", "Tôi là Ben. Tôi đến từ nước Mỹ.", "Tên nước Mỹ có the ở trước: the United States.")
R("Excuse / me. / Where / is / Winmart supermarket?", "Xin lỗi cho tôi hỏi. Siêu thị Winmart ở đâu ạ?")
R("What / time / is it? - It's / five / fifteen.", "Mấy giờ rồi? Bây giờ là năm giờ mười lăm phút.")
R("When / do / you visit / your grandmother? - On / Sundays.", "Khi nào bạn đến thăm bà? Vào các ngày Chủ nhật.")
R("My mum / goes swimming / on / Tuesdays / and Wednesdays.", "Mẹ tôi đi bơi vào các ngày thứ Ba và thứ Tư.")
R("Ben and / Julie are / flying their / kites. They're / happy.", "Ben và Julie đang thả diều. Hai bạn ấy rất vui.")
R("Ben doesn't / like watching / TV. He likes / reading / books.", "Ben không thích xem ti vi. Bạn ấy thích đọc sách.")
R("Her / summer / vacation isn't / in May. It's / in June.", "Kì nghỉ hè của bạn ấy không phải vào tháng Năm. Nó vào tháng Sáu.")
R("Can your / sister play / the piano? - Yes, / she / can.", "Chị của bạn có biết chơi đàn pi-a-nô không? Có, chị ấy biết.")
R("Hoang wasn't / in the city / yesterday. He / was / in the town.", "Hôm qua Hoàng không ở thành phố. Bạn ấy ở thị trấn.")
R("It's Friday / today. I / have history, / geography / and IT.", "Hôm nay là thứ Sáu. Tôi có môn Lịch sử, Địa lí và Tin học.")
R("Look! / The clock / by his bed / reads / half past / eleven.", "Nhìn kìa! Đồng hồ cạnh giường bạn ấy chỉ mười một giờ rưỡi.")
R("Yesterday / was / Sunday. Alex / and Ben were / at the campsite / with their family.", "Hôm qua là Chủ nhật. Alex và Ben ở khu cắm trại cùng gia đình.")
R("My close / friend has / a big / birthday party.", "Bạn thân của tôi có một bữa tiệc sinh nhật lớn.")
R("Nam doesn't / have PE / and IT / on Fridays.", "Nam không có môn Thể dục và Tin học vào các ngày thứ Sáu.")
R("Does / Minh / want some / oranges / at his party?", "Minh có muốn vài quả cam ở bữa tiệc của bạn ấy không?")
R("My aunt / gave me / a present at / my birthday party. It / was / beautiful.", "Cô tôi tặng tôi một món quà ở tiệc sinh nhật. Món quà rất đẹp.")
R("There were / lots of food / and drinks / in / the fridge / yesterday.", "Hôm qua có nhiều đồ ăn và đồ uống trong tủ lạnh.")
R("My father's / forty years / old. He is / a good / doctor.", "Bố tôi bốn mươi tuổi. Bố là một bác sĩ giỏi.")


if __name__ == "__main__":
    from collections import Counter
    print(len(Q), Counter(x["sec"] for x in Q))
    print(Counter(x["sk"] for x in Q))
    assert all(re.search(r"\{\}", x["it"][0]) for x in Q)
