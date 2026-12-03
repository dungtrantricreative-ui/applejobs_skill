# AppleJobs — Deterministic 3D Motion Graphics & HyperFrames Skill

Skill biến **kịch bản, file thu âm (voiceover) và phụ đề SRT** thành dự án video 3D **Three.js + HyperFrames** tất định (deterministic), chuẩn ánh sáng studio, đồng bộ từng khung hình.

Điểm đặc biệt của skill này là **Cổng Kiểm Duyệt Kịch Bản (Pre-Flight Script Quality Gate)**: nếu kịch bản mô tả hình ảnh đầu vào quá tĩnh, thiếu góc máy hoặc viết theo kiểu phim người đóng (lạm dụng biểu cảm mặt), AI sẽ **nói thẳng**, chỉ ra chỗ yếu và đưa bộ quy tắc điện ảnh + đề xuất viết lại trước khi code 3D.

---

## Cấu trúc thư mục

```text
applejobs/
├── SKILL.md                                 # Quy trình & luật vận hành cho AI
├── README.md                                # Tài liệu giới thiệu GitHub & hướng dẫn viết script
├── references/
│   ├── cinematic-script-guide.md            # Bộ quy tắc hình ảnh điện ảnh 10 trụ cột cho người dùng
│   ├── scene-plan.schema.json               # Schema JSON ép luật 3 giây (beats <= 3.0s)
│   └── high-craft-threejs-patterns.md       # Mẫu kỹ thuật Three.js, PMREM, Exploded View
└── scripts/
    ├── srt_to_cues.py                       # Tách SRT thành cues.json đồng bộ nhịp
    └── validate_plan.py                     # Kiểm tra JSON storyboard & luật 3 giây
```

---

## Cách viết Mô Tả Hình Ảnh chuẩn 3D ngay từ đầu

Trước khi yêu cầu AI tạo video, hãy đọc hoặc gửi file [`references/cinematic-script-guide.md`](./references/cinematic-script-guide.md) cho AI để nó viết Shooting Script đạt chuẩn.

### 5 nguyên tắc vàng bắt buộc:
1. **Luật 3 giây (3-Second Visual Change Rule):** Không giữ nguyên 1 góc máy hay xoay vòng đều quá **3,0 giây**. Mỗi `<= 3s` phải có ít nhất 1 thay đổi (đổi cỡ cảnh, cắt góc máy, tách lớp 3D, đổi ánh sáng hoặc bật chữ động ngắn).
2. **Quy đổi diễn xuất người thành Ẩn dụ 3D:** Không viết *"nhân vật nhướn mày / nhếch mép / thở dài"* nếu không có nhân vật 3D có xương. Hãy viết bằng hành động của **vật thể, ánh sáng và góc máy** (ví dụ: *nắp kính đồng hồ bung lên lộ bánh răng, bảng điểm 10 đập xuống bàn, spotlight tắt tối sầm chỉ rọi 1 vật thể*).
3. **Ghi rõ 6 thông số cho mỗi cú máy:** Cỡ cảnh + Góc máy + Chuyển động Camera + Ống kính (Wide/Tele) + Ánh sáng/Bóng tối + Bố cục.
4. **Không lạm dụng phụ đề dài trên màn hình:** Giữ file `.srt` làm trục đồng bộ nhịp cắt cảnh ngầm (`showCaptions: false`), trên màn hình chỉ hiện 1–4 từ khóa **Kinetic Typography** đắt giá.
5. **Xuất 24fps / 30fps đồng bộ tuyệt đối:** Mọi chuyển động tính bằng hàm thuần `poseAt(timeSeconds)` không dùng `Math.random()` hay `requestAnimationFrame`.

### Mẫu Prompt gửi cho AI để viết Script chuẩn:
> *"Hãy đọc bộ quy tắc trong `references/cinematic-script-guide.md`. Dựa vào file lời thoại/SRT của tôi, hãy viết lại thành Shooting Script 3D Motion Graphics chia từng micro-shot <= 3 giây, ghi rõ cỡ cảnh, góc máy, chuyển động camera, tiêu cự, ánh sáng/bóng đổ, bố cục và ẩn dụ vật thể 3D (không dùng biểu cảm khuôn mặt người)."*
