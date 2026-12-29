# -*- coding: utf-8 -*-
"""Đưa nội dung từ baitap/ lên web hoctap (thư mục hoctap/content/), cập nhật catalog.json.

    python tools/hoctap_publish.py              # đưa tất cả
    python tools/hoctap_publish.py science      # chỉ một (vài) môn
    python tools/hoctap_publish.py --no-phieu   # bỏ qua dựng lại phiếu (nhanh hơn, giữ phiếu cũ)

Thêm môn / đề mới: sửa bảng SUBJECTS bên dưới (mỗi đề là một file baitap/de_<id>.json),
gắn kỹ năng trong hoctap/skills/<mon>.json, chạy script, rồi commit + push để Vercel tự deploy.
"""
import copy
import json
import pathlib
import re
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
BT = ROOT / "baitap"
OUT = ROOT / "hoctap" / "content"
SKILLS = ROOT / "hoctap" / "skills"
PHIEU_PY = ROOT / ".claude" / "skills" / "phieu-co-dong" / "scripts" / "build_phieu.py"
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "tao-de-on-tap-html" / "scripts"))
from build_exam import validate  # noqa: E402

# ---------------------------------------------------------------- cấu hình môn
# exams: (id đề = tên file de_<id>.json, nhóm hiển thị)
# phieu: {title, src (html nguồn), kind: build_phieu | science | copy, pdf}
SUBJECTS = [
    {"id": "english", "name": "English", "icon": "abc", "color": "blue",
     "chiTiet": "noi_dung_english.json",
     "exams": [(f"tenses_{i}", "Ngữ pháp các thì") for i in range(1, 6)] + [(f"writing_{i}", "Writing") for i in range(1, 4)],
     "phieu": [
         {"title": "Tờ tóm tắt Writing (A4)", "src": "AnChi_ToTomTat_Writing_A4.html", "kind": "copy", "pdf": "baitap/AnChi_ToTomTat_Writing_A4.pdf"},
         {"title": "Sổ tay sửa lỗi của An Chi", "src": "AnChi_BaiHoc_SuaLoi.html", "kind": "copy", "pdf": "baitap/AnChi_BaiHoc_SuaLoi.pdf"},
     ]},
    {"id": "math", "name": "Math", "icon": "math-function", "color": "amber",
     "chiTiet": "noi_dung_math.json",
     "exams": [("math_frac_1", "Ôn Unit quiz 17/12"), ("math_1", "Đề tổng hợp"), ("math_2", "Đề tổng hợp"), ("math_am", "Luyện chuyên đề"), ("math_moreless", "Luyện chuyên đề")] + [(f"pt_{i}", "Luyện giải phương trình (5 bậc, làm lần lượt)") for i in range(1, 6)],
     "phieu": [{"title": "Phiếu cô đọng Math", "src": "phieu_math.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_Math_AnChi.pdf"},
               {"title": "Phiếu ôn Unit quiz 17/12 (Science và Math, 2 mặt)", "src": "phieu_unit_1712.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_UnitTest_1712_AnChi.pdf"}]},
    {"id": "science", "name": "Science", "icon": "flask", "color": "teal",
     "chiTiet": "noi_dung_science.json",
     "exams": [("science_7", "Ôn Unit quiz 17/12")] + [(f"science_{i}", "Đề theo unit") for i in range(1, 4)] + [(f"science_{i}", "Đề tổng hợp") for i in range(4, 7)],
     "phieu": [{"title": "Phiếu cô đọng Science", "src": "phieu_science.py", "kind": "science", "pdf": "Phieu_co_dong_Science_AnChi.pdf"},
               {"title": "Phiếu ôn Unit quiz 17/12 (Science và Math, 2 mặt)", "src": "phieu_unit_1712.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_UnitTest_1712_AnChi.pdf"}]},
    {"id": "timo4", "name": "TIMO 4", "icon": "trophy", "color": "purple",
     "chiTiet": "noi_dung_timo4.json",
     "exams": [(f"timo4_{i}", "Đề luyện VQG (25 câu, 90 phút)") for i in range(1, 5)] + [(f"timo4_vqg_{i}", "Thi thử Vòng Quốc gia (25 câu, 90 phút)") for i in (1, 2)] + [("timo4_5", "Đề tổng hợp (khó hơn)")] + [(f"timo4_ls_{i}", "Ôn tập dạng L + S (đã học xong)") for i in (1, 2)],
     "phieu": [
         {"title": "Phiếu cô đọng TIMO 4 · tờ 1", "src": "phieu_timo4.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_TIMO4_AnChi.pdf"},
         {"title": "Phiếu cô đọng TIMO 4 · tờ 2", "src": "phieu_timo4_to2.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_TIMO4_AnChi_to2.pdf"},
     ]},
    {"id": "bbb4", "name": "BBB 4", "icon": "award", "color": "blue",
     "chiTiet": "noi_dung_bbb4.json",
     "exams": [(f"bbb4_vqg_{i}", "Thi thử Vòng Quốc gia (25 câu, 75 phút, 125 điểm)") for i in (1, 2, 3, 4, 5)] + [(f"bbb4_luyen_{i}", "Đề luyện theo dạng (25 câu, 75 phút)") for i in (1, 2, 3)],
     "phieu": [{"title": "Phiếu cô đọng BBB 4 (2 mặt)", "src": "phieu_bbb4.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_BBB4_AnChi.pdf"},
               {"title": "Tờ ôn tổng lực trước ngày thi 20/12 (cách làm và 17 câu luyện)", "src": "phieu_bbb4_tong_luc.html", "kind": "build_phieu", "pdf": "Phieu_tong_luc_BBB4_AnChi.pdf"}]},
    {"id": "fmo4", "name": "FMO 4", "icon": "star", "color": "purple",
     "chiTiet": "noi_dung_fmo4.json",
     "exams": [("fmo4_goc_thi", "Đề theo sát đề thi thử của Fermat (20 câu + Ngôi sao, 90 phút)")] + [(f"fmo4_goc_{i}{k}", "Đề theo sát bản gốc FMO (từng câu cùng dạng với phiếu Fermat)") for i in range(1, 9) for k in "ab"]
              + [(f"fmo4_fermat_{i}", "Đề theo 8 bài học của Fermat (20 câu, làm trước)") for i in (1, 2, 3, 4)] + [(f"fmo4_thu_{i}", "Thi thử Vòng Quốc tế (20 câu + Ngôi sao, 90 phút, 100 điểm)") for i in (5, 6, 1, 2, 3, 4)]
              + [(f"fmo4_luyen_{i}", "Đề luyện theo dạng con hay sai (20 câu)") for i in (1, 2)],
     "phieu": [{"title": "Phiếu cô đọng FMO 4 (2 mặt)", "src": "phieu_fmo4.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_FMO4_AnChi.pdf"},
               {"title": "Phiếu 8 bài học của Fermat (2 mặt)", "src": "phieu_fmo4_fermat.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_FMO4_Fermat_AnChi.pdf"}]},
    {"id": "violympic", "name": "Violympic Toán TA", "icon": "medal", "color": "pink",
     "exams": [(f"violympic_{i}", "Đề con đã thi thử (dựng lại từ video)") for i in (1, 2)],
     "phieu": []},
    {"id": "violympic_tv", "name": "Violympic Tiếng Việt", "icon": "book-2", "color": "green",
     "exams": [(f"violympic_tv_{i}", "Đề thật các vòng trước (tham khảo)") for i in (1, 2)],
     "phieu": []},
    {"id": "violympic_ta", "name": "Violympic Tiếng Anh", "icon": "language", "color": "teal",
     "exams": [(f"violympic_ta_{i}", "Đề con đã thi thử (dựng lại từ video)") for i in (1, 2)] + [("violympic_ta_3", "Đề thi thử cấp Cụm Trường (dựng lại từ video)")],
     "phieu": [{"title": "Phiếu cô đọng Violympic Tiếng Anh (2 mặt)", "src": "phieu_violympic_ta.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_Violympic_TA_AnChi.pdf"}]},
    {"id": "ioe4", "name": "IOE lớp 4", "icon": "world", "color": "blue",
     "chiTiet": "noi_dung_ioe4.json",
     "exams": [(f"ioe4_{i}", "Đề cấp Xã/Phường 2025-2026 (8 đề không trùng câu)") for i in range(1, 9)] + [("ioe4_nghe", "Luyện nghe (bài nghe tự soạn)")]
     + [(f"ioe4_pa{i}", "Luyện phát âm (theo bài học)") for i in (1, 2, 3)]
     + [(f"ioe4_bay{i}", "Bẫy hay sai (theo bài học)") for i in (1, 2)] + [("ioe4_kt", "Kiến thức mở rộng")]
     + [(f"ioe4_th{i}", "Tổng hợp (câu mới soạn)") for i in (1, 2)],
     "phieu": [{"title": "Phiếu cô đọng IOE: phát âm và bẫy hay sai (2 mặt)", "src": "phieu_ioe4.html", "kind": "build_phieu", "pdf": "Phieu_co_dong_IOE4_AnChi.pdf"}]},
    {"id": "violympic_ls", "name": "Violympic Lịch sử Địa lí", "icon": "map", "color": "amber",
     "exams": [(f"violympic_ls_{i}", "Đề con đã thi thử cấp Trường (dựng lại từ video)") for i in (1, 2)],
     "phieu": []},
]

