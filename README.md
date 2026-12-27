# Creation-lab

A skill for building **code-drawn vertical Instagram Reels** in the flat editorial
"voice-wave" style — paper background, one ink color, one red accent, real
voice-driven motion, burned-in captions, an original score, and a verified
Instagram publish step.

This repo was rebuilt around the reels made for **@latent_arch** (V6, AI engineering):
`voice-wave` (20 s) and `phone-hears` (30 s retention cut, the recommended start).

## Prerequisites

This repo is the skill, the style rules, and the templates. It does **not** contain the render engine, the TTS, or the fonts. You also need the **lemo-opuscar** library (the render and audio tools). Clone both:

```sh
git clone https://github.com/lemomo-ai/lemo-opuscar.git ~/lemo-opuscar
git clone https://github.com/harman4824h/Creation-lab.git
cd ~/lemo-opuscar && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-voice.txt
```

System tools: `ffmpeg` and `ffprobe` (for muxing and QA), `node` (for the render scripts), and `python3` (for the mix and TTS).

The library is expected at `~/lemo-opuscar` (or `/home/v6/lemo-opuscar`). Every path in the skill uses `$LIB` for that root.

## Quick start

1. Create a reel folder and copy the template:

   ```sh
   mkdir -p ~/reels/my-topic && cp -r Creation-lab/creation-lab/templates/* ~/reels/my-topic/
   cd ~/reels/my-topic
   ```

2. Edit `lines.json` (voice lines) and the headlines in `index.html` for your topic. Keep the palette, fonts, and layout from `references/style.md`.

3. Install the fonts (once per machine, or copy `node_modules` from a previous reel):

   ```sh
   npm i   # installs @fontsource/archivo and @fontsource/ibm-plex-mono
   ```

4. Run the voice step:

   ```sh
   ~/lemo-opuscar/.venv/bin/python ~/lemo-opuscar/core/tts/tts.py lines.json voice/
   ```

5. Build (mix -> events -> video -> mux). Run the render as a normal blocking command:

   ```sh
   LIB=~/lemo-opuscar
   $LIB/.venv/bin/python mix.py
   $LIB/.venv/bin/node $LIB/core/render/events.mjs . --size 1080x1920
   $LIB/.venv/bin/node $LIB/core/render/readcheck.mjs . --size 1080x1920
   $LIB/.venv/bin/node $LIB/core/render/video.mjs . --size 1080x1920 --fps 24 --workers 3 --out out/video.mp4
   sh $LIB/core/render/mux.sh out/video.mp4 out/mix.wav my-topic.mp4 24 0
   ```

6. QA before publishing:

   ```sh
   ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of default=noprint_wrappers=1 my-topic.mp4
   ffmpeg -hide_banner -i my-topic.mp4 -af loudnorm=print_format=summary -f null -
   ffmpeg -hide_banner -i my-topic.mp4 -vf "blackdetect=d=0.1:pix_th=0.00" -an -f null -
   $LIB/.venv/bin/node $LIB/core/render/still.mjs . 1.0 3.0 6.3 10.5 17.6 22.9 26.4 29.0 --size 1080x1920 --out stills
   $LIB/.venv/bin/python $LIB/core/render/sheet.py review/sheet.jpg stills/*.jpg --cols 4 --w 360
   ```

   Expect 1080x1920, 24/1, 720 frames, -14.0 LUFS, peak under -1 dBFS, blackdetect 0, and a clean still sheet.

7. Publish to Instagram following `creation-lab/references/instagram.md`. Use plain `#` in the caption, never `%23`, and read the caption back after posting.

## What you get

- `creation-lab/SKILL.md` — the skill definition: visual DNA, retention
  structure, pipeline, QA, and Instagram publishing rules.
- `references/style.md` — colors, type, grid, motion vocabulary, ban list.
- `references/retention.md` — the 30-second six-scene structure with timings,
  SFX map, and the six fixes from the first build.
- `references/pipeline.md` — every command from `lines.json` to a checked mp4.
- `references/instagram.md` — publish flow, caption rules, and what failed.
- `templates/` — a full working reel (`index.html`, `mix.py`, `build.sh`,
  `lines.json`, `events.json`, `package.json`) to copy and edit.
- `examples/voice-wave/` and `examples/phone-hears/` — the two built reels.

## Rules the skill enforces

- 1080×1920, 24 fps, −14 LUFS, peak under −1 dBFS, no black frames.
- Voice `bm_george`, speed 0.96, English. Original score only.
- No gradients, glow, particles, 3D, shadows, stock icons, emoji.
- Burned-in captions in the safe zone (y ≈ 1588).
- Plain `#` in Instagram captions — never `%23`.
- Read the caption back after publishing and report it.

## License

MIT
