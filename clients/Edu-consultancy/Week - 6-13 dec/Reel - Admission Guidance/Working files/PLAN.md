# Edu Consultancy, Reel 1: "Can you afford a wrong admission?"

Plan v2, 11 Dec 2026 (v1 kept as `PLAN_v1.md`).

## Progress
- **11 Dec: the opening 10 s is made** (`..\EDU_Reel1_opening_10s_v1.mp4`). It is waiting for approval before the two extensions.
  - CAST project: "Edu Consultancy - Can you afford a wrong admission? (9:16)" (`cd04fe7c-81eb-4b8f-8dd5-c21f502e7409`).
  - Clip 1: `f518997c-f906-4705-9cd8-b5b2d1b7bb33`. Extend it, don't regenerate it.
  - First frame: `img1`.
- **Clip 1 transcript:** word for word as scripted (`clip1_transcript.json`).
- **What changed from the plan:**
  - **The presenter ends up centred.** He starts on the left third, but the push-in re-centres him.
  - **The layout follows from that:**
    - logo top-right (x 0.895, y 0.085);
    - headline as a black card over his shirt (y 0.725);
    - question pills as black pills stacked on the right beside his head (right edge 0.965, y 0.205–0.385).
  - **Captions in this segment:**
    - The headline and the pills stand in for subtitles.
    - Only line 1 has a subtitle (y 0.64, thin outline).
  - **Sound:**
    - A synthesized pop (`graphics/pop.wav`) plays on each pill.
    - There is no music bed yet.
- **11 Dec: the full reel is made** (`..\EDU_Reel1_full_31s_v1.mp4`): 31.5 s, a 29 s take plus a 3 s end card with a 0.5 s crossfade.
  - The take is clip 1 + Extend 1 (`b2302edc…`) + Extend 2 (`67fdde30-11ee-42b2-9e04-a3ba2e4c7b3c`, the whole 29 s take). The timeline uses the Extend 2 clip.
  - **Transcript:** word for word as scripted (`take_transcript.json`). Extend 1 ran out of time before "process", so Extend 2 opens with it; the join is seamless.
  - **Camera:** smooth moves instead of cuts (it eases back at 10 s). There is no phone prop: he points to the camera on "Call or WhatsApp us".
  - **Graphics:** all are PNG overlays. The positions and times are in `graphics/layout.py`, and `graphics/build2.py` rebuilds the timeline.
  - **Sound:** synthesized pop, whoosh (at 10.75 s) and chime (end card).
  - **Loudness:** −14.5 LUFS, peak −1.4 dBFS.
  - **Still to do:**
    - **Music:** no bed yet. Add a licensed track in CAST, or Instagram music at upload, at a low level under the voice.
    - **Client confirmations:** see the open items below (number, courses, "100% free", AI presenter).
  - **Cost:** about ₹70 for the opening and about ₹130 for the two extensions, so about ₹200 in all.
Brand facts: `..\..\Brand notes.md`. Sample breakdown: `..\..\Sample reference\gemini_analysis.md`.

**Brief:** the same kind of reel as the client's sample (a presenter talking to camera, question pills, course chips, a Call/WhatsApp ending), but clearly better and about 30 s.

- **Format:** 9:16, 1080×1920, about 31 s (28 s presenter + 3 s end card). For Instagram Reels and WhatsApp status.
- **Audience:** students after Class 12 or a degree, and their parents. All UG and PG courses, across India (their bio).
- **Language:** Indian English, like the sample.

