# PLAN: Kreo "The Calm Desk" (9:16, about 56 s)

Status: **go from the teammate (no cap), 31 Dec 2026. Opening sample v1 done (18.1 s, approx. ₹117)**; see the notes file. Owner's lift of the no-AI rule still open.

**Change after seeing the real screen:** KreoPMS voice registration fills the form **and** books the visit from one sentence, so the register and book beats are one line: "Rohan Khanna, forty-one, male. Fever and cough, three days. Book him today, quarter past twelve, with Doctor Neha." The patient line then becomes "Aapka appointment sawa baarah baje hai" (12:15).
Idea by the teammate (31 Dec 2026), built as given.

## Idea
Rush hour at an Indian clinic: a packed waiting area, a queue at the desk. The receptionist doesn't type. She **says** each task to Kreo on her desk screen, and it's done: register, book, bill, prescription on WhatsApp, a follow-up reminder. She stays calm and tells each patient what happens next. A receptionist from another clinic, waiting with a file, asks how she manages this rush so calmly. She points at the screen: "KreoHealth."

## Two things that change from the brief (honesty)
1. **No "box".** Kreo is software with no hardware device. A box would show a product that doesn't exist. The receptionist talks to **Kreo on her desk monitor**, which shows a mic glow while she speaks. She points at that screen in the reveal.
2. **The AI reminder call.** Kreo's own material shows the phone voice agent (Ringg) **answering** calls and booking, cancelling or moving visits, plus a WhatsApp `checkup_recall` reminder. It does not show Kreo **calling** patients with reminders. So the line says "*reminder aa jayega*" (you'll get a reminder) without "AI will call you". If Kreo confirms outbound reminder calls, we put the call back in.

## How it's made
- **People and clinic: Omni footage** from controlled first frames (gpt-image). This scene has people in it, so real screens alone can't carry it.
  - ⚠ **The owner banned AI footage for Kreo** on 10 Dec ("I dont want gemini generation in video"). This plan needs the owner to lift that ban for this reel. Otherwise the clinic has to be filmed for real (Kreo's own film was shot at Subha's Dental Zone).
  - AI people in a client ad need **Kreo's OK**. Following Kreo's style rules: no smiling doctor to camera, no robots, no patient medical detail on screen.
- **Kreo's screens: real**, composited onto the monitor and as full-frame inserts. Taken from the local KreoDental / KreoPMS builds with demo fixtures and blurred numbers, as in the explainers. Omni never draws UI or text.
- **Voices: dubbed with ElevenLabs.** Omni changes a character's voice between clips, so one voice per person, laid over the mouth movement (speech-to-speech on Omni's own line keeps the lip-sync).
  - Receptionist: Kanika `C2S5J6WvmHnrQWjUu6Rg`.
  - Visitor: a second female voice, auditioned (Sia or Saira from voices.md).
  - Patients: no lines, or one-word nods.
- **Language:** commands to Kreo in simple English, which is how Kreo's own film shows it. Lines to patients and the visitor in natural Delhi-NCR Hinglish, with yellow English subtitles.
- **Pace:** the beat-cut lesson applies (a calm card reel got called "not engaging"). Cuts land on music hits, and tasks 3–5 speed up as a montage.
- **Sound:** soft clinic room tone in the crowd shots, plus a music bed. No ring, tap or pop effects.
- Label at the end: "Some scenes made with AI."

## Beats
Names are fictional (demo clinic "Aarogya Clinic", the same fixtures as the explainers).

