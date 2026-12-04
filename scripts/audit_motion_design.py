#!/usr/bin/env python3
"""Audit an AppleJobs design.json without pretending to judge taste automatically."""
import argparse
import colorsys
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def luminance(hex_color):
    channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground, background):
    a, b = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("design_json", type=Path, help="Path to an art-direction design.json")
    parser.add_argument("--strict", action="store_true", help="Return non-zero when any heuristic warning is present")
    args = parser.parse_args()

    try:
        data = json.loads(args.design_json.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: cannot read JSON: {exc}", file=sys.stderr)
        return 2

    errors, warnings, notes = [], [], []
    for field in ("project", "concept", "genre", "visualMetaphor"):
        if not isinstance(data.get(field), str) or len(data[field].strip()) < 8:
            errors.append(f"{field} must explain the design in a meaningful sentence")

    if "palette" in data:
        if not isinstance(data.get("palette"), list) or not data["palette"]:
            errors.append("palette, when provided, must be a non-empty list of named colors; there is no fixed color-count limit")
        else:
            colors = []
            for index, item in enumerate(data["palette"]):
                if not isinstance(item, dict) or not HEX.match(str(item.get("hex", ""))):
                    errors.append(f"palette[{index}] needs a six-digit hex color")
                    continue
                if not item.get("name") or not item.get("role"):
                    errors.append(f"palette[{index}] needs a name and a role")
                colors.append(item["hex"])
            unique = {c.lower() for c in colors}
            if len(unique) != len(colors):
                warnings.append("palette contains duplicate hex values; consider consolidating tokens")
            vivid = 0
            for color in unique:
                r, g, b = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
                _, saturation, value = colorsys.rgb_to_hsv(r, g, b)
                if saturation >= 0.78 and value >= 0.72:
                    vivid += 1
            if vivid >= 3 and not data.get("vividPaletteReason"):
                warnings.append("palette has several highly saturated colors; explain why this supports the story (heuristic only, not a color ban)")

    if "palette" in data and (not isinstance(data.get("colorIntent"), str) or len(data["colorIntent"].strip()) < 12):
        errors.append("colorIntent must say why the colors fit the story; this does not prohibit any hue")
    motion_text = data.get("motionIntent") or data.get("motionLanguage")
    if not isinstance(motion_text, str) or len(motion_text.strip()) < 12:
        errors.append("motionIntent or motionLanguage must explain what motion communicates")

    pairs = data.get("textPairs", [])
    if not isinstance(pairs, list):
        errors.append("textPairs must be a list")
    else:
        for index, pair in enumerate(pairs):
            fg, bg = pair.get("foreground"), pair.get("background")
            if not (isinstance(fg, str) and HEX.match(fg) and isinstance(bg, str) and HEX.match(bg)):
                errors.append(f"textPairs[{index}] needs valid foreground/background hex values")
                continue
            ratio = contrast_ratio(fg, bg)
            minimum = 3.0 if pair.get("size") == "large" else 4.5
            if ratio + 1e-9 < minimum:
                errors.append(f"textPairs[{index}] contrast {ratio:.2f}:1 is below {minimum:.1f}:1 for {pair.get('size', 'normal')} text")
            else:
                notes.append(f"textPairs[{index}] contrast {ratio:.2f}:1")

    beats = data.get("beats")
    if not isinstance(beats, list) or not beats:
        errors.append("beats must contain timed visual developments")
    else:
        normalized = []
        is_3d = any("camera" in beat for beat in beats)
        for index, beat in enumerate(beats):
            start = beat.get("startSeconds")
            duration = beat.get("durationSeconds")
            if not isinstance(start, (int, float)) or not isinstance(duration, (int, float)) or duration <= 0 or start < 0:
                errors.append(f"beats[{index}] needs a non-negative startSeconds and positive durationSeconds")
                continue
            purpose = beat.get("purpose") or beat.get("cameraPurpose")
            change = beat.get("visualChange")
            if not isinstance(purpose, str) or len(purpose.strip()) < 8:
                errors.append(f"beats[{index}] needs a specific purpose for its movement or camera")
            if not isinstance(change, str) and "camera" not in beat:
                errors.append(f"beats[{index}] needs a visible change")
            if "camera" in beat and (not isinstance(beat.get("cameraPurpose"), str) or len(beat["cameraPurpose"].strip()) < 8):
                errors.append(f"beats[{index}] camera move needs a cameraPurpose")
            normalized.append((float(start), float(start + duration), index))
        normalized.sort()
        for previous, current in zip(normalized, normalized[1:]):
            if current[0] > previous[1] + 3.0:
                warnings.append(f"timeline gap from beat {previous[2]} to {current[2]} exceeds 3 seconds; decide whether the hold is intentional")
        if is_3d:
            moves = [str(beat.get("camera", "")).strip().lower() for beat in beats]
            if len(moves) >= 3 and len(set(moves)) == 1:
                warnings.append("all 3D beats use the same camera move; keep it only if repetition is an intentional visual idea")
            if not data.get("complexityPlan"):
                warnings.append("3D plan has no object-group/relationship breakdown; consider hero, causal props and environment without imposing an object quota")

    print(f"Design audit: {args.design_json}")
    for note in notes:
        print(f"OK: {note}")
    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if errors or (args.strict and warnings):
        return 1
    if not warnings:
        print("OK: core art-direction, contrast and motion-purpose checks passed")
    else:
        print("OK: no blocking errors; review subjective warnings before render")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
