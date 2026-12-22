# Edu Consultancy, Reel 3: "Is your admission file ready?"

Plan v1, 22 Dec 2026. Made by the teammate, whose "yes start making it, firstly for 10 sec" counts as the go for the **opening sample only**. The owner approves the sample before the rest is paid for.

## Progress
- **22 Dec: opening sample made in both voices**: `..\EDU_Reel3_opening_v1_kanika.mp4` and `..\EDU_Reel3_opening_v1_nivaan.mp4` (10.0 s, 300 frames, about −14 LUFS). Waiting for the owner's OK and the voice pick.
  - CAST project "Edu Consultancy - Is your admission file ready? (9:16)", `ec4c62d4-b348-4d65-b708-347731fe16d7`. First frame `70089ec3…`, Clip 1 `52163bb8-339f-4aed-9b81-f12314e65760`.
  - Clip 1 came out as prompted on the first try: the folder opens at 2.5–3.5 s, sheet 1 goes in at about 4.2 s, sheet 2 at about 7 s. Both sheets stay blank, and the clip has no speech, only quiet room tone (about −48 dB).
  - Omni cropped the 2:3 first frame to 9:16, so the folder fills y 0.31–0.68 and the hands the bottom half. **Cards in the top band (y 0.225), logo top-left** (the plant is top-right).
  - Voice: all 8 takes word for word. Used l1 take 1 and l2 take 1 for both voices. Kanika's "birth" ends at about 9.85 s, tight in the sample; Clip 2 continues from there.
  - **Cost so far: about ₹77** (first frame ₹1.5, Clip 1 ₹70, voice about ₹5).
- **22 Dec: the teammate asked for printed papers** ("it should look like marksheet"). Blank sheets don't read as documents.
  - `graphics/mkdocs.py` draws generic prop documents: Class X / XII "Statement of Marks", Transfer Certificate, Migration Certificate. No real board, school, seal or person; names are dotted blanks.
  - `graphics/paste_doc.py` prints one onto the white sheet of a frame, keeping its light (multiply). Each clip ends on a last frame showing its document, and the settled sheet gets the crisp document laid back over it in CAST.
  - Clip 1 regenerated as `clip1b` (first frame `first_frame_916.png` = frame 0 of Clip 1, last frame `last1_class12.png`). The teammate approved the extra ₹70 and **raised the reel's cap to ₹400**.
  - **clip1b** (`832c7f26-53e9-40ee-abd4-fc8c678dc42b`) came out as asked: printed "Statement of Marks" sheets go in, and it ends on exactly the last frame's pixels (0 px offset). The top sheet is still from 9.0 s; before that the hand pats it.
  - The crisp marksheet overlay (`gfx/ov_class12.png`, x 0.4972 y 0.5060 w 0.4167) runs from 9.0 s. Between about 6 and 9 s the small print is Omni's: it reads right at phone size, but a few words are garbled if paused ("Pigsics").
  - Exports: `..\EDU_Reel3_opening_v2_kanika.mp4`, `..\EDU_Reel3_opening_v2_nivaan.mp4` (300 frames, about −14 LUFS). **Cost so far: about ₹147.**
- **22 Dec: full reel v1 made** at the teammate's "kanika, continue with the full reel" (the owner still signs off before posting).
  - 7 more Frames clips, each from one chained still to the next (`build_stills.py`: s0 → s5, every document printed onto the stack): c2 TC, c3 migration, c4 scorecard, c5 income (4 s each), c6 ID card + photos (5 s), c7 phone scan (4 s, s5 → s5), c8 folder closes (7 s, from s5). All 7 came back ready on the first try, ended on their stills, and have no speech.
  - Timeline `tl_full.py`: Kanika l1–l10, a card per line, crisp stack overlays `ov_s1`–`ov_s5` only while no hand is over the stack, still holds after c3 (0.6 s), c5 (0.75 s) and c8 (1.0 s; CAST caps a crossfade at half a neighbour), end card 3 s.
  - Exports: `..\EDU_Reel3_full_v1.mp4` and `..\EDU_Reel3_full_v1 + Prometrix watermark.mp4`: 45.35 s, 1361 frames, −14.0 LUFS, peak −1.5 dBFS, transcript word for word. About 5 s over the 40 s plan: the lines keep their natural pauses.
  - **Cost: about ₹378** (cap ₹400). See `..\Admission File Ready - notes.md`.
