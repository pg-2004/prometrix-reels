# KreoENT explainer (16:9): v1 (21 Dec 2026)

**File:** `KreoENT explainer v1 (87s).mp4`, 1920x1080, 30 fps, 86.53 s, 2,596 frames (exact). Loudness -14.2 LUFS, true peak -1.2 dBFS. Prometrix colour "P" bottom right; music bed at 0.35; no AI footage.
**CAST project (new):** Reel Lab `57af917c-c756-4246-b6b0-a38d4a54e455` ("KreoENT explainer (16:9) v1 - numbers masked").
**Cost: Rs 7.32** (voice only: 8 ElevenLabs v3 takes, cap was Rs 15).

Same recipe as KreoSight / KreoDerma v1, masked from the start ([playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md)).

## Story
| Part | Real KreoENT screen |
|---|---|
| Intro | KreoHealth logo, the six agents, **KreoENT** lifts out, "Run your whole practice by voice." |
| 01 Front desk | New patient, mic, the receptionist says it once (name and number beeped), the form fills itself, "Registered". |
| 02 In the room | Record consultation, consent, recording; the app writes the record: advice, treatment priced, ear examination, audiometry (AC / BC), diagnosis. |
| 03 At the desk | Checkout: ENT consultation + ear wax removal, paid. |
| 04 WhatsApp | Bill on WhatsApp, messages, automations, a check-up recall campaign. |
| 05 On the phone | Incoming call, today's calls, call summary. |
| Close | "So your hands stay where they belong... with your patient." KreoENT by KreoHealth. |

## How the screens were made
- Public KreoENT build (kreohealth.com/kreoent) downloaded and served locally (`clients/Kreo/_apps/KreoENT-build`, port 5186, `serve.py`). Every API call is answered by `fixtures.py` with made-up data.
- Demo clinic "Aarogya ENT Clinic", Noida; Dr. Neha Kapoor and Dr. Arjun Mehta; fictional patients. **No otoscopy / endoscopy images shown.** The audiogram numbers are made up for the demo.
- Fixture shape for the ENT exam: `{right, left, weber, throat, history, plan}` with each ear holding strings plus `ac` / `bc` maps keyed "250"..."8000".

## Privacy
- Phone numbers blurred at capture; karaoke words with 4+ digits blurred.
- Front-desk line split in the CAST timeline: "Rohan Khanna" (1.14 s) and the ten digit words (3.83 s) replaced by a beep.
- No medical history in the fixtures; no client phone number on the end card.

## Checks done
- Export frames = duration x 30; loudness and peak in range (`tools/qc_export.py`).
- Transcript of the final export: none of Rohan / Khanna / the digit words in the dictation window (21.5-36.5 s).
- **By ear, please:** whisper wrote "Creo ENT" for "Kreo ENT" every time. Listen once to "Kreo ENT" at about 0:07 and at about 0:44.

## Voice
Nivaan (narrator) + Kanika (front desk), ElevenLabs v3. Reused 9 generic takes from KreoPhysio. New: q2, q6, q7, r1, 2 takes each; chosen q2_2, q6_2, q7_1, r1_1. The line says "ear, nose and throat clinics... Kreo ENT".

## Open items
- Names on screen (fictional) are readable. Say if you want them blurred.
- End card has no phone number; add Kreo's CTA number only with their OK.
- Otoscopy / endoscopy AI is in the app but not shown (no consented image).
- Product claims come only from the build's own screens; no outcome claims.

## Files
`Working files/`: `fixtures.py`, `cap.py`, `recap.sh`, `steps_*.json`, `privacy_mask.py`, `mask_vo.py`, `vo.py`, `pace.py`, `warp.py`, `stage/opening.html`, `render.py`, `bed_v2.py`, `tl2.py`, `state_v2.json`, `out/vo_mask.json`.
