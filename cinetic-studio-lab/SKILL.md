---
name: cinetic-studio-lab
description: Build code-drawn vertical Instagram Reels (1080x1920, 24 fps) in the flat editorial voice-wave style — paper background, ink type, one accent, real voice-driven motion, burned-in captions, scored SFX, and a verified Instagram publish step. Use when the user wants an AI-engineering explainer reel for @latent_arch, "voice-wave style", a 30-second retention cut, "make a reel like How your phone hears you", or asks to post a reel to Instagram. Covers script → voice → events → mix → render → QA → publish, with the exact files, commands, style tokens, and the mistakes from the first builds.
---

# Cinetic Studio Lab — Code-Drawn Vertical Reels

This skill makes short vertical explainer Reels for the Instagram account **@latent_arch** (V6).
Every reel is drawn in code (HTML canvas), voiced with a local TTS model, scored in Python, rendered frame by frame, checked, and then published.
The output must look like a flat editorial poster that moves — never like AI slop.

The first working builds are bundled in `examples/`:

- `examples/voice-wave/` — 20 s prototype. No scenes, one continuous canvas, 5 voice lines.
- `examples/phone-hears/` — 30 s retention cut. 6 scenes, live wave tied to the voice, burned-in captions, SFX hits, CTA card, end card with a loop motif. **Start from this one.**

Read `references/` before building:

- `references/style.md` — colors, type, layout, grid, and the ban list.
- `references/retention.md` — the 30-second six-scene structure with timings.
- `references/pipeline.md` — every command from voice to mux, plus QA checks.
- `references/instagram.md` — the publish flow, caption rules, and what failed.

## Hard specs

- 1080×1920, 24 fps, H.264 + AAC 48 kHz stereo.
- Length 20–30 s. Default 30 s.
- Loudness −14 LUFS integrated, true peak under −1 dBFS.
- Voice: `bm_george`, speed 0.96, English. One local voice line per sentence group.
- Original score only: a sparse sine pulse at ~98 Hz. No library music, no samples.
- Brand only: `@latent_arch`. Top-left meta: `ai engineering / NN`.
- No gradients, glow, particles, 3D, shadows, or stock icons.
- Burnt-in captions in the safe zone (y ≈ 1588). No static hold longer than 1.2 s.

## The method (short form)

### 1. Write the retention script

A reel is a question the viewer wants answered, plus a payoff and a share trigger.
Use this shape (times for a 30 s cut):

| # | Scene | Window | Job |
|---|-------|--------|-----|
| 1 | Hook | 0–4.4 s | State a wrong belief ("Your phone does not hear you."), show a flat line + red slash, type a curiosity question. |
| 2 | Wave | 4.4–7.6 s | Name the real thing: "Your voice is just a wave." Draw the wave.
| 3 | Slices | 7.6–13.4 s | The mechanism: 16,000 slices a second. Scan head turns the wave into bars + digits, live counter. |
| 4 | Words | 13.4–19.6 s | The model turns numbers into words. Type "hello" with an accent underline. |
| 5 | Recap | 19.6–25.4 s | "That is all it does." Four step rows light up one by one: WAVE / SLICE / NUMBER / WORD. |
| 6 | CTA + end card | 25.4–30.0 s | Phone card with SAVE and SEND taps, then the handle with the flat-line + slash motif from scene 1, so the last frame loops into the first. |

Rules:

- First voice line starts by 0.4 s. Never leave a quiet first second.
- One idea per scene, one headline per scene, 2–6 words per line.
- Every headline has one accent word. Everything else is ink.
- The caption text equals the voice line. Do not write captions that differ from the audio.
- End with a share task, not "follow me": "Save this. Send it to a friend who talks to their phone all day."

### 2. Create the folder

```
reels/<name>/
  index.html      # all scenes, TEXTS contract, EV list, wave functions
  lines.json      # voice lines (id, text, voice, speed)
  mix.py          # score + SFX + voice mix + env.js writer
  build.sh        # events -> mix -> video -> mux  (note: run mix first!)
  package.json    # @fontsource/archivo, @fontsource/ibm-plex-mono
  node_modules/   # copy from a previous reel, or npm i
```

`index.html` loads `env.js` with `<script src="env.js">`. **`mix.py` writes `env.js`.**
`build.sh` runs events before mix, so on a fresh folder run `mix.py` once, or swap the order to mix → events → readcheck → video → mux.

### 3. Voice

