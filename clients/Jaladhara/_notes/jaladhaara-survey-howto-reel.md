<!-- Jaladhaara 'Survey Booking App — Download & Register' how-to reel (2026-12-01): 9 screenshots, same stage/voice as the Expert reel, project 143a8a17, phone number blurred, bookings-open-15-Dec notice -->

Made 2026-12-01 when the user asked for "same reel" as [jaladhaara-expert-howto-reel](../../../clients/Jaladhara/_notes/jaladhaara-expert-howto-reel.md) for the customer app. The 9 screenshots were in `Downloads\Jaladhara\`, named by WhatsApp time, not numbered.

**Result:**
- Project `143a8a17-fb50-459a-8327-0c8d3bb20235`, 48.9 s, 1468 frames, −14.0 LUFS.
- Voice cost about ₹9 (18 Nivaan v3 takes).
- Files in `CLIENT\Jaladhara\Week - 29 nov - 5 dec\Reel - Survey Booking App, Download & Register\`.

**The flow** (a 4-step bar):
1. Play Store, Install → Open.
2. The app's location prompt → Android's prompt, then the mobile login ("Get Verification Code").
3. The profile.
4. The agreement (with a drawn tick).

Then the home screen, ringing Agriculture, Household, Commercial and Industrial as each is named. The last two shots are identical.

**Privacy and claims:**
- The profile shot showed a real-looking number (+91 9643…); its digits were blurred in `src/w6m.jpeg`.
- The app's notice says bookings open 15 Dec 2026, so the VO says "15 December se shuru" and the end card carries a chip.
- Gemini assumed the year was 2024 and called that "two years away"; ignore that kind of date confusion.

**Method:**
- `scratchpad/jalasurvey/` is a copy of `jalaexp`, with `stage/survey.html` generalized: `D.TEXT` for the hook/close/CTA/end-card text, `D.STEPS` for the dot count, `D.TICKS` for checkbox ticks, `D.STEP_ON`.
- Copying `jalaexp/stage/img/*` overwrote this app's logo crops; they were re-cut.
- The CAST backend wasn't running at the session start and had to be started with `nohup venv/Scripts/python.exe main.py`.

**Open:** no search or OTP screenshots.

**English version (2026-12-08):** the user asked for the same reel in English, changing only the voice and the on-screen text, with no Gemini or video generation.
- Its own project `e1945c0d-dcc6-43c7-bf82-a7ec3237746c`, 48.7 s, Nivaan speaking English (`language_code` "en", जलधारा still in Devanagari, heard as "Jaldhara"). Voice ₹11.58 for 21 takes.
- Files: `(English) v1.mp4` and `Reel notes - ENGLISH version.txt` in the same client folder. The cover is shared, since its text was already English.
- Working files are now durable. The Hinglish ones were copied to `Working files\` and the English ones are in `Working files (English)\`.
- Method changes:
  - `timeline.py` derives every start from the take lengths plus the Hinglish gaps;
  - `pick.py` snaps a word that follows a pause to the nearest speech onset, because ElevenLabs alignment drifts after `[short pause]`/`…` (here "Agriculture" was 0.4 s late);
  - `trim.py` cuts dead silence (one take had a 2.4 s gap after "name…");
  - `#sub` got `text-wrap:balance` to avoid one-word second lines.

**Malayalam version (2026-12-08):** project `b4836a58-a194-4fd5-bc39-ce19a4790195`, 49.7 s, voice Ajay (`yK5OyHRDkLof80lsqkUP`, eleven_v3, "ml"). Voice ₹14.96 for 22 takes.
- Files: `(Malayalam) v1.mp4`, `Reel notes - MALAYALAM version.txt` and `Working files (Malayalam)\`.
- It follows the Expert ML convention: subtitles and close/CTA in Malayalam (Noto Serif Malayalam fallback, `.serif` too), with step titles, hook and end card left in English. I offered to translate those for free.
- Takes were checked with Sarvam STT (see [offline-transcribe-tool](../../../playbook/offline-transcribe-tool.md)). Ajay garbled "step by step", so the phrase was dropped. The Malayalam subtitles are longer, so the profile/agree subtitles are split at എന്നിട്ട്.

**Tamil version (2026-12-08):** project `224345c2-3e08-4036-b79b-7cf13559ea44`, 48.2 s, ₹15.32 (18 takes plus 4 auditions).
- Voice: library voice **Muthu** (`gJvkwI7wGFW2czmyfJhp`, "Narrative, Calm and Informal", the most-used Tamil voice), eleven_v3 with "ta".
- Auditions on the hook: Muthu, Prashant V (`yIFUVClxedWzoMYhk15k`) and Samarth (`0Xr3l2lRTBCHqKRYOVtZ`) were clean, with Samarth more formal. Maneesh (`pTM0m0egrCpo5i9b1gpo`) said "survive". All said ஜலதாரா right. The auditions are kept in `out\vo\aud_*.mp3`.
- Script in spoken Tamil ("search பண்ணுங்க", "அப்புறம்"); fonts fall back to Noto Serif Tamil. Files: `(Tamil) v1.mp4`, `Reel notes - TAMIL version.txt`, `Working files (Tamil)\`.
- Tamil runs wide on screen:
  - the home subtitle was split again at இனிமே;
  - the CTA was rewrapped as "இன்னைக்கே download<br>பண்ணுங்க — Jaladhaara." (at three lines the brand fell off the frame);
  - `pick.py` got an OVERRIDES table, because ElevenLabs gave அப்புறம் 0.13 s and put 'Complete' 0.33 s early.

**Telugu version (2026-12-08):** project `ccd20dd7-70f2-4ee4-9064-e879ab8c252a`, 49.3 s, ₹17.54 (24 takes plus 4 auditions).
- Voice: library voice **Dhruva S** (`RmsECPYd2k7yLIMTl1cR`, eleven_v3, "te"). Maddy (`byBvnAtc0165IHbm4c7a`), Srinu (`ge94MQm6fYaUCnxz1us6`) and Sai Datta (`g2tKE8zoQNVS5flc4PQY`) clipped the brand to "జలధార్" (Jaladhaar).
- **Brand spelling lesson:** with జలధార (short final a), even Dhruva clipped it in connected speech. Writing **జలధారా** (long final vowel, as in Hindi जलधारा) made every take say it in full. Try this in other Dravidian scripts if a voice clips the name.
- Fonts fall back to Noto Serif Telugu; the CTA fits on two lines.
- `pick.py` override: ElevenLabs put 'verification' 0.85 s early (inside the previous phrase).
- Files: `(Telugu) v1.mp4`, `Reel notes - TELUGU version.txt`, `Working files (Telugu)\`.


**Kannada version (2026-12-08):** project `ee3b9fc9-74e0-409b-a213-ebd578abdf3a`, 52.5 s, ₹14.20 (18 takes plus 4 auditions).
- Voice: library voice **Kumaran** (`skuB5EKxDUgzOfSsFjqK`, eleven_v3, "kn"). Ishvak (`LHMvGhXWZPfzCiDpiEc1`), Subbanna (`hk5MOeftFsp844OxemT5`) and Srivatsa (`K9wMnqOxfnDmtKBIH8oT`) were also word-perfect in the auditions.
- The brand was written **ಜಲಧಾರಾ** (long vowel) from the start, per the Telugu lesson, and no take clipped it.
- Sarvam's whole-line transcripts dropped the short opening "ಅಷ್ಟೇ!" of the home line. Transcribing the first 1.6 s alone showed it is there, so check a missing short word before re-recording.
- `pick.py` overrides: the onset snap put "industrial" on a 60 ms dip inside the word, and "ಯಾವುದಾದರೂ" onto that same onset. Splitting the take and transcribing each part settled it. Also "open" was moved to its speech run.
- Fonts fall back to Noto Serif Kannada; the CTA fits on two lines. Files: `(Kannada) v1.mp4`, `Reel notes - KANNADA version.txt`, `Working files (Kannada)\`.

**Marathi version (2026-12-08):** project `728b9e4d-315c-4035-b12f-a6343674abf5`, 48.4 s, ₹13.82 (20 takes plus 4 auditions).
- Voice: library voice **Swapnil J** (`sY45IbgHsqwL3lqU9fLk`, "Marathi Podcast Host", eleven_v3, "mr"). Vinayak (`rXW8MF4nX2gHMvBmCDnr`), Raghav (`1CmdrvPq0GFHIvBb1M4Z`) and Shrey (`C9v09R5AIM6tOX6Fn06I`) were also word-perfect. Marathi has a deep library: about 30 male voices, Sharad (`8fqGzH80bdkm2UseeV9f`) the most used.
- जलधारा (Devanagari, as in Hindi) was said in full by every voice. The fonts fall back to Noto Serif Devanagari.
- Every voice's pitch fell at the end of the hook question, so "का?" was added to make it a question in words.
- One CTA take garbled "download" and one dropped the "च" of आजच, so two more takes were recorded.
- A full-mix STT heard करूया as "कर लिया". The take and a 2 s slice of the mix both said करूया: long-context noise, not a real fault.
- No `pick.py` overrides were needed. Files: `(Marathi) v1.mp4`, `Reel notes - MARATHI version.txt`, `Working files (Marathi)\`.