- **22 Dec: full v2, Indian accent.** The teammate: "change the accent to an Indian accent". Kanika's lines remade with `language_code: "hi"` (English text, Indian pronunciation), one take each, all word for word; Vanishree tried too (2 lines wrong). `tl_full.py kanika_in` (l2 starts at 3.75 s, l3 at c2 + 0.45 s, CTA pops on "We'll"). Exports `..\EDU_Reel3_full_v2.mp4` and `..\EDU_Reel3_full_v2 + Prometrix watermark.mp4`: 1361 frames, −14.0 LUFS, peak −1.4. **Cost: about ₹388** (cap ₹400).

**Idea:** a saveable checklist of the documents students usually need for admission, placed one by one into a yellow folder. Top-down desk, **hands only**: no AI person, so it doesn't wait on the AI-presenter OK, and no photo-real face saying a sales line (Reel 2's safety blocks).

- **Format:** 9:16, 1080×1920, about 40 s. Indian English voice-over. Their black, white and yellow cards (as in Reels 1–2), logo in a white box top-left (the plant is top-right).
- **Picture:** 4 Omni 1.2 clips of about 10 s, each from a controlled frame of the same desk. Sheets stay blank; every document name is an on-screen card.
- **Voice:** ElevenLabs eleven_v3, calm and said, not announced, stability 0.5, no excited tags. Two voices to choose by ear: **Nivaan A** (male) and **Kanika** (female).

## Script and screen
| Time | Picture | On screen | Voice-over |
|---|---|---|---|
| 0–4 s | An empty yellow folder on a desk; hands open it | **IS YOUR ADMISSION FILE READY?** | "Admission season is coming. Is your file ready?" |
| 4–9 s | Two sheets go in | ✓ *10th & 12th marksheets* | "First, your tenth and twelfth marksheets. Your tenth also proves your date of birth." |
| 9–13 s | A sheet goes in | ✓ *Transfer certificate* | "Your transfer certificate, from your last school or college." |
| 13–18 s | A sheet goes in | ✓ *Migration certificate* / *changing board or university* | "A migration certificate, if you're moving to a new board or university." |
| 18–22 s | A sheet goes in | ✓ *Entrance scorecard* / *if your course needs one* | "Your entrance exam scorecard, if your course needs one." |
| 22–26 s | A sheet goes in | ✓ *Category / income certificate* / *if applicable* | "A category or income certificate, if you're applying for a reserved seat or a scholarship." |
| 26–29 s | An ID card and passport photos go in | ✓ *ID proof + passport photos* | "Your ID proof, and a few passport-size photos." |
| 29–32 s | A phone photographs a sheet (screen side-on) | *Tip: keep photocopies + scans* | "Keep photocopies, and a scan on your phone." |
| 32–35 s | The folder closes; a hand rests on it | *Every college has its own list. Check yours.* | "Every college asks for something slightly different." |
| 35–38 s | Same shot, still | ✓ *We guide you through it* / 📞 Call / WhatsApp +91 90309 75889 | "Not sure what yours needs? We'll guide you, free." |
| 38–41 s | End card | Logo, number button, *Some scenes made with AI* | — |

## Opening sample (this step)
- First frame (gpt-image, about ₹2): top-down light-wood desk, a closed empty mustard-yellow folder in the centre, a pen and a small plant at the edges, soft daylight, no writing anywhere. The top 12% and bottom 22% stay plain desk, for the logo and cards.
- Clip 1, 10 s: hands open the folder (0–4 s), then lay in two blank sheets (4–9 s). No speech; quiet paper sounds only.
- Voice: lines 1–2, 2 takes each in both voices, transcribed.
- **Cost:** about ₹75. **Cap for this step: ₹100.**

## Full reel (after the owner's OK)
- Clips 2–4 (about 28 s more), the rest of the voice lines, cards, end card. About ₹210.
- **Whole reel: about ₹360, cap ₹400** (raised by the teammate on 22 Dec for the printed-paper redo).

## Honesty
- The list is general and true of most Indian UG admissions. "Every college asks for something slightly different" is said and shown.
- "We guide you" / "free": their bio ("Genuine Guidance") and post ("100% FREE"). No college names, guarantees or "best".
- AI footage (hands) → "Some scenes made with AI" on the end card.

## Open items
1. Confirm the number and "free" (from Reels 1–2).
2. Voice choice: Nivaan A or Kanika.
3. Music bed (none yet).
