# Style recipes — biến tên phong cách thành spec tham số

Mỗi style là một **bộ số + luật**, không phải prompt chung chung. Chọn style khi brief yêu cầu rõ; nếu không, art-direction card được ưu tiên. Không copy nhân vật/artwork/logo của bất kỳ studio nào.

## Low-poly / PS1-N64

Render 360×640 rồi upscale 3× nearest-neighbor. Vertex hơi lệch + dither trong shader; texture code 16–64px. Wide lens đặt gần subject. Caption nhỏ màu vàng, viền đen mỏng, ~2/3 chiều cao. Hợp story hơi buồn/lạ. Check contact sheet ở đúng 3×.

## Voxel / Minecraft-like

~165 block rơi theo thứ tự foundation→walls→roof→last block, có bounce nhẹ. Mọi texture vẽ bằng canvas 16×16 nearest-neighbor. Line 1 ở 0.3s fade 2.6s; line 2 slam cùng chimney ở 2.7s; caption <17 / <9 ký tự. Không dùng asset Mojang.

## 3D cartoon ("what if" style)

Human poseable dựng từ joint (pelvis→spine→chest→neck→head, 2 arms ×3, 2 legs ×3), prop code (sword/bow/bullet flatten/arrow/sparks), texture canvas. Sky studio xanh, DOF + bloom nhẹ + grain, slow-mo impact + camera shake, caption 1–3 words. FOV ~34. C dip-to-black duy nhất tại cú "But". Không copy character.

## 3D map / route

Props: `{destination, minutes, distance, unit, places[], accent, seed}`. Thành phố trắng, park/sông, route vẽ trong khi camera follow, pin đỏ bounce, ETA countdown → "Arrived". Tốc độ đi bộ ~12 min/km, xe đạp ~4, xe hơi ~2. Waypoint bội của 4, x −36..36, z −88..24 (bắc = −z). Camera cuối `(3,0,-27)`.

## Exploded / breakdown

Đúng 6 nhãn `["Name", "note"]` (≤16 / ~22 ký tự), accent `#F08A5D`, dark studio, cột nhãn bên phải. Snapshot ở t=1.0 (assembled) và 3.8 (exploded).

## Line art / minimal (dan koe-like)

Trắng/đen thuần, nét hairline, một chấm trắng đặc, một dòng lowercase có dấu chấm. `light` đảo thành black-on-white. Depth 6–10 → 256 tips ~4s, ±0.25s mỗi level. Không gradient.

## Stick figure

Ink `#221c22`, đầu trắng to, world saturated, camera drift liên tục, whip transition. 110–120 words / 38–40s, 10–12 shot 2–4s. Caption 1–2 lowercase words, Poppins Bold + outline đen, không dấu câu, y≈1250–1420, safe x 100–980 / y 220–1500. SFX gain ~0.38 dưới VO. Kokoro `am_michael 1.12`, GAP 0.12s.

## Flat vector space (Kurzgesagt-like)

Gradient `#140c3f → #0c0830`; crescent tối bên trái + **một** hướng sáng; halo mờ; pill bo tròn Poppins 600; caption trắng thấp. Số liệu có nguồn: Earth→Moon 406,700km, 7 đường kính hành tinh = 380,010km. Không copy artwork.

## Graph / number reveal

Một line chart tối giản, một số đếm theo đầu mũi tên, không callout/chip/marketing word. >12 label thì hiện cách label. Count = value dưới tip × `final/lastValue`. `fontVariantNumeric: tabular-nums`.

## Wrapped / data story

5–7 scene: intro → big number → top-X → persona → percentile → heatmap → share card. Data là props, không hardcode. Crescendo: số nhỏ trước, hero cuối. Share frame thiết kế đầu tiên và đứng **yên ≥2s**. 1080×1920, key content trong 80% giữa. Batch: bundle một lần, render nhiều record, filename ổn định, manifest trạng thái.

## Vox explainer

Palette mẫu: red `#B8312A`, cream `#F1E6D0`, paper `#FBF7EE`, navy `#14213D`, yellow `#F2C230`. On twos (giữ mỗi pose 2 frame @24fps), 8–14 shot, một câu/shot, shot cuối ≤5 words. Sáu loại shot: kinetic statement, paper card, before/after, label call-out, counter, grid.

## Reels / Shorts

1080×1920; hook trong 3s, frame đầu có nghĩa; captions ~65–70% chiều cao, y≈360–1420, tránh 120px phải; narration bắt đầu trong 0.1s; shot trung bình 1.1–1.4s, không shot >2.8s. B-roll ưu tiên: footage thật > screen recording thật > UI mock > AI video > crop highlight. Ảnh tĩnh/Ken Burns **không** tính là B-roll.

Nguồn: artemnovitckii/claude-animation-skills, charlie947/motion-graphics-skills, iart-ai/explainer-video-skills, herk-edit-kit EDITING-PLAYBOOK, hyperframes types/vertical.
