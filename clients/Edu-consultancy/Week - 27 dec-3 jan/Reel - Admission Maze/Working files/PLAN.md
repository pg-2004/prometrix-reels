# Edu Consultancy, Reel 4: "The Admission Maze"

Plan v1, 29 Dec 2026. The teammate chose this idea from four new formats ("go with the admission maze, plan it"). **Nothing is made or paid for yet.** It waits for a "go" for the opening sample; the owner approves the sample before the rest is paid for.

## Progress
- **29 Dec: opening sample made**, at the teammate's "yes start making it first 10 sec": `..\EDU_Reel4_opening_v1.mp4` (10.0 s, 300 frames, −14.1 LUFS, peak −1.5 dBFS, transcript word for word). Waiting for the owner's OK.
  - CAST project "Edu Consultancy - The Admission Maze (9:16)", `73eb05be-75e0-4b76-bcc6-5f414aa5b010`. S0 raw `81946cb0…` (gpt-image, first try, 1024×1536), stills `s0` `377855b6…`, `s1` `94019f95…`, Clip c1 `6d9beb8c-e384-4723-ad65-ae232ade824e`.
  - The AI maze isn't a strict puzzle (open rooms, partitions), so every move follows a real corridor. c1: entrance → up → left in the gap above the low wall → stops behind the low-left lamp. Layout coordinates are in `build_stills.py`.
  - `build_stills.py` makes S1 from S0 locally: the pawn cut out, its spot refilled with board, pasted behind the lamp with a soft shadow, the lamp head turned red with bloom. Crop to 9:16 is x 80–944 of the raw frame.
  - **c1 came out as asked on the first try:** still 0–4.0 s, the pawn glides 4.04–6.75 s without crossing a wall, lamp red at **7.042 s (frame 169)**, lands on S1 (mean diff 2.0). Omni's sound has no voices (−35 dB room tone) and is muted; ours replaces it.
  - The refill left a thin dark seam by the entrance wall; `gfx/patch_entr.png` (cut from c1 frame 0) covers it for the whole reel (x 0.5625 y 0.7164 w 0.0333).
  - `sound.py`: marimba loop at 100 BPM with the beat grid on the lamp (7.042 s); rhythm joins when the pawn moves (4.042 s); wooden ticks at the start, turn and stop; a bonk + buzz on the red lamp. `tl.py`: l1 at 0.4 s, l2 placed so "lose" lands on the red lamp, hook card 0.3–4.54 s, ✕ card from 7.042 s, cards in the bottom band (y 0.885), logo top-left.
  - **Cost so far: about ₹75** (S0 ₹1.5, c1 ₹70, voice ₹3). Cap for this step ₹90.

