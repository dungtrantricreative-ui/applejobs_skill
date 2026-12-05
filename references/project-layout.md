# Project layout — một dự án một thư mục

Mọi output của skill nằm trong `projects/<slug>/`. Không bao giờ viết `index.html`, scene, media thô hay file render vào root workspace. Mục tiêu: xóa sạch một dự án bằng một lệnh, giữ source nhẹ, và biết chắc thư mục nào tốn dung lượng.

## Cấu trúc chuẩn

```text
projects/<slug>/
├── project.json            # manifest: mode, fps, size, seed, versions, status
├── BRIEF.md                # yêu cầu gốc, giả định, các quyết định đã được duyệt
├── art-direction.md        # art-direction card + MOTION spec + brand intake (nếu có)
├── scene-plan.json         # storyboard theo references/scene-plan.schema.json
├── cues.json               # timing từ SRT (có thể tạo lại từ file gốc)
├── attribution.md          # nguồn asset, license, credit
├── VERIFY.md               # bằng chứng render/frame/probe, vấn đề còn lại
├── src/                    # index.html, JS/TS, scene Manim, file dựng dự án
├── assets/
│   ├── voice/              # voiceover, TTS lines.json, timestamps (nặng)
│   ├── music/              # nhạc nền (nặng)
│   ├── sfx/                # hiệu ứng (nhẹ)
│   ├── models/             # .glb/.gltf/.fbx/.blend (rất nặng)
│   ├── textures/           # PBR maps, ảnh (nặng)
│   ├── fonts/              # woff2/ttf local
│   └── images/             # reference, poster, logo chính chủ
├── frames/                 # still QC, có thể xóa bất kỳ lúc nào
├── review/                 # contact sheet, ghi chú P0/P1, evidence
├── renders/
│   ├── drafts/
│   ├── final/
│   └── archives/           # bản cũ thay vì đè lên bản cuối
└── cache/                  # temp, preprocessed, simulation cache — xóa được
```

## Quy ước

- `<slug>`: `^[a-z0-9]+(?:-[a-z0-9]+)*$`. `scripts/new_project.py` từ chối đè lên project đã tồn tại.
- `assets/` là nơi **duy nhất** chứa asset. Code trong `src/` chỉ dùng đường dẫn tương đối `../assets/...` hoặc asset path đã đăng ký trong manifest. Không trải asset khắp workspace.
- Ba vùng có thể xóa mà không mất source: `frames/`, `cache/`, `renders/drafts/`. `renders/archives/` chỉ xóa sau khi bản final đã được verify.
- `attribution.md`: ghi rõ tên asset, tác giả, URL, license, và trạng thái (`CC0` / `CC-BY` / `do not redistribute`). Không được tự bịa logo, số liệu hay screenshot.
- `project.json` lưu `seed`, `engineVersion`, `fps`, `width`, `height`, `durationSeconds`. Frame verify phải dùng lại đúng giá trị này.

## Dọn dung lượng

```bash
python3 scripts/clean_project.py <slug> --cache-only --dry-run
python3 scripts/clean_project.py <slug> --cache-only
python3 scripts/clean_project.py <slug> --all-final-outputs   # chỉ khi đã chốt/hết nhu cầu
rm -rf projects/<slug>                                        # xóa cả dự án
```

`clean_project.py` từ chối path nằm ngoài `projects/`, không bao giờ xóa `assets/` hay `.git/`. Với HyperFrames, không xóa `.hyperframes/` (chứa lịch sử). Với Blender, pack image vào `.blend` trước khi xóa thư mục download tạm.

## Git

Template `.gitignore` trong mỗi project bỏ qua `assets/voice/`, `assets/music/`, `assets/models/`, `assets/textures/`, `frames/`, `cache/`, `renders/`. Source (`src/`, plan, manifest, attribution, VERIFY) vẫn được track. Nếu muốn commit asset, remove dòng tương ứng trong `.gitignore` của project那只.

## Batch / nhiều phiên bản

- Mỗi lần thử lớn tạo slug mới (`my-film`, `my-film-v2`) thay vì ghi đè.
- Batch render từ CSV/JSON dùng chung một project, output `renders/final/<record-id>.mp4`, kèm `renders/manifest.json` (status, output, error, thời gian). dedupe record trùng props.
- Không lưu trữ cache global của dự án này sang dự án khác trừ font đã pin version.

Nguồn cấu trúc: herk-edit-kit (`video-projects/<slug>/`, raw preservation, gitignore), motionmaxxing (`film/` + `look/` + `NOTE.md`), claude-animation-skills (`.work/<name>/` disposable), hyperframes conventions (snapshot history).
