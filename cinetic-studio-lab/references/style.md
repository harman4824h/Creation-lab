# Style — the flat editorial voice-wave look

This is the look the user accepted. Do not drift from it.

## Tokens

| Role | Value | Use |
|------|-------|-----|
| Paper | `#f1eee5` | Full background. One flat color. |
| Ink | `#141414` | Headlines, wave, bars, primary text. |
| Muted | `#6b6860` | Meta text, counters labels, small note text. |
| Accent | `#e8452c` | One accent word per headline, scan head, underline, wipe bar, active rail. |
| Rule | `rgba(20,20,20,0.14)` | 2 px rules. |
| Rules soft | `rgba(20,20,20,0.10)` | Baselines. |

No other colors. No opacity tricks beyond the faded inactive rows (0.30) and the stroke alphas above.

## Type

- **Archivo 600** for headlines: 96 px, line height 104 px, two lines max, left aligned at x = 90.
- **Archivo 400** for captions: 34 px, shrink-to-fit on one line.
- **Plex Mono 400/500** for meta, labels, counters, numbers: 22–34 px.
- **Plex Mono 500 34 px, accent** for the `A WAVE` style call-out.
- Fonts come from `node_modules/@fontsource/archivo` and `@fontsource/ibm-plex-mono`, loaded with `/@film/node_modules/...` URLs and preloaded with `document.fonts.load` before `window.READY = true`.

## Layout grid (1080×1920)

- Margin `M = 90` on both sides. Content width 900.
- Top meta at y = 118: left `ai engineering / NN` in muted mono 26 px; right `latent_arch` in muted mono 26 px.
- Headline block: y = 268 and 372. Rule at y = 430.
- Progress rail at y = 466: 2 px soft track, 6 px accent fill (progress), 8×18 ticks at each scene start.
- Stage center `CENTER_Y = 1040`, wave half-height `WAVE_H = 300`. The wave band is y 710–1370.
- Labels above the wave at `CENTER_Y − WAVE_H − 30` (y ≈ 710). Never put them anywhere else.
- Stage labels below the wave at `CENTER_Y + WAVE_H + 96` (counter y ≈ 1436) or `+ 150` (question y ≈ 1490).
- Captions at `CAP_Y = 1588`, drawn in the safe zone. Keep y 1545–1600 free of other elements.
- Instagram UI danger zones: bottom 300 px and the right edge. Never put meaning there.

## Scene chrome

- Whip-pan in at each cut: translate x from 240 → 0 over 0.22 s, ease-out.
- Impact shake for 0.16 s at each cut: `sin(lt * 120) * 8 * (1 − lt/0.16)` on y.
- Accent wipe bar: 26 px wide, full height, sweeps x from 15 % to 105 % over 0.22 s.
- Headline rises 24 px over 0.3 s at each scene start.

## Motion vocabulary (allowed)

- Live wave: left-to-right scan converts the continuous line into discrete bars, then digits drift off the bars.
- Counter ticking to 16,000.
- Typewriter with a blinking block cursor (question, "hello").
- Pulse rings at voice onsets: accent stroke, radius 16 + 150·dt, fade over 0.7 s.
- Row reveal: slide in from x +460 over 0.2 s, active row gets a 12 px accent bar at `M − 26` and a 3 px drift.
- Phone card: flat paper card, 5 px ink border, SAVE and SEND buttons that invert to ink when tapped, with an accent ring burst.
- End card: handle in Archivo 600 106 px, accent underline draw, flat line + accent slash (same motif as scene 1).

## Banned (the "AI slop" list the user rejected)

- Gradients, glows, blur, drop shadows, glassmorphism, neon.
- Particles, starfields, grids in perspective, floating 3D cubes.
- Stock icons, emoji, emoji labels, "New ✨" badges.
- Purple/indigo templates, rounded pill buttons with gradients.
- Uppercase tracked-out kicker labels repeated on every frame.
- Stock music, whoosh libraries, robot voices with reverb.
- Text in the bottom 300 px or inside the caption zone.
- Static holds longer than 1.2 s.

## Why this look works

It reads as a designed poster: one paper color, one ink, one red.
The only thing moving is the information itself — the wave, the numbers, the word.
The red accent appears at most twice per frame, so the eye always lands on the new idea.
