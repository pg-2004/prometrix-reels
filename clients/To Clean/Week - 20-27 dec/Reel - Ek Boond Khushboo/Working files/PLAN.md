# To Clean, reel 3: "Har bottle mein essential oil" (essential oil in every bottle)

Week 20–27 Dec 2026. Status: **"go" on 23 Dec, version A, cap ₹70. Opening sample v1 (0–11.3 s) done, ₹33.28 spent.**
CAST project `e467cac5-6569-40f7-a45d-34bb01dc3bb2` ("ToClean - Reel 3: Essential oil in every bottle (9:16)").

## Sample v1 as made (0–11.3 s)
- 0–3.0 s: Omni hook `c1` (4 s from `hook_916`), the drop falls out of frame at about 2.9 s. VO v1 take 3.
- 3.0–4.7 s: drawn: the drop falls into the middle and opens into a ring of light, a bright core stays. "Natural essential oil". VO v2 take 2.
- 4.7–7.5 s: Multipurpose (drop 5.04), Tiles (5.74), Tap & Shower (6.50), one at a time. VO v3 take 2.
- 7.5–9.4 s: the four floor cleaners in a row, drops 7.86 / 8.16 / 8.46 / 8.76. VO v4 take 1.
- 9.4–11.3 s: Germ Guard Handwash 5 L (drop 9.80). VO v5 take 1.
- Every word of the mix matches the script in Sarvam. 339/339 frames, −14.0 LUFS, peak −1.6 dBFS.
- Costs: Omni 4 s ₹28, 1 still ₹1.50, 12 voice takes ₹3.78 (line 1 needed 2 extra takes: takes 1–2 slurred "To Clean").
- **Sample v2 (24 Dec):** new sound on the owner's note. Each drop is now a liquid "bloop" (a bubble whose pitch rises), not a glassy plink, and the music is calm felt piano + warm pad + reverb, no drums (`bed.py`; v1's plucked groove kept as `bed_v1.py`). Same picture and voice. 339/339 frames, −14.0 LUFS, peak −1.5 dBFS, words still exact. No extra cost.
- Scripts: `pic.py` (picture), `bed.py` (music), `tl.py` (CAST timeline), `vo.py`, `studio.py`, `cut_lavender.py`, `cast_export.py`.

## Idea
Essential oil is the brand's USP: it goes into every To Clean cleaner. The reel says that one thing and shows it.
One device carries the whole reel: **a single golden drop of oil falls into each bottle in turn**, cut on the beat,
with every bottle landing in the same spot on screen. Then all the bottles stand together, glowing: one brand, one secret.
No story, no skit. About 24 s. Voice: Kanika (`C2S5J6WvmHnrQWjUu6Rg`), calm, said not announced.

## Beats
| Time | Picture | Voice (Kanika) | On screen |
|---|---|---|---|
| 0–3 s | **Hook.** AI macro: a golden drop swells on a green leaf tip, slow motion, falls | "Har To Clean bottle mein… ek cheez common hai." | *One thing in every bottle.* |
| 3–5 s | Drawn in code: the drop falls through the frame and bursts into a ring of golden light | "Natural essential oil." | **Essential oil** (big serif) |
| 5–14 s | **Drop sequence.** Real cut-outs on a soft cream background. Each bottle slides in, the drop lands on its cap, a golden ripple, next bottle. 1.2–1.5 s each: Multipurpose → Tiles → Floor Rose → Lavender → Lemon → Tea Tree → (Handwash → Tap & Shower, see claims) | "Kitchen ke spray mein. Tiles ke spray mein. Pochhe ke har scent mein. *(Haath dhone mein bhi.)*" | small label per bottle: product name + scent word (Rose, Lavender, Lemon, Tea Tree) |
| 14–19 s | All the bottles slide together into one line-up, a soft golden glow behind them | "Isliye safai ke baad… ghar mein bas taazi khushboo." | *Clean, and fresh.* |
| 19–24 s | End card: logo, line-up, Shop at toclean.in button, "Some scenes made with AI" | "To Clean. Har bottle mein essential oil. To Clean dot in par order karo." | **Essential oil in every bottle.** |

The shower filter is left out (it's a filter, not a liquid).
The glass cleaner refill is left out until we have a photo of it.

## Claims: this is the open item that matters
The USP line has to be backed by the client's site or docs. On toclean.in today (checked 23 Dec):

| Says essential oil | Does not mention it |
|---|---|
| Multipurpose spray ("Pure Natural Essential Oils") | Tap & Shower spray |
| Tiles spray ("Pure Natural Essential Oils") | Germ Guard Handwash 5 L |
| Floor cleaners: Rose, Lavender, Lemon, Tea Tree ("made with natural essential oil") | Handwash Rose 5 L |
| | Glass cleaner refill 5 L |
| | 3-in-1 combo page |

The site has no brand-wide line saying "essential oil in every product".

- **Version A, full USP (needs the client's written OK):** "Har bottle mein essential oil", with Handwash and Tap & Shower in the sequence.
  - Needs the client to confirm in writing (WhatsApp is fine) that essential oil is in every liquid product, including the handwash, Tap & Shower and glass cleaner.
  - Better still, the client adds the line to those product pages.
- **Version B, safe today:** same reel, only the six products the site backs. The line becomes "Spray se pochhe tak, essential oil" (from spray to mop) and the end card says **Essential oil in every To Clean cleaner** only if the client confirms; otherwise **Made with natural essential oils**.
- Plan: build the sample as B. Switching to A later only adds two bottles and one voice line.
- Nothing about germs, chemicals, bleach, kids or pets.

## Making it
- **AI:** one Omni clip only, the hook drop (4 s, from a still), plus that still.
- **Everything else is drawn in code** on the real cut-outs from reel 1 (`cut/`: multipurpose, tiles, floor rose/lemon/tea tree, handwash, tap). The drop, ripple, glow and line-up are drawn the same way as reel 2's 11-layer animation.
- **Missing:** a lavender floor-cleaner cut-out (from the client's poster, free) and a glass-cleaner photo. `cut/floor_neem.png` is not on the site, so it isn't used.
- Soft music bed with a light "plink" on each drop.

## Cost
| Item | Cost |
|---|---|
| Hook still | ₹1.5 |
| Omni hook clip, 4 s (one retake allowed: +₹28) | ₹28 |
| Voice, about 5 lines × 2 takes | ₹5 |
| **Total** | **about ₹35** (₹63 with a retake) |

Suggested cap: **₹70**. The opening sample (0–14 s: hook plus the drop sequence) is nearly the whole spend, about ₹33.

## Open items for the client
1. Written OK: essential oil in every liquid product (handwash, Tap & Shower, glass cleaner too)? This decides version A or B.
2. A photo of the glass cleaner refill.
3. Their OK on the one AI shot (the leaf drop).
