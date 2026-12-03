import json
import re
import sys
from pathlib import Path

TIME_RE = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})"
)

def to_seconds(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

def parse_srt(text):
    blocks = re.split(r"\r?\n\s*\r?\n", text.strip())
    cues = []
    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if len(lines) < 2:
            continue
        time_idx = 1 if TIME_RE.search(lines[1]) else 0
        m = TIME_RE.search(lines[time_idx])
        if not m:
            continue
        start = to_seconds(*m.groups()[:4])
        end = to_seconds(*m.groups()[4:])
        if end <= start:
            raise ValueError(f"Invalid cue end <= start at: {lines[time_idx]}")
        caption = " ".join(lines[time_idx + 1:])
        cues.append({
            "index": len(cues) + 1,
            "startSeconds": round(start, 3),
            "endSeconds": round(end, 3),
            "durationSeconds": round(end - start, 3),
            "text": caption
        })
    return cues

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 srt_to_cues.py <input.srt> [output.json]", file=sys.stderr)
        sys.exit(1)
    src = Path(sys.argv[1])
    cues = parse_srt(src.read_text(encoding="utf-8-sig"))
    payload = {
        "cueCount": len(cues),
        "totalDurationSeconds": cues[-1]["endSeconds"] if cues else 0,
        "cues": cues
    }
    if len(sys.argv) >= 3:
        Path(sys.argv[2]).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {len(cues)} cues to {sys.argv[2]}")
    else:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
