# Axiona Consulting: "Three Voices" reel, full v1 (21 Dec 2026)

**File:** `Axiona Consulting - Three Voices - full v1 (44.3s, STAND-IN voices).mp4`. 9:16, 1080×1920, 44.3 s, 1,330 frames, −14.7 LUFS, peak −1.0 dBFS.
**Watermarked copy:** `… + Prometrix watermark.mp4` (colour P bottom-right). It's also in `CLIENT\Videos\Axiona\Week 20 Dec - 27 Dec\Axiona - Three Voices.mp4` with its caption `.txt`.
**Covers:** `cover.jpg` (9:16) and `cover 3x4-safe.jpg` (badge and "Who covers the shift?" inside Instagram's 3:4 crop).

> **Not for posting yet.** Three real people speak on camera, but all voices are **stock stand-ins**. Each person needs their **own cloned voice** (a 1–2 min voice note each) and must approve every word. B and C also need to confirm they work with Axiona Consulting and approve their AI-animated, re-dressed likeness.

**Idea:** three faces take turns (A presenter, B woman, C man; the order rotates A B C A B C A). The reel opens on a question the audience has lived, so they stop scrolling: **"Three people didn't turn up today. Who covers the shift?"** Three dots top-right show who is speaking.

| Time | Who | Says (**bold** = gold keyword in the subtitle) |
|---|---|---|
| 0–4.1 | A, close-up | "**Three people** didn't turn up **today**. **Who covers the shift?**" |
| 4.1–10.5 | B, wide, counting | "**Staff shortages. Delayed replacements. Attendance issues. Payroll chaos.**" |
| 10.5–17.5 | C | "Operations run **better** when your **workforce** is **organised**. That's what we do, at **Axiona Consulting**." |
| 17.5–23.9 | A | "We handle **staffing** and **deployment**, **recruitment** and **replacements**, and **contract workforce**." |
| 23.9–29.6 | B, close | "**Attendance** and **payroll**, **documentation** and **onboarding**, and **statutory compliance**." |
| 29.6–38.3 | C, wide then close | "And you get **one dedicated expert**, who handles **everything**, **end to end**, at a **cost** that **works** for your **business**." |
| 38.3–41.3 | A | "Ongoing **manpower needs**? **Let's connect**." |
| 41.3–44.3 | End card | Round badge, "Ongoing manpower needs?", gold button **Let's connect**, *Some scenes in this video were made with AI.* |

**Look:** the royal system of the first reel: grade and navy vignette, gold-edged wipe at every turn, subtitles with gold keywords (word times from forced alignment), round badge top-left. Sound: bed made in code; ticks stop on "Who covers the shift?"; no licensed music.

## People and voices (all stand-ins)
| Person | Photo | First frame | Voice |
|---|---|---|---|
| A, presenter | `fP.png` (reel 1) | her own photo | Riya Rao `vYENaCJHl4vFKNDYPr8y` |
| B, woman | selfie in a red top | gpt-image: same face, **navy blazer, office** | **Maya** `qdIY0qopatSZG5w9Uv0M` (owner's pick of 6; Vanishree and Kanika sounded fake) |
| C, man | white shirt on a street | gpt-image: same face, **navy blazer, office** | Nivaan A `UksqaCE9jifDW7sC50OM` |
- Omni made each clip with the person's lips; speech-to-speech (looser settings: stability 0.35, no noise removal) turned it into the gender-matched voice, keeping the timing.
- Gemini on the full export: every word right, voice gender matches the face in all 7 turns, same voice for the same person, subtitles match. It rated naturalness 6/10 and lip-sync 6/10 on a 540p proxy (the AI mouth is slightly smoothed). Voice options for B are in `Voice options/Woman line/`.

## Claims
Same as reel 1 (client's brief): six services, "operations run better when workforce is organised", "one dedicated expert" (unconfirmed in writing). No "lowest cost" (we say "a cost that works for your business"), no numbers, no guarantees. The hook is a question, not a claim.

## Open items
1. A voice note from each of the three people, and their approval of every word.
2. B and C: are they Axiona Consulting team? Written OK for the AI likeness. Names/roles if a label is wanted.
3. CTA contact (WhatsApp/phone/email) for the end card and caption.
4. Written OK for "one dedicated expert, end to end".
5. 44.3 s, over the 35–40 s target. I trimmed only the holds after each line; no pauses were squeezed.

## Made with
Reel Lab project `a1deb928-787e-40f0-8b2a-df8f590c1c89`. Omni clips a1 b1 c1 a2 b2 c2 a3 (each from that person's own first frame: `fA.png`, `fB.png`, `fC.png`); `pic.py` (turns, wipes, dots, subtitles `chunks`), `fx.py`, `endcard.py`, `bed.py`, `tl.py`, `cast_export.py`. Text is baked into the picture (CAST can't animate text); to edit a word, change `chunks` in `pic.py` and re-render (about 20 min). A light limiter was applied to the exported audio (peak was −0.8 dBFS).
**Cost:** ₹353.00 recorded (7 Omni clips = 48 s, 2 gpt-image, voice takes), plus speech-to-speech and alignment calls CAST doesn't record (CAST-ISSUES).
