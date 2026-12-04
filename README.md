# AppleJobs — Deterministic 3D & 2D Motion Graphics Video Skill

Skill biến **kịch bản, file thu âm (voiceover) và tệp SRT dùng làm mốc thời gian** thành video **3D (Three.js)** hoặc **2D Motion Graphics / Kinetic Typography / Infographic (HTML + SVG + Canvas 2D)** chạy tất định trên **HyperFrames**, đồng bộ từng khung hình. Nội dung SRT không tự động được burn-in thành phụ đề.

Điểm cốt lõi là **Cổng Kiểm Duyệt Kịch Bản và Art Direction**: chuyển lời thoại thành hành động nhìn thấy được, rồi chọn cỡ/góc máy, bố cục, ống kính, ánh sáng-bóng tối và nhịp theo ý nghĩa cảnh. Các quy tắc cinematic là công cụ lựa chọn, không phải công thức bắt buộc. Không mặc định neon/tím cho 2D, cũng không mặc định vài vật thể với camera orbit cho 3D.

**Mã nguồn ví dụ và thư viện nền đều có trong repo**, không chỉ là link ngoài: [`examples/2d-motion-source`](./examples/2d-motion-source) có project Canvas 2D; [`examples/3d-scene-source`](./examples/3d-scene-source) có scene Three.js nhiều lớp, tương thích `hf-seek`; [`vendor/threejs`](./vendor/threejs/README.md) chứa runtime Three.js 0.177.0 và nhóm addon được chọn; [`vendor/hyperframes`](./vendor/hyperframes/README.md) chứa runtime HyperFrames 0.10.11 cùng adapter/source và tài liệu liên quan. Xem [`vendor/README.md`](./vendor/README.md) để biết phạm vi offline và license.

---

## Cấu trúc thư mục

```text
applejobs/
├── SKILL.md                                 # Quy trình đa chế độ (3D / 2D / Infographic / Mixed)
├── README.md                                # Tài liệu GitHub & mẫu prompt cho người dùng
├── references/
│   ├── cinematic-script-guide.md            # Bộ quy tắc viết kịch bản 3D điện ảnh (10 trụ cột)
│   ├── cinematic-scene-writing-playbook.md  # Chuyển script thành cảnh: camera, bố cục, lens, ánh sáng/bóng
│   ├── 2d-motion-script-guide.md            # Bộ quy tắc viết kịch bản 2D Motion Graphics & Infographic
│   ├── high-craft-threejs-patterns.md       # Mẫu kỹ thuật Three.js (PMREM, Exploded View, 3s beat)
│   ├── 2d-motion-patterns.md                # Mẫu kỹ thuật 2D (Spring Physics, Stagger, SVG Draw, Charts)
│   ├── design-quality-guide.md               # Art direction 2D và checklist tránh cliché AI
│   ├── 3d-scene-choreography.md              # Dàn cảnh nhiều lớp, quan hệ vật thể và camera path 3D
│   └── scene-plan.schema.json               # Schema storyboard mở rộng, không áp quota thời lượng shot
├── vendor/
│   ├── hyperframes/                           # Runtime + adapter seek/Three.js và docs chọn lọc
│   └── threejs/                               # Runtime Three.js local + một số addon cần dùng
└── scripts/
    ├── srt_to_cues.py                       # Tách SRT thành cues.json đồng bộ nhịp
    ├── validate_plan.py                     # Kiểm tra JSON storyboard & cảnh báo nhịp không bắt buộc
    └── audit_motion_design.py               # Kiểm tra palette, tương phản, mục đích beat/camera

examples/
├── 2d-motion-source/                         # Canvas 2D, artwork-only preview và manifest art direction
├── 3d-scene-source/                          # Three.js: nhiều cụm vật thể và 4 shot khác nhau
└── scripts/render-example.mjs                # Render deterministic source thành MP4
```

### Chạy source ví dụ

Cần Node.js, Chromium và FFmpeg. Tại repo root:

```bash
npm --prefix examples install
npm --prefix examples run preview -- 2d-motion-source --host 127.0.0.1
npm --prefix examples run render -- --example=2d-motion-source --duration=12 --fps=30 --out=./examples/2d-motion-source/output.mp4
```

Đổi `--example=3d-scene-source` để xem/render mẫu Three.js. Preview chỉ hiển thị artwork, không có brand/chapter/title overlay, subtitle, scrubber hay thanh điều khiển. `three` được cài từ `vendor/threejs` nên không cần tải thư viện này từ npm; tuy vậy Vite, Playwright, Chromium và FFmpeg vẫn phải được cài/sẵn cache trước nếu máy hoàn toàn offline. Runtime HyperFrames và adapter `hf-seek` có trong repo để tham khảo/tích hợp, nhưng CLI, Studio và toàn bộ engine/dependency của HyperFrames không nằm trong snapshot gọn này.

---

## Hướng dẫn viết mô tả hình ảnh cho người dùng

