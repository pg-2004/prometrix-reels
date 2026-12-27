"""Dr Pradhan's or Piyush's clone reads a line that has no lips on screen (over a full-screen visual). Same voice and logging as sts.py.
  python tts.py <out_prefix> <pradhan|piyush> <file with the line, Devanagari> [takes]   -> out/vo/<out_prefix>_<n>.mp3"""
import asyncio, sys
from pathlib import Path
import sts
from sts import ELEVENLABS_BASE_URL, PID, STATE, TENANT, VOD, _get_headers, credit_service, httpx
MODEL = "eleven_v3"
async def main(prefix, who, f, n=2):
    line = Path(f).read_text(encoding="utf-8").strip()
    async with httpx.AsyncClient(timeout=300) as c:
        for i in range(1, int(n) + 1):
            r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{STATE['voices'][who]}", params={"output_format": "mp3_44100_192"}, headers=_get_headers(),
                             json={"text": line, "model_id": MODEL, "voice_settings": {"stability": 0.5, "similarity_boost": 0.9, "style": 0.0, "use_speaker_boost": True}})
            if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
            (VOD / f"{prefix}_{i}.mp3").write_bytes(r.content)
            await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(line), endpoint="/reel-lab/assets/voiceover", metadata={"project_id": PID, "voice": who})
            print(prefix, i, len(r.content), flush=True)
asyncio.run(main(*sys.argv[1:]))
