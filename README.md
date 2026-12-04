# AppleJobs — Deterministic 3D & 2D Motion Graphics Video Skill

Skill biến **kịch bản, file thu âm (voiceover) và phụ đề SRT** thành video **3D (Three.js)** hoặc **2D Motion Graphics / Kinetic Typography / Infographic (HTML + SVG + Canvas 2D)** chạy tất định trên **HyperFrames**, đồng bộ từng khung hình.

Điểm cốt lõi của skill là **Cổng Kiểm Duyệt Kịch Bản (Pre-Flight Script Quality Gate)**: nếu mô tả hình ảnh đầu vào quá tĩnh, thiếu góc máy (3D) hoặc thiếu bố cục/easing/nhịp chữ (2D), AI sẽ **nói thẳng**, chỉ ra chỗ yếu và đưa bộ quy tắc + đề xuất viết lại trước khi code.

---

## Cấu trúc thư mục

```text
applejobs/
├── SKILL.md                                 # Quy trình đa chế độ (3D / 2D / Infographic / Mixed)
├── README.md                                # Tài liệu GitHub & mẫu prompt cho người dùng
├── references/
│   ├── cinematic-script-guide.md            # Bộ quy tắc viết kịch bản 3D điện ảnh (10 trụ cột)
│   ├── 2d-motion-script-guide.md            # Bộ quy tắc viết kịch bản 2D Motion Graphics & Infographic
│   ├── high-craft-threejs-patterns.md       # Mẫu kỹ thuật Three.js (PMREM, Exploded View, 3s beat)
│   ├── 2d-motion-patterns.md                # Mẫu kỹ thuật 2D (Spring Physics, Stagger, SVG Draw, Charts)
│   └── scene-plan.schema.json               # Schema JSON ép luật 3 giây (beats <= 3.0s)
└── scripts/
    ├── srt_to_cues.py                       # Tách SRT thành cues.json đồng bộ nhịp
    └── validate_plan.py                     # Kiểm tra JSON storyboard & luật 3 giây
```

---

## Hai bộ quy chuẩn viết Mô Tả Hình Ảnh cho người dùng

### 1. Nếu bạn làm video 3D (`3d` mode)
Đọc hoặc gửi [`references/cinematic-script-guide.md`](./references/cinematic-script-guide.md) cho AI.
- **Luật 3 giây:** Không giữ 1 góc máy hay xoay vòng đều quá `3,0s`.
- **Quy đổi diễn xuất:** Không viết *"nhân vật nhướn mày / nhếch mép"*; hãy viết bằng góc máy (*Crash Zoom, Whip Pan, Low Angle*), tách lớp vật thể (*Exploded View*), tương phản tỷ lệ và ánh sáng (*Spotlight Isolation*).

**Mẫu Prompt viết kịch bản 3D:**
> *"Hãy đọc `references/cinematic-script-guide.md`. Dựa vào file lời thoại/SRT của tôi, hãy viết Shooting Script 3D chia từng micro-shot <= 3 giây, ghi rõ cỡ cảnh, góc máy, chuyển động camera, ống kính, bố cục 3 lớp, ánh sáng/bóng đổ và ẩn dụ vật thể 3D."*

---

### 2. Nếu bạn làm video 2D Motion Graphics / Kinetic Typography / Infographic (`2d-motion` / `infographic` mode)
Đọc hoặc gửi [`references/2d-motion-script-guide.md`](./references/2d-motion-script-guide.md) cho AI.
- **Một ý mỗi nhịp (Staging):** Không nhồi nhiều khối lên 1 khung hình cùng lúc; làm mờ/đẩy khối cũ trước khi đưa khối mới vào.
- **Vật lý chuyển động (No Linear):** Dùng *Spring Physics*, *Ease In/Out*, *Anticipation* (-4px lấy đà), *Overshoot* (105% → 100%) và *Stagger* lệch 0,08–0,14s giữa các từ/thẻ.
- **Kỹ thuật Vox & Apple Keynote:** Nhãn dạ quang quét trái → phải, zoom tài liệu + highlight, vẽ đường SVG (`stroke-dashoffset`), biểu đồ cột/tròn nhảy số, bảng màu kỷ luật `60–30–10`.

**Mẫu Prompt viết kịch bản 2D Motion Graphics:**
> *"Hãy đọc `references/2d-motion-script-guide.md`. Dựa vào file lời thoại/SRT của tôi, hãy viết Shooting Script 2D Motion Graphics chia từng beat <= 3 giây, ghi rõ bố cục (Staging), bảng màu 60-30-10, hiệu ứng Spring/Anticipation, chữ động Kinetic (tối đa 1–4 từ), và hành động SVG/biểu đồ minh họa."*

---

## Nguyên tắc chung (áp dụng cho cả 2D & 3D)
1. **Luật 3 giây:** Mọi khung hình đều phải có biến đổi thị giác có chủ đích ít nhất sau mỗi `3,0 giây`.
2. **Không hiện phụ đề dài mặc định:** Giữ `showCaptions: false`, dùng `cues.json` làm trục đồng bộ nhịp cắt cảnh và chỉ hiện **1–4 từ khóa Kinetic** đắt giá.
3. **Đồng bộ khung hình tuyệt đối:** Render 24fps hoặc 30fps, không dùng `requestAnimationFrame`, `Math.random()`, hay CSS `transition` để đảm bảo tua ngẫu nhiên chuẩn từng frame.
