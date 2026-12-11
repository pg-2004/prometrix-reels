"""Voice-over for the TCT "Ask Your Age" reel. ElevenLabs v3, English (Indian accent), reported via credit_service.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
import asyncio, base64, json, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
import os
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None

VOICES = {"alisha": "ftDdhfYtmfGP0tFlBYA1", "monika": "2zRM7PkgwBPiau2jvVXc", "riya": "vYENaCJHl4vFKNDYPr8y",
          "tripti": "MwUMLXurEzSN7bIfIdXF",
          "teddy": "XjGYkUkzth8BPs29fmcV", "mmouse": "dfZGXKiIzjizWtJ0NgPy", "dude": "fBD19tfE58bkETeiwUoC", "mark": "DUnzBkwtjRWXPr6wRbmL",
          "arfa": "N8CqI3qXFmT0tJHnzlrq", "vanishree": "TmPeb2hSxdVrThJLywkg", "kiara": "L2s8m9SlLFEtvsBA4vSf"}
LINES = {
    "hook": "[warmly] Your age changes every year. Your check-up list... doesn't.",
    "hook_old": "[warmly] Your age changes every year. [short pause] Your check-up list... doesn't.",
    "ask": "So... ask your age what it needs checking.",
    "d20": "Twenties. Eyes: one complete eye exam. Teeth: wisdom teeth, and a cleaning.",
    "d40": "Forties. Eyes: a first eye-pressure check. Teeth: a proper look at your gums.",
    "d50": "Fifties. Eyes: pressure, and dryness. Teeth: gums, and wear.",
    "d60": "Sixties. Eyes: a cataract check, and the retina. Teeth: denture fit, and dry mouth.",
    "d70": "Seventy plus. Eyes: a current prescription. Teeth: comfortable chewing.",
    "share": "[warmly] Parents in their sixties or seventies? Send them their card.",
    "end": "Save the series. A new card, every Tuesday.",
    "end2": "Save this... for your next check-up.",
    "b_eyes": "[excited] Eyes — with me!",
    "b_eyes2": "[excited] Eyes, with me!",
    "b_welcome": "[excited] Welcome to The Caring Touch!",
    # v4 (2026-12-07, TCT: "voice is slow and dull"): same words, upbeat tag, no comma before "and", exclamations on the decades
    "hook_e": "[cheerful] Your age changes every year. Your check-up list... doesn't.",
    "ask_e": "[cheerful] So, ask your age what it needs checking!",
    "d20_e": "[cheerful] Twenties! Eyes: one complete eye exam. Teeth: wisdom teeth and a cleaning.",
    "d40_e": "[cheerful] Forties! Eyes: a first eye-pressure check. Teeth: a proper look at your gums.",
    "d50_e": "[cheerful] Fifties! Eyes: pressure and dryness. Teeth: gums and wear.",
    "d60_e": "[cheerful] Sixties! Eyes: a cataract check and the retina. Teeth: denture fit and dry mouth.",
    "d70_e": "[cheerful] Seventy plus! Eyes: a current prescription. Teeth: comfortable chewing.",
    "share_e": "[cheerful] Parents in their sixties or seventies? Send them their card!",
    "end2_e": "[cheerful] Save this for your next check-up!",
}


def log(key, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


async def take(c, voice, key, n):
    text = LINES[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[voice]}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "en",
                           "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "text": text, "alignment": d.get("alignment")})
    ends = (d.get("alignment") or {}).get("character_end_times_seconds") or [0]
    print(p.name, f"{ends[-1]:.2f}s", flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
