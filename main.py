#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Milo the Orange Cat and the Rain Lantern.

Writes a compact, repeatable AI animation video formula (<=1000 chars)
to /output/entry.txt. Stdlib only.
"""

ENTRY = """AI ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.
TEMPLATE: [CHAR]+[ACTION]+[LIGHT]+[SOUND]+[STYLE]; seed 42, 9:16, 24fps, Pixar 3D, soft warm light.
WORKFLOW: 1 sheet+ref 2 lock seed 3 stills 4 img2video 5 mix 6 QC/scene.
TOOLS: Midjourney stills, Runway Gen-4 video, ElevenLabs voice, CapCut edit+mix.
CHAR LOCK: Milo=small orange tabby, big green eyes, blue knitted scarf. Same sheet+ref+seed 42 every prompt; copy-paste, never re-describe.
SOUND LOCK: Milo=one warm voice, fixed ElevenLabs ID; rain loop -18dB; piano 60bpm, same track all scenes; meow only Milo's voice.
QUALITY LOCK: 1080x1920, 24fps, motion 4/10, push-in, no mid-action cuts; warm gold key + cool rain rim, same LUT.
S1: Milo walks alone, gentle rain, lantern unlit, grey light.
S2: lantern glows warm gold, rain turns to sparkles, Milo looks up, smiles.
S3: Milo shares light with friends under one big umbrella, smiling.
CARRY-OVER: seed 42+sheet+ref+voice ID+LUT into every scene; change only action/light."""

MAX_CHARS = 1000


def main():
    text = ENTRY
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS].rsplit(" ", 1)[0]
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
