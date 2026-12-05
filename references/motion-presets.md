# Motion presets — số cụ thể thay cho tính từ

Dùng làm điểm khởi đầu. Mọi giá trị phải được ghi vào `art-direction.md`; không inline màu/easing/spring rải rác trong code.

## Easing

| Vai trò | Curve | Duration @30fps |
|---|---|---|
| Entrance / landing | `cubic-bezier(0.16, 1, 0.3, 1)` (easeOutExpo) | 300–500ms (10–15f) |
| Move trên màn hình | `cubic-bezier(0.65, 0, 0.35, 1)` | 300–400ms |
| Exit | `cubic-bezier(0.7, 0, 0.84, 0)` | 200–300ms, ngắn hơn entrance 40–50% |
| Playful (có lý do) | `cubic-bezier(0.34, 1.56, 0.64, 1)` | overshoot ≤2% thông thường |
| Loop / progress | `linear` | — |

Spring (Remotion): bouncy `{damping:12, stiffness:100}`, snappy `{damping:25, stiffness:180}`, buttery `{damping:50, stiffness:50}`, heavy `{damping:30, stiffness:80, mass:3}`. Biến thể theme: `snappy {14,160,0.6}`, `smooth {20,90,1}`, `bouncy {11,170,0.7}`. Damping ratio: 1.0 none, 0.7–0.85 premium, 0.4–0.6 playful, <0.3 cartoon. Position/size được bounce; opacity/color thì không.

Ease đo được từ motionmaxxing (dùng khi cần "look" có nhịp thật): `softLand = expoOut(3.41)` 12f; `snapSettle` 11f (54% quãng đường trong 10% thời gian); `glide = powerOut(1.7)` 10f; `whip = powerOut(2.52)` 7f; `accelExit = powerIn(2.6)` 13f; `crashOut = powerIn(3.97)` 17f; `popOver` peak 1.08 ở t≈0.72; overshoot trung vị 8.8% của quãng đường, peak sau 35% duration. Một film chỉ một cú visible spring đáng chú ý.

## Stagger & timing

- chars 20–40ms, words 40–70ms, lines 60–100ms, list 40–80ms, dense grid 20–40ms.
- Tổng reveal ≤600–800ms. Bắt đầu element kế khi element trước xong 30–50%. Gap không đều (`3,2,2,2...`) tự nhiên hơn đều.
- Read-time: `0.5s + 0.3s/word`; dòng cuối ≥2s. Micro 100–200ms; UI 200–400ms; hero 400–800ms; camera 800–2000ms.
- Anticipation 60–120ms; follow-through 40–80ms. Element đã landing phải đứng yên.
- Không element nào đi quá 1/3 khung hình mà không có keyframe trung gian; với ≥3 element, ≤1/3 đang active motion.
- 1/3 rule dạng hai: power point ở 33%/67%; 1920×1080 → 640/1280 và 360/720. Grid 12 col (margin 100, gutter 24), baseline 8px.
- Parallax: background 0.1–0.3×, mid 0.5–0.7×, foreground 1.0–1.5×. Một camera move mỗi beat; không chồng push+pan+rotate.

## Safe area & kích thước chữ

- 16:9: 5% hai bên; 9:16: top 12–14%, bottom 18–20%, sides 6%; 1:1: 6–8%; 4:5: sides 6%, top/bottom 8%.
- 1080×1920: band dùng y=288–1248, x=120–888; thu hẹp còn 780 below y=840 (action rail); title ×1.35; shot 1–2s; frame 0 không đen.
- Chữ: headline 7–11% H (9% điển hình), supporting 5–7%, hero number 22–29% H, wordmark 0.22–0.38 W. Remotion: headline ≥84px @1080 wide, supporting ≥44px.
- Dọc: restack layout thay vì crop bản 16:9.

## Beat math (không drift)

`frames_per_beat = 60/BPM*fps`. Cắt tại `Math.round(i * frames_per_beat)` — **làm tròn chỉ số beat tích lũy**, không cộng dồn từng bước (128 BPM @30fps trôi 2 frame sau 32 beat). 120 BPM @30fps = 15f/beat; eighth = 7.5f; bar = 60f. Cắt theo phrase: calm 16 beat, moderate 8, energetic 4, climax 1–2. Lớn nhất rơi đúng drop. J-cut audio lead 4–12f; L-cut trailing 12–24f.

## Chuyển cảnh có nguyên nhân

Hard cut là mặc định (~90% trong scene); tối đa ~1/3 seam giữa các beat là hard cut. Match cut: cùng shape/position/motion vector, sai số 1–2 frame. Cắt tại frame nhanh nhất của chuyển động, khớp hướng và vận tốc. Không crossfade hai world khác nhau. Zoom-through button: track 0.6s + scale 8%→250% trong 0.35s; color flood ~0.4s; whip 0.13–0.3s; iris 0.15s; dip cut darken 40% trong 3 frame. Một film dùng 3–5 loại chuyển tiếp.

## Cinematic polish (khi brief cần)

Shutter 180° + 8 subframes cho final (4 cho draft); grain 0.03 (SVG feTurbulence baseFrequency 0.9, octaves 2, opacity 0.05); DOF aperture 0.0015 / maxblur 0.006; bloom strength 0.03–0.08, threshold 3 cho hero 3D; tone mapping `neutral` khi brand color quan trọng (AgX làm desaturate). Không chồng shutter blur lên smear đã author. Một film một blur grammar.

Nguồn: iart-ai/motion-design-skills (easing/stagger/composition/color), hyperframes `motion.md`/`spec.md`, motionmaxxing `motion.md` + `runtime/motion.js`, charlie947, haidrrrry `theme.ts`, Remotion official skills.
