<!-- Kreo "Six clinics, one Kreo" 9:16 reel (started 22 Dec 2026, project 19249e91): one cut per agent on real screens; KreoSight build saved + eye-exam fixture; 9:16 navy stage with CAST serif lines -->

On 22 Dec 2026 the teammate picked idea 3 of three ("Six clinics, one Kreo") and asked for the first 10 s. Folder: `clients/Kreo/Week - 20-27 dec/Reel - Six Clinics One Kreo/`. CAST project `19249e91-b026-41f7-840c-f29beead3a18`. Opening sample v1 (10.9 s) delivered; voice ₹1.46. Owner's "go" for the full reel still open.

**What's new and reusable:**
- **KreoSight public build** saved to `_apps/KreoSight-build` (serve.py, port 5186, path `/kreosight/`). ENT is at `kreohealth.com/kreoent/` (title "KreoENT — ENT Practice Management"), not yet saved. `/ent/` and `/sight/` only serve the Kreo Connect shell.
- KreoSight's consultation needs `GET /appointments/{id}/eye-exam` → `{appointment_id, updated_at, editable, data}`, where `data` = `{od, os, iop_method, glasses_type, lens_advice, ipd_mm, print_glasses, note, history, plan}` and `od`/`os` hold `ucva, bcva, near, near_glass, iop_nct, sph, cyl, axis, fundus…`. The reel's `fixtures.py` has a fictional exam (`EYE`) and also answers `/patients/{id}/xrays` with `[]`. Without it the page shows "Could not load the clinical record".
- KreoSight's **"Visual eye map"** is a drawn diagram (no photo), which makes it safe to show. ENT has an audiogram and a hearing aid prescription; Sight has a glasses Rx and refraction/IOP (from the bundles' own text).
- Features in both new builds: "Start voice dictation", "Send on WhatsApp", "Voice Agent", "Read with AI" (image reading; don't show patient images).

**9:16 stage method (stage/reel.html):** navy background; real-screen crops in white windows 1000 px wide (a 722 CSS px crop of the 1600×900 capture, from the 2× PNG); the KreoHealth logo builds at the centre, then moves to the top-left at 0.37 of the frame width (wordmark reversed to white with a CSS filter); the picked agent card morphs into the screen window (the screen fades in while the card grows, so there's no empty white box); status chips sit under the window, never on the screen text; inside the window the camera moves in on the text that just changed, so a phone can read it. Bottom serif lines are CAST text items (times, em 0.085–0.095, y 0.90).

**Lessons:**
- The KreoDental "before" and "after" consult captures are scrolled differently (the chart is 177 CSS px lower in `consult_before`). Offset the crop, or the crossfade jumps.
- This machine has no Whisper env (`sttenv`); `tools/stt_sarvam.py --lang en-IN` worked for English takes (set `CAST_BACKEND`).
- `cast_export.py` changes into CAST's folder: give it an absolute output path.
- The colour P watermark is dim on a dark navy reel.

## Full reel v1 (22 Dec 2026, 50.4 s, voice total ₹5.08)
Built after the teammate said "make the full reel now". Files and the caption are in `Six Clinics One Kreo - notes.md` in the reel folder. Owner's sign-off still open.
- **KreoENT public build** saved too (`_apps/KreoENT-build`, port 5187, `/kreoent/`). It uses the **same `/appointments/{id}/eye-exam` endpoint** as KreoSight, but with the ENT shape: `{right, left, weber, throat, history, plan}`, where each ear holds `pinna, eac, tm, middle_ear, rinne, abc, tympanogram, ac{250..8000}, bc{…}`, and `plan.hearing_aid_rx`. The app works out PTA and the type itself ("PTA 35 dB · Moderate sensorineural"), so keep the fictional diagnosis consistent with it. It also has a drawn **ENT map** (ears), which is safe to show.
- **KreoDerma lesions** are dots on the drawn body: `skin-chart.lesions[] = {id, code, view: anterior|posterior, region, x, y, size_mm, concern: new|benign|watch|suspect, lesion_type, ai_flagged}`; the face is at about (60, 42) on the front figure (viewBox 120 wide).
- `cap.py` / `fixtures.py` in this reel take `APP=sight|ent|derma` (port, path, clinic name, complaint, diagnosis).
- Stage: each cut is data (`CUTS`: shots = crops + camera keys in window px); windows wipe in from the right and out to the left; the corner label swaps with a short dip; the grid's feature chips and the badges on every tile land on the voice words; the logo returns to the centre for the end card. Full render: 1,515 frames in 4.6 min.
- Sarvam STT takes 30 s at most: transcribe a long mix in two parts, each starting a second before a line.

## v2 (22 Dec 2026, 57.5 s, voice +₹6.32)
The teammate said the clinic cuts felt empty: one word ("Teeth.") and about 4 s of silence on each. Fix: each line opens with the cut's word, then says what that screen does ("Skin. Every mole and lesion, marked on a map of the body."), and each cut is as long as its line (0.55 s lead, line, 0.75 s tail; Physio kept its 4.8 s). Second shots and camera moves were retimed to land on their words (`stage/reel.html` T and CUTS; `tl.py save v2`). The serif word on screen stays one word. Stage render: 1,728 frames with `~/pwenv` python (Playwright + system Chrome) on this machine.
