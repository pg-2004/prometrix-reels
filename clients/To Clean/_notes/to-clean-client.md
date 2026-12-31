<!-- New client 2026-12-14: ToClean (toclean.in), home-cleaning products; brand facts, product list, label/claim problems; welcome reel planned -->

ToClean sells home-cleaning products at toclean.in (Shopify). The owner asked for a ~25 s 9:16 welcome reel that introduces the brand and products.

**Brand**
- Written "ToClean" in the logo. The site also uses "To Clean", "TO CLEAN" and "It's To Clean".
- Website logo: "To" orange (about #D26A06), "Clean" navy (about #04247E), in an oval swoosh. Labels mostly use orange + green, and the shower filter has its own logo. Official version not confirmed.
- Lines they use: "Everyday cleaning, made simpler" (About page), "Natural. Safe. Effective." (posters).
- Instagram @its_to_clean, YouTube @its_toclean, phone/WhatsApp +91 87662 17802. Maker on the label: Shree Mahalaxmi Production, Delhi.

**Products on the site (14 Dec 2026)**
- Sprays: Multipurpose ₹249, Tiles 500 ml ₹249, Tap & Shower ₹279; the three as a combo ₹749.
- Floor cleaners: Lavender ₹700, Rose ₹700, Lemon ₹599, Tea Tree ₹599. Neem has a photo but is not on the site.
- 5 L cans: Germ Guard Handwash ₹789, Handwash Rose ₹696, Glass Cleaner refill ₹699.
- 11-Layer Shower Filter ₹999 (MRP ₹1,799).

**Watch out**
- Several product pictures have misspelt labels (handwash, multipurpose; one shower-filter box is garbled: `shower_filter_box_black_GARBLED_LABEL.jpg`). Don't show those labels large.
- No proof seen for: 99.9% germs, 2X power, ISO 9001:2015, hair-fall or eczema claims on the filter. Don't use them without documents.
- The homepage says "professional cleaning services"; they appear to sell only products.

**Assets**
- `Source images/`: the client's 16 WhatsApp pictures, renamed, plus files from the site.
- Transparent cut-outs and logos: the welcome reel's `Working files/cut/` and `brand/` (made by `cut.py`). `logo_oval.png` is for dark footage.
- The rose, lemon, tea tree and neem posters line up exactly, so the bottle can stay still while the background changes.

**Welcome reel:** "To cook. To play. To clean." in `Week - 14-20 dec/Reel - To Cook To Play ToClean/`.
- 2026-12-14: the owner said "go" (cap ₹250). Opening sample v1 (10 s) exported in two voices: Kanika (female) and Nivaan (male). Spent ₹111.18. The owner chose the female voice (Kanika) and said "make the full reel".
- CAST project `ab2b40fc-d409-41da-b1b9-6c2f4133d956`; ids in `Working files/state.json`.
- All four Omni clips were first takes, but the mess was too faint. Fix (cheap, reusable with a locked camera): a gpt-image edit of the clip's last frame with the mess added (₹1.50), then only the difference laid over the footage, drop by drop. `mess()` in `pic.py`. The same stills (`mess1.png`, `mess2.png`) are the first frames for the cleaning shots.
- The small print on the handwash label is softened in the line-up because of its misprints. Remove that (in `product()` in `pic.py`) once clean label art arrives.
- Words ("To cook." etc.), yellow lines, voices and music are separate items on the CAST timeline, so they can be edited there. The logo and products are drawn in the picture by `pic.py`.
- **Full v1 delivered 2026-12-14:** 28.5 s, 855 frames, −14.0 LUFS, plus a copy with the colour Prometrix P (asked for by the owner). **₹181.08** in all: 7 Omni clips (23 s), all first takes. Two voice lines were shortened to keep the length; the words appear on screen instead (see the reel's notes).
- **Voice for this client: Kanika** (`C2S5J6WvmHnrQWjUu6Rg`), v3, `[warmly]`, Hindi in Devanagari with English words in Latin. Write "To Clean" as two words so it's said "to clean". Write the site as "To Clean dot in".
- The cleaning shots start from the messy stills (`mess1/2/3.png`), so the places match the hook exactly. The puppy came back in the mop shot without being reused from a reference: Omni kept him from the first frame.
- The floor-cleaner posters are lined up label on label (`poster()` in `pic.py`). The poster text left of the bottle is replaced with the wall colour, and the lavender poster's caption strip with a mirrored table.
- On this machine the internet was slow on 14 Dec: one export took 26 minutes and the polling connection dropped. The export carries on inside CAST; `tl.py render <name> --wait` reattaches to it.

**Floor cleaners already have their own reel** (the teammate said so on 16 Dec 2026). Don't plan another floor-cleaner reel. Next reels go to the other products: shower filter, 3-in-1 spray combo, 5 L handwash, 5 L glass cleaner refill.

**From toclean.in, read 16 Dec 2026** (sale price / MRP, and the directions each product page gives):
- 11-Layer Shower Filter "for Hard Water": ₹999 / ₹1,799, "up to 50,000 litres" a cartridge. Directions: run the water 30–60 s before the first shower; a 4-step install guide. The page also claims less hair fall and skin dryness: don't use that.
- 3-in-1 Home Cleaning Combo (Tap & Shower, Tiles, Multipurpose): ₹749 / ₹1,299.
- Multipurpose: wipe with a microfiber cloth, no rinse needed on non-food surfaces. Tiles and Tap & Shower: leave on 2–3 min, then scrub or rinse.
- Germ Guard Handwash 5 L ₹789 / ₹899. Rose 5 L ₹696 / ₹1,000. Directions: a coin-sized drop, rub for 20 s, rinse.
- Glass Cleaner refill 5 L ₹699 / ₹1,000. Directions: pour into a spray bottle, spray, wipe until dry. There is no photo of it in `Source images/`.
- Not proven, don't use: 99.9% germs, 2X, "100% streak-free", anti-dust.

**Reel 2, shower filter, "Bas beech mein"** in `Week - 14-20 dec/Reel - Bas Beech Mein/` (the owner chose the shower filter on 16 Dec and asked for a better idea than v1; the plan is in `Working files/PLAN.md`).
- 2026-12-16: "go" for the first 10 s only. Opening sample v1: hook (a crusted shower head sputtering, AI) → the same bathroom, dry then a weak shower (AI) → the client's real `Filter.png`, logo, "11-Layer Shower Filter". 10.3 s, ₹97.56 of a ₹150 cap. CAST project `59a48438-b8a2-4a66-a5ed-9a617115d59e`.
- Voice Kanika, `[curious]` worked for the hook question ("Shower pe yeh safed parat?"). "eleven-layer" written in English letters is said right.
- The client's `Filter.png` (chrome filter with adapters and tape, no print on it) is the best product picture: clean, 9:16 already, no misprints. The box photos carry hair-fall and skin claims, and the photo of a man has garbled box text: don't use them.
- Sample v2 (16 Dec), after the teammate's notes: the shower was too low in the wide shot (now about 2.1 m, ceiling to floor in view), and "eleven-layer" now shows an animated exploded stack of 11 numbered layers drawn in code on the real filter photo. ₹127.06 spent of ₹150. **Open item for the client: the real list of the 11 layers** (the reel shows them unnamed until then).
- **Full v1 delivered 2026-12-16:** 28.6 s, 858 frames, −14.0 LUFS, plus a copy with the colour Prometrix P. ₹135.78 of ₹150. Notes, caption and open items in `Bas Beech Mein - notes.md`.
- To stay in the cap, the install demo is three gpt-image stills chained from one another (head off → filter on → same head back), cut on clicks with push-ins. Each edit kept the camera, wall and hands; the filter came out close to the real one from a description alone (chrome, ribs above and below a smooth band, plain). The closing shower is a fourth still.
- Young Serif has no ₹ sign: the price PNG takes ₹ from Poppins (`words.py`).
- Open items for the client: the real list of the 11 layers, whether adapters and tape are in the box, whether the filter carries the print.


**Reel 3, essential oil in every bottle, "Har bottle mein"** in `Week - 20-27 dec/Reel - Ek Boond Khushboo/` (week 20–27 Dec). The teammate rejected a 3-in-1 "party ke baad" idea and asked for essential oil as the brand USP: "it is added in each and every product".
- **The site states essential oil for 6 products only** (checked 23 Dec): Multipurpose and Tiles sprays ("Pure Natural Essential Oils") and the four floor cleaners. Tap & Shower, both handwashes, the glass cleaner and the combo page don't mention it, and no page says "in every product". The reel was made as version A (every product) on the teammate's "go"; **the client must confirm in writing before posting**, otherwise cut to version B (only the 6).
- Full v1 delivered 24 Dec: 21.3 s, 639 frames, −14.1 LUFS, with the colour P in the main file. ₹35.36 of a ₹70 cap. CAST project `e467cac5-6569-40f7-a45d-34bb01dc3bb2`. Notes and caption in `Har Bottle Mein - notes.md`.
- Only the opening shot is AI (a golden drop on a leaf, one gpt-image still + one 4 s Omni clip, first take). Everything after is drawn in code on the real cut-outs on a deep green background that matches the hook (`pic.py`).
- The lavender floor cleaner is a different photo from the other three scents; `cut_lavender.py` traces it by hand (symmetric outline). Cut-out in `Working files/cut/floor_lavender.png`.
- All eight bottles fit one 9:16 frame as two tiers: four floor cleaners (400 px tall) above, three sprays (450) and the handwash (365) below. Overlapping rows hid the floor labels.
- Sound: the owner/teammate didn't like a glassy plink for the drops or a plucked groove; v2 is a liquid "bloop" per drop and calm felt piano + pad, no drums (`bed.py`). Use this softer sound for To Clean's premium/natural reels.
- Kanika slurred "To Clean" at the start of a line twice ("har To Clean bottle"); 2 more takes fixed it. Transcribe every take.

**Reel 4, "Naye saal ki pehli safai", first-person checklist** in `Week - 27 dec - 3 jan/Reel - Pehli Safai/` (the teammate picked it from 4 new formats on 31 Dec; "no cap").
- Full v1 delivered 31 Dec: 30.3 s, 909 frames, −14.1 LUFS, P in the main file. ₹190.39. CAST project `1620508a-5ba0-4c99-8349-f45d0426b0d0`. Notes and caption in `Pehli Safai - notes.md`.
- Format: the viewer's own eyes and hands; a drawn checklist top-right ticks as each job is done; the real packshot appears as a small card under the list. **Keep the bottle out of the AI frame** ("the bottle itself stays out of frame", the spray mist comes in from the edge): Omni never draws a fake label, the real packshot carries the brand.
- All 7 Omni clips were first takes. One weak spot: liquid poured into a bucket swirled into a jellyfish-like shape after about 2.4 s; use the pour only.
- Prices on 31 Dec (products.json): combo ₹749 / ₹1,299; floor cleaners Rose and Lavender ₹700 / ₹1,000, Lemon ₹599 / ₹1,000, Tea Tree ₹599 / ₹2,000 (that MRP looks like a typo; don't quote it). Floor directions: "1–2 capfuls to half a bucket", no rinsing.
- Formats used so far for To Clean: kitchen montage (1), problem → install demo (2), drawn drops on packshots (3), POV checklist (4). Still unused: quiz ("Kaunsa spray kahan?"), no-voice satisfying clean, top-down stop-motion flat-lay.
