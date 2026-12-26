# Creative Hands: Gold Foil workshop teaser (26 Dec 2026)

**What the owner asked:** the same reel as https://www.instagram.com/reel/Dd4CE2qP3hN/ (@tiny_abstract, 9.3 s): fast gold-foil close-ups, a cream sticky-note card with two binder clips in the middle where words type in one by one ("Put that phone down and come to our Gold Foil Painting Workshop"), then the workshop poster as the last frame. Same length, no voiceover, music instead, the owner's poster as the last frame, details of the workshop at the end, **no fees, no slots**.

**Files:** `Gold Foil Teaser.mp4` (plain) and `Gold Foil Teaser + Prometrix watermark.mp4` (colour P bottom-right), both 9.40 s, 1080x1920, 30 fps, 282 frames, -14.0 LUFS, peak -2.5 dBFS. `cover.jpg`.
**CAST:** project `8c052a13-a73d-42fa-98dc-4c4d939a07e3` (the watermark file is that timeline with the P overlay; delete overlay `o_prometrix_wm` to get the plain one). The gold footage is the clips of the two earlier workshop projects, uploaded again free through `/clips/upload`.

| Time | Picture | On the note card |
|---|---|---|
| 0-6.6 | six 1.1 s cuts of the gold-foil work (pressing leaf, rubbing the sheet, flower, brushing dust, peeling, pull-back); logo top-left | 0.3 "Put" · 0.75 "That" · 1.2 small "phone" · 1.6 "Down" · 2.2 "And" · 2.8 "Come to our" · 3.6 orange "Gold Foil" · 4.4 "Painting" · 5.2 "Workshop" |
| 6.4-9.4 | the owner's poster (GOLD FOIL PAINTING WORKSHOP, 4th to 7th January) on a blurred copy of itself, with the address and phone added below | |
Music: Suno V5, instrumental, cut from 19 s of track 1 (the drop), fade-out 0.6 s. No voice.

**What I changed on the owner's poster:** removed the "12 Noon Onwards" block (a slot), patched with matching paper. Kept the date block "4th to 7th January" as on the poster. The poster has no year and no fee. Added under it: "D-244, Vivek Vihar, Phase-1, Delhi 110095", "For enquiry and booking 98106 42551", "Some scenes in this video were made with AI".

## Open items
1. **Dates: this reel and the poster say 4th to 7th January; the "Workshop Awareness" video made on 24 Dec says 4th to 6th January** (the owner first gave 4th-6th). One of them is wrong: ask the client, then fix that video if needed.
2. Music is AI-made (Suno): the owner should OK it and check the team's Suno plan allows commercial posting.
3. AI footage in the montage: client must approve. The poster itself looks AI-made too.
4. The note-card line is adapted from the reference's wording ("damn" dropped, kept family-friendly). The format is the common phone-down trend, the words are ours.
5. Poster tagline "Unleash your creativity with the elegance of gold foil art!" and "Register Now" stay as the owner's design; there is no registration link, the phone number is the only way to book.

## Learned
- CAST's Suno call is broken (needs `callBackUrl`), see CAST-ISSUES.md 2026-12-26.
- Reused my own paid clips for a new project: `POST /clips/upload` is free and keeps them editable in the timeline.
- A typed-text reel is cheapest as cumulative full-frame PNG steps on one overlay track (each step ends where the next begins), no per-word tracks.

## Fix 26 Dec 2026 (owner: "video is blinking, the page looks cut in half")
- **Blink:** a one-frame dark flash at 1.17, 1.60, 2.20, 3.60 and 4.40 s, where one typed-text image replaced the next (the card briefly vanished), plus a flash at 6.4 s where the card was removed before the poster faded in. Found by measuring the brightness of all 282 frames.
- **Fix:** the card is now one constant layer; the words are cumulative text-only images on two alternating tracks that overlap by 0.12 s; the card and logo end 0.1 s after the cut and the poster is also an overlay on top, so the poster comes in on a clean cut at 6.6 s (no crossfade). Re-measured: 0 dark frames in both the plain and watermarked exports; the only jump is the intended cut to the poster.
- **One page:** the centre fold line (and the gradient seam it made) is gone.
- **Learned:** never butt two overlay images end-to-start on one Reel Lab track (the export can drop a frame at the join): overlap them on alternate tracks, and keep static parts in their own layer.

---
# VERSION 2: beat edit on the owner's music (26 Dec 2026)
Owner: use the exact music file `Downloads\audio\ReelAudio-28140.mp3` (9.40 s); the client did not find v1 creative or engaging, "do some magic".
**v1 (note card) is replaced.** Files: `Gold Foil Teaser.mp4` (plain), `Gold Foil Teaser + Prometrix watermark.mp4` (also in Videos), 9.40 s, 282 frames, -14.1 LUFS, peak -1.5 dBFS. CAST project `7541625a-0a6e-4b58-a3b1-62dcb45a27f3`: one uploaded clip (the local render) + the owner's music + the P overlay. The music in the export matches the owner's file exactly (envelope correlation 1.000, 0 ms offset), only the level is normalised.

**Music map (measured):** silence to 0.52 s, hits 0.52 · 1.01 · 1.44 · 2.31 · 3.20 · 3.87 · 4.54 · 5.24, a dip 6.00-6.30, the drop at 6.30.

| Time | Picture | Text |
|---|---|---|
| 0-1.44 | NEW Omni clip: a hand flips a phone and puts it face down on the red velvet (slow motion, it lands exactly on the 1.44 hit) | "PUT" (0.52) · "THAT PHONE" (1.01) |
| 1.44-2.31 | shake + small flash on the hit, the phone slides away (speed ramp), hand reaches for the gold sheets | huge gold "DOWN." |
| 2.31-6.00 | beat cuts at 3x: pencil drawing → glue → gold sheet → rub + peel (gold appears) → brush; punch-in zoom on every hit | "and make" · "something" · gold "that SHINES" (shimmer) |
| 6.00-6.30 | pull-back darkens (anticipation) | |
| 6.30-9.40 | white flash on the drop, poster zooms in, light sweep, drifting gold glitter; 7.79 address + "For enquiry and booking" slide up; 8.12 the phone button pops, 8.35 a glint runs across it | |
Picture is rendered locally by `Working files/v2/render.py` (texts baked in, not editable in CAST; change `TEXT`/`SEG` and re-run, then `tl.py`).
**Cost:** first frame about ₹1.5 + one 4 s Omni clip about ₹28 = **about ₹30**. Everything else reused.
**Engagement:** the caption opens with "Tag someone who needs a screen break" and asks people to comment "GOLD" (someone must answer those).
**Open:** music rights (see the caption's check list), dates 4-7 vs 4-6 January, AI approval.
**Learned:** for "make it engaging": measure the music's hits and cut every change on them; act the hook line out on screen (the phone going down on "DOWN"); ramp speed (slow-mo into the hit, 3x after); hold one quiet beat of darkness before the drop and land the CTA on the drop with a flash.
