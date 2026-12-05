# AppleJobs — Deterministic High-Craft Video Skill

Skill biến brief, voiceover, SRT, dữ liệu hoặc footage thành video **chạy tất định, có kiểm tra frame thật** trước khi giao. Hỗ trợ 3D (Three.js/WebGL/WebGPU), 2D motion graphics / kinetic typography / infographic, Manim (toán – khoa học – đồ thị), asset Blender (`.glb`), và dựng theo transcript/Reels. Mọi dự án nằm riêng trong `projects/<slug>/` để dễ quản lý, dọn dung lượng và xóa.

**Điểm khác biệt sau nâng cấp:** có motion spec bằng số, anti-slop ban list, frame-anchored review (start/mid/end + seam + mid-stroke), visual contract cho 3D, audio measured-not-heard, và cấu trúc project-scoped asset rõ ràng. SRT là mốc thời gian, **không tự động burn thành phụ đề**.

---

## Cấu trúc

```text
applejobs_skill/
├── SKILL.md                       # Router + pipeline bắt buộc
├── README.md
├── references/
│   ├── cinematic-script-guide.md, cinematic-scene-writing-playbook.md
│   ├── 3d-scene-choreography.md, high-craft-threejs-patterns.md
│   ├── 2d-motion-patterns.md, 2d-motion-script-guide.md
│   ├── design-quality-guide.md, scene-plan.schema.json      (cũ)
│   ├── project-layout.md                                    (mới)
│   ├── art-direction-and-motion-spec.md                     (mới)
│   ├── motion-presets.md                                    (mới)
│   ├── audio-and-captions.md                                (mới)
│   ├── visual-contract-and-validation.md                    (mới)
│   ├── deterministic-rendering.md                           (mới)
│   ├── threejs-modern-patterns.md                           (mới)
│   ├── manim-mode.md                                        (mới)
│   ├── blender-asset-pipeline.md                            (mới)
│   ├── style-recipes.md                                     (mới)
│   └── sources-and-attribution.md                           (mới)
├── scripts/
│   ├── new_project.py, check_project.py, clean_project.py   (mới)
│   ├── verify_video.py, beat_grid.py                        (mới)
│   └── srt_to_cues.py, validate_plan.py, audit_motion_design.py
├── templates/
│   ├── project/                   # scaffold cho mỗi dự án
│   └── seek-harness.js            # ?t=N render một frame, seeded RNG
├── examples/                      # source mẫu 2D và 3D, đã có
└── vendor/                        # Three.js 0.177.0 + HyperFrames runtime, đã có
```

---

## Bắt đầu nhanh

Đặt `AJ=<đường dẫn tới thư mục applejobs_skill>` và chạy từ workspace root:

```bash
export AJ=/path/to/applejobs_skill
python3 "$AJ/scripts/new_project.py" my-film --mode 3d --root "$PWD"
# điền projects/my-film/BRIEF.md, art-direction.md, assets/, scene-plan.json
python3 "$AJ/scripts/srt_to_cues.py" projects/my-film/assets/voice/input.srt projects/my-film/cues.json
python3 "$AJ/scripts/beat_grid.py" --bpm 120 --fps 30 --duration 15 --out projects/my-film/review/beats.json
python3 "$AJ/scripts/validate_plan.py" projects/my-film/scene-plan.json
python3 "$AJ/scripts/check_project.py" projects/my-film
# render trong projects/my-film/src/, rồi:
python3 "$AJ/scripts/verify_video.py" projects/my-film --frames 0,mid,end --contact-sheet --probe --video renders/final/my-film.mp4
python3 "$AJ/scripts/clean_project.py" my-film --root "$PWD" --cache-only --dry-run
```

Cần Node.js, Chromium (Playwright) và FFmpeg cho render/verify. `three` được cài từ `vendor/threejs` — không cần tải từ npm. Xem `vendor/README.md`: snapshot gọn, không có HyperFrames CLI/Studio.

---

## Mỗi dự án một thư mục

```text
projects/<slug>/
├── project.json, BRIEF.md, art-direction.md, scene-plan.json, cues.json
├── attribution.md, VERIFY.md
├── src/                              # code dựng video
├── assets/{voice,music,sfx,models,textures,fonts,images}/
├── frames/                           # still QC, xóa được
├── review/                           # contact sheet, ghi chú, verify-report.json
├── renders/{drafts,final,archives}/
└── cache/                            # temp, xóa được
```

