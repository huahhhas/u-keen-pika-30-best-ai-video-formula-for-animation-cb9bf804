[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/huahhhas/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/huahhhas/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — Lock Character, Sound & Quality

A compact, repeatable formula for AI animation video — prompt template, workflow, tool chain and exact settings that lock one character, one sound and one look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern". The program writes the formula (996 characters, under the 1000-character gate) to `/output/entry.txt`.

## The formula

```
AI ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.
TEMPLATE: [CHAR]+[ACTION]+[LIGHT]+[SOUND]+[STYLE]; seed 42, 9:16, 24fps, Pixar 3D, soft warm light.
WORKFLOW: 1 sheet+ref 2 lock seed 3 stills 4 img2video 5 mix 6 QC/scene.
TOOLS: Midjourney stills, Runway Gen-4 video, ElevenLabs voice, CapCut edit+mix.
CHAR LOCK: Milo=small orange tabby, big green eyes, blue knitted scarf. Same sheet+ref+seed 42 every prompt; copy-paste, never re-describe.
SOUND LOCK: Milo=one warm voice, fixed ElevenLabs ID; rain loop -18dB; piano 60bpm, same track all scenes; meow only Milo's voice.
QUALITY LOCK: 1080x1920, 24fps, motion 4/10, push-in, no mid-action cuts; warm gold key + cool rain rim, same LUT.
S1: Milo walks alone, gentle rain, lantern unlit, grey light.
S2: lantern glows warm gold, rain turns to sparkles, Milo looks up, smiles.
S3: Milo shares light with friends under one big umbrella, smiling.
CARRY-OVER: seed 42+sheet+ref+voice ID+LUT into every scene; change only action/light.
```

## How to run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (creating `/output` if needed) and prints it to stdout. Python 3, standard library only, no dependencies.
