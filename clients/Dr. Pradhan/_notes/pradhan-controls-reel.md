<!-- Dr Pradhan 'Who Holds The Controls?' robotic uro-oncology reel, started 2026-12-05: project 9a5ef4b2, his real site photos, 15 s sample delivered, the plan for the 46 s full -->

Started 2026-12-05. It is the second Dr Pradhan reel, after [pradhan-drawer-reel](../../../clients/Dr.%20Pradhan/_notes/pradhan-drawer-reel.md).

**The plan:**
- 46 s, in `CLIENT\Dr. Pradhan\Week - 6-13 dec\Reel - Who Holds The Controls\Working files\PLAN.md`.
- Hook: the father asks "रोबोट… ऑपरेशन करेगा?".
- Then Dr Pradhan (clone `DWhzI4BxthACocpV8wdY`): "the robot does nothing on its own; every move is the surgeon's hand".
- Then: a rice grain on a teal dot, the thumb with small ink dots, the father home with chai, the black card "Cancer nikalna hai. Zindagi nahin.", and the end card.

**The user's rule (2026-12-05):** "if we are showing the doctor, then show Dr Pradhan only (the face should match)". Use his real photos; never an AI-invented doctor.

**His website (dradityapradhanurologist.com) has usable real photos:**
- `blob-4da1283.png`: 1600×1200, him at an open 3D-glasses console. The clean original of the user's "Uro Oncology" image.
- `IMG_2785.JPG`: 1440×2560, him seated beside a da Vinci console.
- A banner: "Dr (Lt Col) Aditya Pradhan, MBBS, MS-General Surgery, DNB (Urology), Director Uro-oncology and Kidney Transplantation".

These are saved in `Working files\source\site\`. The site also has surgery photos, which must not be used.

**Omni accepted his photo as a first frame.** The 9:16 crop is x 165–840 of the 1600 photo. It kept his face (profile, glasses, moustache) through a 10 s push-in to his hands. The push-in started at about 1.5 s, not at the prompted 6 s.

**Sample delivered:**
- `…opening sample v1 (15s).mp4`: 15.0 s, −14.3 LUFS.
- Voices: Bill take 2 for the father, Pradhan take 2 for his lines. All takes were word-perfect.
- Cost so far: ₹146.78 (Omni ₹140, images ₹3, voice ₹3.78) against a ₹350 cap.

**State:**
- Project `9a5ef4b2-b1de-4ba2-b0ee-12fc67d2c2e9`; ids are in `state.json`.
- The rice clip is used only up to 3.5 s; after that the grain swells and turns.
- Both the timeline (`tl.py save full`) and the export are live in CAST.

**Open items:** his approval of the cloned-voice lines, his NMC registration number, the robot's name (unnamed in the reel), and whether the CTA stays.

**Full v1 delivered on 2026-12-05:**
- `…full v1 (46.9s).mp4`: 1407 frames, −14.6 LUFS. Covers: `cover.jpg` and `cover 3x4-safe.jpg`. A notes file holds the caption and open items.
- Total cost **₹244.80** (Omni ₹224 for 5 clips, images ₹7.50, voice ₹13.30).

**User feedback on the sample:** the father's line "रोबोट… ऑपरेशन करेगा?" (Bill) was "not natural, not a scared question".
- Fix: the line became "बेटा… ये ऑपरेशन रोबोट करेगा क्या?", voiced by the **ElevenLabs library voice Danish Khan – Calm (`xZp4zaaBzoWhWxxrcAij`)**, take father3_2.
- Native Hindi library voices (Danish Khan, Raju `zT03pEAEi0VHKciJODfn`, Nazir) work through the direct API. Search with `GET /v1/shared-voices?language=hi&gender=male&age=old`.
- Gemini scored every take about the same. A pitch check (end rise, F0 level) was more useful.

**Shots that worked:**
- The "magnified" zoom: a wide frame I built myself (the close frame shrunk onto tiled paper, shafts extended) → Omni Frames into the close frame.
- The "small openings" shot: a PIL render (a pencil line that fades, then five navy dots) on a generated thumb plate.
- The end card: his tall photo with a slow push-in and navy shading, rendered locally.

**Text on white paper:** white or yellow subtitles don't read. Use ink #1A1A18 for the Hindi line and teal #0F6E6A for the English, with no outline (`say(..., paper=True)` in tl.py).

**v2 (2026-12-05), `…full v2 (48.0s).mp4`:**
- The user had "बेटा…" cut from the father's line. It is the same take trimmed at 1.38 s (`father3_nobeta.mp3`).
- The user called the chai/home clip "out of video context". It is replaced by **Dr Pradhan seated, speaking the promise line to camera, lip-synced** (his request).
- Total cost ₹314.80.
