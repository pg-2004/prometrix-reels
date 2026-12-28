# Edu Consultancy: "Is your admission file ready?" reel, full v2 (22 Dec 2026)

**Files** (not in git; share them through Drive or WhatsApp):
- `EDU_Reel3_full_v2.mp4`: the clean export, **Kanika with an Indian accent**. 9:16, 1080×1920, 45.35 s, 1361 frames at 30 fps, −14.0 LUFS, peak −1.4 dBFS.
- `EDU_Reel3_full_v2 + Prometrix watermark.mp4`: the same reel with the **colour** Prometrix P, bottom-right. 1361 frames. **This is the final** for the owner's `Videos\` library.
- `EDU_Reel3_full_v1*.mp4`: the first version, Kanika read as English (not Indian enough for the teammate). Superseded.
- `EDU_Reel3_opening_v2_kanika.mp4` / `_nivaan.mp4`: the 10 s voice samples. `_v1_` = the first try with blank paper (superseded).

The frame count matches the timeline (42.85 s of picture + 3 s end card − 0.5 s crossfade = 45.35 s), so the export lost no frames.

**Covers:**
- `cover.jpg`: the full folder (marksheets, certificates, ID card and photos on top) with the hook card **IS YOUR ADMISSION FILE READY?** and the logo top-left.
- `cover 3x4-safe.jpg`: the same, with the logo moved down (y 0.20) inside Instagram's 3:4 grid crop. `Working files\make_covers.py` builds both.

**Format:** a new look for the page. There's no presenter, just hands (no faces), seen from the top on a desk. The black cards with yellow accents and the boxed logo are the client's.

**Idea:** a checklist people save: the documents a student usually needs for UG admission, laid into a yellow folder one by one, each one named on a card. It ends with "Every college asks for something slightly different" (honest) and "Not sure what yours needs? We'll guide you, free."

## Caption (suggested)
> Admission season is coming. Is your file ready? 📁
>
> ✅ 10th & 12th marksheets (your 10th also proves your date of birth)
> ✅ Transfer certificate
> ✅ Migration certificate, if you're changing board or university
> ✅ Entrance scorecard, if your course needs one
> ✅ Category / income certificate, if it applies to you
> ✅ ID proof + passport-size photos
> 💡 Keep photocopies, and a scan on your phone.
>
> Every college asks for something slightly different. Not sure what yours needs? We'll guide you, free. Admission guidance for all UG & PG courses, across India.
>
> 📞 Call / WhatsApp +91 90309 75889
> Save this and send it to someone applying this year. Some scenes in this video were made with AI.

Hashtags: #AdmissionDocuments #CollegeAdmission #Admission2027 #AdmissionTips #DocumentChecklist #UGAdmission #PGAdmission #CareerGuidance #StudentsOfIndia #EduConsultancy

## What's on screen
| Time | Picture (top-down desk, hands only) | Voice (Kanika, calm, Indian accent) | Card (top band) |
|---|---|---|---|
| 0–4.0 s | Closed yellow folder; hands open it | "Admission season is coming. Is your file ready?" | **IS YOUR ADMISSION FILE READY?** |
| 4.0–10.0 s | Class X and XII marksheets go in | "First, your tenth and twelfth marksheets. Your tenth also proves your date of birth." | ✓ *10th & 12th marksheets* / *10th also proves date of birth* |
| 10.0–14.0 s | Transfer certificate goes in | "Your transfer certificate." | ✓ *Transfer certificate* / *From your last school or college* |
| 14.0–18.35 s | Migration certificate | "A migration certificate, if you're changing board or university." | ✓ *Migration certificate* / *If changing board or university* |
| 18.35–22.1 s | Entrance score card | "Your entrance scorecard, if your course needs one." | ✓ *Entrance scorecard* / *If your course needs one* |
| 22.1–26.6 s | Income certificate | "A category or income certificate, if it applies to you." | ✓ *Category / income certificate* / *If applicable* |
| 26.6–31.35 s | ID card, then two passport photos | "Your ID proof, and passport-size photos." | ✓ *ID proof + passport photos* |
| 31.35–35.1 s | A phone is lifted over the file (back to camera), click, put back | "Keep photocopies, and a scan on your phone." | *TIP: keep photocopies + scans* |
| 35.1–38.6 s | Hands close the folder | "Every college asks for something slightly different." | *Every college has its own list. / Check yours.* |
| 38.6–42.35 s | A hand rests on the closed folder | "Not sure what yours needs? We'll guide you, free." | ✓ *We guide you through it* + (from "We'll") *Call / WhatsApp +91 90309 75889* |
| 42.35–45.35 s | End card (chime) | | Logo, *Is your file ready? / We'll guide you, free.*, yellow number button, *Admission guidance · All UG & PG courses*, @edu_educationalservices, *Some scenes made with AI* |

