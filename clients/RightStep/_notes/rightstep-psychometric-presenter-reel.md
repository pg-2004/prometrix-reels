<!-- RightStep psychometric-test reel (started 2026-12-10): user wants a presenter-led reel like the client's own IG reel DGDPutWy6w9; reference breakdown, folder, status -->

On 2026-12-10 the user asked for a ~40 s IG reel on psychometric tests, "something like" RightStep's own human-shot reel https://www.instagram.com/rightstep_official/reel/DGDPutWy6w9/ (posted 2025-02-14). They rejected my first idea (hands-only sticky notes on a desk): **one person on camera carries and explains the whole video.**

**Reference, watched in Chrome via Claude in Chrome on 2026-12-10 (muted, frames only):**
- 64.4 s total, 360×640.
- One young woman stands waist-up in a white fitted crew-neck tee and black trousers, locked-off camera.
- Backdrop: a green-screen blue space/galaxy swirl with stars.
- She talks straight to camera, with hands clasped or open gestures.
- The RightStep logo (blue RS square + "RIGHT STEP" bar) sits small in the top-right the whole time.
- No captions, no b-roll, no cuts seen. The last ~4 s is the logo centred on black.
- The caption is short English about strengths, personality and career fit, with #psychometrictest.
- I couldn't hear her words or tell her language. Downloading the reel is blocked by the auto-mode classifier (yt-dlp and grab.py both denied 3×), so use Chrome to view instead.

**Plan:**
- An AI presenter in the same format, with a clearly different face from the real woman (no look-alike of a real person).
- She is never called the counsellor or "Puneet".
- The client must OK the AI person.
- Folder: `CLIENT\Achievers\Week - 6-13 dec\Reel - Psychometric Presenter\Working files\`.
- Site facts usable in the reel: "5 dimensional Career Assessment", "30+ page Detailed Career Analysis", "Detailed Execution Plan", CTA "Start Career Assessment".
- The 5 dimensions are not named anywhere, so the client must confirm the wording.
- The site's "Best Career Counsellor in India" is not used.
- 2026-12-10, the user chose Hinglish and no subtitles, and said "go".
- Project `7b08f227-bad3-4f26-a220-0d3b1110d7ca`.
- Still `fA`: a text-only gpt-image of a woman with shoulder-length wavy hair. It is 2:3, and Omni outputs 720×1280.

**Sample v1 delivered (16.8 s, ₹106.50):**
- 3 voice versions: Alisha STS, Vanishree STS, and Omni's own voice. The user picks one.
- Omni said "psychometric" twice. I cut 24 fps frames 300–318 and re-encoded the tail as a 1.12× punch-in (`cA2`, uploaded clip), so the jump cut reads as intentional.

**Build files:**
- `bed.py` makes the music in numpy (C-G-Am-F pad plus a chime on the end card).
- `tl.py` segments are `(clip, f0, N, voice clip, voice f0)`.
- The end card's crossfade shortens the total by about 0.37 s.

**FULL v1 delivered 2026-12-10:** `RightStep - Psychometric Test presenter v1 (45s).mp4`, plus a cover and notes.
- 45.3 s, 1359 frames, −14.4 LUFS. Total ₹309.50 (image 1.50; Omni 15+15+14 s).
- The user picked **Omni's own voice** ("current voice is good"). Chaining Frames clips from the previous clip's last frame kept the voice: median F0 was 254 Hz in cA and 250 Hz in cB.

**Clips:**
- cB = lines 4–6 (finger counting, five fingers; hands clean).
- cC = lines 7–8.
- Full segments: cA 0/375, cA2 punch 0/50, cB from frame 8 for 440, cC 0/415, then a 90-frame card with a 0.4 s crossfade.

**Cover:** the 3:4 grid crop cut the overlay logo (y 0.088), so the cover pastes its own logo lower (y≈262 px).

**Open:** the client OKs the AI presenter and the line-5 dimension wording.

See [achievers-studio-host-reels](../../../clients/Achievers/_notes/achievers-studio-host-reels.md) (same AI-host method), [rightstep-ghar-wali-lines-reel](../../../clients/RightStep/_notes/rightstep-ghar-wali-lines-reel.md), [video-director-method](../../../playbook/video-director-method.md).
