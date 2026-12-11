# KreoDental explainer (16:9), plan v1 (10 Dec 2026)

Made the VIDYA way: no AI footage. KreoHealth logo intro, then **real KreoDental screens** animated in an HTML stage (camera moves, taps, rings, voice chips), rendered frame by frame, voiced, and assembled in CAST.

## Where the screens come from
- **KreoDental's real frontend** (`C:\Users\Admin\Desktop\Kreo\KreoDental-agent`, cloned from KREOhealth on GitHub, latest commit 9 Dec), running locally on 127.0.0.1:5181.
- Every API call is answered with **demo data** (`fixtures.py`): a fictional clinic ("Aarogya Dental Studio", Noida), fictional doctors (Dr. Neha Kapoor, Dr. Arjun Mehta), front desk (Pooja Rawat) and 12 fictional patients.
- **Nothing live is touched.** All requests to kreohealth.com or any other host are blocked, and nothing reaches Kreo's real backend or the shared patient database.
- The developer-only "Dev: viewing as" switcher and the devtools badge are hidden in captures.
- Features shown are the ones in KreoDental's own `docs/FEATURES.md`.

## Story
| # | Part | Real screen | Narration (idea) |
|---|---|---|---|
| 0 | **Intro** | KreoHealth logo builds; the four Kreo agents (Dental, Derma, Physio, PMS) narrow to KreoDental | "At KreoHealth, we build AI that doesn't just think… it acts. One of them was made just for dentists. KreoDental. Run your whole practice… by voice." |
| 1 | Front desk | New patient → mic → the receptionist's dictation fills the form ("Form filled from voice") | "A new patient walks in. Your front desk just says it… once." + the receptionist's own words. "And the whole form fills itself." |
| 2 | Consultation | Record consultation → consent → recording → notes, diagnosis, teeth 36/37 charted, treatment discussed with prices | "In the chair, the doctor simply talks… and KreoDental writes the record." |
| 3 | X-ray & AI | Upload a film → five-stage AI reading → findings → Accept turns one into a plan line | (full film) |
| 4 | Prescription by voice | "Augmentin 625 twice daily for five days" fills real drugs; allergy guard; the printed A4 sheet | (full film) |
| 5 | Billing | One invoice per visit, cash/UPI, credit | (full film) |
| 6 | WhatsApp | Prescription and bill go to the patient's WhatsApp | (full film) |
| 7 | Voice Agent | Calls answered and booked by phone | (full film) |
| 8 | Today board + Reports | The day at a glance, 7 reports | (full film) |
| 9 | Close | Wall of screens → "Run your practice by voice." → Ask for a 2-minute demo · 90135 43543 · kreohealth.com | |

**Opening sample first:** parts 0–2, about 45 s. The full film (about 2:30) comes after your OK.

## Voice and sound
- Narrator: ElevenLabs v3 **Nivaan** (the VIDYA voice), stability 0 with short tags.
- Receptionist's dictation: **Kanika** (a second voice, so it sounds like the front desk speaking).
- Every take is transcribed word for word.
- Sound: a soft code-made bed with taps, whooshes and ticks on the cues. ElevenLabs Music only with your OK, as on VIDYA.

## Cost
Voice only, a few rupees. No video generation.

## Open items
- KreoDental vs "Kreo PMS" naming on the end card. Their own film says "Kreo PMS … Rs 1,999 per doctor/month".
- Phone 90135 43543 and "2-minute demo" are taken from that film.
- The logo is the redrawn KreoHealth logo (no original file yet).
