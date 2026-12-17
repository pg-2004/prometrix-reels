# ToClean reel 2: shower filter, "Bas beech mein", plan v2 (16 Dec 2026)

**Status (16 Dec): full v1 delivered, 28.6 s, with and without the Prometrix watermark. ₹135.78 of ₹150. Notes, caption and open items: `../Bas Beech Mein - notes.md`. The demo and the closing shot were made as AI stills (not Omni) to stay inside the cap.**

**Sample v2 (16 Dec), after the teammate's notes "the shower is too low" and "show the 11 layers animated": `../ToClean Shower Filter - opening sample v2 (10s).mp4`, 309/309 frames, −14.0 LUFS, peak −1.6 dBFS, voice word-perfect. Total spent **₹127.06** of ₹150 (credit log).**
- New bathroom still made from the old one with the camera further back: shower about 2.1 m up, tap at knee height, ceiling and floor in view (₹1.50). Wide shot remade from it (Omni 4 s, ₹28). The old still is kept as `base_v1_low.png`.
- "Eleven-layer": the filter photo goes soft and dim, and 11 layers fly out of it into an exploded stack, numbered 1–11 top to bottom (water goes in at the top), with a glassy tick on each; they fold back in at 9.7 s (`layers_on()` in `pic.py`, free). The layers are an illustration of the name only: neutral tones, no materials named. **Ask the client for the real layer list**; if they send it, the names can go next to the numbers.
- **Remaining budget: ₹22.94.** The rest of the reel needs about ₹70 with an Omni demo, or about ₹10 with a demo from stills. Either way the cap must be raised before the rest is made.

**Earlier status (16 Dec): "go" given for the first 10 s only. Opening sample v1 exported: `../ToClean Shower Filter - opening sample v1 (10s).mp4`, 10.3 s, 309/309 frames, −14.0 LUFS, peak −1.6 dBFS. Spent ₹97.56 (cap ₹150). CAST project `59a48438-b8a2-4a66-a5ed-9a617115d59e`, ids in `state.json`.**

Sample v1 = shots 1–3: hook (crusted head sputtering) → the bathroom, dry then a weak shower → the real filter photo, logo and "11-Layer Shower Filter". It ends on "…To Clean ka eleven-layer shower filter." The demo line ("Shower head utaaro…bas beech mein") was not squeezed in: the four lines run about 15 s at a natural pace.
- Voice: Kanika v1 take 2, v2 take 1, v3 take 1 (all 8 takes word-perfect in Sarvam; v4 takes are ready for the demo).
- c2 take 1 (₹35) drew a heart and fountain arcs in the water: not used. Take 2 (4 s) asked for water that "only ever falls downwards".
- Exported with `cast_export.py` (CAST's Export button fails on this machine's ffmpeg 9).
- **Budget for the rest:** the demo (Omni 6 s, ₹42) + the promise shot (3 s, ₹21) + stills and voice (~₹7) would bring the total to about ₹168, over the ₹150 cap. Either raise the cap to ₹180, or make the demo from 3 stills (~₹5, total about ₹127).
v1 (a hard-water question, then the product, then the price) was judged not good enough. v2 adds one clear idea, a real demo and a stronger hook.

## Brief
- **Product:** "TO CLEAN 11-Layer Shower Filter for Hard Water", ₹999 (MRP ₹1,799), toclean.in.
- **Goal:** sell the filter to homes with hard water. Show that fitting it is simple.
- **Format:** 9:16, about 24 s. Hinglish voice (Kanika, as in reel 1), English words on screen.

## The idea: "Bas beech mein" (just in between)
Everyone with hard water knows the white crust on the shower. The filter doesn't replace anything: it screws in **between** the pipe and **your own shower head**. That is the client's own install guide (remove head → filter on the arm → same head back on). The reel shows that one simple move and names it: *Bas beech mein.*

