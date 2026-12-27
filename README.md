# Creation-lab

A skill for building **code-drawn vertical Instagram Reels** in the flat editorial
"voice-wave" style — paper background, one ink color, one red accent, real
voice-driven motion, burned-in captions, an original score, and a verified
Instagram publish step.

This repo was rebuilt around the reels made for **@latent_arch** (V6, AI engineering):
`voice-wave` (20 s) and `phone-hears` (30 s retention cut, the recommended start).

## What you get

- `cinetic-studio-lab/SKILL.md` — the skill definition: visual DNA, retention
  structure, pipeline, QA, and Instagram publishing rules.
- `references/style.md` — colors, type, grid, motion vocabulary, ban list.
- `references/retention.md` — the 30-second six-scene structure with timings,
  SFX map, and the six fixes from the first build.
- `references/pipeline.md` — every command from `lines.json` to a checked mp4.
- `references/instagram.md` — publish flow, caption rules, and what failed.
- `templates/` — a full working reel (`index.html`, `mix.py`, `build.sh`,
  `lines.json`, `events.json`, `package.json`) to copy and edit.
- `examples/voice-wave/` and `examples/phone-hears/` — the two built reels.

## Quick start

1. Install the lemo-opuscar render library (`/home/v6/lemo-opuscar`).
2. Copy `templates/` to a new folder, e.g. `reels/my-topic/`.
3. Edit `lines.json` and the headlines in `index.html` to your topic.
4. Run the voice step, then `build.sh` (mix → events → video → mux).
5. Run the QA commands, view the still sheet, play the mp4.
6. Publish with the Instagram steps in `references/instagram.md`.

## Rules the skill enforces

- 1080×1920, 24 fps, −14 LUFS, peak under −1 dBFS, no black frames.
- Voice `bm_george`, speed 0.96, English. Original score only.
- No gradients, glow, particles, 3D, shadows, stock icons, emoji.
- Burned-in captions in the safe zone (y ≈ 1588).
- Plain `#` in Instagram captions — never `%23`.
- Read the caption back after publishing and report it.

## License

MIT