- Voice, model 3D, texture, font, nhạc **chỉ** nằm trong `assets/`. Code trong `src/` dùng path tương đối.
- Xóa sạch một dự án: `rm -rf projects/<slug>`. Giữ source, chỉ lấy lại dung lượng: `python3 scripts/clean_project.py <slug> --cache-only`.
- `scripts/check_project.py` báo disk usage từng thư mục và cảnh báo thiếu attribution/manifest.
- Template `.gitignore` của project bỏ qua asset nặng, `frames/`, `cache/`, `renders/`; source vẫn commit được.

Chi tiết: `references/project-layout.md`.

---

## Pipeline 7 bước

1. **Route** theo artifact + mode (`SKILL.md` §1). Không tự đổi engine của project có sẵn.
2. **Scaffold** project cô lập (`new_project.py`).
3. **Pre-flight gate**: art-direction card, motion spec số, anti-slop bans, brand intake, nói thẳng nếu brief yếu.
4. **Inputs & plan**: SRT → cues, voice → lines.json đo bằng ffprobe, BPM → beat grid cộng dồn, plan JSON → validate.
5. **Build** với một hàm thuần `poseAt(t)` / `renderAt(t)`; `?t=N` render đúng một frame; không rAF/Date/Math.random/CSS timer; font và asset local.
6. **Verify**: still start/mid/end + mỗi hold + hai bên cut + mid-stroke; mở contact sheet bằng mắt; console/GLSL error = fail; probe file encode; ghi `VERIFY.md`.
7. **Deliver & clean**: final trong `renders/final/`, bản cũ vào archives, dọn `cache/` + `frames/`.

---

## Modes & tài liệu cần đọc

| Mode | Đọc |
|---|---|
| `3d` | `high-craft-threejs-patterns.md`, `threejs-modern-patterns.md`, `3d-scene-choreography.md`, `visual-contract-and-validation.md` |
| `webgpu` | `threejs-modern-patterns.md`, `deterministic-rendering.md` |
| `2d-motion` / `infographic` | `2d-motion-patterns.md`, `2d-motion-script-guide.md`, `art-direction-and-motion-spec.md`, `motion-presets.md` |
| `manim` | `manim-mode.md` (mặc định ManimCE + Cairo) |
| `blender-assets` | `blender-asset-pipeline.md` (tool ngoài, tùy chọn) |
| `edit` / Reels | `audio-and-captions.md`, `style-recipes.md` |

Prompt mẫu và nguyên tắc chung giữ ở phần dưới và trong `SKILL.md`.

---

## Hướng dẫn viết brief

### 3D

Chuyển mỗi ý thoại thành hành động/hệ quả nhìn thấy được. Ghi cỡ & góc máy, vị trí/đường đi camera có mục đích (reveal/follow/compare/reframe), bố cục, lens, nguồn/hướng/chất lượng sáng, bóng và nhịp đầu–hành động–kết quả. Giải thích lựa chọn bằng mục đích kể chuyện. Không quota vật thể, không orbit làm mặc định, không neon/tím tự động.

### 2D / Infographic

Một ý chính mỗi beat, phân cấp rõ, chuyển động có nhiệm vụ (dẫn mắt, nhân-quả, mở lớp thông tin, so sánh). Nêu 2 hướng art direction khác bản chất kèm lý do palette. Đủ thời gian đọc; không chép lời thành phụ đề.

### Audio

Nếu có SRT/voice: đưa file vào `assets/voice/`, để skill parse timing. Nếu có nhạc: đưa BPM để dùng beat grid. Caption chỉ khi yêu cầu rõ.

---

## Nguyên tắc chung

1. Nhịp ~3s là chẩn đoán, không phải quota cut; hold có chủ đích hợp lệ.
2. Không tự burn subtitle lời thoại; SRT là timing input.
3. Khung hình sạch: không logo/watermark, title card trang trí, số shot/chapter, progress bar, scrubber.
4. Đồng bộ tuyệt đối: 24/30fps, `t=frame/fps`, `setPixelRatio(1)`.
5. Không tự tin vào render: phải mở ảnh QC. Lint pass không chứng minh taste.
6. Tool cần API key/credit/GUI/>20phút là tùy chọn, phải hỏi user. Xem `references/sources-and-attribution.md`.

Nguồn trích dẫn đầy đủ 28 repo ở `references/sources-and-attribution.md`. Không bundle code GPL/AGPL; mọi snippet đã viết lại có attribution.
