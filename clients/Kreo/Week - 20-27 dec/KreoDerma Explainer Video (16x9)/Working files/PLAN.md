# KreoDerma explainer (16:9), plan v1 (18 Dec 2026): BUILT as v1 (see ../KreoDerma explainer v1 - notes.md). Owner said "create"; cap Rs 15 used, spent Rs 8.12; no skin photos, no CTA number

Same recipe as KreoDental v5, KreoPMS v2 and KreoPhysio v2: no AI footage. KreoHealth logo intro, then **real KreoDerma screens** (the public build at kreohealth.com/kreoderma/, which exists and is titled "KreoDerma — Practice Management") animated in the HTML stage, voiced, assembled in a **new** CAST Reel Lab project. Follow [playbook/html-stage-videos.md](../../../../playbook/html-stage-videos.md) and, from the first capture, [playbook/pii-in-product-videos.md](../../../../playbook/pii-in-product-videos.md).

## Privacy is built in from day one (YouTube removed the unmasked KreoDental)
- Fixtures use obviously fake numbers; `privacy_mask.py` blurs every phone/email in the capture; stage text with digits is blurred.
- **No spoken name or number** in the narration; if the dictation demo needs a name or number it is beeped (`mask_vo.py`) and proven by transcript.
- **Skin photos are the new risk:** a close-up of a person's skin or face is medical imagery. No real or AI-made patient photo. Dermoscopy and the lesion map are shown with the product's own empty/illustrative state or a clearly generic diagram, or the photo area is blurred. Needs your OK on which.
- The `tools/qc_export.py` check (frames, loudness, transcript) runs before delivery.

## Where the screens come from
- The public build, downloaded and served locally (`_apps/KreoDerma-build`, port 5184); every API call answered with demo data (`fixtures.py`), all other hosts blocked. Nothing live is touched. No repo access to KreoDerma from this machine (same as PMS).
- Demo clinic "Aarogya Skin Clinic", Noida, fictional doctors and patients (as in the other three).
- Features shown are the ones found in the build itself: skin type, **Skin & lesion map**, **Dermoscopy AI** (reading and decision support), voice input for notes, prescription (preview, WhatsApp), laser session and procedures, consent form, Voice Agent and campaigns, WhatsApp. I will confirm each on screen before it goes in the film.

## Story (about 85 s, like the others)
| Time | Part | Real screen | Narration (idea) |
|---|---|---|---|
| 0:00-0:15 | Intro | KreoHealth logo → the agents → **KreoDerma** lifts out | "At KreoHealth we build AI that acts. One of them was made for skin clinics. KreoDerma." |
| 0:15-0:40 | 01 New patient by voice | New patient → mic → the front desk says details once → form fills | "A new patient walks in. Your front desk says it once, and the form fills itself." (name and number beeped) |
| 0:40-0:55 | 02 Consultation | Skin type, complaint (acne review), lesion map chips, notes by voice | "In the room the doctor speaks, and KreoDerma writes the record." |
| 0:55-1:05 | 03 Dermoscopy AI | The reading panel and suggestions (image area blurred / generic) | "Dermoscopy AI reads the image and helps the decision. The doctor decides." |
| 1:05-1:15 | 04 Prescription and bill | Prescription preview → WhatsApp → bill | "Prescription and bill go to the patient's WhatsApp." |
| 1:15-1:25 | 05 Voice Agent + close | Calls answered, booked; end card KreoDerma by KreoHealth | "And a voice agent answers the phone. KreoDerma." |

Claims only from the build's own text; no "best", no guarantees, no results claims for treatments (skin outcome claims are risky).

## Voice and sound
Narrator Nivaan (as Dental), receptionist Kanika; ElevenLabs v3, tags of a few words, 2 takes per new line, each transcribed. Reuse the Dental/Physio takes that fit (same pacing rule: one speed for every line). Music 0.35, no tap/pop sfx, Prometrix colour "P" overlay.

## Cost
Voice only, about ₹5-8 (Physio was ₹7.24). **Budget cap for you to set: suggest ₹15.** No video generation, no images.

## Order of work (after "go")
1. Opening sample (intro + parts 01-02, about 40 s) → your OK. 2. Full film. 3. QC. 4. Cover, notes, caption, Videos library.

## Open items (need your answer)
- Which skin imagery is allowed (blurred / generic / none).
- End card: Kreo's CTA number 90135 43543 appears in Kreo's own film; shown or not? (None shown in the other three.)
- Is KreoDerma the agent you want next? Alternatives: KreoENT, KreoSight (their public builds also exist: /ent/, /sight/ both respond).
- Logo for KreoDerma: from the build's own assets.
