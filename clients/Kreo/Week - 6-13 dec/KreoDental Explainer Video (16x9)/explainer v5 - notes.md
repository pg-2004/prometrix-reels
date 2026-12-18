# KreoDental explainer (16:9): v5, names and numbers masked (18 Dec 2026)

**File:** `explainer v5 (84s).mp4`, 1920×1080, 30 fps, 84.03 s, 2,521 frames (exact). Loudness −14.2 LUFS, true peak −1.3 dBFS.
**CAST project (new, v4 untouched):** Reel Lab `36ceaa73-4936-45ff-beab-dc856537eb3a` (timeline = v5; Prometrix "P" overlay; music 0.35).
**Cost: ₹0.** Nothing paid: same voice takes as v4, beeps made locally, screens re-captured from the local demo app.

## Why
YouTube removed v4 on 17 Dec 2026: "Harassment and cyberbullying policy: non-public personally identifiable information" (phone number, medical records…). Not a strike. The data was fictional, but the video showed full patient phone numbers next to names (consultation header, WhatsApp messages table, Voice Agent list and call details, incoming-call banner, registration form and the app's own example hint) and the front-desk voice line said a name and a phone number.

## What changed from v4
1. **Every phone number on screen is blurred** (frosted box) in the capture itself, so no frame has a readable number: consultation header, registration form phone field and dictated-text chip, the app's own "Speak the whole form at once…" example, WhatsApp messages table (10 rows), Voice Agent list and call details, the incoming-call banner. Names stay (fictional).
2. **The dictation chip** ("Rohan Khanna, 41, male. Phone ▒▒▒▒▒ …") blurs the number words.
3. **Voice:** the front-desk line is split in the CAST timeline. "Rohan Khanna" (1.06 s) and the ten digit words (4.28 s) are replaced by a 1 kHz beep (−14 dBFS); the speech either side stays as its own items. Margins ±0.08 s, never into the neighbouring word.
4. Everything else is unchanged from v4 (same pacing, same narrator, same end logo).

## Checks done
- Preview of the edited line transcribed (faster-whisper): "41. Male. Phone. Pain in the lower right back tooth. 3 days…"
- The **final export** transcribed: nothing of "Rohan / Khanna / nine / eight / one / zero / five / seven / two" in 19–35 s; no digit string.
- Re-captured screens diffed against v4's: differences only inside the blur boxes; element boxes identical, so camera moves and taps line up.
- Contact sheet and 11 zoomed frames checked by eye. One defect found and fixed: blur boxes landed on the call-details dialog's own text (a first version blurred table numbers hidden under the dialog); fixed, those frames re-rendered and spliced in, frame count unchanged.

## Open items
- Names on screen are still readable ("Rohan Khanna" in the form and the "Registered" card, patient names in the tables). They are fictional; say if you want them blurred or changed to initials as well.
- The call details still show "Recording isn't available right now". An end card with a CTA needs Kreo's OK on naming, phone number and logo (so no phone number is shown anywhere).
- If YouTube still flags it, appeal: it is demo data, and the numbers are no longer visible or audible.

## Files
`Working files/`: `privacy_mask.py` (blur), `mask_vo.py` (beep windows), `recap.sh` (exact capture commands), `tl5.py` (new project, split voice), `state_v5.json`, `out/vo_mask.json`. Shared tools: `tools/qc_export.py`, `tools/splice_frames.py`. Lesson: [playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md).
