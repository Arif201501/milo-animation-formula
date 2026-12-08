#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the studio formula for Milo the Orange Cat and the Rain Lantern
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The formula locks sound first, then character, then workflow, tools,
and a scene-by-scene application -- so any model can run it without
asking a question.
"""

import os
import sys

ENTRY = (
    "MILO THE ORANGE CAT AND THE RAIN LANTERN \u2014 SOUND-LOCKED FORMULA.\n"
    "SOUND (lock first, never vary): rain steady at -18dB + lantern hum 60Hz "
    "at -24dB + soft piano; same mix every scene, hum swells only when the "
    "lantern lights.\n"
    "CHAR (paste verbatim in every scene): Milo, small orange tabby, white "
    "chest, green eyes, big ears, red scarf; paper lantern half his height, "
    "warm amber glow.\n"
    "WORK: 1) hero portrait + 12-angle character sheet; 2) fixed CHAR+SOUND "
    "prefix on every prompt; 3) batch by angle (close-ups together, wides "
    "together); 4) re-generate drifted shots only; 5) grade to one LUT: "
    "amber 3200K, teal shadows.\n"
    "TOOLS: Midjourney v6 --style raw --ar 16:9 stills; Runway Gen-4 motion "
    "5; DaVinci Resolve grade+mix; 24fps, 16:9.\n"
    "SCENES: 1 Rainy street: Milo=CHAR walks in rain, wide, blue-grey. "
    "2 Finds lantern: Milo=CHAR, close-up, amber flicker, rain steady. "
    "3 Lights: Milo=CHAR lifts lantern, crane up, hum swells. "
    "4 Glow: Milo=CHAR bathed in amber, rain steady, hum holds."
)

REQUIRED_BLOCKS = ("SOUND", "CHAR", "WORK", "TOOLS", "SCENES")


def main() -> int:
    text = ENTRY
    if not text.strip():
        print("error: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(f"error: entry is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    missing = [b for b in REQUIRED_BLOCKS if b not in text]
    if missing:
        print(f"error: missing blocks: {', '.join(missing)}",
              file=sys.stderr)
        return 1
    if not text.startswith("MILO THE ORANGE CAT AND THE RAIN LANTERN"):
        print("error: entry must open with the Milo title line",
              file=sys.stderr)
        return 1
    scenes = text.split("SCENES:", 1)[1]
    if scenes.count("Milo=CHAR") < 4:
        print("error: every scene must reference Milo=CHAR verbatim",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"entry_chars:{len(text)}")
    print(f"entry_path:{out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
