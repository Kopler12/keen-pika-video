#!/usr/bin/env python3
"""Keen Pika Video Formula — Best AI Video Formula for Animation.

Writes the Milo Rain-Lantern formula (a compact, repeatable recipe for
AI animation video) to /output/entry.txt. The text is at most 1000
characters, as the competition gate requires.
"""

import os

ENTRY_TEXT = (
    "THE MILO FORMULA - a repeatable recipe. "
    "TEMPLATE: '[STYLE] Pixar-style 3D, 9:16, 24fps, soft warm light. "
    "[CHAR] Milo, small orange tabby, big green eyes, blue knitted scarf, "
    "seed 4242, ref milo_ref.png. [SCENE] <action>. [MOTION] slow, smooth. "
    "[SOUND] <sfx + music>.' "
    "WORKFLOW: 1) lock sheet+seed+ref; 2) stills in Midjourney/Flux; "
    "3) animate in Runway/Kling; 4) voice in ElevenLabs (Milo voice v_milo, "
    "same ID always); 5) mix in CapCut; "
    "6) QC each frame vs ref before next scene. "
    "CHARACTER LOCK: same description + seed 4242 + ref in every "
    "prompt; never re-roll. "
    "SOUND LOCK: one voice per character, soft rain bed, gentle piano, "
    "Milo's warm meow, same mix levels. "
    "QUALITY LOCK: 9:16, 24fps, one style, warm LUT, motion 0.3-0.5. "
    "SCENES: S1 Milo walks in gentle rain, lantern unlit; "
    "S2 lantern lights warm gold, rain turns to sparkles; "
    "S3 Milo shares the light with friends under one big umbrella. "
    "CARRY-OVER: same seed+ref+voice+LUT every scene; "
    "end each scene on the frame that opens the next."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} chars to {out_path}")


if __name__ == "__main__":
    main()
