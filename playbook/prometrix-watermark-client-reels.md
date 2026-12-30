<!-- User puts the Prometrix COLOUR 'P' (the Kreo one) on client reels; white P rejected 2026-12-11; tool CLIENT\_tools\add_watermark.py -->

On 2026-12-11 the user asked for the Prometrix watermark on the RightStep psychometric and Axiona "Which licence" reels. I first used the white "P" (as on the Achievers Studio host reel, 2026-12-09). The user corrected me: **"use the color watermark, not this white logo watermark, just the watermark we used for kreo."**

**The mark:** `prometrix_P_color.png`, a navy P with teal bars, 622×644. It's at `CLIENT\Kreo\Week - 6-13 dec\KreoDental Explainer Video (16x9)\Working files\brand\`, and also in the Studio Host brand folder.

**Placement (the Kreo corner):**
- 16:9: x 0.957, y 0.935, w 0.034, opacity 0.8.
- 9:16 at the same pixel size and margins: x 0.923, y 0.9635, w 0.060.

**Tool:**
- Run `CLIENT\_tools\add_watermark.py <project_id> --render <out.mp4>`.
- It adds overlay `o_prometrix_wm` to the project's *current* timeline (so editor edits survive), on the top row. Re-running replaces it.
- A reel's own `tl.py save` drops it, so re-run the tool after any rebuild.

**Why:** the reels are Prometrix agency work, and the Kreo mark is the house watermark. It goes on as an overlay so it can be removed.

**How to apply:**
- Use the colour P, never the white one, and never Gemini's ✦. The Achievers Studio host reel (6519392b) had the white P; on 2026-12-11 it was swapped for the colour P (`--replace o_watermark`) and its tl.py now uses `assets.watermark_color`.
- Deliver it as a "+ Prometrix watermark" file next to the clean export.
- On dark navy or black backgrounds (Axiona, RightStep's galaxy, black end cards), the navy part almost disappears and only the teal bars read. Say so when delivering on dark footage.
- The user hasn't said every future reel needs it. Offer it at delivery.
- **Prometrix's own shows: in the main file.** On "The Doctor Is In" Ep 1 (2026-12-14) the owner asked for the watermark in the video itself. The dark studio hid the navy P, so it went on as the colour P on a small white rounded badge (`frames_src/prometrix_P_badge.png` in that episode's working files; 16:9 x 0.957, y 0.932, w 0.032, opacity 0.92), ending where the end card's big logo starts. Subtitles were narrowed to w 0.84 so long lines end before it. The owner's verdict on the badge isn't known yet; the plain colour P is one line in its `tl.py` away.

**On a dark navy film (28 Dec 2026, Inside the Patient's Mind):** the bare colour P's navy bowl disappears, leaving only its bars. Use `brand/prometrix_P_chip.png` (the colour P on its white chip, as on the Prometrix campaign clips) bottom right, w 0.03 on 16:9.