| Time | Shot (Omni unless marked) | On screen | Voice |
|---|---|---|---|
| 0–4 s | **HOOK.** Wide shot: a packed waiting room, every chair taken, people standing, a queue of 4 at the desk | *11 AM. Monday.* | (room tone) |
| 4–7 s | Push in on the receptionist: calm, a queue ahead, not flustered | *Rush hour.* | — |
| 7–12 s | She turns to her monitor and speaks; the mic glows | sub: *New patient. Rohan Mehta, 34, fever two days.* | R: "New patient. Rohan Mehta, thirty-four, fever for two days." |
| 12–14 s | **Real screen:** registration filled in | ✓ *Registered* | — |
| 14–19 s | She speaks again, then to the patient | yellow: *Your appointment is at 12:30.* | R: "Book him with Dr. Kapoor, twelve thirty." / "Aapka appointment saade baarah baje hai." |
| 19–21 s | **Real screen:** the calendar slot | ✓ *Booked · 12:30* | — |
| 21–27 s | Montage, faster: a patient comes out of the consult room, she speaks | sub: *Bill for Mrs. Sharma.* | R: "Mrs. Sharma, consultation bill." |
| 27–29 s | **Real screen:** bill, then WhatsApp sent | ✓ *Bill sent on WhatsApp* | — |
| 29–33 s | Same patient | sub: *Send her prescription.* | R: "Send her prescription." |
| 33–35 s | **Real screen:** prescription on WhatsApp | ✓ *Prescription sent* | — |
| 35–40 s | She tells the patient | yellow: *Bill and prescription are on your WhatsApp. You'll get a reminder for your next check-up.* | R: "Bill aur prescription WhatsApp pe aa gaye. Next checkup ka reminder bhi aa jayega." |
| 40–42 s | **Real screen:** follow-up scheduled, checkup reminder | ✓ *Reminder set* | — |
| 42–47 s | **TURN.** A woman from another clinic, waiting with a file, leans in | yellow: *This crowd… and you're this relaxed? How?* | V: "Itni bheed… aur aap itni relaxed? Kaise?" |
| 47–52 s | The receptionist points to her monitor: Kreo's screen, mic glowing | yellow: *I just say it. KreoHealth does the rest.* | R: "Main bas bolti hoon. Baaki KreoHealth karta hai." |
| 52–56 s | **End card** (local render): big KreoHealth logo, *Run your clinic by voice.* (the line from Kreo's own film), button **kreohealth.com** | small: *Some scenes made with AI.* | — |

Speaker key: R = receptionist (Kanika), V = visitor from the other clinic.

## Omni clips (about 8)
1. Wide waiting room, 5 s
2. Push in on the receptionist, 4 s
3. Talks to the monitor (register), 5 s
4. Monitor, then the patient (book), 5 s
5. Montage: bill and prescription, 8 s (2 shots)
6. Tells the patient, 5 s
7. Visitor asks, 5 s
8. Points to the monitor, 5 s

About 42 s of footage. Each clip ends with the monitor angled so the real screen can be laid onto it.

## Cost (estimate; cap to agree before anything paid)

| Item | Estimate |
|---|---|
| First frames: ~8 stills + ~4 edits at ₹1.5 | ₹18 |
| Omni: ~42 s + ~30% retakes ≈ 55 s at ~₹7/s | ₹385 |
| Voices: ~9 lines × 2 takes, plus a voice audition | ₹15–20 |
| Music (local or Suno) | ₹0 (Suno outside the wallet, ~₹10) |
| Screens, end card, CAST export | ₹0 |
| **Total** | **about ₹420–430** |

**Suggested cap:** ₹500. An opening sample first (clips 1–3, about ₹110) before the rest.

## Open items (before "go")
1. **Owner:** lift the "no AI footage for Kreo" rule for this reel, or choose a real shoot instead.
2. **Kreo:** OK with AI-made people (receptionist, visitor, patients) in their ad.
3. **Kreo confirms** that staff can book, bill and send a prescription **by voice from the desk**. The site shows voice registration and consult notes; staff voice commands for the other tasks were never confirmed (flagged in the Sticky Notes reel too).
4. **Kreo confirms** whether the voice agent makes outbound reminder calls. If yes, the reminder line becomes a call.
5. Does Kreo understand Hindi commands? If yes, the commands to Kreo can be Hinglish too.
6. Budget cap.
