# Pipeline — from lines.json to a checked mp4

All commands run from the lemo-opuscar root (`LIB=/home/v6/lemo-opuscar`).

## 0. Folder

```
<dir>/
  index.html  lines.json  mix.py  build.sh  package.json  node_modules/
```

Create `package.json` with `@fontsource/archivo` and `@fontsource/ibm-plex-mono`, then either `npm i` or copy `node_modules` from the previous reel.

`index.html` must contain, in order:

- five `@font-face` rules pointing at `/@film/node_modules/...` woff2 files;
- `<canvas id="c">` and `<script src="env.js">`;
- constants: `window.DUR`, the palette, `M = 90`, `CENTER_Y`, `WAVE_H`, `SEGS`, `VO`, `CAPS`, `CAP_Y`;
- `envAt(t)` reading `window.ENV`, and `waveAmp(x, t)`;
- one `SCENES[id](t, lt)` function per scene;
- `window.render = (t) => ...` — clears to paper, draws meta, finds the current segment, applies whip-pan and shake, draws the wipe bar, rail, and caption;
- `window.TEXTS = (t) => [...]` — the same boxes the render draws, for `readcheck` (headlines, labels, captions, handle). Captions include `pass: true` only if no other text can overlap them;
- `window.EV` — every `cut`, `vo`, `sfx` with times;
- the font preload + `window.READY = true`.

## 1. Voice

```
$LIB/.venv/bin/python $LIB/core/tts/tts.py <dir>/lines.json <dir>/voice/
```

Check the durations: `for f in <dir>/voice/*.wav; do ffprobe ...` or let `mix.py` print.

## 2. Envelope (first time) and events

`env.js` is written by `mix.py`. `build.sh` runs events before mix, and the render page 404s on a missing `env.js`. On a fresh folder run mix once first, or change `build.sh` to: mix → events → readcheck → video → mux. Current `build.sh` in `examples/` already exists; if you rewrite it, use the safe order.

```
node core/render/events.mjs <dir> --size 1080x1920     # writes events.json from window.EV
"$LIB/.venv/bin/python" <dir>/mix.py                    # writes out/mix.wav and env.js
```

`mix.py` notes:

- `SFX_MAP`: `pop(g)`, `click(1.0, g)`, `ding(g)`, `thump(g)`, `whoosh(0.25, g)`. Imported from `core/audio/sfx.py`.
- `cut` → `whoosh(0.3, 1.0)` at t − 0.03 and `thump(1.0)` at t.
- Voice chain: resample to SR, `compress(thr=0.22, ratio=3.2, att=0.004, rel=0.09)`, `limit(0.9)`.
- Envelope: hop = SR/60, RMS per hop, 5-tap Hanning smooth, normalize to 97th percentile, release `cur = max(v, cur * 0.80)`, clamp 0..1, write `window.ENV=[...]`.
- Ducking: 0.35 under voice ±0.12 s, 80 ms Hann smooth.
- Final: `limit(mix[:DUR*SR], 0.94)`, float wav.

## 3. Read check

```
node core/render/readcheck.mjs <dir> --size 1080x1920
```

Exit code 0 and every item OK. It checks the `TEXTS` boxes. If a box is wrong, fix the draw code and the box together.

## 4. Render

```
node core/render/video.mjs <dir> --size 1080x1920 --fps 24 --workers 3 --out <dir>/out/video.mp4
```

720 frames takes about 36–46 s. Run it as a normal blocking call; a background render was killed early once. The page server mounts the reel folder at `/@film/`; a missing `env.js` shows as `[page] 404 ... /@film/env.js`.

## 5. Mux

```
sh core/render/mux.sh <dir>/out/video.mp4 <dir>/out/mix.wav <dir>/<name>.mp4 24 0
```

## 6. QA commands

```
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of default=noprint_wrappers=1 <name>.mp4
ffmpeg -hide_banner -i <name>.mp4 -af loudnorm=print_format=summary -f null -
ffmpeg -hide_banner -i <name>.mp4 -vf "blackdetect=d=0.1:pix_th=0.00" -an -f null -
node core/render/still.mjs <dir> 1.0 3.0 6.3 10.5 17.6 22.9 26.4 29.0 --size 1080x1920 --out <dir>/stills
"$LIB/.venv/bin/python" core/render/sheet.py <dir>/review/sheet.jpg <stills...> --cols 4 --w 360
```

Expected: 1080×1920, 24/1, 720 frames, −14.0 LUFS, peak ≈ −1.6 dBFS, blackdetect 0.

## Known traps

- Missing `env.js` → 404 in the page server → render fails or draw uses fallback 0.6 amplitude.
- `events.json` and `window.EV` out of sync → audio events that never show, or SFX at wrong times. Edit `index.html`, then rerun events.
- Caption vs stage label collision → check `CAP_Y` and the lowest stage label with 60 px of air.
- Font not loaded before first frame → text drawn in fallback serif. Keep `await document.fonts.load(...)` before `window.READY = true`.
- Two texts at the same y ("0 samples" and the question once overlapped). Put notes above the wave and questions below it.