The logo stays top-left until the end card (the plant fills the top-right corner). A soft pop plays on every card.

## How it was made
- **One controlled first frame** (gpt-image): top-down desk, empty mustard folder, pen, plant, phone, no writing.
- **Printed prop documents** (`graphics\mkdocs.py`, PIL): Class X / XII "Statement of Marks", Transfer Certificate, Migration Certificate, Entrance Score Card, Income Certificate, ID card, passport photos. They're generic: no real board, school, seal or person, and the name fields are dotted blanks.
- **Chained stills** (`build_stills.py`): each document is pasted onto the sheet in the previous still (multiplied by the paper's own light, so it looks printed), giving s0 to s5. Every Omni clip runs **from one still to the next** (frames mode, first + last frame), so all cuts land on identical frames. The first clip (blank-paper version) was regenerated for the user's "the paper is empty" note.
- **Crisp overlays:** while no hand is over the stack, a sharp copy of that still's document stack is laid over it (`ov_s1`–`ov_s5`), because Omni's own small print is slightly garbled while things move. The overlay sits exactly on the paper (checked frame by frame).
- **Holds:** 0.6 s and 0.75 s still images after clips 3 and 5, where the voice line runs longer than the clip; 1.0 s on the closed folder before the end card (CAST caps a crossfade at half a neighbour's length).
- **Voice:** ElevenLabs v3, **Kanika** (`C2S5J6WvmHnrQWjUu6Rg`), stability 0.5, no tags, chosen by the teammate over Nivaan. **v2 reads the English lines with `language_code: "hi"`**, which gives Indian pronunciation (the teammate asked for an Indian accent after v1, read as `"en"`). One take a line, all 10 word for word. Vanishree (`TmPeb2hSxdVrThJLywkg`, Indian English) was also tried: two lines came back wrong ("you are", "and scan").
- **Transcript of the export** (`Working files\full_v2_transcript.txt`): word for word. Whisper skipped "applies to you" in the full file; that stretch alone transcribes complete.
- **Clip sound:** no voices; paper rustle, and the prompted phone-camera click (clip 7 at half volume).

## Claims, checked
- The document list is general to Indian UG admissions; every item that doesn't apply to everyone says "if" (migration, scorecard, category / income). "Every college asks for something slightly different" keeps it honest. No college, board or guarantee is named.
- "10th also proves date of birth": the Class 10 certificate is the usual date-of-birth proof in Indian admissions.
- "We'll guide you, free", "All UG & PG courses", the number: their post and bio (as in Reels 1 and 2).

## Open items (client)
1. **AI footage (hands only, no faces):** "Some scenes made with AI" is on the end card and in the caption. Still worth the client's OK.
2. Confirm the number and "free" (open since Reel 1).
3. **Music:** none. Add a licensed bed in CAST at about 10–12% under the voice, or pick Instagram music at upload.
4. Optional, free: between 6 and 9 s a hand covers the top marksheet, and Omni's print there is slightly garbled if paused ("Pigsics"). A masked crisp overlay could fix it.

## Cost
First frame ₹1.5 · Clip 1 blank-paper version ₹70 (superseded) · Clip 1 printed version ₹70 · clips 2–8 (32 s) ₹224 · voice about ₹22 (44 takes: two voices for the opening, Kanika in English, then Kanika and Vanishree with an Indian accent): **about ₹388** (cap ₹400, raised from ₹350 by the teammate for the printed-paper redo).

## Files
- **`Working files\`:**
  - `PLAN.md`, `state.json` (every CAST id and cost), `prompts\` (first frame and every clip), `opening_transcript.txt`, `full_v1_transcript.txt`, `full_v2_transcript.txt`.
  - `studio.py` (`asset`, `gen`, `clip`, `ext`, `fetch`), `vo.py` (voice lines), `tl.py` (opening only), `tl_full.py [kanika|kanika_in]` (full reel), `cast_export.py` (CAST's export run locally; **give it an absolute output path**, it changes directory to CAST's backend), `make_covers.py`, `build_stills.py`.
  - `graphics\mk3.py` (cards, CTA, end card, pop, chime), `graphics\mkdocs.py` (prop documents), `graphics\paste_doc.py`, PNGs in `graphics\gfx\`, stills in `stills\`.
  - Rebuilding with `tl_full.py` drops the watermark. Re-run `tools/add_watermark.py` after it.
- **CAST project:** "Edu Consultancy - Is your admission file ready? (9:16)", `ec4c62d4-b348-4d65-b708-347731fe16d7`. The timeline holds the watermarked version.
