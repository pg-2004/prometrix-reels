# Edu Consultancy: "Can you afford a wrong admission?" reel, full v1 (11 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `EDU_Reel1_full_31s_v1.mp4`: the clean export. 9:16, 1080×1920, 31.53 s, 946 frames at 30 fps, −14.5 LUFS, peak −1.4 dBFS.
- `EDU_Reel1_full_31s_v2_watermark.mp4`: the same reel with the **colour** Prometrix P, bottom-right. 946 frames, −14.5 LUFS.
- `EDU_Reel1_opening_10s_v1.mp4`: the opening sample sent for approval.

The frame count matches the timeline (29.03 s take + 3 s end card − 0.5 s crossfade = 31.53 s), so the export lost no frames.

**Covers:**
- `cover.jpg`: full 9:16, the frame at 3.5 s with the hook card **CAN YOU AFFORD A WRONG ADMISSION?** and his worried look.
- `cover 3x4-safe.jpg`: the same moment rebuilt from the raw take, with the logo moved down (y 0.085 → 0.19) so the logo and the hook both sit inside Instagram's 3:4 grid crop. `Working files\make_covers.py` builds both.

**Format:** copied from the client's own sample, at their request: a presenter talking to camera, question pills, check chips, course chips and a Call/WhatsApp ending. It is therefore **not** in the house style (serif, no boxes). It uses their black, white and yellow, Biryani Black for headlines and Poppins SemiBold for pills.

**Idea:** the hook from their only Instagram post, "Can you afford a wrong admission?", followed by the student's questions, then "Don't worry", what they help with, and the free-guidance offer.

## Caption (suggested)
> Choosing a college this year? Stop. Can you afford a wrong admission?
>
> Which course, which college, what fees, how admission works: we guide you from start to finish. All UG and PG courses, across India. Our guidance is 100% free.
>
> 📞 Call / WhatsApp +91 90309 75889
> Some scenes in this video were made with AI.

Hashtags: #Admissions #CollegeAdmission #CareerGuidance #UGCourses #PGCourses #BTech #MBA #MCA #EduConsultancy

## What's on screen
| Time | Spoken (AI presenter) | On screen |
|---|---|---|
| 0–5 s | "Choosing a college this year? Stop. Can you afford a wrong admission?" | Black card over his shirt: **CAN YOU AFFORD A WRONG ADMISSION?** ("WRONG" in yellow). Subtitle for line 1 only. |
| 5–11 s | "Which course? Which college? What are the fees? How does admission even work?" | 4 black pills stacked top-right, each with a pop: *Which course? · Which college? · What fees? · Admission process?* |
| 11–15.5 s | "Don't worry. At Edu Consultancy, we guide you from start to finish." | Yellow **DON'T WORRY!** badge (with a whoosh) + *Complete admission guidance* |
| 15.5–21 s | "The right course, the right college, fees, scholarships, and the full admission process." | 5 check chips: *Right course · Right college · Fee details · Scholarships · Admission process* |
| 21–23.6 s | "All UG and PG courses across India." | 4 yellow course chips: *B.Tech · MBA · MCA · Degree courses*, and *All UG & PG courses / Across India* |
| 24.5–26 s | "And our guidance is 100% free." | Big yellow **100% FREE GUIDANCE** |
| 26–28.5 s | "Call or WhatsApp us today." (he points to the lens) | CTA pill: 📞 *Call / WhatsApp +91 90309 75889* |
| 28.5–31.5 s | (chime) | **End card:** logo in a white box, *Begin your career / the right way*, a yellow number button, *100% free admission guidance · All UG & PG*, @edu_educationalservices |

## The presenter and the take
- **An AI presenter**, a young Indian man in a white shirt in a bright counselling office with a mustard armchair. He is a made-up person, not the sample's stock avatar, and is never named.
- **One continuous Omni 1.2 take:** Clip 1 (10 s), then Extend 1 and Extend 2, so the face, voice and room never change. Extend 1 ran out of time before "process"; Extend 2 opens with it, and the join can't be seen or heard. The timeline uses only the Extend 2 clip (the whole 29 s take).
- **Voice:** Omni's own Indian-English voice. Transcribed (`take_transcript.json`): word for word as scripted.
- **Sound:** synthesized pop, whoosh and chime. **No music bed yet.**

## Claims, checked against their Instagram bio and post
- "All UG and PG courses", "across India": their bio ("Admissions Across India, ALL UG AND PG COURSES").
- "100% free": their post ("100% FREE").
- The number +91 90309 75889: their post.
- **Not claimed:** guaranteed admission, "best", college names, rankings, numbers of students.
- The course chips (B.Tech, MBA, MCA, Degree courses) are **our pick**. They need confirming.

## Open items (client)
1. **An AI presenter in their ad:** they need to OK it (their own sample used one).
2. **"Some scenes made with AI" is not on screen yet.** Add it as small text on the end card in the CAST editor, or at least in the caption (as above).
3. Confirm the number, "across India" (vs one city) and "100% free".
4. Which courses go on the chips?
5. "ED-yoo" or "E-D-U"? On screen, "Edu Consultancy" or "EDU Consultancy"?
6. A PNG or SVG logo, if they have one. We cut the JPG out ourselves.
7. **Music:** add a licensed bed in CAST at about 10–12% under the voice, or pick Instagram music at upload.

## Cost
About ₹70 for the opening (first frame + Clip 1) and about ₹130 for the two extensions: **about ₹200 in all** (cap ₹350).

## Files
- **`Working files\`:**
  - `PLAN.md` (v2, with progress), `PLAN_v1.md`, `first_frame.png`, `clip1_transcript.json`, `take_transcript.json`, `state.json` (every CAST id), `make_covers.py`
  - `graphics\`:
    - `mkgfx.py` / `mkgfx2.py` / `mkcard.py`: draw the PNG pills, chips, badges and end card with PIL.
    - `layout.py`: each overlay's time and position.
    - `build2.py`: uploads the overlays and rebuilds the CAST timeline.
    - The scripts expect the PNGs and WAVs in a `gfx\` subfolder, plus an `asset_ids.json`; `state.json` now holds those ids. The pop/whoosh/chime WAVs are not in git, but are in CAST as assets.
    - Rebuilding the timeline with `build2.py` drops the watermark, so re-run `tools/add_watermark.py` after it.
- **CAST project:** "Edu Consultancy - Can you afford a wrong admission? (9:16)", `cd04fe7c-81eb-4b8f-8dd5-c21f502e7409`.
