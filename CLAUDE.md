# CLAUDE.md: Prometrix reels team repo

Claude Code loads this file automatically when it runs inside this folder. Two people use this repo, each with their own Claude Code:
- the **owner**, who runs the agency and approves everything;
- a **teammate**, who makes reels for the clients.

Both machines run CAST (the `piyush` branch) locally with the **same `backend/.env`**. That means you share three things:
- the CAST workspace (tenant `b3f4d1ca…`, workspace `4512d7c7…`);
- the database, which is very likely **production**;
- the credit wallet that every paid generation is billed to.

This repo is the team's shared memory for making client videos: reels, ads and explainers. It holds how we work, what each client needs, what we learned, and the source and working files of every reel so far. **It does not hold videos or audio** (see "What is not in git").

---

## Start of every session

1. `git pull`.
2. Read [playbook/video-director-method.md](playbook/video-director-method.md), the method, and [playbook/reel-craft-user-style.md](playbook/reel-craft-user-style.md), the owner's on-screen style.
3. Read the client's notes: `clients/<Client>/_notes/INDEX.md` and every note it lists. If the client folder has a `READ ME*.md`, read that too. For example, [clients/Dr. Pradhan/READ ME - making a Dr Pradhan reel.md](clients/Dr.%20Pradhan/READ%20ME%20-%20making%20a%20Dr%20Pradhan%20reel.md).
4. **Choose how to make it**, without waiting to be told:
   - software or an app → an **HTML stage on real product screens** (no AI footage). Follow [playbook/html-stage-videos.md](playbook/html-stage-videos.md).
   - a service or real-world business → Omni footage from controlled first frames.
5. Skim [playbook/INDEX.md](playbook/INDEX.md). Open the notes that fit the job:
   - Omni prompting;
   - voices (ElevenLabs v3 tags, clarity, Hinglish);
   - the export frame rule;
   - the watermark;
   - transcription tools.

How to read the notes:
- They were written by the owner's Claude. "The user" means **the owner**.
- A path written `CLIENT\<Business>\…` means `clients/<Business>/…` in this repo.
- RightStep's reel working files sit in `clients/Achievers/` (that is where they were made).

## Rules (never skip)

