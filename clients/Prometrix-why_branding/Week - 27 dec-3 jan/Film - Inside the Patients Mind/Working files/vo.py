"""Voice-over for Inside the Patient's Mind. ElevenLabs v3, Nivaan A, English (language_code en, stability 0.0, [warmly]),
the same settings as the KreoDental explainer. One paragraph per section, word for word from script_lines.json.
Billed via credit_service to this film's project.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json
Voices: nivaan (sample v1, v3 stability 0.0 [warmly]); kishan (leader voice after the owner's feedback, v3 stability 0.5, no tag)."""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {"nivaan": ("UksqaCE9jifDW7sC50OM", 0.0, "[warmly] "), "kishan": ("37frHvUllvzviJDpT2Qa", 0.5, ""),
          # round 2 (owner 30 Dec: Abbott, "exciting, commanding, authority"): v3 Creative (stability 0.0) with a short tag
          "abbott": ("AtEtJxZcH8TRn1nNhXol", 0.0, "[confident] "), "abbott_x": ("AtEtJxZcH8TRn1nNhXol", 0.0, "[excited] ")}
SCRIPT = json.loads((HERE / "script_lines.json").read_text(encoding="utf-8"))
LINES = {k: v["vo"].replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"') for k, v in SCRIPT.items()}


def log(key, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


async def take(c, voice, key, n):
    vid, stab, tag = VOICES[voice]; text = tag + LINES[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{vid}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=300,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "en",
                           "voice_settings": {"stability": stab, "similarity_boost": 0.8}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "chars": len(text), "text": text, "alignment": d.get("alignment")}); print(p.name, len(text), "chars", flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
