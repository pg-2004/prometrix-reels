<!-- 2026-12-02 Malayalam version of the Jaladhaara Expert how-to reel in the SAME CAST project 197ef676; Ajay voice; burned-in subs replaced by redrawing the bottom strip -->

On 2026-12-02 the user asked for [jaladhaara-expert-howto-reel](../../../clients/Jaladhara/_notes/jaladhaara-expert-howto-reel.md) in Malayalam, in the same CAST project, with an ElevenLabs voice.

**The problem:** the Hinglish subtitles and the close/CTA lines are burned into the animation clip. The `jalaexp` scratch files, the screenshots and even the Downloads backup of that folder were gone.

**How it was solved:**
- `jalasurvey/stage/survey.html` is the same stage code, so the background is deterministic.
- The strip under the phone was redrawn with Malayalam text and pasted over the original frames:
  - y ≥ 1612;
  - y ≥ 1500 from 49.2 s, when the phone steps back.
- The phone-move times were fitted against the original frames. HOOK.phone is 4.9 and CLOSE.bas is **49.70** (not the VO start). CTA.at is 53.10.
- The phone's home screen and success screen were cut from the original frames.
- Error outside the text was ≤1.24 levels on every frame.

**Files:**
- Everything is in `CLIENT\Jaladhara\...\Reel - Expert App, Download & Register\Working files (Malayalam)\`: `band.py`, `timeline_ml.py`, `vo.py`, `check.py`, and `hindi_backup/` (the Hindi timeline, to restore).
- The Playwright venv is now durable at `CLIENT\_tools\pwenv`, which uses system Chrome.

**Voice:**
- ElevenLabs library voice **Ajay** (`yK5OyHRDkLof80lsqkUP`) on eleven_v3 with `language_code` "ml". He was the only one of 4 auditioned voices to say ജലധാര right. Sunaina and Amal said "Jaladhar".
- Library shared-voices search: `GET /v1/shared-voices?language=ml`.
- Malayalam runs about as long as Hindi. Only the launch line overran, so s1 was moved +0.4 s.
- Cost ₹15.06 (26 takes).

**Subtitles:** Malayalam script with English UI words in Latin, the brand in Latin. Noto Serif Malayalam is the fallback after Instrument Serif.

**Open:** the client needs a native Malayali to check the wording.
