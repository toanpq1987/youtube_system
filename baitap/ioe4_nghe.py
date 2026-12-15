# -*- coding: utf-8 -*-
"""Câu nghe của IOE lớp 4 cấp Xã/Phường 2025-2026 (Ca 1).

QUAN TRỌNG: PDF nguồn chỉ còn câu hỏi và lựa chọn, đường dẫn âm thanh đã mất. Lời nghe ở đây DO MÌNH TỰ SOẠN cho khớp câu hỏi
và đọc bằng giọng máy (edge-tts), KHÔNG phải bài nghe thật của đề IOE. Đáp án cũng theo lời tự soạn.

    <python có edge-tts> baitap/ioe4_nghe.py     -> tạo mp3 vào hoctap/content/ioe4/audio/ (cần ffmpeg)
"""
import asyncio
import pathlib
import subprocess
import sys
import tempfile

from ioe4_cauhoi import strip4

AU = pathlib.Path(__file__).resolve().parent.parent / "hoctap" / "content" / "ioe4" / "audio"
BASE = "content/ioe4"
VOICE = {"G": "en-US-AnaNeural", "W": "en-GB-SoniaNeural", "M": "en-US-GuyNeural", "B": "en-GB-RyanNeural"}
L = []  # (id, đề, kiểu, đáp án, lựa chọn, tranh, lời nghe [(giọng, câu)], giải thích)


def mc(i, q, opts, right, strip, talk, why):
    assert right in opts
    L.append((i, q, "mc", [right], opts, strip, talk, why))


def fill(i, q, miss, whole, talk, why):
    assert q.count("_") == len(miss), (q, miss)
    L.append((i, q, "fill", [miss] + ([whole] if whole != miss else []), None, None, talk, why))


ABCD = ["A", "B", "C", "D"]
PICK = "Listen and choose the correct picture."
mc("animal", PICK, ABCD, "B", "n_animal", [("G", "Look at that bird! It's green and orange, and it can talk."), ("M", "Oh, it's a parrot!")], "Con chim xanh và cam biết nói là con vẹt (parrot): tranh B.")
mc("day", "Mark's favourite day is ____.", ["Monday", "Sunday", "Friday", "Tuesday"], "Friday", None, [("W", "What's your favourite day, Mark?"), ("B", "It's Friday, because I have music and PE.")], "Mark nói: \"It's Friday\".")
fill("giraffe", "The girl likes gi _ _ _ _ _ s.", "raffe", "giraffes", [("M", "What animals do you like?"), ("G", "I like giraffes because they are tall.")], "giraffes nghĩa là những con hươu cao cổ.")
mc("number", "Which of the following is NOT in the recording?", ["twenty-three", "twenty-nine", "twenty-five", "twenty-two"], "twenty-nine", None, [("W", "Twenty-three. Twenty-five. Twenty-two.")], "Bài nghe đọc 23, 25 và 22. Số 29 (twenty-nine) không có trong bài.")
mc("place", "Where was the speaker last Sunday?", ABCD, "B", "n_place", [("M", "Where were you last Sunday?"), ("G", "I was on the beach with my family. It was great!")], "on the beach nghĩa là ở bãi biển: tranh B.")
mc("uncle", "How old is the speaker's uncle?", ABCD, "D", "n_uncle", [("W", "How old is your uncle?"), ("G", "He's forty-two years old.")], "forty-two là 42: tranh D.")
fill("school", "He doesn't like computer games, and he goes to school by _ _ _ .", "bus", "bus", [("B", "I don't like computer games. I go to school by bus every day.")], "by bus nghĩa là bằng xe buýt.")
mc("mary", "Who is Mary?", ABCD, "D", "n_mary", [("M", "What does Mary look like?"), ("G", "She has short black hair. She's wearing a red dress.")], "short black hair là tóc đen ngắn: tranh D. Bạn ở tranh B cũng tóc đen nhưng tóc dài.")
fill("video", "Paul doesn't like _ _ _ eos.", "vid", "videos", [("G", "Do you like watching videos, Paul?"), ("B", "No, I don't. I like reading comics.")], "videos là các đoạn phim. Paul trả lời \"No, I don't\".")
mc("park", "Which of the following is NOT in the recording?", ["clouds", "flowers", "sun", "park"], "clouds", None, [("G", "Today we are in the park. The sun is bright, and there are many flowers.")], "Bài nghe có park, sun và flowers. Từ clouds (mây) không có trong bài.")
fill("ballet", "She has b _ _ _ et lessons on Saturdays.", "all", "ballet", [("M", "What does she do on Saturdays?"), ("W", "She has ballet lessons on Saturdays.")], "ballet là múa ba-lê. Chữ t ở cuối không đọc lên.")
mc("lucy", "Where's Lucy from?", ["She's from Japan.", "She's from England.", "She's from the United States.", "She's from Australia."], "She's from Australia.", None, [("M", "Is Lucy from England?"), ("G", "No, she isn't. She's from Australia.")], "Lucy không đến từ Anh. Bạn ấy đến từ Úc: Australia.")
fill("piano", "Jane is on the third floor and she's playing the _ _ _ _ _ .", "piano", "piano", [("M", "Where's Jane?"), ("W", "She's in the music room on the third floor. She's playing the piano.")], "piano là đàn pi-a-nô.")
mc("music", PICK, ABCD, "C", "n_music", [("W", "Can you play the guitar?"), ("B", "No, I can't. But I can play the piano.")], "Bạn ấy chơi được pi-a-nô (dấu đúng), không chơi được ghi ta (dấu sai): tranh C.")
mc("timetable", PICK, ABCD, "D", "n_timetable", [("M", "What do you have on Tuesday?"), ("G", "I have English and geography. And on Friday, I have art and science.")], "Thứ Ba có tiếng Anh và Địa lí, thứ Sáu có Mĩ thuật và Khoa học: tranh D.", )
fill("jack", "Jack always plays football on Saturday _ _ _ _ _ _ _ s.", "morning", "mornings", [("W", "When do you play football, Jack?"), ("B", "I always play football on Saturday mornings.")], "Saturday mornings là các buổi sáng thứ Bảy.")
mc("john", "What time does John have music lessons?", ["at 4:30", "at 3:15", "at 3:45", "at 3:30"], "at 3:45", None, [("W", "What time do you have music lessons, John? At three thirty?"), ("B", "No. At three forty-five.")], "John nói: \"At three forty-five\", tức là 3 giờ 45 phút. Giờ 3:30 là người hỏi đoán sai.")
fill("ben", "Ben played _ _ _ _ _ _ _ _ _ _ with his brothers.", "volleyball", "volleyball", [("G", "What did you do yesterday, Ben?"), ("B", "I played volleyball with my brothers.")], "volleyball là bóng chuyền.")
mc("sally", "Choose the CORRECT sentence.", ["Sally has brown hair.", "Sally is good at skipping.", "Sally is skating with a boy.", "Sally is her sister."], "Sally is skating with a boy.", None,
   [("M", "Who's that girl with blonde hair? Is she your sister?"), ("G", "No, she's my friend Sally. She's skating with her brother. She's very good at skating.")], "Sally đang trượt pa-tanh cùng em trai (her brother) nên câu \"skating with a boy\" đúng.", )
