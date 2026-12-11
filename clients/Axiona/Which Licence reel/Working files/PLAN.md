# Axiona Health: "DHA, DOH, MOH… which one is yours?"

Plan v1, 10 Dec 2026. Second Axiona reel, the "which licence" explainer. Reel Lab project `dccdc062-cb6d-45ed-88c6-34d588e21d7e`.

- **Format:** 9:16 at 1080×1920, about 30 s, for Instagram Reels and WhatsApp status.
- **Audience:** Indian doctors and nurses only.
- **Goal:** the viewer learns that the authority depends on where they want to work, and messages Axiona to ask which one is theirs.
- **Look:** all motion graphics in navy #031634 and gold #DBA233, the same look as the DHA reel's step rail. There are **no AI people and no Omni footage**.
- **Voice:** Ishan (`N09NFwYJJG9VSSgdLQbT`) on eleven_v3, so it sounds like the same series as the DHA reel.

## Voiceover (about 60 words)
| # | Line |
|---|---|
| h1 | DHA? DOH? MOH? SCFHS? OMSB? |
| h2 | Which one is yours? |
| h3 | It depends on one thing: where you want to work. |
| r1 | Dubai? That's DHA. |
| r2 | Abu Dhabi? DOH. |
| r3 | The northern emirates? MOH. |
| r4 | Saudi Arabia? SCFHS. |
| r5 | And Oman? OMSB. |
| k1 | Each one has its own exam, and its own process. |
| k2 | Not sure which one is yours? Tell us where you want to work, and we'll guide you from there. |
| k3 | Message Axiona Healthcare on WhatsApp today! |

## Beats
| Time | Picture | On screen |
|---|---|---|
| 0–4 s | The five acronyms slam in one by one on navy and pile up, each with a tick | DHA · DOH · MOH · SCFHS · OMSB |
| 4–6 s | They shuffle into a stack and a gold "?" lands | "Which one is yours?" (big serif) |
| 6–9 s | A gold map pin drops. The acronyms slide right, into a column of dim gold chips. | "Where do you want to work?" |
| 9–20 s | A board with five rows. As each row is named, the place lights up on the left in white serif, a gold line draws across, and its acronym chip turns solid gold. | Dubai → DHA · Abu Dhabi → DOH *(formerly HAAD)* · Northern Emirates → MOH · Saudi Arabia → SCFHS · Oman → OMSB |
| 20–23 s | Under the board, three small tags appear: "own exam", "own documents", "own process" | none beyond the tags |
| 23–27 s | The board folds away and the Axiona logo forms, as in the DHA reel | "Not sure which one is yours?" |
| 27–31 s | End card: big logo, line, gold WhatsApp button, handle | Ask us which licence is yours / WhatsApp +91 95828 99939 / @axionahealthcare |

The logo badge sits top right until the logo reveal. The places are in Cast Serif, and the acronyms and chips in Poppins. The end-card line, button and handle are CAST text items, so they can be edited.

## Made how
- The picture is rendered frame by frame in Python (the DHA reel's toolkit), uploaded to CAST as a clip, then the voice, music, badge and texts are put on the CAST timeline and exported.
- Voice: 2 takes per line. Each take is transcribed on its own with Gemini, and the clearest is picked. The acronyms must be said letter by letter.
- Music: a numpy bed (no paid music) at 100 bpm, with a tick on each acronym, a pluck on each lit row and a riser into the logo. Mixed to −14 LUFS.

## Cost
Voice only: 11 lines × 2 takes is about ₹8–12, plus Gemini checks. **Cap ₹30.** No Omni and no images.

## Honesty checks
- DHA covers Dubai. DOH is Abu Dhabi's Department of Health, formerly HAAD.
- MOH means MOHAP, the licensing authority for the northern emirates. **Sharjah is left out on purpose:** the Sharjah Health Authority (SHA) is taking over licensing there.
- Saudi Arabia means SCFHS (classification and registration, with a Prometric exam).
- Oman means OMSB, which runs the exam; the Ministry of Health issues the licence. The reel names the authority you deal with, so it says "OMSB", as Axiona's own bio does.
- "Its own exam": DHA and MOH use Prometric, DOH uses Pearson VUE, SCFHS and OMSB each run their own Prometric exam. All are different exams.
- No guarantee of a licence, job or visa. No flags, no authority logos and no salary.

## Open items (the same as the DHA reel)
1. Which WhatsApp number? 95828 99939 is on the card.
2. Should the voice say "Axiona Healthcare" or "Axiona Health"?
3. The logo file is the 640px Instagram copy.
4. Does Axiona handle all five? Their bio lists DHA, DOH, MOH, OMSB and SCFHS, so yes, but confirm.
