<!-- Edu Consultancy Reel 3 'Is your admission file ready?' made 2026-12-22 by the teammate: 45.35 s hands-only document checklist, printed prop documents on chained stills, 8 Omni Frames clips, Kanika voice, project ec4c62d4, ~₹388 -->

Made 2026-12-22 by the teammate. The deliverable notes are in [Admission File Ready - notes.md](../Week%20-%2022-28%20dec/Reel%20-%20Admission%20File%20Ready/Admission%20File%20Ready%20-%20notes.md); the plan is in `Working files/PLAN.md`.

**What it is:** a 45.35 s, 9:16 checklist reel. Top-down desk, hands only (no faces): a yellow folder opens, the usual UG admission documents go in one by one (marksheets, TC, migration, entrance scorecard, category/income certificate, ID + photos), a phone "scans" them, the folder closes, "We'll guide you, free", end card with "Some scenes made with AI".

**CAST:** project `ec4c62d4-b348-4d65-b708-347731fe16d7`. Every id is in `Working files/state.json`.

**What worked:**
- **A new look for the page without an AI presenter**, so it didn't wait on the presenter OK and avoided Reel 2's safety blocks (no photo-real face saying a sales line).
- **Printed prop documents, not blank paper.** The teammate rejected blank sheets ("it should look like marksheet"). PIL-drawn generic documents, multiplied onto the sheet in a frame, became the clips' last frames; Omni ended each clip on them exactly. Method: [prop-documents-chained-stills](../../../playbook/prop-documents-chained-stills.md).
- **Chained stills**: 8 Frames clips (10, 4, 4, 4, 4, 5, 4, 7 s), each from one still to the next, all first try. Every cut is on an identical frame.
- **Kanika** (`C2S5J6WvmHnrQWjUu6Rg`), stability 0.5, no tags, chosen by the teammate over Nivaan A. **The teammate wanted an Indian accent**: v1 read the English lines with `language_code "en"`; v2 (final) uses `"hi"` with the same English text, which gives Indian pronunciation, all 10 lines word for word first time. Use `"hi"` for this client's English voice-overs.
- 1361 of 1361 frames, −14.0 LUFS, peak −1.5 dBFS, with `cast_export.py`.

**Watch out for:**
- **The lines ran about 5 s over the 40 s plan** once each kept its pause; short holds (still images) fill the gaps rather than squeezing the voice.
- `cast_export.py` changes directory into CAST's backend, so give it an **absolute** output path (a relative one landed in the CAST folder).
- `tl_full.py` rebuilds the timeline without the watermark, so re-run `tools/add_watermark.py` after it.
- Cards in the top band (y 0.225) with the logo top-left: the plant fills the top-right corner and the hands the bottom half.

**Open with the client:** OK for AI footage (hands only); the number and "free"; music (none in the file).