fill("kelly", "Kelly's from Canada. She likes s _ _ _ _ _ .", "kiing", "skiing", [("W", "Where are you from, Kelly?"), ("G", "I'm from Canada. I like skiing in winter.")], "skiing là trượt tuyết. Từ này có hai chữ i đứng cạnh nhau.")
mc("jim", "Choose the CORRECT sentence.", ["Jim is her friend.", "Jim is skating now.", "Jim is wearing trousers and a T-shirt.", "Jim's trousers are black, and his T-shirt is green."], "Jim is wearing trousers and a T-shirt.", None,
   [("M", "Is that boy your friend?"), ("G", "No, that's my brother Jim. He's reading a book. He's wearing blue trousers and a green T-shirt.")], "Jim mặc quần dài màu xanh dương và áo phông xanh lá. Jim là anh trai, không phải bạn, và đang đọc sách.")
mc("walk", "What does the boy do after he goes for a walk?", ["He does his homework.", "He walks with his dad.", "He goes shopping.", "He does the housework."], "He does his homework.", None,
   [("W", "What do you do in the afternoon?"), ("B", "First, I go for a walk with my mum. After that, I do my homework.")], "\"After that\" nghĩa là sau đó: bạn ấy làm bài tập về nhà (do my homework).")
mc("sport", PICK, ABCD, "A", "n_sport", [("W", "Do you like badminton?"), ("B", "No, I don't. I like basketball.")], "Bạn ấy thích bóng rổ (dấu đúng), không thích cầu lông (dấu sai): tranh A.")
mc("calendar", PICK, ABCD, "B", "n_calendar", [("M", "What do you do at the weekend?"), ("G", "I go roller skating on Sundays. And on Thursdays, I ride a horse.")], "Chủ nhật (SUN) trượt pa-tanh, thứ Năm (THU) cưỡi ngựa: tranh B.")
mc("cinema", "Which of the following is NOT true?", ["The man can't go to the cinema on Saturday.", "Jill can go to the cinema with Ben.", "Jill wants to watch TV today.", "Jill goes to the cinema today."], "Jill goes to the cinema today.", None,
   [("G", "Dad, can we go to the cinema on Saturday?"), ("M", "Sorry, Jill. I can't go on Saturday. You can go with Ben."), ("G", "OK. Today I want to stay at home and watch TV.")], "Hôm nay Jill ở nhà xem ti vi, không đi xem phim. Vậy câu \"goes to the cinema today\" là không đúng.")
