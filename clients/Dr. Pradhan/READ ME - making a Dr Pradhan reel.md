# Making a Dr Pradhan reel: read this first

This file is for you, and for your Claude Code. Claude reads it before starting a new reel for this client (see the repo's `CLAUDE.md`).
It holds the client facts, the rules, the voices, the style and the way of working learned on the first two reels.
Last updated 11 Dec 2026.

---

## 1. The client

- **Name on screen:** Dr Aditya Pradhan. On his website he is "Dr (Lt Col) Aditya Pradhan, MBBS, MS-General Surgery, DNB (Urology), Director Uro-oncology and Kidney Transplantation".
- **What he does:** robotic surgery for prostate, kidney and bladder cancer (uro-oncology), plus kidney transplants.
- **Where:** **Shalby International Hospital, Gurugram.** The weekly plan PDF still says "Dwarka". That is out of date: he moved (see `Week - 23-29 nov\Dr. Pradhan's New Practice Location.png`). Always write Gurugram.
- **Website:** dradityapradhanurologist.com. It is the only source for claims.
- **Campaign line:** "Cancer nikalna hai. Zindagi nahin." (Remove the cancer, not the life.) **A one-time slogan, not for every reel** (the teammate, 18 Dec 2026): Drawer and Controls used it; don't add it to a new reel unless asked.
- **Goal of every reel:** OPD consult bookings. The CTA is one button: **Book an OPD consult**.
- **Audience:** men aged 50+ and their sons and daughters. Hindi first, the way he speaks in OPD, with English words only where Hindi has none.

## 2. Brand rules (from the weekly plan PDF, page 3)

- **Colours:** clinical navy `#122C40`, surgical teal `#0F6E6A`, paper `#F4F1EA`, text `#1A1A18`. One accent per frame (navy *or* teal, not both).
- **Layout:** one small, exact clinical thing against one large, ordinary life. The clinical element is always the smaller thing in the frame, never the hero.
- **Type:** the patient's words and Hindi lines are big and warm. Clinical facts are small and flat.
- **Doctor on camera:** seated, in the chamber or at the console. No white-coat drama, no folded-arm hero shot, no stethoscope. He explains; he does not announce.
- **Never:**
  - survival, success-rate or cure claims;
  - "best";
  - patient photos, scans, testimonials or before/afters;
  - fear imagery;
  - surgery or procedure footage;
  - comparisons with other hospitals or surgeons;
  - anything that would fail an NMC/DMC advertising-norms read.
- **Close:** "Dr Aditya Pradhan · Robotic Uro-Oncologist · Shalby International Hospital, Gurugram", then the button "Book an OPD consult". Add a small line: "MBBS · MS · DNB (Urology) · Some scenes made with AI".

## 3. The hard rules for this client

1. **The only doctor ever shown is Dr Pradhan himself, from his real photos.** Never let AI invent a doctor. Instead, show hands only, or no person at all.
2. **His real photos** are in `Week - 6-13 dec\Reel - Who Holds The Controls\Working files\source\site\`:
   - `blob-4da1283.png`: him at the 3D console, 1600×1200. The 9:16 crop is x 165–840.
   - `IMG_2785.JPG`: him seated beside the console, 1440×2560.

   Do **not** use the surgery photos from his site. Do not use `images.jpg` in this folder either: it is a white-coat, arms-folded shot, which breaks the brand rule.
3. **His voice is his own clone, and he must approve every word it says.** List every cloned-voice line as an open item when you deliver.
4. **Every claim must be on his website.** The claims already checked and used:
   - less blood loss;
   - smaller incisions / small openings;
   - a shorter hospital stay;
   - a faster return to normal activity;
   - the magnified 3D view "helps preserve the nerves". Say "every effort to save the nerves", never a promise.

   Never claim: less pain, port sizes in mm, case numbers, "tremor-free", "best", success rates. Don't name the robot (da Vinci) in words.
5. Add the line **"Recovery varies by patient and stage"** whenever recovery is mentioned.

## 4. Voices (ElevenLabs, model `eleven_v3`)

| Who | Voice | ID | Notes |
|---|---|---|---|
| Dr Pradhan | "Pradhan" (his clone, in the CAST workspace) | `DWhzI4BxthACocpV8wdY` | style "calm, warm, reassuring" |
| Father / older man | Danish Khan – Calm (ElevenLabs library) | `xZp4zaaBzoWhWxxrcAij` | Bill sounded unnatural and was rejected for this role |
| Narrator (grave Hindi storyteller) | Bill (stock) | `pqHfZKP75CvOlQylNhV4` | style "slow, deep, emotional storyteller"; used in The Drawer |
| Other older Hindi men (library) | Raju / Nazir | `zT03pEAEi0VHKciJODfn` / `iLpGCYkFnnGoa4bBSlqm` | alternatives |

Voice rules:
- Write Hindi in Devanagari. Write the line the way a Delhi-NCR speaker actually says it, not translated Hindi.
- Commas and "…" decide where the voice pauses.
- **Keep the style tag to a few words.** A long tag like "[slow, deep, emotional…, with gentle pauses]" gets read aloud.
- Make 2 takes per line and transcribe each one. Reject any take with a wrong word, for example "व्यर्थ" said instead of "डर". Pick the most natural take.
- Never squeeze pauses to hit a length. If clarity makes the reel run a few seconds over, say so.
- Library voices (Danish, Raju, Nazir) work only through the direct ElevenLabs API, i.e. `vo.py`, not the CAST editor.

## 5. On-screen style

These rules come from the edits the owner made to the first reels:
- **Few words.** If a caption only says what the picture already shows, cut it.
- **Statements and subtitles go in the bottom band** (y 0.85–0.96), in big serif (font `times` / Cast Serif, em 0.075–0.095). Keep text off faces, hands and the action.
- **English translation:** yellow `#FFD400` serif at the bottom, no box.
- **On white paper,** white and yellow don't read. Use ink `#1A1A18` for the Hindi line and teal `#0F6E6A` for the English, with no outline.
- No coloured boxes behind text on footage. The only box allowed is the CTA button.
- **End card:** his real photo (slow push-in, navy shading), his name huge in serif, the hospital line under it, and the CTA button alone at the bottom.
- **Loudness:** −14 LUFS, peak under −1 dBFS. Put soft sound effects on visual cues. Never use unlicensed music; paid music needs the owner's OK.
- **Watermark (agency mark):** offer a second file with the colour Prometrix "P" (`brand/prometrix_P_color.png` at the repo root). Use `tools/add_watermark.py <project_id> --render <out.mp4>`. Use the colour P only, never the white P.

## 6. Making the pictures (Gemini Omni 1.2 in CAST Reel Lab, Clip Studio)

- Start from a **controlled first frame** (and a last frame if needed), then animate between them. Chain clips last frame → first frame.
- **His real photo works as a first frame.** Omni kept his face for 10 s.
- **To make him speak to camera (lip-synced in his own voice):**
  1. Make an Omni Frames clip from his seated photo. Put the line in the prompt as Hinglish in Latin letters: `He says, in Hindi…: "…"`.
  2. Run that clip's audio through ElevenLabs speech-to-speech into his clone (`sts.py`).
  3. Place the converted audio with the same `trim_in` as the picture, at volume about 1.7.
- If you write "doctor" or "doctor's chamber", Omni adds a white coat and a stethoscope. Leave out the word, or shoot top-down onto the desk.
- **Write colours in words, never hex codes:** Omni prints hex on the paper. Add "no writing of any kind anywhere".
- **Real names get blocked:** don't put his name in a prompt. Put names on screen with editor text.
- **Camera moves can start early:** "[6-10s] camera glides in" started at 1.5 s. Time the voice to the real clip, not the prompt.
- **Small objects can grow:** the rice grain grew and turned in the last second. Use the clip only up to that point.
- Exact things (report labels, dots, numbers, text) are made locally with PIL or composited, never drawn by Omni.
- **Check each clip's sound** for stray voices, music or sound effects. Mute a bad span with ffmpeg and re-upload it for free; don't regenerate.
- **Lost a clip you paid for?** Generated Omni videos stay in the Gemini Files API for about 48 h and can be downloaded again free.

**Export frame rule** (a known CAST export bug; follow it or the export loses frames):
- **Omni clips (24 fps):** use trims whose frame count N is a multiple of 5, with `t = K/24 + 0.001` where K = 4N/5.
- **Stills:** `t = (N + 0.75)/30`.
- **`trim_in`:** on a 24 fps frame, rounded *down* to 3 decimals.
- **Always count the export's video frames** to check.

## 7. How to work (the method)

1. **Brief:** goal (feel / know / do), length (about 25–48 s, 9:16), language, and the budget for paid generations. Ask the owner only for what is missing.
2. **Plan:** write `PLAN.md` with the idea, timed beats (HOOK 0–3 s → TURN → PROOF → PROMISE → end card + CTA; no campaign-line card unless asked), on-screen text, voice lines, AI vs real, and cost. **Wait for "go".**
3. **Opening sample** (about 15 s) first → full v1 → QC → deliver.
4. **QC:**
   - a 15–20 frame contact sheet;
   - transcribe every voice line;
   - count the frames;
   - measure loudness;
   - re-check every claim against his site.
5. **Deliver** to `Week - <dates>\Reel - <Name>\`. The delivery holds:
   - the MP4;
   - `cover.jpg` and `cover 3x4-safe.jpg` (name and line inside Instagram's 3:4 grid crop);
   - a notes file with the caption, hashtags, what's on screen when, the claims checked and the open items;
   - `Voice options\` with the rejected takes.

   Copy `Who Holds The Controls - notes.md` as the template.
6. **Working files** (scripts, `state.json` with the CAST ids, prompts, voice takes, clip copies) go in that reel's `Working files\` from the start, never only in a temp folder.

## 8. Money

- **Every paid generation bills the shared company wallet.** That includes Omni video (about ₹7 per second), images (about ₹1.5 each) and voice.
- Get a budget cap from the owner before the first paid call. Report the exact cost after each step.
- Past reels: The Drawer ₹381 + ₹19 voice; Who Holds The Controls ₹314.80.

## 9. Setup on your machine (important)

- **CAST:** branch `piyush`, run locally (`cd backend`, then `venv\Scripts\python.exe main.py` → http://localhost:3001/cast). Use the backend venv's Python; plain `python` has none of the packages.
- **Your `.env` uses the same workspace as the owner's:**
  - Both Reel Lab projects are there: The Drawer `d7daa11f-e79e-4e48-a9ad-5e6df3e1dc34` and Who Holds The Controls `9a5ef4b2-b1de-4ba2-b0ee-12fc67d2c2e9`.
  - The "Pradhan" voice clone is there too.
  - **That database is very likely production.** Don't delete or change the old projects, their assets or their timelines. **Make a new Reel Lab project for each new reel**, and treat the old ones as read-only references.
- **The helper scripts hard-code the owner's paths.** Before running them, Claude must change:
  - `d:/My Agent/CAST/backend` in `vo.py`, `sts.py` and `check.py` → your CAST `backend` folder;
  - the ffmpeg path in `tl.py` → `<your CAST>/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe`;
- **Copy the scripts for a new reel; don't edit the old reel's copies.** Give the new reel its own `state.json`, holding the new project id. Their roles:

  | Script | What it does |
  |---|---|
  | `studio.py` | upload images, generate stills, make Omni Frames / Ingredients clips, fetch them |
  | `vo.py` | voice takes through ElevenLabs |
  | `sts.py` | speech-to-speech into his clone |
  | `tl.py` | build the timeline and export |
  | `check.py` | Gemini checks |

  Run them one at a time, because they share `state.json`.
- Don't edit CAST's code. If you hit a CAST bug, add it to `CAST-ISSUES.md` at the repo root and tell the owner.

## 10. Open items with the client (still not settled)

1. His NMC registration number, for the caption and end card.
2. His approval of every line in his cloned voice, in both reels.
3. His approval of the lip-synced "him speaking to camera" clip in Who Holds The Controls v2.
4. Whether "Book an OPD consult" is fine under NMC 2026 guidance on soliciting CTAs.
5. The robot's name (the site says da Vinci Xi). Keep it out of the words until confirmed.
6. A clean full-size copy of his console photo, plus more photos or a 5-second phone video of him, would make the next reels stronger.

## 11. What's in this folder

| Path | What it is |
|---|---|
| `Week - 23-29 nov\` | the move-to-Gurugram post, "The Manual Nobody Gave You" PDF |
| `Week - 29 nov - 5 dec\` | the weekly plan PDF (brand kit), The Drawer reel (`Pradhan V1.mp4`, prompts and narration timings) |
| `Week - 6-13 dec\` | Who Holds The Controls: covers, notes (the final mp4 and voice options are media, kept by the owner), and all working files (plan, scripts, prompts, real photos). Videos, audio, `out\` and `qc\` aren't in git: ask the owner, or open the project in CAST |
| `Report\` | SEO / GMB performance reports (not needed for reels) |
