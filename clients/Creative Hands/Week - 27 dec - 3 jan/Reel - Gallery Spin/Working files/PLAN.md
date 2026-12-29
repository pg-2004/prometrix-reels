# PLAN: Creative Hands, "Gallery Spin" (9:16, 60 s)

Owner's brief (29 Dec 2026), in short:
- Start on a plain, aesthetic screen. The parts of the Creative Hands logo fly in with a cool animation and assemble into the logo.
- All the paintings spin past one by one on a circle, each clearly visible.
- The spin stops. The owner's picks rise up to an "upper level" and get shown.
- The rest of the video is up to us. Mostly HTML; use Gemini where it helps.

## Material
- 20 paintings from the client: `art/01…20`.
  - 13 is the same peony as 05 (a screenshot with black edges), so we drop it. That leaves **19 unique pieces**.
- The owner's picks that rise up (7): 02 Shiva in meditation, 03 bird on sunflower post, 05 peony, 07 sunflower vase, 11 Shivling with flowers, 12 Durga, 17 Kailash with Nandi.
- The logo is `brand/creative_hands_logo.jpg` (1170×964). We cut it into parts (left hand, right hand, palette, brush, 3 pencils, butterfly, splashes, the "Creative Hands" script, "By Neha Jain", the rainbow swash) by keying out the white and using hand-drawn masks.
- Facts are taken only from the flyer and the profile: address, phone, "ART Classes for Everyone", the 8 media taught.

## Beats (30 fps, 1800 frames)

| Time | Beat | On screen |
|---|---|---|
| 0.0–7.0 | **Logo builds** | Warm cream paper with soft light and a slow drift of paper grain (static, no per-frame noise). The paint splashes splat in on the first beats. The two hands sweep in from the left and right with a little spin, and the palette rises behind them. The brush and pencils drop in one by one with a bounce. The butterfly flutters in on a curved path. "Creative Hands" writes itself on left to right, "By Neha Jain" fades up, and the rainbow swash wipes across. A light sweep, then a hold. |
| 7.0–9.0 | **Hand-off** | The logo shrinks to the top-left corner (it stays there as the corner logo). The paintings fly out from behind it into a ring. |
| 9.0–31.0 | **The spin** | A 3D ring of the 19 paintings in thin white frames, seen slightly from above. It turns one step per beat, about 1.15 s per painting. The one at the front comes forward, big, sharp and lit, while the back of the ring stays small and soft. Serif line under the ring: *"Every piece. Made by hand."*, later *"Made at Creative Hands"*. |
| 31.0–34.0 | **Stop + rise** | The ring slows and stops. The 7 picks lift up out of the ring to an upper level with a soft glow. The other 12 dim and sink. |
| 34.0–48.0 | **The showcase** | The 7 come forward one by one, about 2 s each, with a different move each time: a push-in, a slow pan, a light sweep over the frame. Small label in a top corner: *Devotional* (Shiva, Shivling, Durga, Kailash) or *Nature & florals* (bird, peony, sunflowers). **Optional AI beat (see below):** 3 of them come alive for a moment. |
| 48.0–53.0 | **Your turn** | The 7 settle into a floating collage. Paint-chip tags pop in around them on the beats: Oil Pastels · Poster Colour · Gouache · Tanjore · Acrylic · Soft Pastels · Water Colour · Pencil Shading. Line: *"ART Classes for Everyone"* (from the flyer). |
| 53.0–60.0 | **End card** | The logo returns big in the middle, with "Classes & Workshops" and a phone button **98106 42551**. Then D-244, Vivek Vihar Phase-1, Delhi 110095 and @creativehands_nehajain. The colour P watermark sits bottom-right. |

No voiceover; the reel runs on music. Every cut, ring step, rise and tag lands on a beat of the track (measured first, as in `playbook/beat-cut-engaging-reels.md`).

## Optional AI beat: "the paintings come alive" (Omni)
Each painting itself is the first frame, with a small, true-to-the-painting motion and the art left unchanged:
- the bird ruffles its feathers and the leaves sway (03);
- clouds drift over Kailash and the marigold garland stirs (17);
- Durga's saree and the falling leaves flutter (12).

That is 3 clips × 4 s, about ₹84, plus one retry, for a cap of about ₹130. It needs the client's OK, because her art is being animated, and "Some scenes made with AI" goes on the end card. Without it, the reel costs ₹0 in generations.

## How it is built
- An HTML stage (`stage/index.html`) with `render(t)`, recorded frame by frame in Chrome (JPEG, 10 s chunks), as in `playbook/html-stage-videos.md`.
- CAST: a new Reel Lab project containing the stage clip (muted), the music, and the P watermark overlay. It is exported, then the frames (1800) and the loudness (−14 LUFS) are checked.

## Cost
- HTML stage, logo cut-out, render, CAST assembly: ₹0.
- Music: see question 1.
- Optional AI beat: about ₹84–130.

## Questions for the owner
1. **Music:** do you have a track, or should I make a 60 s instrumental with Suno (warm, uplifting, piano and strings with a light beat)? AI music needs the client's OK.
2. **Ending:** end on the workshop (4th–7th January), or keep it evergreen (classes & workshops, phone, address) so the reel works after January too?
3. **Optional AI beat** ("paintings come alive", about ₹130 cap): yes or no?
4. **Who made the 20 pieces?** If all are Neha's own work, the line can say "by Neha Jain". If some are students', it stays "Made at Creative Hands".

## Owner's decisions (29 Dec 2026)
"go": Suno music; not a workshop reel (evergreen ending: classes & workshops, phone, address); **no AI footage**; all 20 pieces are **Neha's own work** (so "Painted by Neha Jain" is used); start with the first 20 s.

## Build notes (sample, 29 Dec)
- Music: Suno V5 instrumental, `out/music_1.mp3` (91.6 s, 99.4 bpm). It is used **from 2.789 s**, so the reel's beat grid is t = 0.6002·k. In reel time: gentle intro 0–7.2, kick enters 7.2, full beat 9.6, break 16.8–19.2, big section 19.2. Track 2 (126.7 s) is the spare. `music_map.py` maps it.
- Logo: `cut_logo.py` cuts the logo into 14 parts (white keyed out, every pixel in one part, palette filled in behind the tools and hands). `prep.py` makes `stage/art/` (19 pieces, 13 dropped as a duplicate) and `stage/bg.jpg`.
- Stage `stage/index.html` `render(t)`; `render.py` serves it over local http (CSS masks need it) and records it; `tl.py` puts the clip and the music in CAST project `6ea51c3d-b7c4-4a0f-ae21-d72765d21a75`; `tools/add_watermark.py` adds the colour P; `cast_export.py` exports; `qc.py` checks.
- Sample timing: logo build 0–6.9 (splashes, palette, hands, brush, 3 pencils, butterfly flight, "Creative Hands" write-on with sparkles, byline, swash), light sweep 7.2, hand-off 8.4 (the logo goes to the top-left corner and the paintings burst into the ring), spin from 9.6 at one painting per 2 beats. Lines: "Every piece. Made by hand." 9.9, then "Painted by Neha Jain" 16.9.
- Spin order: 12, 04, 08, 01, 18, 07, 10, 05, 19, 02, 06, 14, 11, 15, 03, 09, 17, 16, 20. The last arrives at 31.2 and the spin ends at 32.4, in the softer part of the music: the stop and rise go there.
- Sample QC: 600 frames, −14.5 LUFS, true peak −1.35 dBFS, no dark-frame dips.
