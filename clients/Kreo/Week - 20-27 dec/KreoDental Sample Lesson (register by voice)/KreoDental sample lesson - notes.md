# KreoDental sample lesson: register a patient by voice (brief of 22 Dec 2026)

Files: `kreo-sample-take1.mp4` (raw recording, 92 s, 1920x1080, 30 fps, speech only), `Kreo sample lesson - with voice-over.mp4` (lesson: names blurred, narrator added).

## Answers to the brief's questions (take 1, live demo `kreohealth.com/kreodental-ux/dashboard`)
1. Did every step happen as written? Yes, all 10 steps. Extra: a Welcome pop-up appears on every fresh browser; I clicked "Don't show again" (owner approved). Without that, the "Getting started" guide jumps to Settings ~15 s after load.
2. "Working..." lasted 3.2 s (2.7-3.2 s in dry runs).
3. Name "Priya Sharma", age 42, sex Female were right. Phone saved as 1234567845 (shown "12345678-45" in the transcript line, and "1234567845" in the field and search).

## How it was made
- Playwright + Chrome, fake microphone fed with an ElevenLabs voice (Kanika) saying the step-3 line. NOT a real person on a real mic.
- Orange ring = injected cursor overlay (Playwright video has no cursor).
- Narrator: ElevenLabs v3 Nivaan, one take per line, transcribed OK. Voice cost about Rs 8.8 (cap 15). "Kreo" is heard as "Krio" by Whisper only.
- Blur on the other patients' names (Today list). Final audio about -15 LUFS, peak -1.3 dBFS.

## Open items
- Priya Sharma (P-68) is now registered on the shared demo account. A Doctor login cannot delete her: an admin must use Patients > row menu > Delete patient before a second take.
- Voice-over line 2 was shortened ("The form opens. Click the microphone. When it says Listening, say the details.") so it ends before the speech starts.
- Brief asks for a real person's voice and mic: replace the step-3 audio if the team wants that.
