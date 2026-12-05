#!/usr/bin/env python3
"""Check a project folder for structure, manifest, attribution and disk usage."""
import argparse
import json
import sys
from pathlib import Path

REQUIRED_DIRS = [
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
    "renders",
    "cache",
]
REQUIRED_FILES = [
    "project.json",
    "BRIEF.md",
    "art-direction.md",
    "scene-plan.json",
    "cues.json",
    "attribution.md",
    "VERIFY.md",
]


def usage(path):
    total = 0
    rows = []
    for child in sorted(path.iterdir(), key=lambda p: p.name):
        if not child.is_dir():
            continue
        size = sum(f.stat().st_size for f in child.rglob("*") if f.is_file())
        total += size
        rows.append((size, child.name))
    return total, sorted(rows, reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    candidate = Path(args.project)
    if candidate.is_dir() and candidate.parent.name == "projects":
        root = candidate.parent.parent.resolve()
    else:
        root = Path(args.root).resolve()
    project = candidate.resolve() if candidate.is_dir() else (root / "projects" / candidate).resolve()
    if not project.is_dir():
        print(f"check_project: missing project {project}", file=sys.stderr)
        sys.exit(1)
    if project.parent != (root / "projects").resolve():
        print("check_project: project must live directly under <root>/projects/", file=sys.stderr)
        sys.exit(1)

    errors = []
    warnings = []
    for relative in REQUIRED_DIRS:
        if not (project / relative).is_dir():
            errors.append(f"missing directory: {relative}")
    for relative in REQUIRED_FILES:
        path = project / relative
        if not path.is_file():
            errors.append(f"missing file: {relative}")
        elif path.stat().st_size == 0 and relative not in {"cues.json", "VERIFY.md"}:
            warnings.append(f"empty file: {relative}")

    manifest = {}
    if (project / "project.json").is_file():
        try:
            manifest = json.loads((project / "project.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"project.json invalid: {exc}")
        else:
            for key in ("slug", "mode", "fps", "width", "height", "seed", "durationSeconds"):
                if key not in manifest:
                    errors.append(f"project.json missing: {key}")
            if manifest.get("slug") != project.name:
                errors.append("project.json slug does not match folder name")

    if (project / "scene-plan.json").is_file():
        try:
            plan = json.loads((project / "scene-plan.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"scene-plan.json invalid: {exc}")
        else:
            if plan.get("showCaptions"):
                warnings.append("showCaptions=true: confirm the user explicitly requested burned-in dialogue")
            if manifest and plan.get("fps") != manifest.get("fps"):
                warnings.append("scene-plan fps differs from project.json")

    attribution = (project / "attribution.md").read_text(encoding="utf-8", errors="replace") if (project / "attribution.md").is_file() else ""
    if "no external assets" not in attribution.lower() and len(attribution.strip()) < 40:
        warnings.append("attribution.md looks empty; record source/license for every external asset")

    total, rows = usage(project)
    print(f"Project: {project}")
    print(f"Mode: {manifest.get('mode', 'unknown')}  Seed: {manifest.get('seed', 'unknown')}")
    print("Disk usage:")
    for size, name in rows:
        print(f"  {size / 1024 / 1024:9.2f} MB  {name}/")
    print(f"  {'total':>9}  {total / 1024 / 1024:.2f} MB")
    for warning in warnings:
        print(f"Warning: {warning}")
    if errors:
        for error in errors:
            print(f"Invalid project: {error}", file=sys.stderr)
        sys.exit(1)
    print("Project OK")


if __name__ == "__main__":
    main()
