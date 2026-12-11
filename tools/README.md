# Shared tools

| Script | What it does | Run with |
|---|---|---|
| `add_watermark.py <project_id> [--replace ids] [--render out.mp4]` | adds the colour Prometrix "P" (`../brand/prometrix_P_color.png`) to a Reel Lab project's current timeline as an overlay, optionally exports | CAST's `backend\venv\Scripts\python.exe` (needs `httpx`) |
| `stt.py [--lang en] files…` | offline word check of voice takes (faster-whisper), with words per second | its own venv: `python -m venv sttenv` then `sttenv\Scripts\pip install faster-whisper numpy` (needs `ffmpeg` on PATH) |
| `stt_sarvam.py [--lang ml-IN] files…` | word check for Malayalam/Hindi/other Indic takes via Sarvam (uses `SARVAM_API_KEY` from CAST's `.env`; set `CAST_BACKEND` if CAST isn't at `d:/My Agent/CAST/backend`) | CAST's backend venv Python |

The virtual environments are not in git; create them on each machine.