## 31 Dec: switched to a 3D HTML stage (no Omni)
The owner asked: "make it using HTML, but complex the maze and 3D… speed up the pawn a little… improve the building at the maze end and make it 3D too."
- **Built in `html/`** (the Omni files above stay as they were; the teammate's CAST project `73eb05be` is untouched and read-only).
  - `html/stage/stage.js` is a Three.js scene with `render(t)`: a 9×13 maze (seeded growing-tree generator, `SEED = 1552`), with extruded rounded walls on a dark model base.
  - The seed was picked by score: 3 dead ends off the true route (low-left, mid-right, high-left) and pawn legs of 2.9–3.6 cells/s.
  - Glossy yellow lathe pawn: it leans into its motion and bounces off the dead-end wall. The lamps on the end walls glow red, with bloom and a red point light.
  - A modelled college at the exit: steps, a 6-column portico with a pediment, wings with windows, a ribbed dome with a lantern, a gate arch at the maze exit, and white foam model trees.
  - Guide line: a glowing yellow tube drawn from the pawn to the college, used up behind the pawn as it walks. The college windows light up warm when the pawn arrives, then the camera pushes in.
  - **Hook:** the camera starts low behind the pawn, looking up the maze at the college, and cranes up to the overhead story view by 3.9 s.
  - Tilt-shift blur at the top and bottom, and a vignette.
- **Same timing as the Omni sample,** so the audio was reused: the pawn starts at 4.042 s, the first lamp turns red at 7.042 s, and "lose" lands on it.
  - The voice takes l1/l2, music, tok, deadend and pop were downloaded from `73eb05be`.
  - `render.py` renders on the GPU in Chrome at about 0.2 s a frame (300 frames in 55 s).
- **CAST project "Edu Consultancy - The Admission Maze, 3D HTML (9:16)"** `ff9021f4-aa34-4474-b67c-f403a55defa2` (`html/state.json`). `html/tl.py` lays out the stage clip (muted), the voice, sound, logo, hook card and x1 card; then `tools/add_watermark.py`.
- **Opening sample:** `..\EDU_Reel4_opening_3D_html_v1.mp4`, 10.0 s, 300 frames, −14.0 LUFS, peak −1.5 dBFS. **Cost ₹0** (the voice takes were reused, already paid for in the Omni sample).
- **No AI footage any more:** every frame is modelled in code. The end card no longer needs "Some scenes made with AI" (the voice is still ElevenLabs).
- **31 Dec, full reel v1 done** after the owner's "perfect, go ahead with full reel":
  - 38.0 s, 1140 frames, −14.0 LUFS, peak −1.4 dBFS, transcript word for word.
  - Voice l3–l7: 10 takes, ₹4.40 billed.
  - Every beat is on the 0.6 s music grid, and the lamps land on "lose", "Stop" and "everyone".
  - Files are listed in `..\The Admission Maze - notes.md`. **Reel total about ₹78.9.**
- **Rest of the reel:** beats 2–7 are already in the scene with placeholder times (`T` in `stage.js`). Once voice lines 3–7 are made (about ₹8), set `T` from their timing and render the full reel. Omni c2–c5 (about ₹147) are no longer needed.

## Idea
After 12th, admission feels like a maze. A tiny yellow game piece (the student) tries a tabletop maze and hits three dead ends, each one a real admission mistake. Then a line of yellow light shows the way through, the piece follows it to a small college gate, and the voice says we'll guide you, free.

- **Why it's different from Reels 1–3:** no presenter, no hands, no checklist. It's a miniature world with a story (try, fail, fail, fail, get guided, arrive), and one picture says the brand's whole pitch: admission is a maze, so get a guide.
- **Format:** 9:16, 1080×1920, about 38 s. Indian-English voice-over. Their black, white and yellow, with the boxed EDU logo top-left.
- **No AI people**, so it doesn't wait on the AI-presenter OK. AI footage of objects still gets "Some scenes made with AI".

## Look
- **One miniature diorama, shot like a toy model:** top-down at a steep angle, tilt-shift blur at the top and bottom edges, warm studio light.
- Off-white maze walls on a matte charcoal board. The piece is glossy bright yellow. A small cream gateway with two pillars and an arch stands at the top: the college, with no writing on it.
- **Layout for a phone:** the entrance is at the bottom centre and the gate at the top centre, so the piece travels up the screen. There is one main path with three short dead ends off it: low left, middle right, high left. Each dead end has a tiny lamp, switched off.
- The maze fills y 0.20–0.80. The plain board above and below is left free for the logo (top-left) and the cards (bottom band, y 0.84–0.94).
- **The camera stays locked.** Every clip runs from one still to the next, as in Reel 3, so the cuts are invisible and the cards always sit in the same place.

## Script and screen
| Time | Picture | On screen (bottom band) | Voice-over (Kanika, calm) |
|---|---|---|---|
| 0–4.5 s | Wide on the maze; the piece waits at the entrance. Nothing moves but the light | **AFTER 12TH, ADMISSION FEELS LIKE A MAZE** ("MAZE" in yellow) | "After twelfth, admission can feel like a maze." |
| 4.5–9 s | The piece glides in and turns into the low-left dead end; it bumps the wall and the lamp glows red | ✕ *Missed a counselling date* | "Miss a counselling date, and you can lose that round." |
| 9–14 s | It backs out and tries the middle-right corridor; red lamp | ✕ *"Pay today to block your seat"* | "Pay today to block a seat? Stop, and check first." |
| 14–19 s | It backs out and tries the high-left corridor; red lamp | ✕ *Popular course, wrong for you* | "Or you pick a course just because everyone else did." |
| 19–24 s | **TURN:** the piece returns to the centre and stops. A line of yellow light runs from it, through the right turns, to the gate | **You don't need luck. You need a guide.** | "You don't need luck here. You need a guide." |
| 24–30 s | The piece follows the yellow line up to the gate; the gate lights warm | ✓ *All UG & PG courses · Admissions across India* | "We guide you through every turn. All UG and PG courses, across India." |
| 30–35 s | Hold on the lit gate with a slow push-in (done locally, free) | *Genuine guidance · **100% FREE*** / 📞 Call / WhatsApp +91 90309 75889 | "Genuine guidance, and it's free. Talk to us before you choose." |
| 35–38 s | End card | Big logo, number button, *Some scenes made with AI* | — |

If a line runs long with its natural pause, the reel runs long; no squeezing.

## How it's made
1. **One controlled first frame, S0** (gpt-image, about ₹2 a try): the maze as described, with the piece at the entrance, all lamps off and no writing of any kind anywhere. AI mazes often come out with impossible routes, so I regenerate until the main path and the three dead ends read clearly at phone size (budget 3 tries).
2. **The other stills are made locally from S0, free,** so every still matches S0 pixel for pixel. The piece is cut out with its shadow and pasted at each new spot. The red lamp glow, the yellow light line and the lit gate are painted on as added light.
   - S1: piece in dead end 1, lamp red. S2: dead end 2. S3: dead end 3.
   - S4: piece at the centre, yellow line lit. S5: piece at the gate, gate lit.
3. **Five Omni 1.2 Frames clips, each from one still to the next:** c1 S0→S1 9 s (the first 3.5 s nothing moves), c2 S1→S2 5 s, c3 S2→S3 5 s, c4 S3→S4 5 s, c5 S4→S5 6 s. That's 30 s of Omni. Prompts say "camera locked", the piece "glides smoothly along the floor, never through a wall", colours in words, "no writing of any kind anywhere", and "no voices, no music".
4. **Sound, made in numpy, free:**
   - a light plucked/marimba loop at about 100 BPM;
   - a soft wooden tick as the piece moves, and a low bonk with a short buzz at each red lamp;
   - a bright chime when the yellow line lights, and a warm swell at the gate.
   - Cards and cuts land on the hits (playbook: beat-cut-engaging-reels). The voice ducks the music, not the effects.
5. **Cards, logo, CTA chip and end card** are drawn in PIL and laid on in CAST, with the P watermark as a second file.
6. **Voice:** ElevenLabs eleven_v3, Kanika `C2S5J6WvmHnrQWjUu6Rg` with `language_code "hi"` on the English text (Indian accent, as in Reel 3 v2). Stability 0.5, no tags, 2 takes per line, transcribed.

## Cost
| Step | What | About |
|---|---|---|
| **Opening sample** | S0 (up to 3 tries ₹6), c1 9 s (₹63), lines 1–2 (₹3); music and stills free | **₹72, cap ₹90** |
| Full reel | c2–c5, 21 s (₹147), lines 3–7 (₹8) | ₹155 |
| **Whole reel** | | **about ₹227, cap ₹300** (room for one 5 s retry) |

## Risks I'll check
- **Route through a wall:** the clip lands on the right still, but in between Omni might slide the piece through a wall. I check every clip frame by frame; a retry of a 5 s clip costs ₹35.
- **Stray writing** on the gate or the board: "no writing" is in every prompt; I check the contact sheet.
- **Stray sounds or voices** in the Omni audio: I check each clip and mute Omni's own audio, because the music and effects are ours.

## Honesty
- "All UG & PG courses", "Admissions across India" and "Genuine guidance" come from their bio; "free" comes from their post ("100% FREE").
- The three dead ends are general cautions, not claims about anyone. Each is worded as "can" or as advice ("Stop, and check first"). No college names, no "best", no guarantees, no success rates.
- AI footage (objects only) → "Some scenes made with AI" on the end card.

## Open items for the client
- OK for AI footage (objects only, no people).
- Confirm the number +91 90309 75889 and "100% free".
- Confirm "We guide you through every turn" describes their service.
- Music: ours, made in code, so it's safe to post. They can swap in an Instagram sound at upload if they prefer.
