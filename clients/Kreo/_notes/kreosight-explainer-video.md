# KreoSight explainer video (16:9), v1, 21 Dec 2026

85 s, Rs 6.98 (voice only), CAST project `cc0ca3b0-1f87-4852-80a5-c97a4a24d203`. Deliverables and notes: `clients/Kreo/Week - 20-27 dec/KreoSight Explainer Video (16x9)/`. Library copy: `Videos\Kreo\Week 20 Dec - 27 Dec\KreoSight - Explainer video (16x9).mp4` + caption .txt.

Method = same as [kreoderma-explainer-video.md](kreoderma-explainer-video.md): copy the sibling's `Working files`, swap fixtures/steps/lines, re-point the stage. Masked from the start ([playbook/pii-in-product-videos.md](../../../playbook/pii-in-product-videos.md)). No eye photos shown.

## Lessons (new)
- **Newer builds use custom dropdowns**, not `<select>`: the WhatsApp campaign template is a `button#waCampTemplate` (`role=combobox`) with `[role=option]` items. Click it, then the option; the `select` step in `cap.py` no longer finds it.
- **Eye exam fixture:** `GET/PUT/PATCH /appointments/{id}/eye-exam` must return the wrapper `{appointment_id, data: <exam>, updated_at}`, not the bare exam. A bare exam renders only the diagnosis / fundus (read from other routes) and leaves visual acuity, IOP and refraction blank. `updated_at: null` makes the app prefill "NIL" history.
- **Registration fixture:** `transcribe-extract` fields `medical_history` / `allergies` / `current_medicines` must be strings, not lists (a list crashes the page: `n.split is not a function`).
- `tl2.py new` reads `out/vo_mask.json` on import: put `{}` there for the first call.
- Whisper writes "Creosite" for "Kreo Sight"; ask a person to listen once.