```
$LIB/.venv/bin/python $LIB/core/tts/tts.py <dir>/lines.json <dir>/voice/
```

`$LIB` is the lemo-opuscar root (`/home/v6/lemo-opuscar`). The TTS writes one wav per line id.

### 4. Events, mix, envelope

- Event types used by `mix.py`: `vo` (voice line), `cut` (scene change: whoosh + thump), `sfx` (`pop`, `click`, `ding`, `thump`, `whoosh` with gain `g`).
- `events.json` is produced by `events.mjs` from `window.EV` in `index.html`. Keep the two lists identical — edit `index.html` first, then run events.
- `mix.py` mixes voice, the 98 Hz pulse (ducked under voice to 35 %), and SFX, then writes `env.js`: the real voice envelope at 60 values/second, normalized to the 97th percentile, with a quick attack and a slow release. The wave in `index.html` reads `window.ENV` and multiplies its amplitude by `0.28 + 0.72 * envAt(t)`. This is what makes the wave move only when the voice speaks.

### 5. Render

```
cd $LIB
node core/render/events.mjs  <dir> --size 1080x1920
"$LIB/.venv/bin/python"      <dir>/mix.py
node core/render/readcheck.mjs <dir> --size 1080x1920
node core/render/video.mjs   <dir> --size 1080x1920 --fps 24 --workers 3 --out <dir>/out/video.mp4
sh core/render/mux.sh        <dir>/out/video.mp4 <dir>/out/mix.wav <dir>/<name>.mp4 24 0
```

Run the render as a normal (blocking) command. A render launched in the background was killed early once.

### 6. QA before you call it done

- `readcheck` exits 0 and every text box is inside the safe area.
- 720 frames for 30 s at 24 fps. `ffprobe` duration matches `window.DUR`.
- −14 LUFS ±0.5, peak below −1 dBFS (measure on the final mp4, not the wav).
- Blackdetect finds nothing.
- Render 8 stills at scene midpoints and view them all as one sheet: `sheet.py <dir>/review/sheet.jpg <stills...> --cols 4 --w 360`.
- On the sheet, look for exactly these bugs, found in earlier builds:
  - caption collision with a question or underline (keep 60 px clear above `CAP_Y`);
  - a label drawn at the same y as the question ("0 samples" was moved to `CENTER_Y − WAVE_H − 30`);
  - wave bars ending under caption text (draw a paper strip behind the caption);
  - anything inside the Instagram UI zones: bottom 300 px and the right edge for buttons.
- Say plainly that stills are not motion. Ask the user to play the mp4.

### 7. Publish to Instagram

Read `references/instagram.md` before publishing. The short version:

1. Upload the mp4 to a clean public HTTPS URL (catbox works: `curl -F "reqtype=fileupload" -F "fileToUpload=@<dir>/<name>.mp4" https://catbox.moe/user/api.php`). Check a range GET returns bytes.
2. Create the Reel container with `INSTAGRAM_POST_IG_USER_MEDIA`: `ig_user_id`, `media_type: REELS`, `video_url`, caption, `share_to_feed: true`, `thumb_offset`.
3. Publish with `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`, `max_wait_seconds: 300`.
4. Fetch the post with `INSTAGRAM_GET_IG_MEDIA` and **read the caption back**. It must show real `#hashtags`, not `%23...`.
5. Report the link, the caption, and what you checked.

Caption rule learned the hard way: **write plain `#` in the caption string. Never encode it as `%23`.**
Instagram stores `%23` literally when the tool does not decode it.

## Caption template

```
<One-sentence claim that matches the hook.>

<One-sentence share task or payoff.>

#aiengineering #howitworks #latent_arch
```

## Checklist (verify before declaring done)

- [ ] 30 s (or 20 s), 1080×1920, 24 fps, −14 LUFS, peak < −1 dBFS, no black frames
- [ ] Voice starts before 0.5 s; no quiet first second
- [ ] One headline, one accent word, one caption per scene
- [ ] Wave amplitude moves with `window.ENV` from the real voice
- [ ] At least one SFX hit per reveal: pop, click, ding, whoosh
- [ ] Burned-in captions in the safe zone; no overlap with any label
- [ ] Progress rail under the headline rule (y ≈ 466), not at the bottom
- [ ] End card shows `@latent_arch` and repeats the scene-1 motif (loop)
- [ ] Stills sheet viewed; overlaps fixed
- [ ] Published caption read back and shows real `#` hashtags
