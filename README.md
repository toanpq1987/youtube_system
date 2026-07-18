# Ký Sự Sân Cỏ — YouTube Production System

Bộ tool nội bộ phục vụ sản xuất kênh YouTube **Ký Sự Sân Cỏ** (kể chuyện bóng đá bằng hoạt hình AI: Veo 3 + nano banana + Suno + giọng đọc thật).

Tất cả tool là **single-file HTML** — mở trực tiếp bằng Chrome/Edge, không cần cài đặt, không cần server.

## Các tool

| Tool | File | Công dụng |
|------|------|-----------|
| Script → Prompts | `script-to-prompts.html` | Dán kịch bản → xuất list prompt Veo 3 (theo style + nhân vật tham khảo), text đọc voice, cue nhạc Suno, prompt character sheet |
| Production Tracker | `production-tracker.html` | Theo dõi 52 video của lộ trình 90 ngày qua từng công đoạn sản xuất, deadline theo tuần, cảnh báo trễ. Hỗ trợ đồng bộ nhiều máy qua Firebase — xem `DEPLOY.md` |
| Asset Library | `asset-library.html` | Kho tài sản tái sử dụng: character sheet, nhạc, SFX, branding — tag, ghi chú, đánh dấu ảnh REF chính |
| Milestone Tracker | `milestone-tracker.html` | Đồng hồ đếm về đích YPP đa kênh: subs/views tự động qua YouTube Data API (cần API key), giờ xem nhập tay từ Studio, tốc độ 14 ngày + ETA từng mốc, biểu đồ tiến độ, bảng tổng quan nhiều kênh. Dùng chung cấu hình đồng bộ Firebase với Production Tracker |
| Trend Watcher | `trend-watcher.html` + `api/trends.js` | Gom tin bóng đá từ nhiều RSS (24h, Tuổi Trẻ, BBC, Guardian, ESPN) qua serverless function, gợi ý mỗi tin khớp góc nội dung nào, lưu ý tưởng (đồng bộ Firebase). **Cần chạy trên Vercel** — serverless function fetch tin phía server để tránh CORS |
| Teleprompter & Take Manager | `teleprompter.html` | Đọc kịch bản từng đoạn (parser chung với Script → Prompts), thu âm nhiều take qua micro (MediaRecorder), đánh ★ take tốt nhất, takes lưu IndexedDB sống qua reload, tải về theo tên `doanXX_takeN.webm`. Phím tắt: Space thu/dừng, ←/→ chuyển đoạn |
| Retention × Script Analyzer | `retention-analyzer.html` | Đăng nhập Google (OAuth, cần Client ID — hướng dẫn trong tool), tải đường retention của video qua YouTube Analytics API, trích mốc thời gian từ kịch bản (PATTERN INTERRUPT ~m:ss, tiêu đề m:ss–m:ss) hoặc nhập tay, vẽ chồng mốc lên đường cong, chỉ ra 3 cú rớt sâu nhất kèm mốc kịch bản gần đó |

## Cách dùng nhanh

### Script → Prompts
1. Khai báo nhân vật (`Tên: mô tả ngoại hình`) → bấm **📇** tạo prompt character sheet → generate trên nano banana → lưu ảnh vào Asset Library, đánh dấu REF.
2. Dán kịch bản → chọn style → **🎨** xuất prompt (đã kèm lệnh bám ảnh tham khảo) → khi generate trên Veo 3, đính kèm ảnh REF.
3. **🎙️** xuất text sạch để thu voice.

### Production Tracker
- Lần đầu: đặt **Ngày bắt đầu lộ trình** → bấm **📅 Nạp lịch 90 ngày mẫu** (52 video, tiêu đề có ⚡ = bám tin nóng, chỉnh theo thực tế).
- Dữ liệu lưu trong localStorage của trình duyệt → **Export JSON định kỳ để backup** (đổi máy/đổi trình duyệt là mất nếu không backup).

### Asset Library
- Chọn thư mục asset (ngoài repo này, ví dụ `D:\KySuSanCo\assets`) → **🏗 Tạo cấu trúc chuẩn**:
  `01_characters / 02_styles / 03_music / 04_sfx / 05_branding / 06_thumbnails`
- Metadata lưu vào `catalog.json` ngay trong thư mục asset (đi kèm asset, không phụ thuộc trình duyệt).
- Quy tắc chống trôi nhân vật: mọi lần generate đều đính kèm đúng **ảnh REF gốc**, không dùng ảnh lấy từ video đã tạo.

## Nguyên tắc hệ thống

- Giọng đọc là giọng thật. Kịch bản là chất xám thật. Tool chỉ tăng tốc phần cơ khí.
- Không build tool sản xuất hàng loạt end-to-end (rủi ro chính sách "inauthentic content" của YouTube).
- Chỉ build tool mới sau khi đã làm thủ công ≥ 3 lần và thấy đau thật.

## Roadmap tool (theo độ ưu tiên)

- [x] Script → Prompts
- [x] Production Tracker (#1)
- [x] Asset Library (#3)
- [x] Milestone Tracker (#4)
- [x] Trend Watcher (#8)
- [x] Retention × Script Analyzer (#5)
- [x] Teleprompter + Take Manager (#6)
- [ ] Batch Asset Runner (#2) — gọi Gemini API chạy list prompt tự động, lưu file theo naming convention
