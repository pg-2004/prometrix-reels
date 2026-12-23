<!-- New client onboarded 2026-12-03: Axiona Health (healthcare recruitment + EZEE Medical Licensing, India→Gulf); brief at CLIENT\Axiona; blockers before any creative -->

Axiona Health was onboarded on 2026-12-03. The user calls it "Axiona HealthCare". The brief is at `C:\Users\Admin\Desktop\CLIENT\Axiona\Axiona-Health-Brand-Brief.md`. Working files go in that folder ([keep-working-files-per-business](../../../playbook/keep-working-files-per-business.md)). The first task was not given yet when this was written.

The brief tags each fact: **[SITE]** is safe to use, **[CONFIRM]** must not be used, and **[PROPOSED]** needs sign-off.

**Blockers from the brief (§13):**
- no logo file (the palette is a guess until the logo is sampled);
- the brand name is inconsistent (Axiona Health / Axionhealth / AxionaHealth / @axionahealthcare);
- the phone, address and email are unsettled, so none may go on a creative;
- the "1+" stats are template data;
- the "5 years private healthcare" line is template copy;
- there is no package pricing;
- HAAD/NCLEX support is unclear.

**Hard rules that clash with the usual reel method:**
- Never guarantee a job, visa or licence.
- No salary figures.
- No authority logos (DHA/MOH/DOH/Dataflow).
- No patients or clinical imagery.
- No candidate documents.
- No invented testimonials or counts.
- One audience per piece (candidate *or* hospital).
- Imagery is modest and Gulf-appropriate.
- AI-made doctors and nurses need client OK ([video-director-method](../../../playbook/video-director-method.md) §8).

