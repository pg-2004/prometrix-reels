<!-- Standing instruction (2026-11-21): when making any reel, fix CAST bugs found and add missing features to CAST itself, not just work around them -->

On 2026-11-21 the user said: while making any reel they ask for in future, if I find an issue in CAST or feel a feature should exist, fix or build it in CAST as well, so the system keeps improving. Workarounds alone (e.g. trimming to 9.967 s, baking panels into PNGs, ffmpeg-muting a clip outside CAST) are not enough.

**Why:** the reels are real use of the product, so every workaround I need is something a normal user would hit too.

**How to apply:**
- Finish the reel first, using a workaround if needed.
- Then fix the root cause in the repo: small, tested changes, keeping parity rules (`timeline-core.js` ↔ `reel_timeline.py`) and tests.
- Report each fix with what to test.
- reel lab phased delivery still holds. Don't commit or push unless asked, and no paid generations to test a fix without OK.
- Keep each fix to one piece of work at a time rather than a big batch.

**Fixed 2026-11-25 (uncommitted, the user hasn't tested):** the export's audio ended at the last sound-carrying item, so a reel ending on an image end card had no audio for its last seconds. `reel_render` now pads the master with `apad=whole_dur=total`. There's a real-export test plus a graph assertion in `tests/test_reel_render.py` ([konkan-one-plug-reel](../clients/Konkan/_notes/konkan-one-plug-reel.md)).

**Also built 2026-11-25 (uncommitted):** Reel Lab Download buttons now save the file instead of opening a tab (`shared.js` `downloadFile` + a handler in `pages/reel-lab.js`). The editor voiceover has an optional **Style** box (`VoiceoverRequest.style` → ElevenLabs v3), with 2 tests in `test_reel_editor.py`. A long style gets read aloud; see [elevenlabs-v3-style-tags](../playbook/elevenlabs-v3-style-tags.md) (a guard is a candidate).

**Fixed 2026-11-26 (uncommitted):** `reel_timeline.MAX_AUDIO_ITEMS` 12 → 40. The old cap silently dropped every audio item past 12 on save (a narrated reel lost 10 voice lines); test `test_a_narrated_reel_keeps_all_its_audio`. Other caps silently truncate too (text 40, overlay 30, video 50) — a warning in the editor is a candidate.

**Fixed 2026-11-26 (uncommitted):** `MAX_TEXT_ITEMS` 40 → 120, because a countdown is one text per number; test `test_a_countdown_keeps_every_number` ([lexai-vidya-red-light-reel](../clients/Prometrix/_notes/lexai-vidya-red-light-reel.md)).

**Fixed 2026-11-26 (uncommitted): export loudness** ([rightstep-ten-years-reel](../clients/RightStep/_notes/rightstep-ten-years-reel.md)).
- The master's one-pass `loudnorm=I=-14:LRA=11` behaves as an automatic gain control once a quiet stretch runs past about 4 s. It undid the editor's volumes: an end tone at 0.5 or 0.1 came out identical, and lowering the ticks made the pauses louder.
- `reel_render` now renders PCM into `mixed.mov` and measures with `ebur128`. `finish_audio` then applies one fixed gain to -14 LUFS (capped so peaks go at most 6 dB into the limiter), runs `alimiter`, writes AAC once and copies the video.
- Tests `TestLoudness` and `TestFinishAudio`: a 9 s quiet stretch keeps its 20 dB drop; the old filter gave 14.4.
- Side effect: Omni clip audio sits near -40 LUFS, so reels now get about +20–26 dB, and a hand-placed SFX must be set quiet (end tone 0.01, clock 0.04).

**Found 2026-11-26, not fixed:**
- An audio asset shorter than `MIN_ITEM_SECONDS` (0.3 s) is silently dropped from the timeline, so a click or tick SFX vanishes. Pad it, or fix the normalizer.
- Prometrix has no `api_models` row for `bulbul:v3`, so every Sarvam TTS call in CAST, the podcast path included, gets a 409 and is unbilled. Needs a Prometrix migration (see prometrix cast billing rows).
- The editor Voiceover offers only ElevenLabs, not Sarvam's Indian voices.
- A single countdown or counter text item would be nicer than 60 texts.

**Built 2026-11-27 (uncommitted, the user asked for it): new transitions.** "slide_left", "slide_up" and "wipe_left" join cut/crossfade/fade_black:
- `reel_timeline.TRANSITIONS`;
- `reel_render.XFADE` (ffmpeg slideleft/slideup/wipeleft; directions checked by sampling frames);
- editor.js `TRANSITIONS` chips plus `applyBlend` CSS transform/clip-path preview;
- tests: normalize, a graph test for each kind, and a real export (red/green halves mid-slide).

The user thought CAST had no transitions; crossfade and fade-black were already on the ⇄ button. A slide fixes a hard cut between two identical-looking frames that reads as "magic".

**Found 2026-11-27, not built** ([rightstep-ghar-wali-lines-reel](../clients/RightStep/_notes/rightstep-ghar-wali-lines-reel.md)):
- The editor can't animate a still: no push-in/Ken Burns, no pop or slam for overlays. I rendered those outside and uploaded them as clips.
- Captions follow the voiceover's own script, so a Devanagari voiceover gives Devanagari captions. A Roman transliteration option would help Hinglish reels.

Known candidates from the 2026-11-14 to 11-21 reels:
- the export frame drift ([reel-export-trim-bug](../playbook/reel-export-trim-bug.md));
- text and overlay items without an id get `""`;
- multi-line text backgrounds draw stepped per-line boxes;
- no way to mute a range of a clip in the editor;
- no music generation;
- the stored clip `duration_seconds` is the audio length, not the picture length.

**Found 2026-12-01, not fixed: concurrent credit reports fail and are lost.** In project 9eb369fb, clips that finished in the same second had their reports fail together. That happened twice: 08:29:21 UTC (3 clips) and 09:34:02 (2 clips). Every `POST /cost-computation/report` got HTTP 500. `credit_service.record` logs a warning and `cost_inr 0.0` and never retries, so 28 s of Omni (about ₹196) went unbilled. Single reports never failed, which points to a race in Prometrix's wallet or ledger write. Before adding a retry, find out whether Prometrix deduplicates on `request_id`; a 500 after commit plus a retry would bill twice. ElevenLabs Music and sound-effect calls made from scratch scripts bypass `credit_service` entirely.

**Found 2026-12-07, not fixed: in Clip Studio, Frames + @mentions makes the first frame loose.** When a clip has a first frame and references whose roles are worded in the prompt, `roles_in_prompt` sends no Omni `task`. Omni then treated the first frame as a look reference and reset the pose: TCT clip e34fdb26, ₹21 wasted. The same prompt with no refs (image_to_video) started exactly on the frame. Candidate fixes: warn in the composer when a first frame and mentions are combined, or keep `image_to_video` when a first frame is present. Test with one paid clip first.
