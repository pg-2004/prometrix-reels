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
