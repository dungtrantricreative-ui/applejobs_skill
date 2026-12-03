import json
import re
import sys

file_path = sys.argv[1] if len(sys.argv) > 1 else "ai/example-plan.json"
errors = []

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
    moves = {"static", "push-in", "pull-out", "orbit-left", "orbit-right", "pan-left", "pan-right", "tilt", "crash-zoom", "whip-pan", "match-cut"}
    for idx, shot in enumerate(shots):
        label = f"shots[{idx}]"
        if not isinstance(shot.get("id"), str) or not re.match(r"^[a-z0-9-]+$", shot["id"]):
            errors.append(f"{label}.id must use lowercase letters, digits, and hyphens")
        s_start = shot.get("startSeconds", -1)
        s_dur = shot.get("durationSeconds", 0)
        if s_start < 0 or s_dur <= 0 or s_start + s_dur > dur + 1e-6:
            errors.append(f"{label} has an invalid start or duration")
        # Enforce 3-second visual change rule: shots > 3.5s must define beats <= 3.5s apart
        beats = shot.get("beats", [])
        if s_dur > 3.5:
            if not isinstance(beats, list) or len(beats) == 0:
                errors.append(f"{label} exceeds 3.5s ({s_dur}s) without micro-beats (violates 3-second rule)")
            else:
                prev = s_start
                for b in beats:
                    at = b.get("atSeconds", -1)
                    if at - prev > 3.5 + 1e-6:
                        errors.append(f"{label} has a gap > 3.5s before beat at {at}s")
                    prev = at
                if (s_start + s_dur) - prev > 3.5 + 1e-6:
                    errors.append(f"{label} has a trailing gap > 3.5s after last beat")
        cam = shot.get("camera", {})
        if cam.get("move") not in moves or not (0 <= cam.get("intensity", -1) <= 1):
            errors.append(f"{label}.camera is invalid")
        for o_idx, ov in enumerate(shot.get("overlays", [])):
            o_label = f"{label}.overlays[{o_idx}]"
            if not isinstance(ov.get("text"), str) or len(ov["text"]) > 240:
                errors.append(f"{o_label}.text is invalid")
            if ov.get("role") not in roles:
                errors.append(f"{o_label}.role is unsupported")

if errors:
    for err in errors:
        print(f"Invalid plan: {err}", file=sys.stderr)
    sys.exit(1)

print(f"Plan OK: {file_path}")
