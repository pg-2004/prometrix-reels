# KreoDental: hook reel 1, "Gloves on." (10 Dec 2026)

**File:** `KreoDental hook 1 - Gloves on (19s).mp4`. 9:16, 1080×1920, 19.33 s (580 frames), −14.2 LUFS, peak −1.0 dBTP. Cover: `cover.jpg`.
**CAST project:** 6c6b1854-d56d-4b97-8b73-d76fb7b3abef (Reel Lab, Editor tab). Every text, the logo and the button are editor items.
**Plan for the whole series:** `Working files\PLAN.md`.

## What's on screen when
| Time | Picture | Voice (George) | Text |
|---|---|---|---|
| 0–3.5 s | Gloved hands with mirror and probe over the tray; they freeze | "Gloves on. Patient in the chair." | Gloves on. |
| 3.5–7.2 s | The glove comes off and drops; the bare hand starts typing | "And you still have to stop… and type?" | And you still have to type? |
| 7.2–11.8 s | Front-desk typing → doctor typing → prescription pad → bill printing (slow push-ins) | "Registration. Case notes. Prescriptions. Bills." | one word per cut |
| 11.8–14.8 s | Paper card, turquoise sound wave moving with the voice | "What if… you just said it?" | What if you just said it? |
| 14.8–19.3 s | End card: KreoHealth logo, KreoDental, line, button, phone | "KreoDental. Run your practice by voice." | Run your practice by voice. · [Ask for a 2-minute demo] · Call 90135 43543 · kreohealth.com |

KreoHealth logo top-right from 0 to 14.8 s. No faces, no patients, no readable patient data.

## Post caption (suggested)
Gloves on, patient in the chair, and the clinic still runs on typing. 🦷
What if you just said it? KreoDental runs your practice by voice.
Ask for a 2-minute demo: 90135 43543
#DentalClinic #Dentist #DentalPractice #ClinicManagement #HealthcareAI #KreoHealth #KreoDental

## How it was made
- Six pictures (gpt-image). Two Omni 1.2 clips (shots 1–2; shot 2 keeps Omni's own keyboard sound).
- Four stills joined into one clip with push-ins, and the sound-wave card drawn from the voice's loudness (`make.py`).
- Voice: ElevenLabs v3 "George" (the earlier Kreo reel's voice). Takes l1_1, l2_1, l3_2, l4_1, l5_1, all transcribed word for word.
- Sound: a code-made bed (ticking tension, then a warm chord from "What if", a chime on the end card).
  - ElevenLabs sound effects: steel clink, desk phone, pen, receipt printer, swell (`sfx/`).
  - The typing is Omni's own from shot 2.
- Rebuild: `python tl.py save` then `python tl.py render <name>`.

## Cost: ₹68.28
- 6 pictures: ₹9.
- Omni 8 s: ₹56.
- Voice (10 takes): ₹3.28.
- Not billed in Prometrix: ElevenLabs sound effects.

## Open items (check before posting)
- **KreoDental vs Kreo PMS:** Kreo's own film (same clinic workflow) ends on "Kreo PMS … from Rs 1,999 per doctor/month". The reel says KreoDental and gives no price.
- **Phone 90135 43543** is taken from that film. Confirm it's the right number for KreoDental leads.
- **"Run your practice by voice"** and the voice-first promise: their film shows registration, notes and prescriptions by voice. Confirm these are live in KreoDental.
- **Logo:** the redrawn KreoHealth logo from the earlier reel. Swap in the original file if Kreo sends one.
- **Not seen:** the KreoDental dashboard itself. Claude in Chrome wasn't connected in this session. Reels 2–5 show the real screens, so they need a demo clinic with made-up patients.
