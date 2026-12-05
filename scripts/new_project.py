#!/usr/bin/env python3
"""Scaffold an isolated, project-scoped video workspace."""
import argparse
import hashlib
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DIRS = [
    "src",
    "assets/voice",
    "assets/music",
    "assets/sfx",
    "assets/models",
    "assets/textures",
    "assets/fonts",
    "assets/images",
    "frames",
    "review",
    "renders/drafts",
    "renders/final",
    "renders/archives",
    "cache",
]
TEMPLATE_FILES = [
    "BRIEF.md",
    "art-direction.md",
    "scene-plan.json",
    "cues.json",
    "attribution.md",
    "VERIFY.md",
    "project.json",
    ".gitignore",
]


def fail(message):
    print(f"new_project: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--mode", default="2d-motion")
    parser.add_argument("--root", default=".")
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--duration", type=float, default=15.0)
    args = parser.parse_args()

    if not SLUG_RE.match(args.slug):
        fail("slug must be lowercase kebab-case: ^[a-z0-9]+(?:-[a-z0-9]+)*$")
    if args.fps not in {24, 25, 30, 48, 50, 60}:
        fail("fps must be one of 24, 25, 30, 48, 50, 60")
    if args.duration <= 0 or args.duration > 120:
        fail("duration must be in (0, 120]")

    root = Path(args.root).resolve()
    target = root / "projects" / args.slug
    if target.exists():
        fail(f"refusing to overwrite existing project: {target}")

    template_root = Path(__file__).resolve().parent.parent / "templates" / "project"
    if not template_root.is_dir():
        fail(f"missing template directory: {template_root}")

    seed = int.from_bytes(hashlib.sha256(args.slug.encode("utf-8")).digest()[:4], "big")
    values = {
        "{{SLUG}}": args.slug,
        "{{MODE}}": args.mode,
        "{{DATE}}": datetime.now(timezone.utc).date().isoformat(),
        "{{WIDTH}}": str(args.width),
        "{{HEIGHT}}": str(args.height),
        "{{FPS}}": str(args.fps),
        "{{DURATION}}": str(args.duration),
        "{{SEED}}": str(seed),
    }

    target.mkdir(parents=True, exist_ok=False)
    for relative in DIRS:
        directory = target / relative
        directory.mkdir(parents=True, exist_ok=True)
        (directory / ".gitkeep").write_text("", encoding="utf-8")

    for name in TEMPLATE_FILES:
        source = template_root / name
        if not source.is_file():
            fail(f"missing template file: {source}")
        text = source.read_text(encoding="utf-8")
        for key, value in values.items():
            text = text.replace(key, value)
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(text, encoding="utf-8")

    print(f"Created {target}")
    print(f"mode={args.mode} seed={seed} {args.width}x{args.height}@{args.fps} {args.duration:g}s")
    print("Next: fill BRIEF.md + art-direction.md, then run scripts/validate_plan.py on scene-plan.json")


if __name__ == "__main__":
    main()
