# Axiona Consulting: "Three Voices" reel (plan, waiting for "go")

**Status (21 Dec 2026):** "go" given for the first frames and the sample. **Opening sample (10.5 s, turns 1 and 2) done:** `../Axiona Consulting - Three Voices - opening sample (10.5s, STAND-IN voices).mp4`. Reel Lab project `a1deb928-787e-40f0-8b2a-df8f590c1c89`. Cost so far ₹94.0 (2 gpt-image first frames, 2 Omni clips of 6 s and 7 s, voices).
- First frames `fB.png`, `fC.png` (navy blazer, office). Clips `a1` (presenter) and `b1` (woman) are made.
- **Woman's voice: Maya** (`qdIY0qopatSZG5w9Uv0M`, owner's pick from 6 options, 21 Dec; Vanishree and Kanika sounded fake): Vanishree came out deep and robotic (Gemini 4/10 natural); Kanika scored 6/10 natural, 7/10 professional. Alisha tied on naturalness but was more mechanical.
- Checks: 316 frames, -14.6 LUFS, peak -1.4 dBFS, words right.
- Next: turns 3-7 (clips c1, a2, b2, c2, a3), end card, full reel.
**Brand:** Axiona **Consulting**. The round badge is in `brand/badge_round.png`. Same brief and claims as the "Workforce Partner" reel (`../../Reel - Workforce Partner/`).
**Audience:** business owners, operations, plant and HR heads with ongoing manpower needs.
**Goal:** stop the scroll with a question they've lived, show a *team* (three faces, one after another), and end on "Let's connect".
**Format:** 9:16, 1080×1920, about 40 s, English narration. IG + FB + LinkedIn.
**Look:** the same royal system as the first reel: navy and gold, serif subtitles with gold keywords, gold-edged wipes, grade and vignette, badge top-left, animated end card (`pic.py`, `fx.py`, `endcard.py` copied from Workforce Partner).

## The three people
| | Person | Photo | Voice (stand-in) |
|---|---|---|---|
| **A** | the presenter from the first reel (woman, black top) | `person_A_presenter_clean.png`, already professional | Riya Rao `vYENaCJHl4vFKNDYPr8y`, the same stand-in as reel 1 |
| **B** | woman, red top, selfie in a small room | `person_B_woman_red_top.png`: a close selfie with a lens flare and a patterned jacket | **Vanishree** `TmPeb2hSxdVrThJLywkg`: a different, natural Indian-English woman's voice |
| **C** | man, white shirt, on a street | `person_C_man_white_shirt.jpg`: a bright street behind him, white bars at the sides | **Nivaan A** `UksqaCE9jifDW7sC50OM`: a natural Indian-English man's voice |

**Professional look (you allowed face-only with professional attire):**
- **A** stays as she is (black turtleneck, office corridor).
- **B and C** get a new first frame (gpt-image from their photo as the reference): same face, **navy blazer over a white blouse/shirt**, the same modern office as A (white walls, warm wood, framed pictures), so the three look like one team. Hair, face and features are kept. The red top, the patterned jacket and the street are gone.
- **Risk:** AI re-dressing can drift a face. I check each first frame against the photo, and show you before the video is made.

## The hook: a question they've lived
**"Three people didn't turn up today. Who covers the shift?"**
- Her first frame, her first words, and "Who covers the shift?" in big gold serif. It starts at 0 s with no logo intro.
- Alternatives: "Your best employee just resigned. Who covers tomorrow?" or "It's Monday, 9 AM. Half your team is on leave. Now what?"

## Script and timing (each person speaks, then the next appears with a gold wipe; the order keeps rotating A → B → C)
| # | Who | Time | Says (subtitled, **bold** = gold keyword) | Framing |
|---|---|---|---|---|
| 1 | **A** | 0–4.5 s | "**Three people** didn't turn up today. Who **covers the shift**?" | tight |
| 2 | **B** | 4.5–10.5 s | "Staff **shortages**. Delayed **replacements**. **Attendance** issues. **Payroll** chaos." | wide, counting on fingers |
| 3 | **C** | 10.5–17.5 s | "Operations run **better** when your **workforce** is **organised**. That's what we do, at **Axiona Consulting**." | medium |
| 4 | **A** | 17.5–23.5 s | "We handle **staffing** and **deployment**, **recruitment** and **replacements**, and **contract workforce**." | medium, open palm |
| 5 | **B** | 23.5–29 s | "**Attendance** and **payroll**, **documentation** and **onboarding**, and **statutory compliance**." | tight |
| 6 | **C** | 29–37 s | "And you get **one dedicated expert**, who handles **everything**, **end to end**, at a **cost that works** for your business." | wide, one finger on "one" |
| 7 | **A** | 37–40 s | "Ongoing **manpower needs**? Let's **connect**." | medium, a small nod |
| end | | 40–42.5 s | Dissolve to the end card: the round badge, "Ongoing manpower needs?", gold button **Let's connect**, *Some scenes in this video were made with AI.* | |

**Rotation device:** three small gold dots in the top-right corner. The current speaker's dot is lit, so the viewer reads "a team of three".
**Sound:** a bed made in code (no licensed music), a soft tick on each wipe, and a low hit as the badge lands. About −14 LUFS, peak < −1 dBFS.

## AI vs real
- **Real:** three real people's photos (sent by the client), the badge, all text.
- **AI (Gemini Omni):** a short talking clip for each turn (7 clips), each started from that person's own first frame, which keeps the face. Their lips move to the words.
- **AI (gpt-image):** the navy-blazer first frames of B and C.
- **Voices:** Omni writes each clip's speech, and speech-to-speech converts it into the gender-matched stock voice, which keeps the lip-sync.

## Claims
Everything is from the client's brief, as in reel 1: the six services, "operations run better when your workforce is organised", and "one dedicated expert" (still unconfirmed in writing). "Three people didn't turn up today" is a *hypothetical question*, not a claim about anyone. No "lowest cost", no numbers, no guarantees.

## Open items (needed before posting; the first frames and sample don't wait on them)
1. **Who are B and C**, and are they Axiona Consulting team members? Their **written OK** to be shown, and to be animated with AI. Names and roles if you want labels.
2. **Voices:** these are stock stand-ins, *not for posting*. Real people speaking need their **own cloned voice** and their approval of every word. A 1–2 min voice note from each of the three (A's is already pending from reel 1).
3. CTA contact (WhatsApp/phone/email) and the hook choice.

## Cost (paid generations, shared wallet)
| Item | Est. |
|---|---|
| First frames for B and C (gpt-image, 2 tries each) | ₹6 |
| 7 Omni talking clips: 6 + 7 + 8 + 7 + 6 + 9 + 5 = 48 s at ₹7 | ₹336 |
| Speech-to-speech and checks (7 clips, 3 voices) | ~₹10 |
| **Total** | **≈ ₹352** |

**Proposed budget cap: ₹450** (room for 1–2 clip retakes). Cost is reported after every step.

## Order of work after "go"
1. Make the first frames of B and C. Show them to you, and check the faces against the photos.
2. **Opening sample (about 11 s, turns 1 and 2: A's hook and B)** with the gold wipe, subtitles and the speaker dots: about ₹95.
3. Then turns 3 to 7, the end card and the full reel (about 40 s).
4. QC: contact sheet, every line transcribed, the voices checked against each person's gender, frame count, loudness. Then deliver: MP4, covers, notes and caption. File it in `Videos\Axiona\Week 20 Dec - 27 Dec\` and add the watermarked copy.
