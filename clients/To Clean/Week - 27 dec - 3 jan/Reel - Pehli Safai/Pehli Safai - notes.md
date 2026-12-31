# ToClean: "Naye saal ki pehli safai" (the new year's first clean), first-person checklist, full v1 (31 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `ToClean Pehli Safai - Naye saal ki pehli safai - full v1 (30s).mp4`: **the reel, with the colour Prometrix P bottom-right** (x 0.923, y 0.9635, w 0.060). 9:16, 1080×1920, 30.3 s, 909 of 909 frames at 30 fps, −14.1 LUFS, peak −1.4 dBFS.
- `… full v1 (30s) - no watermark.mp4`: the same reel without the P.
- `ToClean Pehli Safai - opening sample v1 (12s).mp4`: the sample.
- `cover.jpg` (9:16) and `cover 3x4-safe.jpg`.

**Idea:** the camera is the viewer's own eyes and hands on the first morning of the year. A checklist top-right ticks off as each job is done, each with its own To Clean product and the directions from its product page. It ends on the 3-in-1 combo.

## Caption (suggested)
> Naye saal ki pehli safai… checklist ready? ✅
>
> Hob pe Multipurpose: spray karo, ponchh do.
> Tiles pe Tiles Cleaner: 2–3 minute rukko, phir ragdo.
> Nal pe Tap & Shower: lagao, dho do, sukha ponchh do.
> Aur pochhe mein: aadhi baalti, ek dhakkan floor cleaner.
>
> 3-in-1 Home Cleaning Combo, sirf ₹749 (MRP ₹1,299) 🛒 toclean.in
> Some scenes in this video were made with AI.

Hashtags: #ToClean #NewYearCleaning #KitchenCleaning #CleaningChecklist #HomeCleaning #CleanHome #IndianHomes #DelhiHomes #CleaningHacks #NewYear2027

## What's on screen
| Time | Voice (Kanika) | Picture (POV) | Words |
|---|---|---|---|
| 0–3.25 s | "Naye saal ki pehli safai… checklist ready?" | walking up to the counter, confetti from last night | checklist slides in (Hob / Tiles / Tap / Floor), logo; *New Year's first clean… ready?* |
| 3.25–7.4 s | "Hob pe Multipurpose. Spray karo, ponchh do." | two sprays from off-frame, two wipes, clean steel | Multipurpose packshot; **Hob** ticks at 6.8 s; *Multipurpose on the hob. Spray, wipe.* |
| 7.4–14.6 s | "Tiles pe Tiles Cleaner. Do-teen minute rukko, phir ragdo." | spray, foam runs; a green sponge scrubs | Tiles packshot; **2–3 min** timer; **Tiles** ticks at 14.2 s |
| 14.6–19.4 s | "Nal pe Tap and Shower. Lagao, dho do, sukha ponchh do." | spray, the tap runs, the cloth wipes it dry and shining | Tap & Shower packshot; **Tap** ticks at 19.0 s |
| 19.4–24.8 s | "Aur pochhe mein… aadhi baalti, ek dhakkan." | one capful poured into a bucket; the mop glides over the floor | Lemon floor-cleaner packshot; **Floor** ticks at 24.4 s |
| 24.8–30.3 s | "Saal ki shuruaat… saaf ghar se. To Clean dot in par order karo." | the clean kitchen, push-in; end card | *A new year, starting with a clean home.* / big logo / three sprays / *3-in-1 Home Cleaning Combo* / **₹749** ~~MRP ₹1,299~~ / **Shop at toclean.in** / @its_to_clean / *Some scenes made with AI* |

## What is real and what is AI
- **AI:** the kitchen, the hand, the cleaning (7 Omni clips from gpt-image first frames), the clean-kitchen still at the end.
- **Real:** every product shown is the client's own packshot (cut-outs), composited as a card; the logo; the price.
- The bottle in the hand is kept out of frame (only a plain white nozzle peeks in for a moment in some clips), so no fake label was drawn.
- **Drawn in code:** the checklist and ticks, the timer, the end-card line-up.

## Claims, checked against toclean.in (31 Dec)
- 3-in-1 combo ₹749 / MRP ₹1,299, in stock (products.json, read 31 Dec).
- Multipurpose: spray, wipe with a cloth. Tiles: leave 2–3 min, scrub. Tap & Shower: leave on, rinse, wipe dry. Floor cleaner: "Add 1–2 capfuls to half a bucket of clean water" ("ek dhakkan" is within that), no rinsing needed.
- **Not said:** germs, 99.9%, chemicals, "streak-free", essential oil.
- The scrub clip leaves a little foam on the tiles; the reel doesn't claim a perfect result.

## Decisions
- c6 (the pour) is used only to 2.4 s: after that the liquid swirled into an odd, jellyfish-like shape.
- The end is a still with a push-in, not an Omni clip.
- 30.3 s, longer than the planned 23 s: four jobs at a natural pace, plus a 2.5 s scrub with music only.

## QC
- Frames: 909 of 909 in both files.
- Voice: all 12 takes checked with Sarvam (hi-IN); takes with "mel pe" (v4 take 1) and "pothe" (v5 take 2) not used. The full mix transcribed again, every word right.
- Clip sound: only spray hisses, water, cloth and room tone; Sarvam's "haan ji" on the near-silent clips is a hallucination (the loud parts are 3–4 kHz hiss).
- Picture: contact sheets of every clip and of the export; full-size checks of the hook, the end card and the covers.
- CAST's shared database refused connections ("too many clients already") during the sample export; a retry a minute later worked.

## Open items (client)
1. Their OK on the AI hands and kitchen (as in reels 1 and 2).
2. Re-check ₹749 / ₹1,299 on the day of posting.

## Cost
**₹190.39** in all (no cap set; working ceiling ₹200): 7 stills ₹10.50, Omni 29 s ₹175 (hook 4 s, hob 5 s, tiles 4 s, scrub 4 s, tap 5 s, pour 4 s, mop 3 s, all first takes), 12 voice takes ₹4.89.

## Rebuild
`Working files/`: `crop916.py` → `pic.py video 30.3 out/pic_full.mp4` → `bed.py 30.3 out/bed_full.wav` → `words.py` → `tl.py up-…` / `tl.py save full` (adds the P; `NO_WM=1` leaves it out) → `cast_export.py <project> <out.mp4>` (CAST's Export button fails on this machine's ffmpeg 9). `make_covers.py` makes the covers.
CAST project "ToClean - Reel 4: Naye saal ki pehli safai, POV checklist (9:16)", `1620508a-5ba0-4c99-8349-f45d0426b0d0`. Its timeline has the full reel with the P (overlay `o_prometrix_wm`); words, voice, music, logo, price and button are separate items.
