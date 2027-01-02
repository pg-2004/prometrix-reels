# CAST issues found while making reels

Add one entry per problem. The owner fixes CAST in the CAST repo and marks the entry done.

Format:

```
## <date>: <short title>  [open | fixed <commit>]
- Where: page / route / script
- What happened: …
- Workaround used: …
```

## Known, still open

## 2026-12-17: Reel Lab can't make a 4:5 project (WhatsApp)  [open]
- Where: `routes/reel_projects.py` `_resolve_choice` (create and PATCH) checks `aspect_ratio` against the video model's shapes (`services/video_models.py`: 9:16, 16:9, 1:1). The renderer itself (`reel_render.output_size`) would handle "4:5" (1080×1350).
- What happened: the BEACON WhatsApp clip is 4:5 (WhatsApp/Meta template cards are 1080×1350), but its Reel Lab project could only be 9:16 (project bbca4bbf).
- Workaround used: the CAST project holds the 9:16 version; the 4:5 WhatsApp file is made outside CAST with the same picture stage and CAST's exported music track. Likely fix: allow editor-only shapes (4:5, and maybe 3:4) for `studio` projects that upload their own clips, independent of the generation model's shapes.

## 2026-11-20: export loses frames  [fixed 2026-12-12, not committed yet]
- Where: Reel Lab export (`reel_render`).
- What happened: trims at whole seconds come out a frame short, and later video drifts from its audio.
- Workaround used: see `playbook/reel-export-trim-bug.md`.

