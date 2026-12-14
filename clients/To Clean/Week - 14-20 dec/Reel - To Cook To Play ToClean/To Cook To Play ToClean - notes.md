# ToClean: "To cook. To play. To clean." welcome reel, full v1 (14 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `ToClean welcome reel - full v1 (28s).mp4`: the clean export. 9:16, 1080×1920, 28.5 s, 855 of 855 frames at 30 fps, −14.0 LUFS, peak −1.5 dBFS.
- `ToClean welcome reel - full v1 (28s) + Prometrix watermark.mp4`: the same reel with the **colour** Prometrix P, bottom-right (x 0.923, y 0.9635, w 0.060). 855 frames, −14.0 LUFS. On the dark kitchen counter only the teal bars read clearly.
- `ToClean welcome - opening sample v1 - female / male voice (10s).mp4`: the samples sent for approval. The owner chose the female voice.
- `cover.jpg` (9:16) and `cover 3x4-safe.jpg`.

**Length:** 28.5 s (brief: about 25 s). The two cleaning shots and the scent run needed the room.

**Idea:** the brand name finishes a sentence. A home is made to cook, to play, to splash, and after all that, ToClean. The three small messes in the hook are the three places the products clean later.

## Caption (suggested)
> To cook. To play. To splash. And after all that… ToClean. 🧡
>
> Welcome to ToClean: everyday cleaning, made simpler.
> Kitchen, taps, tiles, floors, hands and showers, all from one brand.
>
> 🛒 toclean.in
> Some scenes in this video were made with AI.

Hashtags: #ToClean #HomeCleaning #CleanHome #FloorCleaner #KitchenCleaning #BathroomCleaning #IndianHomes #CleaningTips

## What's on screen
| Time | Voice (Kanika) | Picture | Words |
|---|---|---|---|
| 0–2.5 s | "Ghar hota hai… to cook." | tadka splatters over the hob | *A home is made…* (yellow) / **To cook.** |
| 2.5–4.5 s | "To play." | a muddy puppy chases a ball and leaves paw prints | **To play.** |
| 4.5–6 s | "To splash!" | water flies over the tap | **To splash.** |
| 6–9.5 s | "Aur uske baad… ToClean!" | a hand wipes wet glass clear; logo; six products land on the table | *And after all that…* (yellow) |
| 9.5–12 s | "Kitchen ke liye, Multipurpose Cleaner." | the same hob wiped clean; the spray lands | **Kitchen** |
| 12–15 s | "Taps aur tiles ke liye, unke apne spray." | the same tap wiped; two sprays land | **Taps & tiles** |
| 15–16.75 s | "Floor ke liye," | a mop takes the paw prints off; the puppy watches from the door | **Floors** |
| 16.75–20 s | "Lavender. Rose. Lemon. Tea tree." | the client's own photos: the bottle stays still, the world around it changes | scent name / *Natural essential oil scents* |
| 20–22.25 s | "Haathon ke liye, Germ Guard Handwash." | the handwash can, close | **Hands** |
| 22.25–24 s | "Aur shower ke liye, filter." | the client's splash photo, slow push-in | **Shower** |
| 24–28.5 s | "Welcome to ToClean! Order karein, toclean.in par." | the sunny room with the whole range | *Welcome to* + logo / *Everyday cleaning, made simpler.* / button **Shop at toclean.in** / @its_to_clean / *Some scenes made with AI* |

## What is real and what is AI
- **Real:** every product, label and logo, the four scent photos and the shower-filter photo (the client's files).
- **AI:** the kitchen, puppy, basin, glass-wipe and cleaning shots, and the living room.
- The messes are fresh, everyday ones. There is no before/after claim about old stains or limescale.

## Claims, checked against toclean.in and the labels
- "Everyday cleaning, made simpler": About page.
- "Natural essential oil scents": floor-cleaner labels ("Scents of natural essential oil") and product pages.
- Kitchen, taps, tiles, floors, hands and shower: the uses on each product page.
- **Not said:** 99.9% germs, 2X power, ISO, less hair fall, "no harsh chemicals". Some of these can be seen as small print on the client's own packs.

## Voice: two planned lines were shortened
Planned: "Floor ke liye, natural essential oils ki khushboo." and "Roz ki safai, ab simple. Welcome to ToClean!"
In the reel: "Floor ke liye," and "Welcome to ToClean!" The dropped words appear on screen instead ("Natural essential oil scents", "Everyday cleaning, made simpler."), which keeps the reel at 28.5 s. The full takes exist (`kanika_v5_2`, `kanika_v7_1`) if the owner wants them back, at about +3.5 s.

## QC
- Frames: 855 of 855 in both files; the picture cuts sit on the music's 120 bpm grid.
- Voice: every word checked twice, with offline Whisper per take and Gemini on the finished reel. Gemini heard no stray voices or harsh sounds.
- Picture: contact sheets at every stage; full-size crops of the product line-up, the drops and the paw prints.

## Open items (client)
1. **Official logo:** the website's orange + navy is used. Most labels are orange + green, and the shower filter has its own.
2. **Label misprints** on the handwash picture ("FCO FRIEWOLY", "Moisturiziny", "clieanliness") and the multipurpose one ("GUTI"). The handwash small print is blurred on purpose. Please send clean label art.
3. **The shower-filter box** in the photo shows MRP ₹1,799 and a "hair fall" line. The site sells it at ₹999. Is the photo fine to use?
4. **AI scenes** (hands, a puppy) need their OK.
5. **Neem floor cleaner** is left out because it isn't sold on the site.
6. **Tap & Shower Cleaner:** 200 ml on the label, 500 ml in the site title.

## Cost
**₹181.08** in all (cap ₹250): Omni 23 s ₹161 (7 clips, all first takes), 8 images ₹12, 18 voice takes ₹8.08. Of this, ₹111.18 went on the opening sample.

## Rebuild
`Working files/`: `cut.py` (cut-outs) → `pic.py` (picture) → `words.py`, `bed.py`, `vo.py` → `tl.py save full kanika` / `tl.py render`. Ids are in `state.json`. `crop916.py` rebuilds the 9:16 first frames; `make_covers.py` makes the covers.
Rebuilding with `tl.py save` drops the watermark, so re-run `tools/add_watermark.py <project> --render <out>` after it.
The CAST project is "ToClean - Welcome reel: To cook, to play, to clean (9:16)", `ab2b40fc-d409-41da-b1b9-6c2f4133d956`. Words, voice, music, logo and button are separate items there, so they can be edited.
