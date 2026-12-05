#!/usr/bin/env python3
"""Generate cumulative-rounded beat frames for edit timing."""
import argparse
import math


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bpm", type=float, required=True)
    parser.add_argument("--fps", type=int, required=True)
    parser.add_argument("--duration", type=float, required=True)
    parser.add_argument("--phrases", type=int, default=8)
    parser.add_argument("--out")
    args = parser.parse_args()

    if args.bpm <= 0 or args.fps <= 0 or args.duration <= 0 or args.phrases <= 0:
        parser.error("bpm, fps, duration and phrases must be positive")

    frames_per_beat = 60.0 / args.bpm * args.fps
    beats = math.floor(args.duration / (60.0 / args.bpm))
    cuts = [round(i * frames_per_beat) for i in range(beats + 1)]
    cuts = [frame for frame in cuts if frame < math.ceil(args.duration * args.fps)]
    grid = {
        "bpm": args.bpm,
        "fps": args.fps,
        "durationSeconds": args.duration,
        "framesPerBeat": round(frames_per_beat, 4),
        "phraseFrames": round(frames_per_beat * args.phrases, 4),
        "cuts": cuts,
        "phraseCuts": [frame for frame in cuts if frame % max(1, round(frames_per_beat * args.phrases)) == 0],
    }
    import json
    text = json.dumps(grid, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(f"frames_per_beat={grid['framesPerBeat']} phrase={grid['phraseFrames']} cuts={len(cuts)}")
    print(text if args.out is None else f"written: {args.out}")


if __name__ == "__main__":
    main()
