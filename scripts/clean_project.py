#!/usr/bin/env python3
"""Reclaim disk space inside one project. Never touches assets, src or git metadata."""
import argparse
import shutil
import sys
from pathlib import Path

CLEAN_DIRS = ["cache", "frames", "renders/drafts"]
RENDER_DIRS = ["renders/final", "renders/archives"]


def directory_size(path):
    if not path.exists():
        return 0
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file())


def clear(path, dry_run):
    if not path.exists():
        return 0
    size = directory_size(path)
    if not dry_run:
        for child in list(path.iterdir()):
            if child.is_dir() and not child.is_symlink():
                shutil.rmtree(child)
            else:
                child.unlink()
    return size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--root", default=".")
    parser.add_argument("--cache-only", action="store_true")
    parser.add_argument("--include-renders", action="store_true")
    parser.add_argument("--all-final-outputs", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    project = (root / "projects" / args.slug).resolve()
    projects = (root / "projects").resolve()
    if project.parent != projects or not project.is_dir():
        print(f"clean_project: refusing unsafe path {project}", file=sys.stderr)
        sys.exit(1)
    targets = list(CLEAN_DIRS)
    if args.include_renders or args.all_final_outputs:
        targets += RENDER_DIRS
    elif args.cache_only:
        targets = ["cache"]

    total = 0
    for relative in targets:
        path = project / relative
        if path == project or projects not in path.parents:
            print(f"clean_project: refusing unsafe target {path}", file=sys.stderr)
            sys.exit(1)
        freed = clear(path, args.dry_run)
        total += freed
        print(f"{'[dry-run] ' if args.dry_run else ''}cleared {relative}: {freed / 1024 / 1024:.2f} MB")
    print(f"{'Would free' if args.dry_run else 'Freed'} {total / 1024 / 1024:.2f} MB from {project}")


if __name__ == "__main__":
    main()
