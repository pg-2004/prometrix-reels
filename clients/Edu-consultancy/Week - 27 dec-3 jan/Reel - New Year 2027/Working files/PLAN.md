# Edu Consultancy: New Year 2027 greeting (10 s)

Plan v1, 1 Jan 2027. The owner asked: "Create one 10 seconds reel from Education consultancy for New Year greetings". **1 Jan: go from the owner** ("go ahead with voice and the number button", cap ₹10). **v1 made the same day:** 10.0 s, 300 frames, −14.1 LUFS, voice ₹1.08. See `..\Happy New Year 2027 - notes.md`.

**Slot:** post 1–3 Jan 2027 (the greeting goes stale after the first week). **Format:** 9:16, 1080×1920, 10.0 s.

## Idea: "Naya saal, sahi raasta" (new year, the right path)
A New Year's night in the same 3D model world as Reel 4 ("The Admission Maze"), so the page feels like one series.
- A countdown on three gold lamps.
- On zero, the yellow guide line shoots from the pawn to the college.
- The college lights up and fireworks burst over the dome.

It's a warm greeting with one soft brand line, not a sales pitch.

## Beats (on a 0.6 s music grid, like Reel 4)
| Time | Picture (3D HTML stage, night) | On screen | Voice (optional, Kanika, Indian accent) |
|---|---|---|---|
| 0–2.4 s | **Hook:** the maze at night under a deep blue sky, the pawn at the entrance. Three lamps along the true route light gold one by one, on the beat | Big **3 · 2 · 1** in the bottom band, in time with the lamps | — |
| 2.4–5.4 s | On zero, the yellow guide line shoots through the maze to the college in under a second. The college windows light, and 3–4 gold and white firework bursts pop over the dome, on beats | **HAPPY NEW YEAR** (white) / **2027** (big, yellow) | "Happy New Year!" |
| 5.4–8.0 s | The camera pushes in on the lit college; the fireworks keep going; the pawn waits at the gate | *Naya saal, sahi raasta.* (yellow) | "May 2027 take you down the right path." |
| 8.0–10.0 s | End card over the darkened, glowing college | Big logo; *Wishing every student the right path in 2027*; @edu_educationalservices | — |

- The logo sits top-left until the end card. The text is composited in CAST, in the Edu look from Reels 1–4 (Biryani / Poppins, white and yellow).
- There's no sales claim. The end card carries only the greeting and the handle.
- **Option:** add the usual yellow "Call / WhatsApp +91 90309 75889" button on the end card (the number is still unconfirmed by the client).

## How it's made
1. **Picture (free):** a copy of Reel 4's 3D stage (`Reel - Admission Maze/Working files/html/stage`), in a night version:
   - dark blue sky and moonlight instead of studio light;
   - the countdown lamps in gold;
   - a fast guide line, the college lit;
   - firework particles, drawn as additive sparks with gravity and fade and seeded so every render is the same, bursting on the beat;
   - the crane and push-in camera moves.
2. **Sound (free, numpy):** a bright celebratory marimba loop, with ticks on 3-2-1, a whoosh on zero, and a soft pop and crackle on each firework. The voice ducks nothing; the effects stay low.
3. **Voice (optional):** 2 lines, 2 takes each, ElevenLabs eleven_v3, Kanika `C2S5J6WvmHnrQWjUu6Rg` with `language_code "hi"`, as in Reels 3–4. Transcribed.
4. **CAST:** a new Reel Lab project. Stage clip (muted) + voice + music + text overlays + logo; the colour P watermark as a second file. Export, count frames, about −14 LUFS.

## Cost
| Item | About |
|---|---|
| 3D stage, music, effects, text, renders, exports | ₹0 |
| Voice (2 lines × 2 takes, if wanted) | about ₹1 (Reel 4's lines billed about ₹0.45 a take) |
| **Total** | **about ₹1, or ₹0 without voice. Suggested cap ₹10** |

## Honesty
- A greeting only: no claims, no "best", no guarantees.
- "The right path" is a wish, not a promise.
- No AI footage (the picture is modelled in code), so no AI line.

## Open items
- With or without the voice line?
- With or without the phone-number button on the end card?
