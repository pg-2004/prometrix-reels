# KreoDental sample lesson: register a patient by voice (brief of 22 Dec 2026)

Files: `kreo-sample-take1.mp4` (raw recording, 92 s, 1920x1080, 30 fps, speech only), `Kreo sample lesson - with voice-over.mp4` (lesson: names blurred, narrator added).

## Answers to the brief's questions (final take, live demo `kreohealth.com/kreodental-ux/dashboard`)
1. Did every step happen as written? Yes, all 10. Extra: a Welcome pop-up appears on every fresh browser; I clicked "Don't show again" (owner approved). Without that, the "Getting started" guide jumps to Settings ~15 s after load.
2. "Working..." lasted 3.7 s in the final take (3.2 s and 5.5 s in other runs).
3. Kreo wrote name "Anita Verma", age 42, sex Female and phone 1234567891 correctly (transcript line shows the phone as "12345678-91" style grouping in an earlier run).

## Test patients created on the shared demo account (a Doctor login cannot delete them; an admin must)
- Priya Sharma (P-68), from the first take (cursor ring was offset, take discarded).
- Anita Verma, from the final take. The brief's Priya Sharma could not be used again: the app refuses a second patient with the same name and phone ("already registered... Nothing was saved").

## How it was made
- Playwright + Chrome, fake microphone fed with an ElevenLabs voice (Kanika) saying the step-3 line. NOT a real person on a real mic.
- Orange ring = injected cursor overlay (Playwright video has no cursor). The app runs at CSS zoom 0.9 on <html>, so the ring position must be divided by the zoom, else it is drawn ~10 % short of the real pointer (fixed in record.py).
- Narrator: ElevenLabs v3 Nivaan, one take per line, transcribed OK. Voice cost about Rs 8.8 (cap 15). "Kreo" is heard as "Krio" by Whisper only.
- Blur on the other patients' names (Today list). Final audio about -15 LUFS, peak -1.3 dBFS.

## Open items
- Two test patients now exist on the shared demo account (see above). Admin: Patients > row menu > Delete patient.
- Voice-over line 2 was shortened ("The form opens. Click the microphone. When it says Listening, say the details.") so it ends before the speech starts.
- Brief asks for a real person's voice and mic: replace the step-3 audio if the team wants that.