# Từ khóa cho kỹ năng "auto" (môn Science). Câu nào không khớp thì dùng kỹ năng mặc định của phần (nếu có).
AUTO = {
    "sci.plants": r"flower|seed|pollen|pollinat|petal|stigma|anther|ovary|ovule|germinat|root|stem|leaf|leaves|plant|fruit|sepal|carpel|stamen|fertili[sz]|dispers",
    "sci.sound": r"sound|vibrat|pitch|volume|loud|quiet|drum|string|guitar|ear\b|echo|decibel|travel through",
    "sci.solutions": r"dissolv|solute|solvent|solution|soluble|sugar|salt|stir|filter|sieve",
    "sci.states": r"solid|liquid|gas|melt|boil|freez|evaporat|condens|particle|water cycle|steam|ice|vapou?r|precipitat|cloud|rain|heat|temperat",
    "sci.air": r"\bair\b|oxygen|carbon|pollut|smoke",
    "sci.method": r"fair test|variable|predict|experiment|result|conclu|measure|observ|investigat",
}


def item_text(sec, i):
    t = sec["type"]
    if t == "match":
        it = sec["items"][i]
        opt = sec["options"][ord(it[1]) - 65]
        return f"{it[0]} {opt}"
    if t == "fill":
        return f"{sec['items'][i][0]} {' '.join(sec['items'][i][1])}"
    if t == "choice":
        return f"{sec['items'][i][0]} {' '.join(sec['items'][i][1])}"
    if t == "rewrite":
        return " ".join(sec["items"][i])
    if t == "para":
        parts = sec["text"].split("{}")
        return f"{parts[i][-80:]} {' '.join(sec['answers'][i])} {parts[i + 1][:60]}"
    return sec.get("task", "") + " " + sec.get("title", "")


