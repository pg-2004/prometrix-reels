# Edu Consultancy: "The Admission Maze" reel, full v1, 3D HTML (31 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `EDU_Reel4_full_3D_v1.mp4`: the clean export. 9:16, 1080×1920, 38.0 s, 1140 frames at 30 fps, −14.0 LUFS, peak −1.4 dBFS.
- `EDU_Reel4_full_3D_v1 + Prometrix watermark.mp4`: the same reel with the **colour** Prometrix P, bottom-right, 1140 frames. **This is the final** for the owner's `Videos\` library.
- `EDU_Reel4_opening_3D_html_v1.mp4`: the 10 s opening sample of the 3D version, approved by the owner ("perfect, go ahead with full reel").
- The teammate's Omni opening (`EDU_Reel4_opening_v1.mp4`, on their machine) is superseded. The owner chose HTML.

**Covers:**
- `cover.jpg`: the hook frame (the yellow pawn at the maze entrance, the college at the top), with **AFTER 12TH, ADMISSION FEELS LIKE A MAZE** in the bottom band and the logo top-left.
- `cover 3x4-safe.jpg`: the logo moved down and the card moved up into the maze, inside Instagram's 3:4 grid crop. Built by `Working files\html\make_covers.py`.

**Format:** a miniature 3D world, modelled in code (Three.js). **There is no AI footage**, so no "made with AI" line is needed (the voice is ElevenLabs). The owner asked for a harder maze than the AI one, real 3D, a slightly faster pawn and a better 3D building at the end.

## What's on screen
| Time | Picture | Voice (Kanika, Indian accent) | Card (bottom band) |
|---|---|---|---|
| 0–3.9 s | **Hook:** low behind the pawn, looking up the maze at the college; the camera cranes up to the overhead view | "After twelfth, admission can feel like a maze." | **AFTER 12TH, ADMISSION FEELS LIKE A MAZE** |
| 4.0–8.8 s | The pawn speeds through the corridors into dead end 1 and hits the wall; the lamp turns red on "lose" (7.04 s) | "Miss a counselling date, and you can lose that round." | ✕ *Missed a counselling date* |
| 8.8–13.6 s | Back out, along the true route, into dead end 2; red on "Stop" (11.84 s) | "Pay today to block a seat? Stop, and check first." | ✕ *"Pay today to block your seat"* |
| 13.6–18.5 s | Dead end 3, high on the left; red on "everyone" (16.64 s) | "Or you pick a course just because everyone else did." | ✕ *Popular course, wrong for you* |
| 18.5–23.2 s | **Turn:** the pawn backs out and waits. On "guide" (21.44 s) the old lamps dim, and a glowing yellow line draws from the pawn through the maze to the college (chime) | "You don't need luck here. You need a guide." | **YOU DON'T NEED LUCK. YOU NEED A GUIDE** |
| 23.2–28.6 s | The pawn follows the line; the line is used up behind it | "We guide you through every turn. All UG and PG courses, across India." | ✓ *All UG & PG courses* / ✓ *Admissions across India* |
| 28.6–34.0 s | The pawn arrives at the steps; the windows and portico light up warm (swell); the camera pushes in on the lit college | "Genuine guidance, and it's free. Talk to us before you choose." | *Genuine guidance · 100% FREE* / (from "Talk") 📞 *Call / WhatsApp +91 90309 75889* |
| 34.0–38.0 s | **End card** over the darkened, lit college | | Big logo, **Admission is a maze. / Get a guide.**, yellow number button, *Free admission guidance · All UG & PG courses*, @edu_educationalservices |

- The logo stays top-left until the end card.
- Music: the teammate's numpy marimba at 100 BPM, extended to 38 s on the same beat grid.
- Every pawn start, wall hit and the guide line sits on a beat, with a tok, a dead-end bonk and a soft pop on each card.

## How it was made
All the files are in `Working files\html\`. `..\PLAN.md` has the 31 Dec section.
- **`stage/stage.js`** (Three.js, vendored in `stage/vendor`, no CDN):
  - **The maze:** a 9×13 maze from a seeded growing-tree generator (`SEED = 1552`). The seed was picked by a score: three dead ends off the true route, at low-left, mid-right and high-left, with even pawn speeds of 2.9–3.6 cells/s.
  - **The pawn:** a lathe-turned glossy yellow pawn on a rounded-corner path. It leans as it moves, eases in and hits each dead-end wall at speed, then bounces back.
  - **The college:** a modelled college with a 6-column portico and pediment, wings, a ribbed dome with a lantern, a gate arch at the maze exit, and foam-model trees.
  - **The look:** bloom, tilt-shift blur and a vignette. `render(t)` draws each frame; the beats are in `T`.
- **`render.py`** renders with Chrome on the GPU (Playwright) at about 0.15 s a frame: 1140 frames in about 3 minutes.
- **Voice:** `vo.py`, ElevenLabs eleven_v3, Kanika `C2S5J6WvmHnrQWjUu6Rg` with `language_code "hi"`, stability 0.5, no tags.
  - l1 and l2 are the teammate's takes, downloaded from their project.
  - l3–l7 were made here, 2 takes each, all word for word.
  - Picked for even pace: l3 take 1, l4 take 2 (take 1 ran at 3.7 words/s), l5 take 1, l6 take 1, l7 take 1.
- **`tl_full.py`** places each take from its ElevenLabs word timing, so the red lamps land on their words. It also lays out the cards (`mkgfx_html.py`) and the sound (`sfx_full.py`, reusing the teammate's `sound.py`).
- **CAST project** "Edu Consultancy - The Admission Maze, 3D HTML (9:16)" `ff9021f4-aa34-4474-b67c-f403a55defa2` (`html/state.json`). Exported locally with `cast_export.py`. The clean copy was exported with the watermark overlay taken off, then the timeline was restored with it.
- **Transcript of the export** (`html/full_v1_transcript.txt`): word for word.

## Claims, checked
- "All UG & PG courses", "Admissions across India" and "Genuine guidance" come from their Instagram bio. "Free" and the number come from their post ("100% FREE", +91 90309 75889).
- The three dead ends are general cautions, worded as "can" or as advice ("Stop, and check first"). There are no college names, no "best", no guarantees and no success rates.

## Open items (client)
1. Confirm the number +91 90309 75889 and "100% free" (open since Reel 1).
2. Confirm "We guide you through every turn" describes their service.
3. Music is ours, made in code, so it's safe to post. They can swap in an Instagram sound at upload.

## Cost
- **Paid in the earlier Omni sample:** first frame ₹1.5, Omni c1 10 s ₹70 (now unused, superseded by the HTML version), voice l1/l2 ₹3.
- **Paid here:** voice l3–l7, 10 takes, **₹4.40** (billed, from the credit log).
- **Free:** the 3D stage, renders, music, cards, CAST exports and covers, ₹0.
- **Total: about ₹78.9** against a ₹300 cap. The Omni plan's remaining clips (about ₹147) were not needed.

## Caption (suggested)
The full caption is in `CLIENT\Videos\Edu-consultancy\Week 27 Dec - 3 Jan\Edu Consultancy - The Admission Maze.txt` on the owner's machine. Its hook line is "12th ke baad admission ek maze jaisa lagta hai. 🧩".
