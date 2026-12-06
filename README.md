# Keen Pika Video Formula — Best AI Video Formula for Animation

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kopler12/keen-pika-video/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kopler12/keen-pika-video/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that holds one
character, one sound and one look across every scene — applied scene by
scene to the example story **Milo the Orange Cat and the Rain Lantern**.

## The formula

**Prompt template** — every scene prompt is built from the same slots:

> `[STYLE] Pixar-style 3D, 9:16, 24fps, soft warm light. [CHAR] Milo, small
> orange tabby, big green eyes, blue knitted scarf, seed 4242, ref
> milo_ref.png. [SCENE] <action>. [MOTION] slow, smooth. [SOUND] <sfx +
> music>.`

**Workflow** — 1) lock character sheet + seed + reference image; 2) stills
in Midjourney/Flux; 3) animate in Runway/Kling (image-to-video); 4) voice in
ElevenLabs (Milo voice `v_milo`, the same voice ID in every scene); 5) mix in
CapCut; 6) QC each frame against the reference before starting the next scene.

**The three locks**

- **Character lock** — the same Milo description, the same seed (`4242`) and
  the same reference image in every prompt; the look is never re-rolled.
- **Sound lock** — one voice per character, a soft rain bed, gentle piano,
  Milo's warm meow, the same mix levels in every scene.
- **Quality lock** — 9:16, 24fps, one Pixar-style 3D look, one warm LUT,
  motion 0.3–0.5 so movement stays smooth.

**Applied scene by scene** — S1: Milo walks alone in gentle rain, lantern
unlit. S2: the lantern lights warm gold and rain turns to sparkles. S3: Milo
shares the light with his friends under one big umbrella.

**Carry-over** — the same seed, reference, voice and LUT in every scene; each
scene ends on the frame that opens the next, so consistency survives from one
scene to the next.

## Run it

```sh
python3 main.py   # writes the formula to /output/entry.txt
```

The output is a single UTF-8 text of 1–1000 characters, as the competition
gate requires.

## License

MIT — see [LICENSE](LICENSE).
