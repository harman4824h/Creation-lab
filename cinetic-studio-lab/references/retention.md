# Retention — the 30-second six-scene reel

Source of truth: `examples/phone-hears/index.html`.

## Timings

| Scene | Window | Voice at | Headline | Stage | Caption |
|-------|--------|----------|----------|-------|---------|
| s1 Hook | 0.0–4.4 | 0.40 | Your phone **does not** hear you. | Flat ink line draws in 0.32 s; accent slash slams at 0.55 s with a ring; "0 samples" note; typewriter question "So how does it know?" at 1.7 s with accent underline at 2.15 s | Your phone does not hear you. |
| s2 Wave | 4.4–7.6 | 4.60 | Your voice is **just a wave.** | Wave draws left→right in 1.0 s, amplitude ramps 0.9 s, accent label "A WAVE" + "air pressure" at 5.6 s | Your voice is just a wave. |
| s3 Slices | 7.6–13.4 | 7.70 | **16,000** slices a second. | Scan head crosses in 4.9 s; line right of scan, bars + digits left; counter to 16,000; labels "measured slices" / "raw sound" | It cuts that wave into sixteen thousand tiny slices every second. |
| s4 Words | 13.4–19.6 | 13.50 | Numbers become **words.** | Full bars + digits; labels "numbers" / "words"; "hello" types at 16.6 s with accent underline, scale 1.08→1.0 | Each slice becomes a number. A model turns the numbers into words. |
| s5 Recap | 19.6–25.4 | 19.80 | That is all it does. | Four rows: WAVE 01, SLICE 02, NUMBER 03, WORD 04 at local 1.7 / 2.3 / 2.9 / 3.5 (global 21.3 / 21.9 / 22.5 / 23.1); active row accent bar + drift; live wave strip at y = 1420 | That is all it does. Wave. Slice. Number. Word. |
| s6 CTA | 25.4–30.0 | 25.50 | Save it. **Send it.** | Phone card (250,640)–(830,1360) with bob; SAVE tap at 0.6 s, SEND tap at 1.4 s; "SAVE · SEND" line at 1.45 s; at local 2.25 s (global 27.65) the end card: `@latent_arch`, accent underline, flat line + slash loop motif | Save this. Send it to a friend. |

The end card repeats the scene-1 flat line + slash so the last frame looks like the first. That is the loop.

## SFX map (event type `sfx`)

| Moment | Time | Name | Gain |
|-------|------|------|------|
| Slash hits the flat line | 0.55 | pop | 0.6 |
| Question types | 1.70 | click | 0.5 |
| "A WAVE" label | 5.60 | pop | 0.5 |
| "hello" appears | 16.60 | pop | 0.8 |
| "hello" underline completes | 16.85 | ding | 0.35 |
| Each step row | 21.3 / 21.9 / 22.5 / 23.1 | click | 0.5 |
| SAVE / SEND taps | 26.0 / 26.8 | click | 0.6 |
| End card | 27.62 / 27.68 | whoosh + pop | 0.5 / 0.6 |

Every cut also fires `cut` in `mix.py`: whoosh 0.3 s at −0.03 s and thump at the cut time.
The mix also adds a soft click 0.08 s before each voice line and a 98 Hz sine pulse every 1.0 s (ducked to 35 % under voice).

## The six fixes that turned the first cut into the retention cut

The user asked "what is missing?" and then "fix all". These were the answers and they are now mandatory:

1. **Burn captions in.** The viewer watches on mute. Draw the caption in canvas at `CAP_Y`, same words as the voice, on a paper strip.
2. **Tie the wave to the voice.** Use the real RMS envelope (`env.js`, 60 Hz). Do not fake it with a sine.
3. **Kill the quiet first second.** Flat line draws at 0.0, slash at 0.55, question at 1.7, voice at 0.4.
4. **Hit every reveal with sound.** See the SFX map. No silent reveals.
5. **Make the end card and loop.** Handle + underline + the scene-1 motif. No dead tail.
6. **Remove static holds.** Every scene has at least one moving element at all times; recap rows slide in and drift; card bobs; strip wave is live.
7. **Progress rail moves up to y = 466.** The bottom 300 px belongs to Instagram UI.

## Hook formula

- Name the wrong belief in 4–6 words, present tense: "Your phone does not hear you."
- Show it visually as a flat line, then break it with the accent: a red slash.
- Ask the question the reel will answer, typed on screen: "So how does it know?"

## Script rules

- Voice: `bm_george`, speed 0.96. Short declaratives. No filler.
- 5–6 voice lines. Each 1.9–5.1 s long.
- Total voice ≈ 21.6 s across 30 s. Gaps hold the visuals.
- Last line is a share task: "Save this. Send it to someone who talks to their phone all day."
