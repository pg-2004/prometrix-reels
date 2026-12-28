# ToClean: essential oil reel "Har bottle mein essential oil", full v1 (24 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `ToClean Essential Oil - Har bottle mein - full v1 (21s).mp4`: **the reel, with the colour Prometrix P bottom-right** (x 0.923, y 0.9635, w 0.060, full opacity). 9:16, 1080×1920, 21.3 s, 639 of 639 frames at 30 fps, −14.1 LUFS, peak −1.5 dBFS.
- `ToClean Essential Oil - Har bottle mein - full v1 (21s) - no watermark.mp4`: the same reel without the P.
- `ToClean Essential Oil - opening sample v1 / v2 (11s).mp4`: the samples. v2 changed the sound (see Decisions).
- `cover.jpg` (9:16) and `cover 3x4-safe.jpg`.

**Idea:** essential oil is the brand's USP (the teammate's brief: "it is added in each and every product"). One golden drop of oil falls from a leaf, then lands on every To Clean bottle in turn. At the end all eight stand together and one last drop lights them all at once.

**Version A** (essential oil in every product, handwash and Tap & Shower included), on the teammate's "go". **Not to be posted until the client confirms the claim in writing** (open item 1).

## Caption (suggested)
> Har To Clean bottle mein ek cheez common hai… natural essential oil. 🌿
>
> Kitchen spray, tiles spray, tap & shower spray, floor cleaner ke chaaron scents (Rose, Lavender, Lemon, Tea Tree) aur Germ Guard handwash.
> Safai ke baad ghar mein bas taazi khushboo. ✨
>
> 🛒 toclean.in
> Some scenes in this video were made with AI.

Hashtags: #ToClean #EssentialOil #NaturalCleaner #FloorCleaner #HomeCleaning #CleanHome #IndianHomes #DelhiHomes #FreshHome

## What's on screen
| Time | Voice (Kanika) | Picture | Words |
|---|---|---|---|
| 0–3.0 s | "Har To Clean bottle mein… ek cheez common hai." | AI: a golden drop of oil swells on a leaf tip and falls out of frame | *One thing in every To Clean bottle…* (yellow) |
| 3.0–4.7 s | "Natural essential oil." | drawn: the drop falls into the middle and opens into a ring of light | logo top-left; **Natural essential oil** |
| 4.7–7.5 s | "Kitchen, tiles aur nal ke spray mein." | a drop lands on Multipurpose, Tiles, then Tap & Shower | *In the kitchen, tile and tap sprays.* |
| 7.5–9.4 s | "Pochhe ke har scent mein." | the four floor cleaners in a row, a drop on each | *In every floor-cleaner scent.* |
| 9.4–11.4 s | "Aur haath dhone mein bhi." | a drop on the Germ Guard Handwash 5 L | *And in the handwash too.* |
| 11.4–15.3 s | "Isliye safai ke baad… ghar mein bas taazi khushboo." | all eight bottles rise into two tiers; at 13.25 s one drop lands and a band of gold runs down every bottle | *So after cleaning, just fresh fragrance.* |
| 15.3–21.3 s | "To Clean. Har bottle mein essential oil. To Clean dot in par order karo." | end card on the line-up | big logo / **Essential oil in every bottle.** / button **Shop at toclean.in** / @its_to_clean / *Some scenes made with AI* |

## What is real and what is AI
- **Real:** every bottle is the client's own packshot or poster (cut-outs from reel 1, plus `cut_lavender.py` for the lavender bottle from `floor_lavender.jpg`), and the logo.
- **AI:** the opening shot only (the leaf and the drop: one still and one 4 s Omni clip).
- **Drawn in code:** the green background, the drops, rings, golden bands, glow and the line-up.

## Claims, checked against toclean.in (23 Dec)
- Essential oil is stated on the site for 6 products: Multipurpose spray, Tiles spray ("Pure Natural Essential Oils"), and the Rose, Lavender, Lemon and Tea Tree floor cleaners ("made with natural essential oil").
- **Not on the site:** essential oil in the Tap & Shower spray, the Germ Guard handwash, the Rose handwash, the glass cleaner. The reel (version A) says they have it, on the teammate's word that it's in every product. **Needs the client's written confirmation** (open item 1).
- "Bas taazi khushboo" / "just fresh fragrance": the sprays' and floor cleaners' pages ("fresh natural fragrance", "long-lasting scent"), the handwash page ("fresh scent").
- **Not said:** germs, 99.9%, chemicals, bleach, safe for kids or pets, "2X". The handwash label's own "2X More Power" shows on the real pack; the reel doesn't say it.
- The shower filter is left out (it's a filter, not a liquid). The glass cleaner is left out (no photo).

## Decisions
- One AI shot only. Everything else is drawn on the real packshots, so the bottles are exactly the client's.
- Sound v2 (owner's note on sample v1): each drop is a liquid "bloop" (a bubble whose pitch rises as it closes), not a glassy chime; the music is calm felt piano, a warm pad and reverb, no drums. v1's plucked groove is kept as `bed_v1.py`.
- The line-up is two tiers (floor cleaners above, sprays and handwash below). A first try with one row in front of the other hid the floor cleaners' labels.
- 21.3 s, not the planned 24 s. Lines at a natural pace.

## QC
- Frames: 639 of 639 in both files.
- Voice: all 16 takes checked with Sarvam (hi-IN). Line 1 takes 1–2 slurred "To Clean" ("chuklean", "hal To Clean"), so 2 more were made; take 3 is used. The full mix was transcribed again, every word right ("dot in" was once heard as "dot en"; the take on its own came back right).
- Picture: contact sheets of the hook clip, the samples and the full export; full-size checks of the sprays, the floor row, the line-up and the end card. Subtitles that wrapped to two lines were shortened.

## Open items (client)
1. **Written OK that essential oil is in every liquid product**, including the Tap & Shower spray and the handwash (and the glass cleaner). Without it, post version B instead: drop the Tap & Shower and handwash beats and change the end line to "Made with natural essential oils".
2. A photo of the glass cleaner refill, if they want it in the line-up.
3. Their OK on the AI opening shot.

## Cost
**₹35.36** in all (cap ₹70): Omni 4 s ₹28, 1 still ₹1.50, 16 voice takes ₹5.86.

## Rebuild
`Working files/`: `cut_lavender.py` → `crop916.py` → `pic.py video 21.3 out/pic_full.mp4` → `bed.py 21.3 out/bed_full_v2.wav` → `tl.py up-…` / `tl.py save full` (adds the P; `NO_WM=1` leaves it out) → `cast_export.py <project> <out.mp4>` (CAST's Export button fails on this machine's ffmpeg 9). `make_covers.py` makes the covers.
CAST project "ToClean - Reel 3: Essential oil in every bottle (9:16)", `e467cac5-6569-40f7-a45d-34bb01dc3bb2`. Its timeline has the full reel with the P (overlay `o_prometrix_wm`); words, voice, music, logo and button are separate items.
