#!/usr/bin/env python3
"""Validate storyboard structure and report pacing diagnostics without enforcing fixed shot lengths."""
import json
import re
import sys

file_path = sys.argv[1] if len(sys.argv) > 1 else "ai/example-plan.json"
errors = []
warnings = []

try:
    with open(file_path, "r", encoding="utf-8") as f:
        plan = json.load(f)
except Exception as exc:
    print(f"Invalid plan: cannot parse {file_path}: {exc}", file=sys.stderr)
    sys.exit(1)

required = ["title", "durationSeconds", "fps", "width", "height", "seed", "shots"]
for key in required:
    if key not in plan:
        errors.append(f"missing field: {key}")

if not isinstance(plan.get("title"), str) or not plan["title"].strip():
    errors.append("title must be a non-empty string")
dur = plan.get("durationSeconds", 0)
if not (isinstance(dur, (int, float)) and 0 < dur <= 120):
    errors.append("durationSeconds must be in (0, 120]")
if plan.get("fps") not in {24, 25, 30, 48, 50, 60}:
    errors.append("fps must be one of 24, 25, 30, 48, 50, 60")
if not isinstance(plan.get("width"), int) or not isinstance(plan.get("height"), int):
    errors.append("width and height must be integers")
if not isinstance(plan.get("seed"), int) or plan["seed"] < 0:
    errors.append("seed must be a non-negative integer")
shots = plan.get("shots")
if not isinstance(shots, list) or not (1 <= len(shots) <= 180):
    errors.append("shots must contain 1 to 180 items")
else:
    roles = {"title", "subtitle", "caption", "callout", "cta"}
    for idx, shot in enumerate(shots):
        label = f"shots[{idx}]"
        if not isinstance(shot, dict):
            errors.append(f"{label} must be an object")
            continue
        if not isinstance(shot.get("id"), str) or not re.match(r"^[a-z0-9-]+$", shot["id"]):
            errors.append(f"{label}.id must use lowercase letters, digits, and hyphens")
        s_start = shot.get("startSeconds", -1)
        s_dur = shot.get("durationSeconds", 0)
        if not (isinstance(s_start, (int, float)) and isinstance(s_dur, (int, float)) and s_start >= 0 and s_dur > 0 and s_start + s_dur <= dur + 1e-6):
            errors.append(f"{label} has an invalid start or duration")
        beats = shot.get("beats", [])
        if isinstance(s_dur, (int, float)) and s_dur > 3.5 and (not isinstance(beats, list) or len(beats) == 0):
            warnings.append(f"{label} is a long shot/hold ({s_dur:g}s) without explicit beats; keep it if the duration is intentional")
        elif isinstance(beats, list) and beats and isinstance(s_start, (int, float)) and isinstance(s_dur, (int, float)):
            prev = s_start
            for b_idx, beat in enumerate(beats):
                if not isinstance(beat, dict):
                    errors.append(f"{label}.beats[{b_idx}] must be an object")
                    continue
                at = beat.get("atSeconds", -1)
                if not isinstance(at, (int, float)) or not isinstance(beat.get("action"), str) or not beat["action"].strip():
                    errors.append(f"{label}.beats[{b_idx}] needs atSeconds and a non-empty action")
                    continue
                if at < s_start or at > s_start + s_dur:
                    errors.append(f"{label}.beats[{b_idx}] must fall within its shot")
                    continue
                if at - prev > 3.5:
                    warnings.append(f"{label} has a visual-development gap over 3.5s; decide whether the hold is intentional")
                prev = at
            if (s_start + s_dur) - prev > 3.5:
                warnings.append(f"{label} has a trailing hold over 3.5s after its last beat; keep it if intentional")
        cam = shot.get("camera", {})
        if not isinstance(cam, dict) or not isinstance(cam.get("move"), str) or not cam["move"].strip() or not isinstance(cam.get("intensity"), (int, float)) or not 0 <= cam["intensity"] <= 1:
            errors.append(f"{label}.camera needs a named move and intensity from 0 to 1")
        overlays = shot.get("overlays", [])
        if not isinstance(overlays, list):
            errors.append(f"{label}.overlays must be a list")
            continue
        for o_idx, ov in enumerate(overlays):
            o_label = f"{label}.overlays[{o_idx}]"
            if not isinstance(ov, dict):
                errors.append(f"{o_label} must be an object")
                continue
            if not isinstance(ov.get("text"), str) or len(ov["text"]) > 240:
                errors.append(f"{o_label}.text is invalid")
            if ov.get("role") not in roles:
                errors.append(f"{o_label}.role is unsupported")

if errors:
    for err in errors:
        print(f"Invalid plan: {err}", file=sys.stderr)
    sys.exit(1)

for warning in warnings:
    print(f"Pacing note: {warning}")
print(f"Plan OK: {file_path}")