1. **The gate:** brief → short plan (`PLAN.md`: idea, timed beats, on-screen text, voice lines, AI vs real, cost) → wait for the owner's **"go"** → opening sample → full video → QC → deliver.
2. **Money:**
   - Get a budget cap before the first paid generation. Omni video costs about ₹7/s, images about ₹1.5, voices a few rupees per line.
   - Report the exact cost after each step. Never go past the cap without asking.
   - **Every time you finish a clip, an opening sample, a full reel or any other video, end your message with a cost report for that part.** Give each paid item and its cost (for example: first frame ₹1.5, Clip 1 10 s ₹70, voice ₹3), the total for this part, the running total for the whole reel, and the cap. Write ₹0 for free work (local stills, graphics, music, re-exports). Say so if a figure is an estimate.
   - Every generation bills the shared wallet.
   - **Cost report (the owner's standing rule, 29 Dec 2026):** every time anything is generated or made (a clip, an image, a voice line, music, a reel or full video, a re-render or re-export), tell the owner what it cost in ₹, in that same message. Give:
     - what was made, with its cost (for example "Omni clip B, 6 s: ₹42");
     - retries and rejected takes, counted too;
     - the total for this reel so far, against the cap.
     - Say ₹0 when nothing was billed (HTML renders, local or CAST exports, uploads).
     - Say so when a cost is outside the wallet log (Suno), and give the best estimate.
     - Use the real billed amount when the wallet or credit log shows it, otherwise the rates above, marked "approx.".
     - Also put the final cost in the reel's notes file.
   - **Cost table format (the owner's standing rule, 2 Jan 2027: "I need always this report in all chats"):** at the end of every message that finishes a generation step (a sample, a clip, a full reel, a re-render), give the cost as a **table**, never as a sentence. One row per item, with billed and free items both listed, then a row for this part and a row for the reel total against the cap. Mark estimates "approx." and say when an item is missing from the wallet log. Example (the VIDYA "Owner Ya Clerk" opening sample):

     **Cost (opening sample)**
     | Item | ₹ |
     |---|---|
     | First frame (1 image) | 1.50 |
     | Omni clip 1, 12 s | 84.00 |
     | Omni extension, 10 s | 70.00 |
     | 3 voice auditions (speech-to-speech; not in the wallet log, approx.) | ~8 |
     | Animation, sound bed, exports, uploads, first export (not sent) | 0 |
     | **This sample** | **₹155.50 billed + ~₹8 approx.** |
     | **Reel total so far / cap** | **≈ ₹163.50 / ₹600** |
3. **Real people:**
   - Never invent a real person's face or voice.
   - Use their own photos or footage, or their own cloned voice. They must approve every word the clone says.
   - Omni blocks real names in prompts. Put names on screen as editor text instead.
4. **Honesty:**
   - Every claim must come from the client's own site or docs.
   - No "best", no guarantees, no success rates.
   - Placeholders are marked and listed as open items.
   - AI people in a client ad need the client's OK.
   - Add "Some scenes made with AI" where AI footage is used.
5. **CAST is shared and likely production:**
   - **Make a new Reel Lab project for every new reel.**
   - Treat other people's projects (ids in notes and `state.json` files) as read-only references.
   - Never delete or overwrite assets, clips or timelines you didn't make.
   - Don't run SQL writes or data-changing tests against the `.env` database.
6. **Don't edit CAST's code from this repo and don't run git in the CAST repo.** When CAST gets in the way (a bug, a missing feature, a confusing error), add an entry to [CAST-ISSUES.md](CAST-ISSUES.md) and tell the owner. The owner fixes CAST in the CAST repo.
7. **Never commit secrets.** API keys live only in CAST's `backend/.env`. Scripts read them from there or from the environment. Never paste a key into a file here.
8. **Watermark:** offer a second file with the colour Prometrix "P" (`brand/prometrix_P_color.png`, via `tools/add_watermark.py`). Never use the white P or Gemini's ✦.

## Where things go

- Each reel lives in its own folder: `clients/<Client>/Week - <dates>/Reel - <Name>/`.
  - Deliverables sit at the reel folder's top level: the MP4, `cover.jpg`, `cover 3x4-safe.jpg` and a notes file. See `clients/Dr. Pradhan/Week - 6-13 dec/Reel - Who Holds The Controls/Who Holds The Controls - notes.md` as the template.
  - Everything used to make it goes in `Working files/`: `PLAN.md`, scripts, `state.json` with the CAST project/asset/clip ids, prompts, first frames, captures.
- **Final reel library (do this for every final reel):** when a reel is final, also copy it into `C:\Users\Admin\Desktop\CLIENT\Videos\<Client>\Week <d Mon> - <d Mon>\` (for example `Week 20 Dec - 27 Dec`) and write its Instagram caption beside it.
  - **One final video per reel.** No samples, no older versions, no working files. If a reel replaces an earlier one (for example the 8 Dec Konkan restaurant reel replaced the 3 Dec passenger reel), only the newest goes in. If there is a watermarked version, that is the final; name it without "+ Prometrix watermark".
  - **File name:** `<Client> - <Reel name>.mp4`, with no version or aspect-ratio tags. Several outputs of one job get a short bracket, like `(Tamil)`.
  - **Caption file:** same name with `.txt`, UTF-8. It holds the caption to paste (keywords worked in, in the client's language or Hinglish), 8–12 hashtags, a KEYWORDS line, and a CHECK BEFORE POSTING list (open placeholders such as registration numbers, unconfirmed phone numbers, AI-people sign-off). Add "Some scenes in this video were made with AI." where AI footage is used. Reuse the caption already in the reel's notes file if there is one. Examples are in any week folder under `Videos\`.
  - Week = the week the reel is planned for, Sunday to Sunday. Copy, never move. This folder is on the owner's machine only (not in git); the teammate sends the final file to the owner.
- **One reel, one person at a time.** Two people editing the same `state.json` or the same CAST timeline will clash.
- **After every reel, write down what was learned:**
  - add a note, or a section to an existing one, in `clients/<Client>/_notes/`, and add a line to its `INDEX.md`;
  - put a lesson for every client (Omni, voices, export, style) in `playbook/`.
- Commit with a clear message, then push. The other person's Claude only knows what is in this repo.

## What is not in git (see `.gitignore`)

- **Video and audio:** mp4, mov, mp3, wav and the like, plus `out/`, `qc/` and `frames/` folders, and any file over 15 MB. Finished videos are shared with the owner and the client through Google Drive or WhatsApp, not git.
  - The owner's full archive, media included, stays in `C:\Users\Admin\Desktop\CLIENT\<Business>\` on their machine.
  - If you need a past clip or voice take, ask the owner. Or fetch it from CAST: every clip, asset and export is in the Reel Lab project, viewable at `http://localhost:3001/cast/reel-lab`.
- Python virtual environments, `__pycache__` and `.env` files.

## CAST setup notes

- CAST runs at `http://localhost:3001` (pages under `/cast`, API under `/cast/api` or `/api`). Start it with `cd backend` then `venv\Scripts\python.exe main.py`. Plain `python` has none of CAST's packages; use `backend\venv\Scripts\python.exe`. Restart CAST after pulling new JS/CSS.
- **About 90 working scripts hard-code `d:/My Agent/CAST`**: the CAST backend path, its `.env` and the bundled ffmpeg at `backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe`. On a machine where CAST lives elsewhere, either clone CAST to `D:\My Agent\CAST` too (the easiest fix, nothing to edit), or replace that path in the scripts you copy for a new reel.
  - `tools/stt_sarvam.py` reads the `CAST_BACKEND` environment variable instead.
- Reel Lab API used by the scripts: `/api/reel-lab/projects/{id}/…` (`assets`, `assets/generate`, `clips`, `studio`, `timeline`, `render`). Copy a recent reel's `studio.py` / `vo.py` / `sts.py` / `tl.py` as a starting point, with a fresh `state.json` holding the new project id.
- **Export frame rule** (a known export bug: follow it or frames get lost): see [playbook/reel-export-trim-bug.md](playbook/reel-export-trim-bug.md). Always count the export's video frames.

## Quick reference

- **Story:** HOOK 0–3 s → TURN → PROOF (1–3 beats) → EMOTIONAL PROMISE → CTA (one button, with logo).
- **On screen:**
  - few words;
  - statements and subtitles bottom band y 0.85–0.96, big serif (`times`, em 0.075–0.095), white;
  - English translations in yellow `#FFD400` serif, no box;
  - labels small in a top corner;
  - no coloured boxes on footage;
  - big real logo in a top corner;
  - end card: huge serif name, CTA button at the bottom.
- **Voice:** ElevenLabs `eleven_v3`. Every client's voice, with its ID, is in [playbook/voices.md](playbook/voices.md); the ID gives the same voice again, no old audio needed.
  - Style tags of a few words only (long ones get read aloud).
  - 2 takes per line, transcribed. Reject wrong words.
  - Never squeeze pauses to hit a length.
  - Write Hindi the way a Delhi-NCR speaker says it.
  - Transcribe with `tools/stt.py` (English, offline Whisper) or `tools/stt_sarvam.py` (Indic).
- **Omni:**
  - Start from a controlled first frame.
  - Write colours in words (hex gets printed), and say "no writing of any kind anywhere".
  - State counts and sizes.
  - Exact text, logos and UI are composited, never drawn by the model.
  - Check every clip's sound for stray voices and effects.
- **QC:**
  - a 15–20 frame contact sheet;
  - every voice line transcribed;
  - frame count;
  - about −14 LUFS, peak < −1 dBFS;
  - claims re-checked.
