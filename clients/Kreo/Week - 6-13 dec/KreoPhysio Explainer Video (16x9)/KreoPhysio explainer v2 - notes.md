# KreoPhysio explainer (16:9): v2, names and numbers masked (18 Dec 2026)

**File:** `KreoPhysio explainer v2 (86s).mp4`, 1920×1080, 30 fps, 86.23 s. Loudness about −14.3 LUFS, true peak −1.3 dBFS. Frame count checked against duration×30.
**CAST project (new, v1 untouched):** Reel Lab `42a67029-fbdb-4b54-83af-d93c342058d2` (v1 was `42f6e5e7…`). Prometrix "P" overlay; music 0.35.
**Cost: ₹0.** Same voice takes as v1, beeps made locally, screens re-captured from the local demo app.

## Why
YouTube removed the sister KreoDental explainer on 17 Dec 2026 (harassment policy, non-public personal information: phone number, medical records). This video was built the same way: real app screens with fictional patients and full phone numbers, and a voice line that says a name and a phone number. Not yet uploaded, so fixed before posting.

## What changed from v1
1. **Every phone number on screen is blurred** (frosted box) in the capture itself: registration form and dictated-text chip, the app's own example hint, patient list and record, appointments, WhatsApp messages, Voice Agent list and call details, incoming-call banner. Names stay (fictional).
2. **Stage text:** any digit string in the karaoke line is blurred.
3. **Voice:** the front-desk line is split in the CAST timeline. Rohan Khanna (1.22 s) and the ten digit words (5.02 s) are replaced by a 1 kHz beep; speech either side stays as its own items. Margins ±0.08 s, never into the neighbouring word.
4. Everything else is as v1.

## Checks done
- Final export transcribed (faster-whisper): none of "Rohan / Khanna / nine / eight / one / zero / five / seven / two" in the masked window; no digit string.
- Re-captured screens diffed against v1: differences only inside blur boxes.
- Contact sheet and zoomed frames checked by eye.

## Open items
- Names on screen are still readable (fictional). Say if you want them blurred or turned into initials.
- No client phone number appears anywhere; add one on the end card only with Kreo's OK.
- If YouTube flags it anyway, appeal: demo data, numbers neither visible nor audible.

## Files
`Working files/`: `privacy_mask.py`, `mask_vo.py`, `recap.sh`, `tl2.py`, `state_v2.json`, `out/vo_mask.json`, `out/export_v2.mp4`. Lesson: [playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md).