| # | Time | Picture | Voice (Kanika) | On screen |
|---|---|---|---|---|
| 1 HOOK | 0–3 | AI, macro: the face of a chrome shower head crusted with white scale. A few nozzles are blocked and water spurts out crooked. | "Shower pe yeh safed parat?" | *That white crust on your shower?* (yellow) |
| 2 | 3–6 | AI: the same bathroom, wider. A steel bucket and mug with white rings, the tap with the same crust. | "Yeh hard water hai… aur yahi paani roz aap pe girta hai." | *That's hard water. And it falls on you every day.* (yellow) |
| 3 TURN | 6–8 | Real: `Filter.png`, the chrome filter on marble, slow push-in. Logo top-left from here. | "Isliye… To Clean ka 11-layer shower filter." | **11-Layer Shower Filter** |
| 4 DEMO | 8–13 | AI, hands only, the same shower as shot 1: unscrew the head → screw the chrome filter onto the arm → screw the same head back on under it. Three short cuts. | "Shower head utaaro, filter lagao, wahi head wapas." | step numbers **1 · 2 · 3**, small, top-right (sans) / big: **Bas beech mein.** |
| 5 PROOF | 13–16 | Real: `Filter.png` wide, showing the adapters and tape that come with it. | "Saath mein adapters aur tape. Ek filter, pachaas hazaar litre tak." | **Up to 50,000 litres** |
| 6 PROMISE | 16–19 | AI: the fitted filter, a steady morning shower stream, light steam, warm window light. | "Ab har shower… filter hoke." | **Every shower, filtered.** |
| 7 CTA | 19–24 | End card: the real filter cut-out on soft blue-white, big logo. | "Sirf nau sau ninyanve mein. To Clean dot in par order karo!" | **₹999** with small struck-through *MRP ₹1,799* / button **Shop at toclean.in** / @its_to_clean / small: *Some scenes made with AI* |

## Why this is better than v1
- **The hook is a picture**, not a question over a generic shot: a white crust you've seen at home, in close-up.
- **One idea the viewer remembers:** "bas beech mein". It answers the unspoken worry ("do I need a new shower or a plumber?") without claiming anything.
- **A real demo** in place of a feature list, taken step for step from the client's install guide.
- **Value is shown, not said:** what's in the box, 50,000 litres, ₹999 against ₹1,799.

## Craft
- Shots 1, 2, 4 and 6 are in **one bathroom**: white tiles, a chrome arm, the same shower head. The first frames are made from one base still, so everything matches.
- The filter in the AI shots is drawn from `Filter.png` as a reference (chrome, ribbed, no print). Omni draws no text or logo on it. The logo and price are always the real files, composited.
- Demo (shot 4): first and last frames are controlled (head on the arm → filter between arm and head) and Omni animates between them. If the twisting looks wrong, the fallback is three still frames with a quick push-in on each.
- Serif white words in the bottom band, yellow English subtitles, and nothing on top of the hands or the filter.
- Sound: a light bed, running water, a soft metal *click* on each step of the demo, a chime on the price.
- Voice: Kanika (`C2S5J6WvmHnrQWjUu6Rg`), v3, `[warmly]`. Write the price in words so it's said right.

## Honesty
- Used, with sources: "for Hard Water" and "11-Layer" (product title), "up to 50,000 litres" (page and box), the install steps (the client's install guide), ₹999 / MRP ₹1,799 (site).
- **Not said:** less hair fall, less skin dryness, removes chlorine, "safe for all skin", "pure water". These are on the page or box but have no proof.
- The crust in the hook is a fact about hard water, not a before/after promise. The reel never shows the filter removing the crust.
- The box photo with "hair fall" and the AI photo of a man (garbled box text) are **not used**.

## Cost
| Item | Est. |
|---|---|
| Omni: shots 1+2 (6 s), shot 4 (5 s), shot 6 (3 s) = 14 s at ₹7/s | ₹98 |
| Stills: base bathroom, crust close-up, filter fitted, plus 2 spare, at ₹1.5 | ₹8 |
| Voice: 7 lines × 2 takes | ~₹5 |
| **Total** | **~₹111** |

**Cap to ask for: ₹150**, which allows one retake of the demo (the riskiest shot).
**Opening sample:** shots 1–4 (0–13 s) with the voice, about ₹85.
New CAST project: "ToClean - Reel 2: Shower filter, bas beech mein (9:16)".

## Open items (ask the client, none block the sample)
1. **Does the real filter carry the "TO CLEAN" print?** `Filter.png` has none, while the box art does. The AI shots keep it plain.
2. **Do the adapters and tape come in the box?** They're in `Filter.png`. If not confirmed, shot 5 drops that line.
3. The client's OK on AI hands and an AI bathroom (as in reel 1).
4. Re-check the price on toclean.in before export.

**Caption tip (not in the video):** "Pehli baar lagane ke baad 30–60 second paani chala dein" (run the water 30–60 s first, from the product page).
