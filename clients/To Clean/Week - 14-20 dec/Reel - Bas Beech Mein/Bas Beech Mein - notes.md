# ToClean: shower filter reel "Bas beech mein", full v1 (16 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `ToClean Shower Filter - Bas beech mein - full v1 (28s).mp4`: **the reel, with the colour Prometrix P bottom-right** (x 0.923, y 0.9635, w 0.060, at full opacity so its navy part reads on the dark wood; the teammate asked for the watermark in the reel). 9:16, 1080×1920, 28.6 s, 858 of 858 frames at 30 fps, −14.0 LUFS, peak −1.5 dBFS.
- `ToClean Shower Filter - Bas beech mein - full v1 (28s) - no watermark.mp4`: the same reel without the P.
- `ToClean Shower Filter - opening sample v1 / v2 (10s).mp4`: the samples. v2 fixed the shower height and added the 11-layer animation.
- `cover.jpg` (9:16) and `cover 3x4-safe.jpg`.

**Idea:** everyone with hard water knows the white crust on the shower. The filter doesn't replace anything. It screws in **between** the pipe and your own shower head: *bas beech mein*.

## Caption (suggested)
> Shower pe yeh safed parat? 🚿 Yeh hard water hai.
>
> To Clean 11-Layer Shower Filter: shower head utaaro, filter lagao, wahi head wapas. Bas beech mein. ✨
> Up to 50,000 litres per filter. Pehli baar lagane ke baad 30–60 second paani chala dein.
>
> ₹999 (MRP ₹1,799) 🛒 toclean.in
> Some scenes in this video were made with AI.

Hashtags: #ToClean #ShowerFilter #HardWater #BathroomCare #IndianHomes #HomeCare #DelhiHomes

## What's on screen
| Time | Voice (Kanika) | Picture | Words |
|---|---|---|---|
| 0–2.3 s | "Shower pe yeh safed parat?" | AI: close-up of a crusted shower head; water comes on in crooked jets | *That white crust on your shower?* (yellow) |
| 2.3–6.7 s | "Yeh hard water hai… aur yahi paani roz aap pe girta hai." | AI: the bathroom from ceiling to floor, white marks on tap, bucket, mug; a weak shower comes on | *That's hard water. / And it falls on you every day.* (yellow) |
| 6.7–10.2 s | "Isliye… To Clean ka eleven-layer shower filter." | the client's real `Filter.png`, push-in; on "eleven-layer" it opens into 11 numbered layers, which fold back in | logo top-left; **11-Layer Shower Filter** |
| 10.2–15.9 s | "Shower head utaaro, filter lagao, wahi head wapas. Bas… beech mein!" | AI stills, hands only: head off → filter on → same head back on; a click on each step, then a push-in on the filter between arm and head | Step 1 / 2 / 3 (small, top-right); **Bas beech mein.** / *Just in between.* |
| 15.9–21.4 s | "Saath mein adapters aur tape. Ek filter, pachaas hazaar litre tak." | the real photo: close on the adapters and tape, then the whole filter | **Up to 50,000 litres** |
| 21.4–24.1 s | "Ab har shower… filter hoke." | AI still: the fitted filter, shower running, warm morning light, slow push-in | **Every shower, filtered.** |
| 24.1–28.6 s | "Sirf nau sau ninyanve mein. To Clean dot in par order karo!" | end card on the real photo | big logo / **₹999** with struck-through *MRP ₹1,799* / button **Shop at toclean.in** / @its_to_clean / *Some scenes made with AI* |

## What is real and what is AI
- **Real:** the filter photo with adapters and tape (`Source images/from website/Filter.png`), the logo, the price.
- **AI:** the bathroom, the crusted shower head, the hands and the fitted filter (drawn to look like the real one, plain chrome with no print), the closing shower.
- **Drawn in code:** the 11 layers. They illustrate the product's name only, in neutral tones with no materials named.
- The crust is a fact about hard water, not a before/after promise. The reel never shows the filter removing it, and the shower head keeps its crust after the filter is fitted.

## Claims, checked against toclean.in and the client's images
- "11-Layer Shower Filter for Hard Water": the product title.
- "Up to 50,000 litres": the product page and the box.
- Head off → filter on → same head back: the client's install guide (`Shower_Filter_2.png`).
- Adapters and tape: shown in the client's product photo `Filter.png` (see open item 2).
- ₹999, MRP ₹1,799: the site on 16 Dec.
- **Not said:** less hair fall, less skin dryness, removes chlorine, "pure water", "safe for all skin". These are on the page or box with no proof.

## Decisions
- The install demo and the closing shot are **AI stills with push-ins**, not Omni footage. That kept the reel inside the ₹150 cap. Moving versions would cost about ₹65 more (Omni: demo 6 s ₹42, shower 3 s ₹21).
- The reel runs 28.6 s, not the planned 24 s. The lines are spoken at a natural pace, without squeezed pauses.
- No logo during the close-up on the adapters (16–18.7 s), because it would sit on the filter.

## QC
- Frames: 858 of 858 in both files.
- Voice: all 14 takes checked with Sarvam (hi-IN); the finished mix transcribed again, every word right. In the full mix "Clean dot" was once heard as "Clean jot"; the end line on its own came back right.
- Picture: contact sheets for every clip and for the export; full-size checks of the hook, the wide shot, the layers opening and closing, the demo stills and the end card.
- First Omni take of the wide shot drew a heart and fountain arcs in the water: not used.

## Open items (client)
1. **The real list of the 11 layers.** The reel shows them unnamed; names can go next to the numbers.
2. **Do the adapters and tape come in the box?** The voice says so, from their own photo. If not, the line "Saath mein adapters aur tape" can be cut (the full take is separate in CAST).
3. **Does the real filter carry the "TO CLEAN" print?** `Filter.png` has none; the AI filter is plain to match.
4. **AI hands and bathroom** need their OK (as in reel 1).
5. Re-check ₹999 / MRP ₹1,799 on the site before posting.

## Cost
**₹135.78** in all (cap ₹150): Omni 17 s ₹119 (4 clips: hook 4 s, wide shot 5 s rejected + 4 s low shower + 4 s final), 7 stills ₹10.50, 14 voice takes ₹6.28.

## Rebuild
`Working files/`: `crop916.py` → `pic.py video 28.6 out/pic_full.mp4` → `bed.py 28.6 out/bed_full.wav` → `words.py` → `tl.py up-…` / `tl.py save full` → `cast_export.py <project> <out.mp4>` (CAST's Export button fails on this machine's ffmpeg 9). `make_covers.py` makes the covers. For the watermark: `tools/add_watermark.py <project>`, export. `tl.py save full` rebuilds the timeline without the watermark.
The CAST project is "ToClean - Reel 2: Shower filter, bas beech mein (9:16)", `59a48438-b8a2-4a66-a5ed-9a617115d59e`. The timeline there has the colour P watermark (overlay `o_prometrix_wm`, bottom-right, opacity 1.0, added 16 Dec; delete it in the editor for a clean export); words, voice, music, logo, price and button are separate items there, so they can be edited.
