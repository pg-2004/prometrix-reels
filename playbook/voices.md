# Voices: the registry

**The same voice in the next reel comes from the voice ID, not from old audio files.**

An ElevenLabs voice is an ID. Call `text-to-speech/<ID>` with the same model (`eleven_v3`), the same short style tag and the same language, and you get the same voice, on any machine, for anyone with CAST's `.env`. Both of us use the same ElevenLabs key, so we share:
- the cloned voices, such as Dr Pradhan's;
- the stock voices;
- the library voices.

Old takes are only needed to **reuse an exact recording** that was already approved. Those takes are also uploaded in each reel's CAST project as audio assets.

How to call a voice:
- **Stock voices and workspace clones** work in the CAST editor's voiceover.
- **Library voices** (most of the Indian ones below) work only through the direct ElevenLabs API: copy a reel's `vo.py`, whose `VOICES` dict holds the IDs.
- **Sarvam voices** are speaker names, not IDs (`bulbul:v3`). Sarvam TTS has no Prometrix billing row, so it isn't billed.

When you pick a new voice for a client, **add it here** and in the client's note.

## By client: the voices to keep using

| Client | Role | Voice | ID | Model / settings | Note |
|---|---|---|---|---|---|
| Dr Pradhan | Dr Pradhan himself | **Pradhan** (his clone) | `DWhzI4BxthACocpV8wdY` | v3, style "calm, warm, reassuring"; speech-to-speech `eleven_multilingual_sts_v2` for lip-sync | he must approve every word |
| Dr Pradhan | worried father / older man | **Danish Khan – Calm** (library) | `xZp4zaaBzoWhWxxrcAij` | v3, Hindi | Bill was rejected for this role; The First Visit used it by speech-to-speech over Omni's lip-synced clip |
| Dr Pradhan | son, about 32 (Hindi) | **Nivaan A** (library) | `UksqaCE9jifDW7sC50OM` | speech-to-speech over Omni's clip | The First Visit, 18 Dec |
| Dr Pradhan | wife, about 58 (Hindi) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | speech-to-speech over Omni's clip | Prostate Or Cancer, 24 Dec; the husband was Danish Khan – Calm |
| Dr Pradhan | grave Hindi narrator | **Bill** (stock) | `pqHfZKP75CvOlQylNhV4` | v3, style "slow, deep, emotional storyteller" | The Drawer v4 |
| TCT | narrator (Indian English) | **Vanishree** (library) | `TmPeb2hSxdVrThJLywkg` | v3, en | owner's pick over Alisha |
| TCT | **Dr. Neeraj** (TCT's doctor, Hindi narrator) | **his own clone** "Dr. Neeraj" | `KdfEN0xgjjcg8qq0f1dq` | v3, "hi", stability 0.5, no tag | Inki Aankhon Se Dekhiye, 29 Dec (teammate's pick); 10/10 takes word for word. **He must approve every word.** A second clone "TCT-DoctorNeerajManchanda" `cW9lFlPuxreLcimMqEFr` also exists |
| TCT | Blinky (mascot) | **Teddy** (library) | `XjGYkUkzth8BPs29fmcV` | v3; dub over Omni's mouth, mute Omni's speech | Omni changes a mascot's voice between clips |
| TCT | Dr. Tara (animated doctor, Hindi) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | speech-to-speech over Omni's clip (`eleven_multilingual_sts_v2`, stability 0.5) | Nuskhe and Patients Ke Sawaal reels; keeps lip-sync |
| TCT | Smiley (mascot, Hindi) | **Bholu** (library) | `5krdMTA5HonvWAlY2vSx` | speech-to-speech over Omni's clip | Patients Ke Sawaal, 18 Dec; Kiran `ss0PMu3rEfIwrYgOOl5S` was the other option |
| TCT | alternative narrators | Alisha / Riya Rao | `ftDdhfYtmfGP0tFlBYA1` / `vYENaCJHl4vFKNDYPr8y` | v3, en | Alisha is slow with `[cheerful]` |
| Konkan | energetic Hindi narrator | **Bunty** (library) | `nwj0s2LU9bDWRKND5yzA` | v3, Hindi | E-Metro reels |
| Konkan | calm female Hindi narrator | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | v3, Hindi, **stability 0.5, no tag** | NDuro 2.0 "Poora bazaar" reel; teammate picked her over Bunty, Jeevan (`kgtHcFiFHhJ3FFuaGsN7`) and Nivaan, 17 Dec |
| Axiona | energetic narrator | **Ishan** (library) | `N09NFwYJJG9VSSgdLQbT` | v3, `[excited]` | same series as the DHA reel |
| Axiona | narrator (DHA reel) | Irina (library) | `o6qTxWUeRyzRYZyUNDVJ` | v3 | |
| Axiona Consulting (Three Voices) | woman B / man C | **Maya** `qdIY0qopatSZG5w9Uv0M` / **Nivaan A** `UksqaCE9jifDW7sC50OM` | speech-to-speech over Omni clips (stability 0.35, no noise removal) | stand-ins; A reuses Riya below. 21 Dec |
| Axiona Consulting | presenter (woman from the client's photo) | **STAND-IN: Riya Rao** | `vYENaCJHl4vFKNDYPr8y` | speech-to-speech over Omni's clips (`eleven_multilingual_sts_v2`, stability 0.5) | not for posting: replace with **her own clone** once she sends a voice note (Workforce Partner reel, 19 Dec) |
| Axiona | nurse's own thought (New Year reel) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | v3, stability 0.5, language "hi", no tag | Hinglish, calm |
| Achievers Studio | male / female pair | **Nivaan A** / **Kanika** (library) | `UksqaCE9jifDW7sC50OM` / `C2S5J6WvmHnrQWjUu6Rg` | v3, stability 0.0, inline tags | host reel = Kanika via speech-to-speech; **energetic host: Sia – Excited & Enthusiastic Creator `m8xuPUrPnV7Qel198nAA`**, speech-to-speech, stability 0.3, style 0.5 (Naya Saal v2, 22 Dec; runner-up Saira `vghiSqG5ezdhd8F3tKAD`) |
| Kreo | narrator / receptionist | **Nivaan A** / **Kanika** | as above | v3 | explainers; Sticky Notes reel used George `JBFqnCBsd6RMkjVDRZzb` |
| Prometrix / VIDYA | narrator | **Nivaan A** | `UksqaCE9jifDW7sC50OM` | v3, stability 0.0, `[sighs]` `[short pause]` `[warmly]` | VIDYA explainer, staff-room reel |
| Prometrix / Inside the Patient's Mind (English film for doctors) | **energetic news-anchor narrator** (owner 30 Dec: Kishan and Abbott "sleepy, too lazy"; wants "energetic, exciting, commanding … news channel person type") | **Robby – Dynamic and Professional** (library) | `vl67BWhZHh0QyG35TvXt` | **v3, language_code "en", stability 0.0**; CAPS on the stressed words, "!" on hook and payoff, one short tag per sentence (`[excited]` / `[confident]` / `[curious]` on questions); words unchanged (`vo_energy.py` asserts it) | replaced Kishan 30 Dec. Intro natural speed; explanatory paragraphs read slower (12 against 15 chars/s), so they get 1.08× atempo. Measured 15.3 st pitch range, 14 % pauses (Kishan 7.5 st, 40 %). Also tried: Castlemore `XjLkpWUlnhS8i7gGz3lZ`, Pulse `mhgBlD8CmCSdwLDOIJpA`, Daniel radio news `3WqHLnw80rOZqJzW9YRB`, Aaditya `LQbs67CHbe7cOBfXGskQ`, Abbott `AtEtJxZcH8TRn1nNhXol` |
| Prometrix / Inside the Patient's Mind (English film for doctors) | **leader voice** (owner: "powerful, impactful leader, so natural it sounds human") | **Kishan – Strong, Deep and Confident** (library, Indian) | `37frHvUllvzviJDpT2Qa` | **v3, language_code "en", stability 0.5, no tag**, one paragraph per section | replaced Nivaan 28 Dec. Measured: F0 ~105 Hz, 10.5 st pitch range, 144 wpm. Shortlist in the film's `Voice options (leader voices, 28 Dec)/`: Jim Executive `tXxkePQsw0G69D8VeDzp` (British C-suite), Vishal `mns5K1FhCnNocEbmYxhJ`, Brad `d7KZ4gJXiEWKJV0PMsGG`, Matt `0aXOy31Cjamp6gJcyqYu` (very deep but monotone) |
| Prometrix / Inside the Patient's Mind (English film for doctors) | narrator | **Nivaan A** | `UksqaCE9jifDW7sC50OM` | v3, **`language_code` "en"**, stability 0.0, `[warmly]`, one paragraph per section | owner's pick 28 Dec; the intro paragraph reads ~15 % faster than the rest (list-like lines), so it was spaced out at sentence pauses |
| Prometrix / DM ad | narrator (Hinglish) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | v3, stability 0.0, `[warmly]` | "Customer aapko kahan dhundta hai?" ad; teammate picked her as warmer than Nivaan A, 19 Dec |
| Prometrix / LexAI | voices | Sarvam **Amit**, **Priya** | (Sarvam speakers) | bulbul | not billed (no row) |
| Jaladhara | Hinglish narrator | **Nivaan A** | `UksqaCE9jifDW7sC50OM` | v3; write जलधारा in Devanagari | |
| Jaladhara | Malayalam | **Ajay** | `yK5OyHRDkLof80lsqkUP` | v3, `language_code` "ml" | only one who said ജലധാര right |
| Jaladhara | Tamil | **Muthu** | `gJvkwI7wGFW2czmyfJhp` | v3, "ta" | |
| Jaladhara | Telugu | **Dhruva S** | `RmsECPYd2k7yLIMTl1cR` | v3, "te" | others clipped the brand name |
| Jaladhara | Kannada | **Kumaran** | `skuB5EKxDUgzOfSsFjqK` | v3, "kn" | |
| Jaladhara | Marathi | **Swapnil J** | `sY45IbgHsqwL3lqU9fLk` | v3, "mr" | |
| Jaladhara | English, Odia | see `clients/Jaladhara/_notes/jaladhaara-survey-howto-reel.md` | | | |
| Edu Consultancy | calm narrator (Indian English) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | v3, **`language_code` "hi" on English text** (Indian accent), **stability 0.5, no tag** | "Is your admission file ready?" reel; teammate picked her over Nivaan A, then asked for an Indian accent ("en" sounded too neutral), 22 Dec. Vanishree misread 2 of 10 lines here. Reels 1–2 used Omni's own presenter voice |
| RightStep | Hinglish narrator | Sarvam **priya** | (Sarvam speaker) | bulbul v3, pace 1.1 (direct API) | clearest; stock Sarah `EXAVITQu4vr4xnSDxMaL` was v1 |
| To Clean | warm female narrator (Hinglish) | **Kanika** (library) | `C2S5J6WvmHnrQWjUu6Rg` | v3, stability 0.0, `[warmly]`; write "To Clean" as two words | owner picked her over Nivaan, 14 Dec |
| RightStep | presenter (psychometric) | **Omni's own voice** | (none) | made with the clip | can't be called by ID. For the same voice later, chain clips from the last frame (it held), or pick an ElevenLabs voice and speech-to-speech every clip into it |

## Spare voices already auditioned (word-perfect)

- **Hindi, older men:** Raju `zT03pEAEi0VHKciJODfn`, Nazir `iLpGCYkFnnGoa4bBSlqm`, Danish Khan tense `x3I60lc1eeBSTsQ7sT6I`.
- **Hindi, energetic:** Jeevan `kgtHcFiFHhJ3FFuaGsN7`, Leo `TNHbwIMY5QmLqZdvjhNn`. Rejected: Rian `dtb2DcRUiZX01F9bvBi0` (glitch), Viraj `bajNon13EdhNMndG3z05` (British).
- **Tamil:** Prashant V `yIFUVClxedWzoMYhk15k`, Samarth `0Xr3l2lRTBCHqKRYOVtZ`. Rejected: Maneesh `pTM0m0egrCpo5i9b1gpo` (wrong word).
- **Kannada:** Ishvak `LHMvGhXWZPfzCiDpiEc1`, Subbanna `hk5MOeftFsp844OxemT5`, Srivatsa `K9wMnqOxfnDmtKBIH8oT`.
- **Marathi:** Vinayak `rXW8MF4nX2gHMvBmCDnr`, Raghav `1CmdrvPq0GFHIvBb1M4Z`, Shrey `C9v09R5AIM6tOX6Fn06I`, Sharad `8fqGzH80bdkm2UseeV9f`.
- **Telugu (clipped the brand):** Maddy `byBvnAtc0165IHbm4c7a`, Srinu `ge94MQm6fYaUCnxz1us6`, Sai Datta `g2tKE8zoQNVS5flc4PQY`.

To find more: `GET /v1/shared-voices?language=hi&gender=male&age=old` (change language, gender and age as needed).

## Rules that keep a voice sounding the same

- Use the same model (`eleven_v3`) and the same **short** style tag. Long tags get read aloud.
- Use the same language code for non-Hindi Indic voices.
- Write Hindi in Devanagari, and the brand name the way it should be said.
- Make 2 takes per line and transcribe each one (`tools/stt.py`, `tools/stt_sarvam.py`).
- Omni's own voices aren't stable between separate clips. For a recurring character, dub with one ElevenLabs voice.
