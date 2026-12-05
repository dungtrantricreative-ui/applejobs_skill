# Audio, beat sync & captions

## Nguyên tắc cốt lõi

- SRT/`cues.json` là **mốc thời gian**, không phải lớp phụ đề mặc định. `scene-plan.json.showCaptions` mặc định `false`. Chỉ burn-in khi user yêu cầu rõ.
- Một mảng timing duy nhất điều khiển cả cut lẫn caption → không thể lệch nhau. Beat/caption/VO cue phải được bake thành props/timing array trước render; không phân tích audio lúc render.
- Nhịp: `frame = t*fps`, làm tròn chỉ số beat tích lũy (`scripts/beat_grid.py`). VO ~2.3 words/s cho explainer (140 wpm), 2.5 words/s cho TTS Kokoro, 4.0–4.7 words/s cho Reels có cắt nhanh.
- Ưu tiên voice là clock nếu có voiceover; music là clock nếu chỉ có nhạc. Text lands on anchor word.

## TTS local (Kokoro) khi chưa có voice

`SESSION/PROJECT/assets/voice/`: `narration.txt` (mỗi dòng một câu, chỉ spoken text), `lines.json`, `voiceover.mp3`. Dùng tool có sẵn của môi trường (`tts-generate.py` nếu có) hoặc Kokoro-82M trực tiếp. Giọng mẫu: `af_heart`, `af_nova`, `am_adam`, `am_michael`, `bf_emma`, `bm_george`. Speed: 0.7–0.8 tutorial, 1.0 mặc định, 1.1–1.2 intro. Cache key = hash(model, text, voice, speed). Trim silence threshold 0.01, pad 0.02s đầu / 0.05s cuối; GAP ~0.12s giữa các line, +0.12 sau hook/câu hỏi.

**Đo, đừng đoán**: `ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 <clip>`. Ghi `duration_s` exact vào `lines.json`; dùng làm `run_time=` (Manim) hoặc `data-duration` (web). Concat bằng `apad,atrim=duration=<measured>,asetpts=PTS-STARTPTS` rồi một lần `concat=n=...:v=0:a=1` để tránh encoder padding.

## Caption thiết kế (không phải transcript)

- Karaoke là baseline: 1–3 words/chunk (2–4 energy cao, 4–6 calm), một group tại một thời điểm. Appear 2 frame **trước** word; hard swap; hard kill `tl.set(opacity:0, visibility:'hidden')` tại `group.end` + self-lint bằng `tl.seek(g.end+0.01)`.
- Chữ xuất hiện 0.1–0.3s sau start (0s trông như có sẵn). Không che miệng/cằm. Không white-on-light. Chỉ fade group **hoặc** word, không cả hai.
- `fitTextFontSize()`: maxWidth 1600 landscape / 900 portrait, base 78, min 42. Caption dọc: đáy cách ≤672px từ bottom; critical text trong y≈360–1420, tránh 120px bên phải.
- Một treatment cho cả reel; đổi style sau 2–4 group nếu cần. Accent word dùng cho 5–20% chunk, không liên tiếp.
- Tách chữ an toàn: `aria-label` trên container, `aria-hidden="true"` trên fragment; tách sau `document.fonts.ready`.

## Audio-reactive đúng cách

Không bao giờ dựng EQ bar / spectrum / waveform làm visual. Audio chỉ cho timing + intensity; nội dung cho hình.

1. Pre-extract band energy ở build time: `extract-audio-data.py audio.mp3 --fps 30 --bands 8` → `AUDIO_DATA.frames[f]`. Không callback chạy theo thời gian thực.
2. Hoặc gom theo group: lấy peak bass (`bands[0..1]`) và treble (`bands[6..7]`) trong đoạn, tạo tween tĩnh: `scale = 1 + peakBass*0.06`, glow = `peakTreble*12px`, reset bằng `tl.set` trước khi group kết thúc.
3. Map bass→scale 3–6% (text) / 10–30% (shape), treble→glow. Hit đặt 2–3 frame **trước** visual landing (trông sync hơn là đúng 0ms); reaction 0–45ms sau.

## Mix & master (đo bằng ffprobe/loudnorm, báo cáo là "measured, not heard")

- VO peak −16 đến −12 dBFS; music bed ~0.14–0.3 dưới VO (duck −9dB, attack 80ms, release 300ms); SFX peak-normalize −3 dBFS, hit 3–6dB trên bed.
- Master −14 LUFS, −1 dBTP (một số nguồn dùng −16..−14 LUFS). Clear 8–15dB trong 0.2–0.5s trước cú lớn nhất. Loop bed fade-in 0.4s / fade-out 1.5s; bắt đầu ở bar mạnh, kết thúc ở bar line.
- Trên 15s: cần music + SFX gắn với action nhìn thấy được: click chỉ khi click thật, whoosh khi cut/card nhanh, soft key tick khi chữ hiện, pop khi badge/số, một riser vào payoff. Rotate 2–3 take.
- Không fade chữ nói cuối cùng. Không dùng `ffmpeg concat -c:v copy` giữa các segment low-FPS.

## Kiểm tra

`npx hyperframes audio out.mp4 --json` hoặc ffprobe: codec, sample rate, duration, loudness. Ghi kết quả vào `VERIFY.md` kèm câu "audio was measured, not heard".

Nguồn: iart-ai/motion-design-skills beat-sync-editing, hyperframes `sound.md`/`captions.md`/audio-reactive, herk-edit-kit captions/tts/audio-reactive, Yusuke710 TTS pipeline, claude-remotion-skill design-rules, motionmaxxing sound-sync.
