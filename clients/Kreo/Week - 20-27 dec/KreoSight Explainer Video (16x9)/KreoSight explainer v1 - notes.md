# KreoSight explainer (16:9): v1 (21 Dec 2026)

**File:** `KreoSight explainer v1 (85s).mp4`, 1920x1080, 30 fps, 85.33 s, 2,560 frames (exact). Loudness -14.3 LUFS, true peak -1.2 dBFS. Prometrix colour "P" bottom right; music bed at 0.35; no AI footage.
**CAST project (new):** Reel Lab `cc0ca3b0-1f87-4852-80a5-c97a4a24d203` ("KreoSight explainer (16:9) v1 - numbers masked").
**Cost: Rs 6.98** (voice only: 8 ElevenLabs v3 takes, cap was Rs 15). Nothing else is paid.

Same recipe as KreoDerma v1 and the masked Dental / PMS / Physio versions ([playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md)).

## Story
| Part | Real KreoSight screen |
|---|---|
| Intro | KreoHealth logo, the six agents, **KreoSight** lifts out, "Run your whole practice by voice." |
| 01 Front desk | New patient, mic, the receptionist says it once (name and number beeped), the form fills itself, "Registered". |
| 02 In the room | Record consultation, consent, recording; the app writes the record: advice, spectacles priced, visual acuity, eye pressure, diagnosis. |
| 03 At the desk | Checkout: eye consultation + spectacles, UPI, paid. |
| 04 WhatsApp | Bill on WhatsApp, messages, automations, a check-up recall campaign. |
| 05 On the phone | Incoming call, today's calls, call summary. |
| Close | "So your hands stay where they belong... with your patient." KreoSight by KreoHealth. |

## How the screens were made
- Public KreoSight build (kreohealth.com/kreosight) downloaded and served locally (`clients/Kreo/_apps/KreoSight-build`, port 5185, `serve.py`). Every API call is answered by `fixtures.py` with made-up data.
- Demo clinic "Aarogya Eye Clinic", Noida; Dr. Neha Kapoor and Dr. Arjun Mehta; fictional patients. **No eye photos or imaging shown.**
- Eye exam fixture (visual acuity, IOP, refraction) follows the app's own shape; see the lessons in `_notes/kreosight-explainer-video.md`.

## Privacy
- Phone numbers on screen are blurred at capture (`privacy_mask.py`); karaoke words with 4+ digits blurred.
- Front-desk line split in the CAST timeline: "Rohan Khanna" (0.94 s) and the ten digit words (4.34 s) replaced by a beep.
- No medical history in the fixtures; no client phone number on the end card.

## Checks done
- Export frames = duration x 30; loudness and peak in range (`tools/qc_export.py`).
- Transcript of the final export: none of Rohan / Khanna / the digit words in the dictation window (20.9-34 s).
- 20-frame contact sheet checked.
- **By ear, please:** whisper wrote "CreoSight" / "Creosite" for "Kreo Sight" in every take. Listen once to "Kreo Sight" in the intro (about 0:06) and at about 0:42.

## Voice
Nivaan (narrator) + Kanika (front desk), ElevenLabs v3. Reused 9 generic takes from KreoPhysio. New: q2, q6, q7 (Nivaan) and r1 (Kanika), 2 takes each; chosen q2_2, q6_1, q7_2, r1_1.

## Open items
- Names on screen (fictional) are readable. Say if you want them blurred.
- End card has no phone number; add Kreo's CTA number only with their OK.
- Product claims come only from the build's own screens; no outcome claims.

## Files
`Working files/`: `fixtures.py`, `cap.py`, `recap.sh`, `steps_*.json`, `privacy_mask.py`, `mask_vo.py`, `vo.py`, `pace.py`, `warp.py`, `stage/opening.html`, `render.py`, `bed_v2.py`, `tl2.py`, `state_v2.json`, `out/vo_mask.json`.