fill("daisy", "Daisy is _ _ _ _ _ _ _ . She can have some milk now.", "thirsty", "thirsty", [("G", "Mum, I'm thirsty."), ("W", "There's some milk in the fridge, Daisy. You can have it now.")], "thirsty nghĩa là khát nước.")
mc("jane", "Choose the CORRECT sentence.", ["They can listen to the boy's new CDs first.", "Jane doesn't want to come to his house.", "Jane doesn't do her homework.", "Jill has a video, and the boy has new CDs."], "They can listen to the boy's new CDs first.", None,
   [("B", "Hi, Jane. Do you want to come to my house? I have some new CDs."), ("G", "Yes, please! I finished my homework. I have a new video, too."), ("B", "Great! Let's listen to my CDs first. Then we can watch your video.")],
   "Bạn trai nói: \"Let's listen to my CDs first\". Người có video là Jane, không phải Jill.")
fill("jill", "Jill is drawing a picture of a _ _ _ _ _ _ _ _ .", "kangaroo", "kangaroo", [("M", "What are you drawing, Jill? Is it a rabbit?"), ("G", "No. It's a kangaroo.")], "kangaroo là con chuột túi. Từ này kết thúc bằng hai chữ o.")
mc("clubs", "Choose the INCORRECT sentence (chọn câu SAI).", ["Sam goes skateboarding at 4:00 and Ruby does karate at 5:30.", "Ruby does karate at 9:30 and Jenny does gymnastics at 10 o'clock.", "Sam goes skateboarding at 4:00 and Jenny does gymnastics at 10:00.", "The speaker is talking about Ruby, Jenny and Sam."],
   "Ruby does karate at 9:30 and Jenny does gymnastics at 10 o'clock.", None, [("W", "My friends love sports. Jenny does gymnastics at ten o'clock. Sam goes skateboarding at four o'clock. And Ruby does karate at five thirty.")], "Ruby tập karate lúc 5:30 (five thirty), không phải 9:30. Vì vậy câu này sai.")
fill("sam", "Sam's father works at the _ _ _ _ _ _ _ _ .", "hospital", "hospital", [("W", "Is your father a teacher, Sam?"), ("B", "No, he's a doctor. He works at the hospital.")], "Bố của Sam là bác sĩ, làm việc ở bệnh viện: hospital.")
fill("fred", "Fred is reading a storybook about _ _ _ _ _ .", "space", "space", [("W", "What are you reading, Fred?"), ("B", "I'm reading a storybook about space. I love the stars and the moon.")], "space là vũ trụ. Fred thích các ngôi sao và mặt trăng.")
mc("ann", "What does Ann need to buy?", ["some sandwiches", "some cheese", "apples and bananas", "some bread"], "some bread", None,
   [("W", "Ann, can you go to the shop? We have cheese and apples, but we need some bread."), ("G", "OK, Mum. I'll buy some bread.")], "Nhà đã có phô mai và táo rồi. Ann cần mua bánh mì: some bread.")


def items():
    out = []
    for i, q, kind, ans, opts, strip, talk, why in L:
        media = f'<audio controls preload="none" src="{BASE}/audio/{i}.mp3"></audio><div class="small muted">Bấm nút ▶ để nghe. Được nghe lại nhiều lần.</div>'
        if strip:
            media += strip4(strip)
        sol = ["Lời bài nghe: " + " – ".join(t for _, t in talk), why]
        out.append([q + (" {}" if kind == "mc" else "\nAnswer: {}"), ans, sol, opts, media])
    return out


async def make():
    import edge_tts
    AU.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for i, *_, talk, _why in L:
            dst = AU / f"{i}.mp3"
            if dst.exists() and "--lai" not in sys.argv:
                continue
            parts = []
            for k, (v, t) in enumerate(talk):
                f = f"{tmp}/{i}_{k}.mp3"
                await edge_tts.Communicate(t, VOICE[v], rate="-10%").save(f)
                parts.append(f)
            inp = sum((["-i", p] for p in parts), [])
            flt = "".join(f"[{k}]apad=pad_dur=0.5[a{k}];" for k in range(len(parts))) + "".join(f"[a{k}]" for k in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1"
            subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", flt, "-ac", "1", "-b:a", "64k", str(dst)], check=True)
    print("OK", len(list(AU.glob("*.mp3"))), "mp3")


if __name__ == "__main__":
    print(len(L), "câu nghe")
    asyncio.run(make())