## What changed from v1
- **One continuous take instead of 3 separate clips.** Omni 1.2 makes a 10 s clip, then extends it twice (+10 s, +8 s). An extension continues the same take, so the face, the voice and the room stay identical. Separate clips risk a slightly different voice in each one. The angle changes come from cuts written into the prompt.
- **Graphics appear on the word. They don't animate.** CAST's editor shows a text or image from its start time to its end time. It has no pop, slide or fly-off. A pop sound on each appearance makes up for most of that. An optional upgrade is listed at the end.
- **Framed for the graphics.** The presenter stands left of centre, so the pills and chips sit in empty space on the right and never cover his face.
- **Instagram safe zones.** The top bar, the right-hand buttons and the bottom caption area are kept clear. The subtitles sit higher than CAST's default.
- **Burned-in subtitles.** Most people watch with the sound off. The sample had no subtitles.
- **A Hinglish version is not cheap.** Omni makes the lips together with the speech, so another language means new takes (about ₹200). The graphics and end card can be reused.

## What we keep from the sample, and what we fix
| Sample | Ours |
|---|---|
| No brand anywhere | Logo (white box, like their post) on screen the whole time; big logo on the end card; their black, white and yellow throughout |
| Soft opening ("Are you looking to get admission…") | The hook from their own post, both spoken and on screen from frame 1: **Can you afford a WRONG admission?** |
| One locked-off shot for 15 s | A slow push-in, then 2 cuts (wider, then closer), all in one take |
| Robotic AI voice, warping around the mouth | Omni makes the face and voice together, so lips match; natural Indian English; we audition takes |
| Chips over his chest and face; "MCA" ×3 | Each chip once, in the empty space to his right |
| Someone else's name and number, "Bangalore" | Their own number; "across India" |
| Grammar slip ("other college") | Script checked word by word |
| No sound design | Light music bed, a pop on each chip, a whoosh on "Don't worry", a chime on the end card |

## Script: 70 words, 28 s of speech (about 2.5 words per second, calm and clear)
| Time | Spoken (presenter to camera) | On screen |
|---|---|---|
| 0–3 s | "Choosing a college this year? Stop." | Headline from frame 1: **CAN YOU AFFORD A WRONG ADMISSION?** ("WRONG" in yellow) |
| 3–5 s | "Can you afford a wrong admission?" | The headline stays |
| 5–10 s | "Which course? Which college? What are the fees? How does admission even work?" | 4 pills appear one per question, stacked on the right: *Which course?* · *Which college?* · *Fees?* · *Admission process?* |
| 10–12 s | "Don't worry." | The pills and headline go. A **DON'T WORRY** badge (black on yellow) appears |
| 12–15 s | "At Edu Consultancy, we guide you from start to finish:" | Under the badge: *Complete admission guidance* |
| 15–20 s | "the right course, the right college, fees, scholarships and the full admission process." | 5 white chips with a yellow tick appear one per item: *Right course · Right college · Fee details · Scholarships · Admission process* |
| 20–23 s | "All UG and PG courses, across India," | The chips change to course chips: *B.Tech · MBA · MCA · BBA · Degree* (wording to be confirmed), and a line *All UG & PG · Across India* |
| 23–26 s | "and our guidance is 100% free." | A large **100% FREE GUIDANCE** badge |
| 26–28 s | "Call or WhatsApp us today." | A yellow bar near the bottom: 📞 *Call / WhatsApp +91 90309 75889* |
| 28–31 s | (music and chime) | **End card:** black background, logo large in a white box, *Begin your career the right way* (echoing their bio), a yellow button with the number, and @edu_educationalservices |

"Edu" is said **ED-yoo**, unless the client says "E-D-U".

## Screen layout (1080×1920)
- **Logo:** top-left, in a white rounded box, about 18% of the width, just below Instagram's top bar (about y 0.10).
- **Headline / DON'T WORRY badge:** across the top band (about y 0.17–0.24), in Poppins SemiBold.
- **Presenter:** chest-up, his face at about x 0.35, y 0.38.
- **Pills and chips:** a column on the right (x 0.62–0.92, y 0.30–0.58). This stays above Instagram's like/comment buttons, which start at about y 0.62.
- **Subtitles:** white text with an outline, at about y 0.72. **Not** CAST's default y 0.92, because Instagram's caption area covers the bottom 20%.
- **CTA bar:** at about y 0.66 during 26–28 s. The subtitles are hidden for those 2 s so the two don't overlap.

