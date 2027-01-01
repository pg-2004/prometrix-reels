# Edu Consultancy: "Happy New Year 2027" greeting, v1, 3D HTML (1 Jan 2027)

**Files** (not in git; share them through Drive or WhatsApp):
- `EDU_NewYear2027_v1.mp4`: the clean export. 9:16, 1080×1920, 10.0 s, 300 frames at 30 fps, −14.1 LUFS, peak −1.7 dBFS.
- `EDU_NewYear2027_v1 + Prometrix watermark.mp4`: the same with the **colour** Prometrix P, bottom-right. **This is the final**, copied to `Videos\Edu-consultancy\Week 27 Dec - 3 Jan\Edu Consultancy - Happy New Year 2027.mp4` with its caption.

**Covers:**
- `cover.jpg`: fireworks over the lit college (stage 5.75 s) with the **HAPPY NEW YEAR 2027** card and the logo.
- `cover 3x4-safe.jpg`: the logo and card inside Instagram's 3:4 crop. Built by `Working files\html\make_covers.py`.

**Go:** the owner, 1 Jan 2027: "go ahead with voice and the number button" (plan: `Working files\PLAN.md`).

**Idea:** "Naya saal, sahi raasta" (new year, the right path). The night version of Reel 4's 3D maze world (same maze, pawn and college), so the page reads as one series. It's a warm greeting with no sales claims.

## What's on screen
| Time | Picture | Voice (Kanika, Indian accent) | On screen |
|---|---|---|---|
| 0–2.3 s | Low behind the pawn at the maze entrance, at night under stars; three gold lamps light near → far on the beat | — | **3 · 2 · 1** tiles, mid-frame |
| 2.3–3.2 s | **Zero:** the pawn hops, and the yellow guide line shoots through the maze to the college; the college windows light up | "Happy New Year!" (2.45 s) | — |
| 2.9–4.9 s | The camera cranes up; firework bursts (gold and white) over the dome | | **HAPPY NEW YEAR / 2027** (bottom band) |
| 4.9–8.2 s | Slow push-in on the lit college, with more fireworks | "May 2027 take you down the right path." | *Naya saal, sahi raasta.* |
| 8.3–10 s | End card over the darkened college | | Logo, **Happy New Year 2027**, *Wishing every student the right path.*, yellow button **Call / WhatsApp +91 90309 75889**, @edu_educationalservices |

- The logo is top-left until the end card.
- Music and effects are numpy, on a 100 BPM grid with beats at 0.5 + 0.6n:
  - rising pings on 3-2-1;
  - a whoosh and hit on zero;
  - a C-major marimba groove with glockenspiel;
  - a hiss, boom and crackle for every burst;
  - a final chord at 8.3 s.

## How it was made
All the files are in `Working files\html\`.
- **`stage/stage.js`:** Reel 4's stage (maze `SEED = 1552`, pawn, college), relit for night:
  - a star gradient sky, moonlight, and fog matched to the horizon;
  - three gold countdown lamps on walls picked to sit in the middle of the hook view;
  - the guide line shooting from the entrance to the steps;
  - seeded fireworks: shells with trails, 300 streaking sparks a burst with drag, gravity and twinkle, and a point light that lights the scene.
- **`render.py`:** 300 frames in 66 s on the GPU.
- **`vo.py`:** Kanika `C2S5J6WvmHnrQWjUu6Rg`, `language_code "hi"`, 2 takes a line, all word for word. Used l1 take 2 and l2 take 1. "2027" was written as "twenty twenty-seven" in the script.
- **`mkgfx_ny.py`:** the cards, reusing Reel 4's card helpers.
- **`sfx_ny.py`:** the music and effects.
- **`tl_ny.py`:** the CAST timeline. Then `tools/add_watermark.py`.
- **CAST project** "Edu Consultancy - New Year 2027 greeting, 3D HTML (9:16, 10 s)" `fa00146a-b791-4ca7-ab9d-e5aa1e3f3bc2`.
- **Transcript:** `Working files\html\full_v1_transcript.txt`, word for word.

## Claims
A greeting only: no claims, no "best", no guarantees. "The right path" is a wish. The number is from their post (still to be confirmed by the client). No AI footage.

## Open items (client)
1. Confirm the number +91 90309 75889.
2. Post by 3 Jan.

## Cost
Voice, 4 takes (2 lines × 2): **₹1.08** (billed, from the credit log). Stage, renders, music, effects, cards, exports and covers: ₹0. **Total ₹1.08** against a ₹10 cap.