**Instagram audit (2026-12-03)** is in `CLIENT\Axiona\Instagram reference\Instagram-audit.md`, with 12 thumbnails.
- The real logo is a white serif "Axiona" with a gold swoosh and star, "HEALTH" in gold, and the tagline "Where Strategy Meets Care", on navy. Sampled colours: **navy #031634 and gold #DBA233**. The brief's teal palette is wrong.
- Licensing covers DHA/DOH/MOH/**SCFHS/OMSB**. Germany is also a market.
- There are two phone numbers (9582899939 for WhatsApp, 8929647040). There are also two emails: hr@ for hiring and contact@ for licensing.
- The account already posts salaries, "20% OFF", flags, AI people and a 3D cartoon style. Ask the client before following any of these.

**CAST fit:**
- The proposed fonts (Plus Jakarta Sans / Inter) are not in `reel_fonts`. The brief names Poppins SemiBold as its fallback, and CAST already has it.
- Proposed colours: navy #0A2540, teal #0C6B74, gold #F2A33C (CTA only).
- Reels: 1080×1920 with content inside the middle 1080×1420. The logo goes bottom-centre on reel covers.

**DHA Licence reel (started 2026-12-03):**
- Reel Lab project `b9ff9c20-d77d-4793-86f8-7837d4e80bc1`. Files are in `CLIENT\Axiona\DHA Licence reel\`; `Working files` holds PLAN.md, state.json, vo.py, check.py, mid.py, bed.py and tl.py.
- The user said "go, create 15 seconds" without answering the 4 open questions (number, spoken name, AI people, "free"). I used "Axiona Healthcare" in the voiceover.
- **Opening sample v2: 18.3 s**, −14.1 LUFS.
  - Shot A: a nurse in a break room.
  - Shot B: a close-up of her face while the jargon piles up (DHA, DataFlow, Exams, Documents, plus 6 more).
  - Then a navy logo reveal, using a logo cut from IG post 12, alpha-unmixed on #031634.
  - Narrator: Irina (`o6qTxWUeRyzRYZyUNDVJ`). Nivaan was also auditioned.
- Cost ₹115.28: Omni 15 s = ₹105, 2 gpt-image = ₹3, 16 v3 takes = ₹7.28.
- Irina is slower than planned, so the full reel will run about 52 s unless the user picks Nivaan or trims words.
- **Voice feedback (2026-12-03):** the user liked the picture but rejected Irina, saying the calm girl's voice "will not go here, do it something energetic".
  - Auditioned 4 energetic Indian male library voices on eleven_v3 with `[excited]` tags: Viraj `bajNon13EdhNMndG3z05` (sounds British, out), Rian `dtb2DcRUiZX01F9bvBi0` (glitch on line 2), **Ishan `N09NFwYJJG9VSSgdLQbT`** (picked) and Leo `TNHbwIMY5QmLqZdvjhNn`.
  - **v3 sample** uses Ishan, runs 15.5 s and is re-timed. Shot B starts 1.5 s into its clip, and the bed now has a 100 bpm kick and a logo impact. The Irina-timed scripts are kept as `*_irina_v2.py`.
  - Gemini still called Ishan "warm, professional, measured". If the user wants more hype, next to try: Leo, Jeevan `kgtHcFiFHhJ3FFuaGsN7`, Bunty `nwj0s2LU9bDWRKND5yzA`.
  - Project total so far: ₹124.47.
- **Lesson:** never run `vo.py` for several voices in parallel. They all write one `vo.json` and corrupt it, and the lost takes are still billed.
- **Full reel v1 delivered (2026-12-03):** `Axiona DHA reel - full v1 (48.5s).mp4` plus a notes .md (timeline, caption, hashtags, open items) and a cover jpg, in `CLIENT\Axiona\DHA Licence reel\`.
  - Built by `full.py` (opening from `mid.py`, then skyline cD, a step-rail graphic, case manager cE (muted, because Omni added speech), nurse at home cF with a notification banner, corridor cG, and the end card) and by `tl.py save full`.
  - The end-card call to action, the WhatsApp +91 95828 99939 button and the handle are CAST text items, so they can be edited.
  - A bottom dark gradient (`shade()`) keeps white subtitles readable on bright shots.
  - Gemini QC was clean, with no guarantee or salary claims.
  - Total ₹271.15: Omni 34 s = ₹238, 6 images = ₹9, 48 voice takes = ₹24.15.
  - Still open: the number, the spoken name ("Healthcare" vs the logo's "Health"), the real logo file, OK for AI people, "free", and whether to keep Sheryan/Prometric.

**"Which licence is yours" reel (2026-12-10), the second reel:**
- Reel Lab project `dccdc062-cb6d-45ed-88c6-34d588e21d7e`. Files are in `CLIENT\Axiona\Which Licence reel\`. `Working files` holds `lic.py` (the picture), `kit.py` (a copy of the DHA `mid.py`), `bed.py`, `vo.py`, `check.py` and `tl.py`.
- It's all navy and gold motion graphics, with no AI people or Omni: five acronyms slam in, then a board pairs each place with its authority, then the logo and end card.
- Full v1 delivered: 35.8 s, Ishan voice, ₹6.56.
- Facts checked:
  - MOH (MOHAP) covers Ajman, UAQ, RAK and Fujairah. **Sharjah is moving to SHA, so it's left off.**
  - DOH was formerly HAAD.
  - OMSB runs Oman's exam; Oman's MoH issues the licence.
- **Lesson:** v3 can say "DOH" as the word "doh" even when the per-take check says it spelled the letters. Write it as "D.O.H." and ask Gemini a direct letters-or-word question for each acronym take.
- **Series idea:** one deep-dive per authority in the DHA reel's format.

**"5 questions doctors ask us" reel (2026-12-14), the third reel (weekly plan 14–20 Dec):**
- Reel Lab project `75d2b483-3683-4c57-a758-feb46c5c7812`. Files are in `clients/Axiona/Week - 14-20 dec/Reel - 5 Questions/` (made by the teammate). `Working files` holds `q5.py` (picture, timed from `vo.json`), `bed5.py`, `vo.py`, `check.py`, `tl.py`, `cover.py`, `kit.py` (copied from Which Licence, paths via `cast_paths.py`) and `cast_export.py`.
- Full v1: 49.2 s, Ishan voice, about ₹7. Navy and gold motion graphics. Each question has a gold n/5 pill, a white serif question and a gold answer that snaps in as Ishan starts it; a five-dot progress rail fills up. The end-card CTA, WhatsApp button, link and guidance note are CAST text items.
- **The teammate wanted a voice-over** even though the plan said "readable on mute". With Ishan reading every answer, each question needs about 7.5 s, so the reel runs 49 s instead of the plan's 25–30 s.
- They changed the hook to "Five questions doctors ask us before starting their career in the Gulf… answered fast!"
- The answers are our drafts; Axiona must approve them. Open: the number, the booking link, "free".
- **Lessons:**
  - A 30 fps uploaded picture exports exactly when its length is a whole number of frames (`FULL_END = round(x * 30) / 30`, trim end + 0.001). A 20.92 s sample lost its last frame.
  - `tools/stt_sarvam.py` rejects audio over 30 s: split the export's sound into halves for the transcript check.

**"Next year, pakka" New Year reel (2026-12-23), the fourth reel, first for nurses:**
- Reel Lab project `2c301e4d-c74f-47c8-9dcd-8899cca4d655`. Files are in `clients/Axiona/Week - 27 dec - 3 jan/Reel - Next Year Pakka/` (made by the teammate, who asked for 10 seconds). Full v1: 10.0 s, ₹55.36.
- One 7 s Omni clip, cut to a 1.2x closer framing at the turn so it plays as two shots, then a 3.3 s end card (`pic.py`, `endcard.py`).
- **Recurring nurse:** a gpt-image edit from the DHA reel's `fA.png` kept her face. Use `nurse_ref.png` to bring her back.
- **Voice:** Kanika, not Ishan, because the line is the nurse's own thought. `eleven_v3`, language "hi", stability 0.5, no tag.
- **Lessons:**
  - 10 s holds about 20 spoken words in three short lines. "Pachees / chhabbees" is over a second shorter than "twenty twenty-five / twenty-six", with the full years on screen.
  - `tools/stt_sarvam.py` crashes on Hindi output in a Windows console: set `PYTHONIOENCODING=utf-8`.
- Four more ideas pitched the same day, not made: agent red flags ("If an agent says this, walk away"), DataFlow ("Where does your degree go?"), name mismatch across documents, and a hospital-side roster reel.

**"Agent red flags" reel (2026-12-23), the fifth reel:**
- Reel Lab project `6895cec1-6aec-4851-b485-a6973f98e99b`. Files are in `clients/Axiona/Week - 3-10 jan/Reel - Agent Red Flags/` (teammate). Full v1: 33.2 s, ₹6.34, Ishan in calm Hinglish (language "hi", stability 0.5, no tag).
- A made-up chat window: messages pop in and get a red flag as the true line is spoken. `flags.py` times everything from `vo.json`, so new voice takes re-time the picture (run `flags.py render`, `bed.py`, and refresh `times.json`).
- Red (#C8453B) is used only for the flags, as the brief asks.
- Open: Axiona must be happy to be held to it; their older posts say "Fast-Track Approval".
- Ideas pitched and not made yet: DataFlow, name mismatch across documents, hospital-side roster.
