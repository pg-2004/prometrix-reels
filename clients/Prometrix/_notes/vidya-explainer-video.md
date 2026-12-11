<!-- Prometrix VIDYA 16:9 explainer for prometrix.ai/agent/vidya: FULL FILM v1 (2:31) delivered 2026-11-30 (user loved v2 opening); HTML-stage method, Nivaan voice, ElevenLabs Music, demo-VIDYA captures -->

**Brief (2026-11-28):** a 2:30–3:00 16:9 "why buy VIDYA" video for the VIDYA buying page (Meta-ads leads land there). Sample first; the full film waits for the user's approval.

**v1 (15 s), rejected on 2026-11-30.** The user said the AI-generated tired-owner shot "won't go to prometrix.ai site". They liked the logo and the real-UI shots. They asked for:
- a Prometrix logo reveal;
- a short Prometrix intro that hands over to VIDYA;
- catchy problem→answer beats (their examples: attendance, timetable, reporting to parents);
- a very impressive, emotional, human voice, where "pause, pitch, gasp must be felt".

See [prometrix-brand-video-style](../../../clients/Prometrix/_notes/prometrix-brand-video-style.md).

**v2 opening, made 2026-11-30** (`CLIENT\Prometrix\VIDYA Explainer Video (16x9)\VIDYA Explainer - opening sample v2.mp4`, 34.9 s, −14.7 LUFS):
1. Prometrix logo from the site's SVG, with the bars rising.
2. A 3D ring of the 13 real agents, narrowing to VIDYA.
3. Three beats on real screens: roll-call taps (Diya and Yash absent), clash notes snapping into the timetable week, parents chips into a phone showing VIDYA's real templates.
4. Close: "So you can get back to your real work — teaching."

The storyboard .md was rewritten for v2; `Voice options\` holds the Irina and Nivaan auditions. The voice cost ₹9.64; nothing else was paid.

**Method:**
- **Animation:** one HTML page (`scratchpad/vidya/stage/opening.html`, a `render(t)` driven by timing table `T`), rendered frame by frame in system Chrome with Playwright in a scratch venv (`scratchpad/pwenv`, `channel="chrome"`), then uploaded as one clip. The Playwright MCP was gone that session.
- **Voice:** ElevenLabs v3 with stability 0.0 ("Creative") and inline tags ([sighs], [short pause], [warmly]); none were read aloud. Library voices **Nivaan A** (`UksqaCE9jifDW7sC50OM`, male, hi-IN, the more pitch movement) and Irina (`o6qTxWUeRyzRYZyUNDVJ`). The script is `vo3.py`.
- **Sync:** word times from the with-timestamps alignment set `T`.
- **Sound:** a numpy bed (`bed.py`: pad plus cue SFX).
- **Calling the ElevenLabs Music API was blocked by the permission classifier**, so it needs the user's explicit OK.

**Demo VIDYA:**
- Run `scratchpad/vidya/run_demo_backend.sh` (8011), then vite on 5174 with `VITE_API_BASE`. Tenant `5a1d0e00-…0a01`, academy "Saksham Tutorials", demo week 12–18 Oct.
- 2026-11-30: added 7 batch classes (Tue–Fri evenings) to that local demo tenant via `POST /vidya/api/v1/schedule`, so the week looks real.
- The WhatsApp screens are gated behind "Connect your WhatsApp" in the demo.
- Real school names and phone numbers appear on the Students screen.

**Facts:** VIDYA is a coaching-academy OS; the page lists "AI doubt resolution", which the product doesn't have (flagged). Payment confirmation is manual. ₹1,999/mo.

**Full film v1, delivered 2026-11-30** (the user approved Nivaan and music; they had called v2 "perfect"):
- File: `VIDYA Explainer - full film v1 (2m31s).mp4` plus a poster frame; the storyboard has a "Final film" section.
- CAST export 150.9 s, 4528 frames, −14.4 LUFS. The voice cost ₹17.92 this round.
- Not billed in Prometrix, so not in the credit log: ElevenLabs Music, and VIDYA's own OpenAI paper generation.

**How it was built:**
- Parts C and D are `stage/part2.js`, a `renderP2(t)` called from the opening's `render(t)`; the whole film was rendered as one clip.
- Nine beats each have a numbered label, an English headline, a serif sub line, and the real screen in a window with camera keys, taps, rings, and voice chip/waveform overlays.
- D is a 3×3 wall of screens, then the price card with Buy Now ↓.
- Captures are in `scratchpad/vidya/cap3/`: today, adm0/1, prog_student, progress_list, worksheet, paper_*, fee_*, bot0 and botb1–5, scribe, reports, roles, act1. CSS boxes are in `marks.json`.
- Changes made in the demo tenant: a real 80-mark paper generated through `POST /papers/generate` (spec parsed one answer at a time; type "full" = 80 marks), a ₹9,000 payment (receipt ST/26-27/214), a UPI link, a roll-call save and undo, and a bot enquiry.
- The Undo button appears only for actions taken in the same session.
- The ElevenLabs music came out as an intro, a groove from 65 s, and a fade by 146 s (it ignored the "ring-out"), so it was placed at 3.2 s.

**VIDYA product notes for the user:**
- The paper screen shows "Written with Claude" though VIDYA generated it with OpenAI (`source="openai"`); kept out of frame.
- The page lists "AI doubt resolution", which the product doesn't have.

**Optional upgrades suggested:**
- A real AI worksheet check, which needs a photo upload to VIDYA's S3.
- A spoken "cancel anytime" line.

See [reel-voice-clarity](../../../playbook/reel-voice-clarity.md), [lexai-vidya-red-light-reel](../../../clients/Prometrix/_notes/lexai-vidya-red-light-reel.md).
