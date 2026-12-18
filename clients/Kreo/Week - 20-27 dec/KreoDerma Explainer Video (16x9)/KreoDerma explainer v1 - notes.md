# KreoDerma explainer (16:9): v1 (18 Dec 2026)

**File:** `KreoDerma explainer v1 (86s).mp4`, 1920x1080, 30 fps, 86.03 s, 2,581 frames (exact). Loudness -14.2 LUFS, true peak -1.2 dBFS. Prometrix colour "P" bottom right; music bed at 0.35; no AI footage.
**CAST project (new):** Reel Lab `864efb23-db7d-4f83-ab22-314632fba84a` ("KreoDerma explainer (16:9) v1 - numbers masked").
**Cost: Rs 8.12** (voice only: 10 ElevenLabs v3 takes, cap was Rs 15). Nothing else is paid.

Same recipe as KreoDental v5, KreoPMS v2 and KreoPhysio v2, built with the privacy rules from the start ([playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md)).

## Story
| Time | Part | Real KreoDerma screen |
|---|---|---|
| 0:00-0:15 | Intro | KreoHealth logo, the six agents, **KreoDerma** lifts out, "Run your whole practice by voice." |
| 0:15-0:41 | 01 Front desk | New patient, mic, the receptionist says it once (name and number beeped), the form fills itself, "Registered". |
| 0:41-0:55 | 02 In the room | Record consultation, consent, recording, the app writes the record. Advice for the patient, treatment discussed with its price, notes and diagnosis. The skin & lesion map (a generic body diagram) is on screen. |
| 0:55-1:00 | 03 At the desk | Checkout: consultation + chemical peel, UPI, paid. |
| 1:00-1:11 | 04 WhatsApp | Bill sent on WhatsApp, messages, automations, a check-up campaign. |
| 1:11-1:18 | 05 On the phone | Incoming call, today's calls, call summary. |
| 1:18-1:26 | Close | "So your hands stay where they belong... with your patient." KreoDerma by KreoHealth. |

## How the screens were made
- The public KreoDerma build (kreohealth.com/kreoderma, title "KreoDerma - Practice Management"), downloaded and served locally (`clients/Kreo/_apps/KreoDerma-build`, port 5184). No sign-in, no live data: every API call is answered by `fixtures.py` with made-up data; every other host is blocked.
- Demo clinic "Aarogya Skin & Hair Clinic", Noida; Dr. Neha Kapoor and Dr. Arjun Mehta (dermatologists); fictional patients.
- Only features visible in the build are shown: skin & lesion map, consultation by voice, prescription advice, treatment plan, billing, WhatsApp, Voice Agent. **Not shown: Dermoscopy AI and skin photos** (no consented images; see open items).

## Privacy (what YouTube removed the Dental video for)
- Every phone number on screen is blurred in the capture (`privacy_mask.py` in `cap.py`); the karaoke transcript words with 4+ digits are blurred.
- The front-desk line is split in the CAST timeline: "Rohan Khanna" (1.15 s) and the ten digit words (4.33 s) are replaced by a 1 kHz beep. Margins about 0.08 s, never into a neighbouring word.
- Fixtures carry **no medical history**: the Physio/Dental fixtures' "Diabetes (type 2)" tag and "Metformin 500" line are removed (they read as a medical record).
- No client phone number is shown anywhere.

## Checks done
- Export frames = duration x 30; loudness and peak in range (`tools/qc_export.py`).
- Transcript of the final export: none of Rohan / Khanna / nine / eight / one / zero / five / seven / two in the dictation window (20.5-34.8 s). Outside the window "one of them", "Zero typing" are ordinary narration.
- 20-frame contact sheet: every number blurred.
- **By ear, please:** whisper wrote "Creo Dharma" for "KreoDerma" once in the final mix and "Creoderma" in every single take (5 of 5). Please listen to "Kreo Derma" in the intro (about 0:09) and at about 0:45 once.

## Voice
Nivaan (narrator) + Kanika (front desk), ElevenLabs v3. Reused 9 generic takes from KreoPhysio (n1, n3, n4, n5, n9, n10, n11, n12, n8_5). New: q2 (4 takes, the first two with a `[short pause]` tag ran too long, so the line was re-recorded with plain ellipses), q6, q7, r1 (Kanika), 2 takes each, every take transcribed.

## Open items
- **Dermoscopy AI** is a headline KreoDerma feature but needs a real, consented skin image. Left out.
- Names on screen (fictional) are readable, same as the other three. Say if you want them blurred too.
- End card has no phone number (90135 43543 is in Kreo's own film; add only with Kreo's OK).
- Product claims come only from the build's own screens; no outcome claims.

## Files
`Working files/`: `PLAN.md`, `fixtures.py`, `cap.py`, `recap.sh` (exact capture commands), `steps_*.json`, `privacy_mask.py`, `mask_vo.py`, `vo.py`, `pace.py`, `warp.py`, `stage/opening.html`, `render.py`, `bed_v2.py`, `tl2.py`, `state_v2.json`, `out/vo_mask.json`.
