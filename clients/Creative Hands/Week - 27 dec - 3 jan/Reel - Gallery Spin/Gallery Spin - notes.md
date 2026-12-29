# Creative Hands: Gallery Spin (29 Dec 2026)

**What the owner asked:** a ~60 s reel, mostly HTML. It opens on a plain, aesthetic screen where the parts of the Creative Hands logo fly in and assemble. Then all of Neha's paintings spin by one by one on a circle, each clearly seen. The spin stops, the owner's 7 picks rise to an upper level, and they are shown. The rest was ours to design. Decisions on 29 Dec: Suno music, **not a workshop reel**, **no AI**, all pieces are **Neha's own work**.

**Files:**
- `Gallery Spin + Prometrix watermark.mp4` (final, also in Videos) and `Gallery Spin.mp4` (plain).
- Both: **54.6 s** (after the 1.3x spin, see below), 1080x1920, 30 fps, 1638 frames, −14.1 LUFS, true peak −1.32 dBFS.
- `cover.jpg` and `cover 3x4-safe.jpg` (Durga in front of the ring, "Every piece. Made by hand.").

**CAST:** project `6ea51c3d-b7c4-4a0f-ae21-d72765d21a75`.
- One uploaded clip (the HTML-stage render), plus Suno track 1 from 2.789 s with a 1.4 s fade-out, plus the colour P overlay `o_prometrix_wm`.
- To get the plain file, delete the overlay. `tl.py full60_v3 1.6` rebuilds the timeline with the 3 parts (`PARTS` holds the split points and speed).
- The texts are baked into the stage. To change one, edit `Working files/stage/index.html` and re-render (`render.py video 60 full60`). Chunks are 10 s, so delete only the chunks that changed.

| Time | Picture | Text |
|---|---|---|
| 0–7.2 | Cream watercolour paper. The real logo builds from 14 cut-out parts on the beat: splashes burst (paint droplets), palette rises, hands sweep in, brush and 3 pencils drop, the butterfly flies in flapping, "Creative Hands" writes on with sparkles, byline, rainbow swash | |
| 7.2 | A light sweep across the logo, as the kick enters | |
| 8.4–9.6 | The logo shrinks to the top-left corner. The 19 paintings burst out and whirl into a 3D ring | |
| 9.6–32.4 | The ring steps one painting to the front every 2 beats (1.2 s), with a soft light over each. Gold dust drifts; a sparkle burst comes at 19.2 (big section) | 9.9 "Every piece. Made by hand." · 16.9 "Painted by Neha Jain" · 25.2 "One pair of hands. Endless colour." |
| 32.4–34.5 | The spin has stopped. The 7 picks lift into a row at the upper level; the other 12 sink away | |
| 34.8–51.6 | Each pick comes forward big for 4 beats, with its own move (push-in, pan, 3D swing, pull-back, rise, tilt, push) and a glow of its own colour. The next one grows while the last goes back | Shiva "Devotion" · peony "Softness" · Kailash "Stillness" · bird "Joy" · Durga "Strength" · sunflowers "Warmth" · Shivling "Faith" (with 01/07 counter) |
| 51.6–55.2 | The 7 fan out like a hand of cards | "ART Classes for Everyone" (flyer), then 8 media tags pop: Oil Pastels, Poster Colour, Gouache, Tanjore, Acrylic, Soft Pastels, Water Colour, Pencil Shading (flyer) |
| 55.2–60 | The logo flies back to the centre with a paint burst, then a light sweep | "Classes & Workshops" · pill "Call 98106 42551" with a glint · "D-244, Vivek Vihar Phase-1, Delhi 110095" · "@creativehands_nehajain" |

**Music:** Suno V5 instrumental (warm piano, pizzicato, claps, 99.4 bpm), `Working files/out/music_1.mp3`, used from 2.789 s, so beat k of the reel is at 0.6002·k s. Track 2 is the spare.

## Change 29 Dec 2026 (owner)
- "19 paintings. One pair of hands." was removed, because Neha has made many more than the 19 shown. It is now **"One pair of hands. Endless colour."** (80 px so it fits). The caption and YouTube title were fixed the same way.
- **The spin is split out in the editor and plays at 1.3x.** CAST video items: `v_logo` stage 0–9.0 (1x), `v_spin` 9.0–32.4 at **speed 1.3**, `v_show` 32.4–60 (1x).
  - The split runs from the end of the burst into the ring to the start of the rise. That part is 39 beats; at 1.3x it lasts 30 beats (18.0 s), so exactly 9 beats are removed.
  - The music runs straight through and everything after the spin stays on the beat. Checked: the export matches the stage within 1 frame at 8 points.
  - Reel = 54.6 s. The table times above are stage times. After 9.0 s, reel time = 9 + (stage − 9) / 1.3 up to 27.0, then stage − 5.4.
- Exports were made with CAST's server render (`add_watermark.py --render` and `POST /render`), because the local `cast_export.py` hit a database pool timeout (psycopg PoolTimeout) twice.

**Cost:** ₹0 from the CAST wallet (no image or video generation). Suno: one generation (not logged in the wallet).

## Open items
1. **Suno music is AI-made:** the client should OK it. Check the Suno plan allows commercial use.
2. The 7 mood words (Devotion, Softness…) are ours, not the client's. They are not claims, but the client may want her own titles.
3. 03 (bird), 11 (Shivling) and 01 (lotus pond) are small files (about 680 px wide). They are shown big, so they are slightly soft. Higher-resolution photos from Neha would sharpen them.
4. 11 (Shivling) is a photo that shows Neha's hand and sari. It is her own photo, but confirm she's fine with it.
5. 13 was a duplicate of 05 (the peony), so it is not used.

## Learned
- **Logo build from a flat JPG:** `cut_logo.py` cuts it into parts with polygons. A colour rule keeps the palette's beige off the hands. Each pixel goes to the first part that claims it, so the parts stack back into the exact logo. The palette is filled in behind the brush, pencils and hands (a blur fill from its own beige) so it looks whole before they land. Make light, solid parts (the palette wood) fully opaque, not keyed: keyed beige comes out half transparent.
- **CSS masks need http:** `mask-image: url(part.png)` does not work from `file://`. `render.py` serves the stage from a local http server.
- **Measure HTML elements while visible:** tags laid out while their container was `display:none` all stacked at one spot (width 0). Show the container briefly while measuring.
- **Swaps:** a dim "waiting" state must not apply to the card that is arriving, and the next card must start growing before the last one has gone, or the frame looks empty for a moment.
- **Music start offset:** start a Suno track at a bar line so the reel's own beat grid is simply 0.6002·k. Kicks found from the 35–160 Hz onset envelope.

## Instagram caption
In `C:\Users\Admin\Desktop\CLIENT\Videos\Creative Hands\Week 27 Dec - 3 Jan\Creative Hands - Gallery Spin.txt`.
