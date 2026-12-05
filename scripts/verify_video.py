#!/usr/bin/env python3
"""Extract QC frames, build a contact sheet and probe the encoded artifact."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError((result.stderr or result.stdout).strip() or " ".join(command))
    return result.stdout.strip()


def probe_duration(ffprobe, video):
    text = run([ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(video)])
    return float(text)


def resolve_times(tokens, duration, fps):
    values = []
    for token in tokens:
        if token == "mid":
            value = duration / 2
        elif token == "end":
            value = max(0.0, duration - 1.0 / fps)
        else:
            value = float(token)
        if not 0 <= value <= duration:
            raise ValueError(f"frame time {value:g}s outside duration {duration:g}s")
        values.append(round(value, 4))
    return values


def seek_url(url, t):
    if "{t}" in url:
        return url.replace("{t}", str(t))
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}t={t}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--root", default=".")
    parser.add_argument("--frames", default="0,mid,end")
    parser.add_argument("--video")
    parser.add_argument("--url")
    parser.add_argument("--contact-sheet", action="store_true")
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--ffprobe", default="ffprobe")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    candidate = Path(args.project)
    project = candidate.resolve() if candidate.is_dir() else (root / "projects" / candidate).resolve()
    if not project.is_dir():
        print(f"verify_video: missing project {project}", file=sys.stderr)
        sys.exit(1)
    manifest = {}
    if (project / "project.json").is_file():
        with open(project / "project.json", encoding="utf-8") as handle:
            manifest = json.load(handle)
    fps = int(manifest.get("fps", 30))
    duration = float(manifest.get("durationSeconds", 0))

    if args.video and not Path(args.video).is_absolute():
        video = project / args.video
    else:
        video = Path(args.video) if args.video else None
    if video and not video.is_file():
        print(f"verify_video: missing video {video}", file=sys.stderr)
        sys.exit(1)

    if video:
        if shutil.which(args.ffprobe) is None:
            print("verify_video: ffprobe not found on PATH", file=sys.stderr)
            sys.exit(2)
        duration = probe_duration(args.ffprobe, video)
    elif not args.url:
        print("verify_video: provide --video <file> or --url <seek harness URL>", file=sys.stderr)
        sys.exit(1)
    if duration <= 0:
        print("verify_video: unknown duration; set durationSeconds in project.json", file=sys.stderr)
        sys.exit(1)

    try:
        times = resolve_times([token.strip() for token in args.frames.split(",")], duration, fps)
    except ValueError as exc:
        print(f"verify_video: {exc}", file=sys.stderr)
        sys.exit(1)

    frames_dir = project / "frames"
    review_dir = project / "review"
    frames_dir.mkdir(parents=True, exist_ok=True)
    review_dir.mkdir(parents=True, exist_ok=True)

    captured = []
    if video:
        if shutil.which(args.ffmpeg) is None:
            print("verify_video: ffmpeg not found on PATH", file=sys.stderr)
            sys.exit(2)
        for index, t in enumerate(times):
            target = frames_dir / f"qc-{index:02d}-{t:g}s.png"
            run([args.ffmpeg, "-v", "error", "-y", "-i", str(video), "-ss", str(t), "-frames:v", "1", str(target)])
            captured.append(target)
            print(f"frame {t:g}s -> {target.name}")
    else:
        if shutil.which("npx") is None:
            print("verify_video: npx not found on PATH (needed for playwright screenshots)", file=sys.stderr)
            sys.exit(2)
        for index, t in enumerate(times):
            target = frames_dir / f"qc-{index:02d}-{t:g}s.png"
            run(["npx", "playwright", "screenshot", "--wait-for-timeout=500", seek_url(args.url, t), str(target)])
            captured.append(target)
            print(f"frame {t:g}s -> {target.name}")

    if args.contact_sheet and captured:
        sheet = review_dir / "sheet.png"
        if len(captured) == 1:
            shutil.copyfile(captured[0], sheet)
        else:
            command = [args.ffmpeg, "-v", "error", "-y"]
            for target in captured:
                command += ["-i", str(target)]
            command += ["-filter_complex", f"hstack=inputs={len(captured)}", "-frames:v", "1", str(sheet)]
            if shutil.which(args.ffmpeg) is None:
                print("verify_video: ffmpeg not found; contact sheet skipped", file=sys.stderr)
            else:
                run(command)
        print(f"contact sheet -> {sheet}")

    report = {"project": str(project), "times": times, "frames": [str(path.relative_to(project)) for path in captured]}
    if args.probe:
        if not video or shutil.which(args.ffprobe) is None:
            print("verify_video: --probe requires --video and ffprobe", file=sys.stderr)
            sys.exit(2)
        data = json.loads(run([args.ffprobe, "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)]))
        streams = [stream for stream in data.get("streams", []) if stream.get("codec_type") == "video"]
        if not streams:
            print("verify_video: no video stream in artifact", file=sys.stderr)
            sys.exit(1)
        stream = streams[0]
        width = int(stream.get("width", 0))
        height = int(stream.get("height", 0))
        rate = stream.get("avg_frame_rate", "0/1")
        numerator, _, denominator = rate.partition("/")
        actual_fps = float(numerator) / float(denominator or 1)
        expected_width = int(manifest.get("width", width))
        expected_height = int(manifest.get("height", height))
        expected_fps = int(manifest.get("fps", round(actual_fps)))
        problems = []
        if (width, height) != (expected_width, expected_height):
            problems.append(f"size {width}x{height} != {expected_width}x{expected_height}")
        if abs(actual_fps - expected_fps) > 0.02:
            problems.append(f"fps {actual_fps:g} != {expected_fps}")
        report["probe"] = {
            "codec": stream.get("codec_name"),
            "size": [width, height],
            "fps": round(actual_fps, 4),
            "pix_fmt": stream.get("pix_fmt"),
            "color_range": stream.get("color_range"),
            "color_space": stream.get("color_space"),
            "duration": float(data.get("format", {}).get("duration", 0)),
            "problems": problems,
        }
        print(f"probe: {width}x{height} {actual_fps:g}fps codec={stream.get('codec_name')} pix_fmt={stream.get('pix_fmt')}")
        if problems:
            for problem in problems:
                print(f"probe problem: {problem}", file=sys.stderr)
            sys.exit(1)

    report_path = review_dir / "verify-report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"report -> {report_path.relative_to(project)}")
    print("Remember: inspect the contact sheet with your eyes; a probe pass is not visual approval.")


if __name__ == "__main__":
    main()