## 2026-12-15: Sarvam TTS cost report rejected (HTTP 409)  [open]
- Where: `services/credit_service.record_tts` → `https://prometrix.ai/api/v1/cost-computation/report`, called with `model_name="bulbul:v3"` (a reel's `vo.py`, Sarvam "priya" by direct API).
- What happened: every Sarvam call printed "credit: report to Prometrix failed for model='bulbul:v3': 409 Conflict". The ElevenLabs `eleven_v3` reports in the same run went through. The local log (`generated_audio/cast_credit_tx.log`) records each Sarvam call at ₹0.00. 18 calls on RightStep "aur kya?" (project 02188b66).
- Workaround used: none needed for the reel: the audio was made. Sarvam is listed at ₹0 in the reel's notes. Likely fix: add `bulbul:v3` to the cost-computation model list with its real price, or check why the server answers 409 (a duplicate request id?).

## 2026-12-12: speech-to-speech cost report rejected (HTTP 422)  [open]
- Where: `services/credit_service.record_tts` → `https://prometrix.ai/api/v1/cost-computation/report`, called with `model_name="eleven_multilingual_sts_v2"` (the reels' `sts.py`).
- What happened: each speech-to-speech call printed "credit: report to Prometrix failed … 422 Unprocessable Entity". The audio was made, but the cost was not recorded centrally. Two calls on TCT "Nuskhe" (project 650b356a, 12 Dec). Again on 15 Dec: 10 calls on Achievers "Booking itni aasaan" (project 5cbf56ec). Again on 24 Dec: 6 calls on Dr Pradhan "Prostate Or Cancer" opening sample (project 7c0f8152). Again on 29-30 Dec: 8 calls on Dr Pradhan "Kidney Stone" (project 0f761ac8). Again on 31 Dec: 2 calls on Kreo "The Calm Desk" (project 60af5043). Again on 2 Jan 2027: 3 voice-audition calls on Prometrix VIDYA "Owner Ya Clerk" (project 327aa58b); the local log shows `cost_inr` 0.0 for these.
- Also: `sts.py` / alignment calls that go straight to ElevenLabs (e.g. `/v1/forced-alignment`) have no cost report at all.
- Workaround used: none. The costs are listed by hand in the reel's notes so the owner can reconcile the wallet. Likely fix: add the STS model (and forced alignment) to the cost-computation model list, or map STS to a known TTS model name.

## 2026-12-11: no pop-in animation for text and image overlays  [open]
- Where: Reel Lab Editor (`editor.js`) and export (`reel_render.py`).
- What happened: an overlay or text item can only appear at its start time and vanish at its end. There is no pop, fade or slide, so a sample reel's animated pills and chips can't be matched (Edu Consultancy Reel 1).
- Workaround used: a synthesized pop sound on each pill or chip as it appears. Suggested fix (from the Edu PLAN): a "pop in" option, a quick fade plus a scale from 85% to 100%, using ASS `\fad` and `\t` in `reel_render.py` and the same effect in the `editor.js` preview. About half a day of work.
- Again on 19 Dec (Axiona Consulting "Workforce Partner", project 62a788ea): the user asked for "good animation and transitions". Every text and the logo were baked into the uploaded picture with animation (`fx.py`: rise, glow, numeral pop with a gold rule, caps reveal, light sweep, button pop with sheen; gold-edged diagonal wipes between clips). Cost of the workaround: the words can't be edited in the CAST editor any more; a change means editing `pic.py` and re-rendering.

## 2026-12-12: the editor exports at most 3 minutes  [fixed 2026-12-12, not committed yet: now 10 min, 150 clips, 500 texts, 150 audio]
- Where: `backend/services/reel_timeline.py`, `MAX_EXPORT_SECONDS = 180`.
- What happened: "The Doctor Is In" episodes are 4 to 5 minutes, so one project can't export a whole episode.
- Workaround planned: build the episode as two projects and join the two exports.

## 2026-12-14: export stalls on a slow connection, because it downloads every source again  [open]
- Where: `backend/services/reel_render.py`, `render_project` (`_fetch_to` for every clip, image and audio, 4 at a time, into a new temp folder).
- What happened: "The Doctor Is In" (174.5 s, 34 shots, 39 audio items, about 60 sources and 300 MB) sat at 1% for 20 minutes while S3 gave 37 KB/s. The same files were on this machine, uploaded minutes before. The export then has to upload its result to S3, and the person has to download it again.
- Workaround used: `local_render.py` in the podcast's working files runs CAST's own export code (`build_ffmpeg_args`, `_stack_sources`, `run_ffmpeg`, `finish_audio`) on the local copies. Nothing in CAST or its database changes. It took 1.5 to 2.5 minutes, and its file matched CAST's server export of the same timeline frame for frame (PSNR infinite, same loudness).
- Suggested fix: keep a local cache of uploaded sources by S3 key (uploads already pass through the backend), and read from it before fetching. Show "downloading sources n of N" instead of 1%.

## 2026-12-17: Reel Lab export re-normalises a music-only mix, so the audio volume slider does nothing [open]
When a Reel Lab timeline's only sound is one music item, the export measures the mix and brings it back to -14 LUFS (`reel_render.finish_audio`), so a music volume of 0.25 exports as loud as 1.0. Found making the Prometrix campaign clips (the owner wanted the music at 25 %). Workaround: the final re-encode in `clients/prometrix-campaign/_pipeline/cast_run.py` applies `volume=0.25` after CAST's export. Wanted: a way to keep a quiet mix (for example normalise only when the volume is 1.0, or a "keep my levels" switch on export).

## 2026-12-26: Suno music fails silently, the bridge now wants a callBackUrl [open]
- Where: `backend/services/audio_providers.py`, `generate_music` (POST `/api/v1/generate`).
- What happened: the Suno bridge answers HTTP 200 with `{"code":400,"msg":"Please enter callBackUrl.","data":null}`. The code only checks the HTTP status, finds no `taskId`... in my run a script copying its logic then polled `record-info` with `taskId=None` for 16 minutes and exited 0 with no track. Nothing was billed (the submit was refused).
- Workaround used: Creative Hands Gold Foil teaser, `Working files/music.py` sends the same body plus `"callBackUrl": "http://localhost/suno-callback"` (a dummy, nothing is sent out), then polls `record-info`; it returned two V5 tracks of about 2 minutes in under a minute.
- Suggested fix: send a `callBackUrl` (configurable, a dummy is fine if polling is used), and treat a body `code` other than 200, or a missing `taskId`, as an error right away instead of polling.
- Also: Suno generations are not logged in `credit_service` (there is no `record_music`), so they do not show in the shared wallet.

## 31 Dec 2026: export fails twice over on the teammate's machine (Konkan "Countdown 2027")
- CAST's Export (POST /render) fails with "The export failed while processing the video" (the known ffmpeg 9 `-filter_complex_script` problem).
- The workaround `cast_export.py` now also fails: `psycopg_pool.PoolTimeout: couldn't get a connection after 30.00 sec`, even a plain
  `SELECT 1` through `reel_project_store.get_db_connection()`, while CAST servers are running (the API itself answers fine). It looks like the
  running servers' pools use up the database's connection limit, so a second process can't get one.
- Done instead: mixed the MP4 locally with ffmpeg from the same timeline. Asks: fix the ffmpeg 9 export, and lower the pool size or let the export run through the API.

## 2026-12-31: local export (`cast_export.py` → `reel_render.render_project`) fails with `psycopg_pool.PoolTimeout`
Achievers "Sorted." reel, project e1c2bf28. The running server answered the same project (GET/PUT timeline 200), but a separate process calling `get_db_connection()` timed out after 30 s, three times in a row over a few minutes. Worked around by mixing the saved timeline with ffmpeg (`mix_local.py` in that reel). Asks: why a second process can't get a pool connection (pool size / DB limit?), and a render path that doesn't need its own DB connection.

## 2026-12-31: shared database refuses connections ("too many clients already")  [open]
- Where: `services.reel_project_store.get_db_connection` (the local export script `cast_export.py`, which reads the project row), against the shared Postgres in `backend/.env`.
- What happened: every connection failed with `FATAL: sorry, too many clients already`, then `psycopg_pool.PoolTimeout` after 30 s. It lasted about 4 minutes, and the 4th retry worked. The running CAST server kept answering API calls meanwhile (it already held pooled connections).
- Workaround used: retry once a minute. Likely fix: lower each process's pool size (`min_size`/`max_size`) or raise `max_connections` on the server; several machines and scripts each open their own pool.

## 2026-12-31: finished Omni clips (and one still) logged at ₹0 in the credit log  [open]
- Where: the credit log (`backend/generated_audio/cast_credit_tx.log`) for Kreo "The Calm Desk" (project 60af5043).
- What happened: five Omni clips were made in parallel. c6 (₹56) and the retried c4 (₹70) were logged correctly. c3, c7 and c8 (6 s each, ready, downloaded and used) were logged with `cost_inr: 0.0`, and so was the still s4 (made in a row of three). The wallet understates the reel by about ₹127.50.
- Workaround used: the real cost is listed by rate in the reel's notes, for the owner to reconcile. Likely cause: the cost lookup fails under concurrent requests, or a per-request price cache is missed. Check whether the actual provider bill matches.