### 1. Nếu bạn làm video 3D (`3d` mode)
Đọc [`references/cinematic-scene-writing-playbook.md`](./references/cinematic-scene-writing-playbook.md), [`references/cinematic-script-guide.md`](./references/cinematic-script-guide.md), [`references/3d-scene-choreography.md`](./references/3d-scene-choreography.md) và [`references/high-craft-threejs-patterns.md`](./references/high-craft-threejs-patterns.md).
- Xây dựng nhóm vật thể có vai trò và tương tác khi chúng giúp kể chuyện; không thêm mesh chỉ để đạt quota.
- Đạo diễn camera để reveal, follow, compare hoặc reframe; không lấy orbit loop làm mặc định. Camera tĩnh vẫn có thể hợp lý.
- Dùng mốc khoảng 3 giây để chẩn đoán nhịp khi phù hợp, không bắt buộc đổi shot hay animate theo chu kỳ.
- Chọn phong cách theo chủ đề và chất liệu, không mặc định studio neon hoặc một preset điện ảnh chung.

**Mẫu Prompt viết kịch bản 3D:**
> *"Hãy đọc `references/cinematic-scene-writing-playbook.md`, `references/cinematic-script-guide.md` và `references/3d-scene-choreography.md`. Dựa vào lời thoại/SRT, chuyển mỗi ý thành hành động/hệ quả nhìn thấy được; viết shot mô tả cỡ và góc máy, vị trí/đường đi camera, bố cục và điểm nhìn, phối cảnh/lens khi hữu ích, nguồn/hướng/chất lượng ánh sáng, bóng và tương phản, blocking vật thể cùng nhịp đầu–hành động–kết quả. Giải thích lựa chọn bằng mục đích kể chuyện; các quy tắc 1/3, cân xứng, low/high-key và camera move là tùy chọn, không phải quota. Chọn số lượng shot/vật thể theo câu chuyện; không mặc định orbit, neon/tím hoặc title/subtitle overlay."*

---

### 2. Nếu bạn làm video 2D Motion Graphics / Kinetic Typography / Infographic (`2d-motion` / `infographic` mode)
Đọc hoặc gửi [`references/cinematic-scene-writing-playbook.md`](./references/cinematic-scene-writing-playbook.md) và [`references/2d-motion-script-guide.md`](./references/2d-motion-script-guide.md) cho AI.
- **Staging có phân cấp:** Giữ điểm chú ý rõ; chồng lớp hoặc chuyển tiếp theo quan hệ nội dung, không buộc phải làm mờ/đẩy hết khối cũ ở mỗi beat.
- **Motion có nhiệm vụ:** Chọn easing, Spring, stagger, SVG path, chart hoặc parallax khi chúng giúp hiểu nội dung; không dùng chúng như bộ preset chung.
- **Art direction riêng:** Nêu luận điểm hình ảnh, chất liệu, palette và lý do. Tím/neon/gradient không bị cấm nhưng không được chọn theo quán tính; quy tắc 60–30–10 chỉ là gợi ý.

**Mẫu Prompt viết kịch bản 2D Motion Graphics:**
> *"Hãy đọc `references/cinematic-scene-writing-playbook.md`, `references/2d-motion-script-guide.md` và `references/design-quality-guide.md`. Dựa vào lời thoại/SRT, chuyển ý thành hình ảnh có chủ thể, hành động và kết quả rõ; mô tả phân cấp bố cục, lớp hình, hướng/chất lượng sáng và bóng, cách xuất hiện/chuyển động của typography hoặc infographic khi cần. Đề xuất 2 hướng Art Direction không mặc định neon/tím; nêu lý do cho palette và motion. Chọn nhịp theo nội dung, giữ đủ thời gian đọc, không dùng hiệu ứng trang trí hoặc chép lời thành phụ đề."*

---

## Nguyên tắc chung (áp dụng cho cả 2D & 3D)
1. **Nhịp có ý nghĩa:** Kiểm tra sự phát triển thị giác trong các khoảng khoảng `3,0 giây` khi câu chuyện cần; không bắt buộc cut/zoom/animate đúng nhịp cố định, và hold có chủ đích vẫn hợp lệ.
2. **Không tự động thêm phụ đề lời thoại:** Dùng SRT/`cues.json` để đồng bộ nhịp, không chép nguyên lời thoại thành subtitle overlay. Chữ tiêu đề, nhãn sơ đồ và callout ngắn là typography được thiết kế riêng; chỉ thêm phụ đề burn-in khi người dùng yêu cầu rõ.
3. **Khung hình sạch:** Không tự thêm logo/watermark, title card trang trí, số chương/shot, nhãn trang, progress bar, scrubber hoặc giao diện player; chỉ giữ chữ/hình thật sự kể chuyện.
4. **Đồng bộ khung hình tuyệt đối:** Render 24fps hoặc 30fps, không dùng `requestAnimationFrame`, `Math.random()`, hay CSS `transition` để đảm bảo tua ngẫu nhiên chuẩn từng frame.
