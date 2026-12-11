<!-- Word check for voice takes without Gemini — stt.py (faster-whisper, offline) for English, stt_sarvam.py (Sarvam saarika) for Malayalam/Indic -->

Built 2026-12-08 for the Jaladhaara English reel, after the user said not to use Gemini for that job.
- Run `C:\Users\Admin\Desktop\CLIENT\_tools\sttenv\Scripts\python.exe C:\Users\Admin\Desktop\CLIENT\_tools\stt.py [--lang en|hi|auto] [--model small] take1.mp3 ...`.
- It prints the transcript, each word's time and words per second.
- It decodes through ffmpeg, because the bundled `av` build rejects faster-whisper's own `open()` arguments.
- The `small` model hears English well and reports a Devanagari brand name in Latin (जलधारा came back as "Jaldhara").
- With `--lang hi` on English audio it returns garbage, so match the language to the take.
- Its word start times run early after pauses. For timing, trust speech onsets from the loudness envelope over both Whisper and the ElevenLabs alignment.

See [video-director-method](../playbook/video-director-method.md) (step 4: transcribe every take), [reel-voice-clarity](../playbook/reel-voice-clarity.md).

**Malayalam and other Indic languages:** Whisper is weak on these.
- Use `backend/venv/Scripts/python.exe C:\Users\Admin\Desktop\CLIENT\_tools\stt_sarvam.py [--lang ml-IN] take.mp3 ...`.
- It calls Sarvam `/speech-to-text` with `saarika:v2.5` and CAST's SARVAM_API_KEY. Each take must be under 30 s.
- English words come back transliterated into Malayalam script. A stumble shows up as a garbled word (e.g. "കമർമർഷ്യൽ").
- It costs about ₹30 an hour of audio, and Prometrix doesn't record it.
- `saarika:v2` is deprecated; the API names `saaras:v3` as its successor.
