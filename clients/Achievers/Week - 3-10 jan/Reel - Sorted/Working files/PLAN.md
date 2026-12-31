# Achievers Studio: "Sorted." reel, plan v1 (31 Dec 2026)

**Brief:** the teammate wants a reel like @the.lazystudio's "Need a logo? Sorted." (instagram.com/reel/DfFEMw3BPui, 16 s), after asking for a format different from the three AI-host reels.

**What the reference does:** pure kinetic type on a plain dark screen, no footage. A small red ball on a thin string swings like a pendulum. Each swing wipes a grey question ("Need a logo?") into a bold white answer ("Sorted."), and the ball comes to rest as the answer's full stop. Six questions, about 2.3 s each, then "DM us." with the ball as the full stop. A voice reads only the questions. The studio's name stays small at the bottom.

**Our version:** the same mechanic, in Achievers' own look, so it's ours and not a copy of their brand.
- **The pendulum is a podcast mic** hanging on its cable: a small yellow mic whose round head is the full stop.
- **Background:** Achievers deep blue `#062B73`. Questions are pale blue-grey; answers are bold white (Anton, the brand font); the mic is brand yellow `#FFC928`.
- **Bottom, the whole time:** the Achievers.Studio logo and a small line "PODCAST STUDIO · RAMPRASTHA, GHAZIABAD".
- **No host, no AI footage, no AI people.** It's an HTML stage rendered frame by frame (the Kreo method), so nothing needs the client's OK for AI people.

## Beats (about 20 s, 9:16). v2, 31 Dec: short questions first, then longer ones (teammate: "start with one or two word questions, then long; it feels good and curious")
Each pair lasts as long as its question needs: the voice reads the question as the mic swings in, then "Sorted." lands on the swing back.
| # | Question (voice reads it, on screen in pale blue) | Answer (on screen, white) |
|---|---|---|
| 1 | "Podcast?" | Sorted. |
| 2 | "Lights?" | Sorted. |
| 3 | "Achhe mics?" | Sorted. |
| 4 | "Camera bhi?" | Sorted. |
| 5 | "Guest ke saath record karna hai?" | Sorted. |
| 6 | "Recording ki files usi din chahiye?" | Sorted. |
| 7 | "Podcast shuru karna hai... par setup nahi hai?" | Sorted. |
| end | (voice: "WhatsApp karo.") | **WhatsApp karo.** with the mic as the full stop; below it "₹999/hour se · 98990 91521 · 98992 71521" |

Alternatives for the answer word if "Sorted." feels too close to the reference: "Ho jayega." or "Ready."

## Claims (website draft + client's WhatsApp of 18 Dec, as checked for "Naya Saal")
| Line | Source |
|---|---|
| Lights, mics | "professional lighting, broadcast-grade microphones"; Gold adds Hollyland collar mics, Platinum the Deity mic |
| Camera | Platinum package adds the camera |
| Guest | every package is a setup for two |
| Files the same day | FAQ: "Raw audio and, with Platinum, raw video are handed over at the end of your slot" |
| ₹999/hour | Silver package price |
| Numbers, place | 98990 91521 / 98992 71521 (WhatsApp), Ramprastha, Ghaziabad |

No "best", no guarantee. No AI footage, so no "made with AI" line.

## Sound
- Voice (v2, teammate: "keep the voice same as it uses"): the reference is a young man, casual, confident and punchy (Gemini). We match the style with a young Hindi male library voice, not the person: auditioned Bunty Fun Podcast Host `3OUAuH7CeDSQhCCijs1Y`, Rinku `7bSkifVKziSjY8X32KJd`, Aarush `PGnJCOJM679NpBwi71JI`, Viraj Viral Ad `pHG3exaXQt8bmTWbaVOs`, Shubham `983MWEFpvTx7pRXpZTVF`, Taksh `hr8Jn6R7mrb0ncJHDryQ` (v3, language_code hi, stability 0.5, no tag). 2 takes per line, transcribed with Sarvam.
- A swish and a soft thud on each swing, like the reference.
- A light music bed under it (code-made, ₹0).

## How it is made
`stage/reel.html` with a `render(t)` timing table, rendered in Chrome with `~/pwenv` (Playwright) at 30 fps, then assembled in a **new** CAST Reel Lab project with the voice, the bed and the colour P watermark; exported with `cast_export.py`.

## Cost
Voice only: about 8 lines × 2 takes ≈ ₹6–8. Render, music and export ₹0. Budget cap to confirm.

## Open items
1. Teammate's "go", the budget cap, and the answer word (Sorted. / Ho jayega. / Ready.).
2. Client to confirm the ₹999 price is still current.

## Progress
- 31 Dec: CAST project `e1c2bf28-b600-4fb9-8ac7-d0257061e623` (state.json). Voice audition, 6 voices × 3 lines: ₹2.58.