def n_items(sec):
    return len(sec["answers"]) if sec["type"] == "para" else (1 if sec["type"] == "writing" else len(sec["items"]))


def classify(text):
    low = text.lower()
    hits = [k for k, rx in AUTO.items() if re.search(rx, low)]
    # ưu tiên chủ đề nội dung, chỉ dùng "method" khi không có chủ đề nào khác
    topic = [h for h in hits if h != "sci.method"]
    return topic[:2] if topic else hits[:1]


def apply_skills(exam, mapping, warns):
    for sec in exam["sections"]:
        m = mapping.get(str(sec["id"]))
        if m is None:
            continue
        if m == "auto":
            item_sk = {}
            for i in range(n_items(sec)):
                found = classify(item_text(sec, i))
                if found:
                    item_sk[str(i)] = found
                else:
                    warns.append(f"  auto: chưa phân loại được câu {sec['id']}.{i + 1}: {item_text(sec, i)[:60]}")
            sec["itemSkills"] = item_sk
            sec["skills"] = sorted({s for v in item_sk.values() for s in v})
        elif isinstance(m, dict):
            sec["skills"] = m.get("default", [])
            sec["itemSkills"] = m.get("items", {})
        else:
            sec["skills"] = m


def build_phieu(p, dst, warns):
    src = BT / p["src"]
    try:
        if p["kind"] == "copy":
            html = src.read_text(encoding="utf-8")
            if re.search(r'src="(?!data:|https?:)', html):
                warns.append(f"  {p['src']}: còn ảnh đường dẫn tương đối, có thể không hiện trên web")
            dst.write_text(html, encoding="utf-8")
        elif p["kind"] == "build_phieu":
            tmp_pdf = OUT / "_tmp_phieu.pdf"
            subprocess.run([sys.executable, str(PHIEU_PY), str(src), str(tmp_pdf), "--html", str(dst)],
                           check=True, capture_output=True, timeout=180)
            tmp_pdf.unlink(missing_ok=True)
        elif p["kind"] == "science":
            subprocess.run([sys.executable, str(src), "--html", str(dst)], check=True, capture_output=True, timeout=180, cwd=str(BT))
        return True
    except Exception as e:  # noqa: BLE001
        warns.append(f"  phiếu {p['src']}: lỗi {e}")
        return False


