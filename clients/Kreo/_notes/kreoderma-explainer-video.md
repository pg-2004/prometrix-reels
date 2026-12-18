<!-- KreoDerma 16:9 explainer v1 (86 s, Rs 8.12) made 2026-12-18, project 864efb23; public /kreoderma build run locally; masked from day one; Dermoscopy AI left out (no consented skin image) -->

Fourth Kreo explainer, same HTML-stage recipe as [kreodental-explainer-video](kreodental-explainer-video.md), [kreopms-explainer-video](kreopms-explainer-video.md) and [kreophysio-explainer-video](kreophysio-explainer-video.md), with the privacy rules of [playbook/pii-in-product-videos.md](../../../playbook/pii-in-product-videos.md) applied before the first capture.

**Where things are:**
- Folder: `clients/Kreo/Week - 20-27 dec/KreoDerma Explainer Video (16x9)` (reel files + `Working files/`). CAST project `864efb23-db7d-4f83-ab22-314632fba84a`.
- App: the public build at kreohealth.com/kreoderma/ (title "KreoDerma - Practice Management", a Dental-style app), saved in `clients/Kreo/_apps/KreoDerma-build` and served on 127.0.0.1:5184 with `serve.py`. No repo access to KreoDerma from this machine.
- Library: `Videos\Kreo\Week 20 Dec - 27 Dec\KreoDerma - Explainer video (16x9).mp4` + caption.

**What the build is like (things that differ from Dental/Physio):**
- API base `/kreoderma/api/v1`. Skin chart routes: `GET /patients/{id}/skin-chart` returns `{skin_type, lesions[], conditions[], injections[], actions{}}` (empty lists render the generic body diagram, so no skin photo is needed), plus `/skin-chart/scores` and `/skin-images` (empty lists).
- The recording result's `proposed_chart` is `{lesions, conditions, scores, injections, unplaced, skin_type}`. Keep all empty: a non-empty one makes the app call chart-write routes the fixtures do not answer. Notes, diagnosis, `proposed_lines` (treatment + price) and `proposed_prescription` (advice chips) are enough for the "doctor talks, app writes" beat.
- The consultation page needs a scroll step to show notes + diagnosis (`rec_4_notes`); the "From the recording" card holds the advice chips and the priced treatment.
- Registration modal is shorter than Physio's (no history chips), so the field rings use Dental-like coordinates (see `stage/opening.html` RINGS).
- Fixtures must not carry medical history ("Diabetes", "Metformin"): it showed in the header and the Medical alerts card.

**Voice:** 9 generic takes reused from Physio; new q2, q6, q7, Kanika r1 (2 takes each, q2 re-recorded). A `[short pause]` tag made q2 run 7.8 s and overflow its slot; plain "..." pauses gave 5 s. Whisper heard "Creo Dharma" once for "Kreo Derma": ask a person to listen.

**Lessons:**
- New agent from an existing one took about 2 hours of work: copy the sibling's `Working files`, change fixtures/steps/lines, retime only the changed beats in `stage/opening.html` (rings, camera, beats keyed to the new words).
- Run `tools/qc_export.py` with the pwenv python (`C:\Users\Admin\Desktop\CLIENT\_tools\pwenv\Scripts\python.exe`) and give the out folder as the 2nd argument, not `--out`; with CAST's venv it can silently produce no transcript.
- Dermoscopy AI needs a real, consented skin image: left out. Ask Kreo for one before a Dermoscopy video.
