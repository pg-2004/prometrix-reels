# KreoENT explainer video (16:9), v1, 21 Dec 2026

86.5 s, Rs 7.32 (voice only), CAST project `57af917c-c756-4246-b6b0-a38d4a54e455`. Deliverables and notes: `clients/Kreo/Week - 20-27 dec/KreoENT Explainer Video (16x9)/`. Library copy: `Videos\Kreo\Week 20 Dec - 27 Dec\KreoENT - Explainer video (16x9).mp4` + caption .txt.

Method = [kreosight-explainer-video.md](kreosight-explainer-video.md) / [kreoderma-explainer-video.md](kreoderma-explainer-video.md): copy the sibling's `Working files`, swap fixtures/steps/lines, re-point the stage. Masked from the start. No otoscopy images.

## Lessons (new)
- The ENT build still calls the exam route `/appointments/{id}/eye-exam`, but the data is ENT: `{right, left, weber, throat, history{presenting, ent, medical, surgical, allergy}, plan{..., hearing_aid_rx}}`, each ear `{pinna, eac, tm, middle_ear, rinne, abc, tympanogram, ..., ac{}, bc{}, ext_nose, septum, turbinate, meatus}`. Fields must be strings; `ac` / `bc` are `{"250": dB, ... "8000": dB}`.
- Patient-profile routes must hold lists: `dental-profile` needs `medical_history: []` and `current_medicines: ""` (a string crashed `g.map`), and `proposed_alerts` lists must be arrays (`k[I].filter`).
- The audiogram card warns "Asymmetric hearing" by itself when ears differ by 15 dB or more; that is the app, not an edit.
- New builds are fetched with curl: the index.html names the assets; also grab the `html2canvas` and `jspdf` chunks the main JS imports.
- Whisper writes "Creo ENT" for "Kreo ENT"; ask a person to listen once.