## The presenter and the shot (Omni 1.2, its own voice)
- **Who:** a young Indian man, about 28, warm and confident, in a crisp white shirt.
  - His face must be **different from the sample's actor**, who is a stock avatar. We won't copy a real person.
  - He is never named.
  - A woman presenter is an easy alternative if the client prefers.
- **Where:** a bright, modern counselling office with bookshelves, a plant, a window and **one mustard-yellow armchair** in the soft-focus background. The yellow ties the room to the brand colour.
- **First frame:** an image made from text, 9:16. It shows him standing left of centre with clear space on his right, and has no text, logos or signs.
- **The take** (Clip Studio › Frames → Video, then Extend twice). Each prompt has timed beats and the exact lines:
  - **Clip 1 (0–10 s):** a slow push-in from medium to medium close-up, reaching it on "Stop." He counts the 4 questions on his fingers.
  - **Extend 1 (10–20 s):** a cut to a slightly wider shot. He relaxes and smiles on "Don't worry", and gestures with open hands.
  - **Extend 2 (20–28 s):** a cut back to a closer shot. On "Call or WhatsApp us" he lifts a phone (screen facing away), then smiles at the lens.
  - Every prompt says: Indian English accent, natural conversational pace, **no background music, no on-screen text**.
- **The gate:** an extension continues Clip 1, so Clip 1 must be approved **before** anything is extended. If Clip 1 is redone, both extensions are redone too.
- **Checks:**
  - Transcribe every take and compare it word by word with the script.
  - Keep Omni's own voice if it is clear. If it isn't, run ElevenLabs speech-to-speech with Nivaan, which keeps the lip timing.
- **Added in CAST's Editor, never by Omni:** the logo, every pill, chip and badge, the subtitles, the number, the end card, the music and the sound effects.

## Graphics and sound (built in CAST's Editor)
- **Badges and chips** (DON'T WORRY, the ✓ chips, 100% FREE, the CTA bar): made as transparent PNGs with rounded corners and icons, then placed as overlays. Text boxes in the editor are square and the fonts may lack ✓ and 📞, so PNGs are safer.
- **Pills and short lines:** can be plain text items with a background box (white at 85%, black text).
- **End card:** one 1080×1920 PNG plus text items, joined to the footage with a crossfade.
- **Audio:** an upbeat royalty-free music bed at about 10–12% volume under the voice, with fade in and out. A soft pop on each chip, a whoosh at 10 s, and a chime at 28 s. These files still need to be sourced.

## Cost
- Omni 1.2: 28 s at about $0.07/s, about ₹175. The first frame is about ₹5.
- Allow for one retake of a 10 s segment.
- **Estimate about ₹200–250, cap ₹350.**
- **The opening comes first:** Clip 1 with its graphics (about 10 s, about ₹65). The two extensions follow after your OK.

## Honesty checks
- **"100% free guidance"** is their own claim (on their Instagram post). We keep it, but the client should confirm.
- **"All UG and PG courses, across India"** comes from their bio. The named courses need confirming.
- We say nothing about guaranteed admission, being "the best", college names, rankings or numbers of students.
- The AI presenter needs the client's OK. Their own sample also used one.

## Open items for the client
1. The number for the CTA and end card: +91 90309 75889, from their post?
2. "Across India", or one city like the sample's Bangalore?
3. Which 5 courses go on the chips?
4. Is the name said "ED-yoo" or "E-D-U"? And on screen, is it "Edu Consultancy" or "EDU Consultancy"?
5. A male or female presenter? Is AI OK?
6. A PNG or SVG of the logo, if they have one. Otherwise we cut the JPG out ourselves.

## Optional CAST upgrade (not needed for this reel)
A "pop in" option for text items: a quick fade plus a scale from 85% to 100%. It would use ASS `\fad` and `\t` in `reel_render.py`, with the same effect in `editor.js` so the preview matches. This would bring CAST to the sample's animated look on every future reel. It's about half a day of work, including the preview parity test.
