# Manim mode (math / science / graph)

Mặc định **ManimCE**, không phải ManimGL. Không trộn cú pháp. Giữ engine/version của project có sẵn; migration là quyết định riêng.

## Gate môi trường (trước khi code)

```bash
python --version
python -m manim --version
python -m manim checkhealth        # fail nếu executable là manimgl/manimlib
```

CE 0.22.x / Python 3.11+. Cài đặt cô lập: `uv sync --python 3.13 --extra typst` hoặc `uv pip install "manim>=0.22,<0.23"`. Backend toán: LaTeX/MathTex mặc định; Typst/MathTypst thay thế (`manim[typst]`) khi không cài LaTeX — cú pháp Typst khác TeX (`frac(n,d)`, không `\frac`). Không tự đổi plain text thay công thức đã yêu cầu; nếu fallback, báo rõ.

CE vs GL (đừng trộn): CE `Create` / `Tex,MathTex` / `TransformMatchingTex` / `set_camera_orientation` / `next_section` / `add_subcaption`; GL `ShowCreation` / `TexText,Tex` / `TransformMatchingStrings` / `self.frame` / presenter `-p`. CE `-p` = play, GL `-p` = presenter.

## Frame-first, không tin render thành công

```bash
manim -ql scene.py MyScene            # preview thấp
manim -sql scene.py MyScene           # 1 PNG cuối, không encode video
manim -sql scene.py MyScene -n 0,3    # frame sau animation index 3 (MID)
ffmpeg -i "$VIDEO" -vf "select=eq(n\,30)" -vframes 1 layout.png
manim -qh scene.py MyScene --renderer=cairo --format=mp4 --disable_caching
```

Cairo là default headless. Soi opening/mid/end + transition midpoint ở **display width**. Kiểm tra: công thức đúng, glyph không vỡ, label không chồng, không vượt 0.8-unit safe margin, số đúng. Retry tối đa **3 lần** mỗi scene: đọc log → sửa tại chỗ → giữ nguyên class name. Timeout 180s/scene. `python -m manim render` (không dùng flag cũ `--write_to_movie`, `-g`, `--flush_cache`).

## Cấu trúc scene

- Mỗi clip = một class `Scene1_Introduction`, `Scene2_DerivePDE` → re-render chọn lọc + chapter.
- Config đặt **trước** `super().__init__()`: `config.pixel_width/height`, `config.frame_width/height`, `config.frame_rate`. 16:9 → 854×480, frame 16×9, 15fps; 9:16 → 480×854, frame 9×16; 1:1 → 480×480.
- Raw string `r"..."`, `{{ }}` để giữ identity khi morph, `TransformMatchingTex` / `TransformMatchingShapes`. `Transform(a,b)` giữ **a** là object sống; muốn swap dùng `ReplacementTransform`. Không hai `.animate` trên cùng object trong một `play()`.
- Graph: **một** `ValueTracker` làm nguồn sự thật + `always_redraw` + `ax.c2p()` + `clear_updaters()`; dùng `linear` cho physical time. `Sector(outer_radius=...)` sai (thuộc `AnnularSector`). Progress bar rebuild bằng helper, không animate `.width`.
- Layout: `next_to/arrange/VGroup/c2p`, không đoán tọa độ. Pango/AAT-kerning Apple font có thể lỗi: dùng GPOS hoặc Monaco. `Text` cho prose đôi khi spacing lạ → ưu tiên `Tex`.

## Narrated pipeline (voice là clock)

1. `assets/voice/narration.txt` — mỗi dòng một câu spoken.
2. TTS Kokoro local (af_heart mặc định) → `voiceover.mp3` + `lines.json` với `duration_s` đo bằng ffprobe. Kiểm tra số clip == số dòng. Đọc `timestamps.json` **trước khi viết code**.
3. Mỗi dòng = đúng một `self.add_subcaption(text, duration=duration_s)` — cùng text, cùng thứ tự. Không burn subtitle thành mobject. Mọi `play()` có `run_time=` explicit; kết thúc `self.wait(max(0, dur - used))`.
4. Lint subtitle (simulate timeline) trước render. Render từng scene → stitch:
   ```bash
   ffmpeg -y -f concat -safe 0 -i concat.txt \
     -c:v libx264 -preset fast -crf 23 -pix_fmt yuv420p -movflags +faststart out.mp4
   ```
   Stream-copy chỉ khi mọi scene cùng codec params. Mux audio rồi ffprobe WxH/fps/duration.
5. Viewer: bấm `T` tại timestamp → ghi `[0:07] Scene: issue` → `ffmpeg -ss 7 -vframes 1` → Read frame → sửa đúng scene → lint → render lại scene đó → re-mux. `report.json` ghi `"visual_review": "not performed"` cho đến khi thật sự nhìn ảnh.

## Silent / auto-split

`story.json`: 1–6 scene, 5–15s/scene, `continuity_out(N) == continuity_in(N+1)`, reading pause `self.wait(max(2, words/3))`, `shared.py` chứa palette + helper dùng chung (mỗi scene import, không copy), outline phải được duyệt **trước** khi code. `self.next_section()` chỉ đặt tên beat, không tự tách file (cần `--save_sections`).

## Anti-pattern nhanh

`from manimlib import *` trong CE · `ShowCreation` · `run_time=0` · TeX không raw · animate object chưa add / sau FadeOut · f-string thiếu dấu cách · hardcoded width nhỏ hơn text · màu hex rời palette · image resampling mode cũ · `paragraph_config["color"]` cho Code (0.21+) · `TypstMath` (đúng là `MathTypst`) · tin last-frame PNG là đủ · wall-clock trong `construct()`.

Nguồn: iart-ai/manim-skills, Yusuke710/manim-skill, awesome-skills/manim-skill, bassimeledath/manimate, ManimCommunity/manim, 3b1b/manim.