def main(argv):
    only = [a for a in argv if not a.startswith("--")]
    no_phieu = "--no-phieu" in argv
    OUT.mkdir(parents=True, exist_ok=True)
    cat_path = OUT / "catalog.json"
    old = json.loads(cat_path.read_text(encoding="utf-8")) if cat_path.exists() else {"subjects": []}
    old_by = {s["id"]: s for s in old["subjects"]}
    subjects, errors = [], 0
    for S in SUBJECTS:
        sid = S["id"]
        if only and sid not in only:
            if sid in old_by:
                subjects.append(old_by[sid])
            continue
        print(f"== {S['name']}")
        warns = []
        d = OUT / sid
        (d / "de").mkdir(parents=True, exist_ok=True)
        sk = json.loads((SKILLS / f"{sid}.json").read_text(encoding="utf-8")) if (SKILLS / f"{sid}.json").exists() else {"defs": {}, "map": {}}
        entry = {"id": sid, "name": S["name"], "icon": S["icon"], "color": S["color"], "exams": [], "phieu": []}

        # Đề
        for eid, group in S["exams"]:
            src = BT / f"de_{eid}.json"
            exam = json.loads(src.read_text(encoding="utf-8"))
            errs, ws, total, mins = validate(exam)
            for e in errs:
                print(f"  ERROR {eid}: {e}")
            errors += len(errs)
            if errs:
                continue
            exam = copy.deepcopy(exam)
            apply_skills(exam, sk.get("map", {}).get(eid, {}), warns)
            untagged = [s["id"] for s in exam["sections"] if not s.get("skills")]
            if untagged:
                warns.append(f"  {eid}: phần chưa gắn kỹ năng {untagged} (sẽ dùng tên phần)")
            (d / "de" / f"{eid}.json").write_text(json.dumps(exam, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            title = re.sub(r"\s*·\s*An Chi\s*$", "", exam.get("heading", eid))
            entry["exams"].append({"id": eid, "title": title, "subtitle": exam.get("subtitle", ""), "minutes": exam.get("minutes", 0),
                                   "group": group, "file": f"content/{sid}/de/{eid}.json", "points": total})
            print(f"  đề {eid}: {len(exam['sections'])} phần, {total} điểm")

        # Kiến thức chi tiết
        if S.get("chiTiet") and (BT / S["chiTiet"]).exists():
            doc = json.loads((BT / S["chiTiet"]).read_text(encoding="utf-8"))
            for sec in doc["sections"]:
                for b in sec["blocks"]:
                    if b["type"] == "image":
                        p = BT / b["path"]
                        if p.exists():
                            (d / "img").mkdir(exist_ok=True)
                            shutil.copyfile(p, d / "img" / p.name)
                            b["path"] = "img/" + p.name
                        else:
                            warns.append(f"  thiếu ảnh {b['path']}")
            (d / "chi_tiet.json").write_text(json.dumps(doc, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            entry["chiTiet"] = f"content/{sid}/chi_tiet.json"
            print(f"  kiến thức: {len(doc['sections'])} phần")

        # Phiếu cô đọng
        for i, p in enumerate(S.get("phieu", [])):
            name = f"phieu_{i + 1}.html"
            ok = (d / name).exists() if no_phieu else build_phieu(p, d / name, warns)
            if not ok and not (d / name).exists():
                continue
            item = {"title": p["title"], "html": f"content/{sid}/{name}"}
            pdf = ROOT / p["pdf"] if "/" in p.get("pdf", "") else ROOT / p.get("pdf", "")
            if p.get("pdf") and pdf.exists():
                shutil.copyfile(pdf, d / f"phieu_{i + 1}.pdf")
                item["pdf"] = f"content/{sid}/phieu_{i + 1}.pdf"
            entry["phieu"].append(item)
            print(f"  phiếu: {p['title']}")

        # Kỹ năng
        (d / "skills.json").write_text(json.dumps(sk.get("defs", {}), ensure_ascii=False, indent=1), encoding="utf-8")
        entry["skills"] = f"content/{sid}/skills.json"
        for w in warns:
            print("  WARN", w.strip())
        subjects.append(entry)

    cat = {"version": time.strftime("%Y%m%d%H%M%S"), "subjects": subjects}
    cat_path.write_text(json.dumps(cat, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nOK catalog.json: {len(subjects)} môn, {sum(len(s['exams']) for s in subjects)} đề. version {cat['version']}")
    if errors:
        print(f"Có {errors} lỗi đề, các đề lỗi đã bị bỏ qua.")
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
