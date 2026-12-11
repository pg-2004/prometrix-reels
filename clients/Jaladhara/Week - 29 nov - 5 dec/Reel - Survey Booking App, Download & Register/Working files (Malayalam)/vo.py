"""Jaladhaara Survey Booking how-to reel, MALAYALAM version: narration in Ajay (ElevenLabs library, native Malayalam, v3 Creative),
the voice of the Expert reel's Malayalam version; billed via credit_service. Own Reel Lab project.
  python vo.py setup                  -> creates the 9:16 Reel Lab project (state.json)
  python vo.py take <line>... [--n 2] -> records takes, uploads each, keeps alignment in vo.json"""
import asyncio, base64, json, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
import os; os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; STATE = HERE / "state.json"; VO = HERE / "vo.json"; (HERE / "out" / "vo").mkdir(parents=True, exist_ok=True)
BASE = "http://localhost:3001/api/reel-lab"
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
MODEL, VOICE = "eleven_v3", "yK5OyHRDkLof80lsqkUP"          # Ajay - Engaging Malayalam tone; the only voice that said ജലധാര right
LANG = "ml"
LINES = {   # Malayalam; English app words in Latin (as Malayalis say them); ജലധാര in Malayalam script so it is said right
    "hook": "[warmly] നിങ്ങളുടെ സ്ഥലത്ത് groundwater survey വേണോ? [short pause] എങ്കിൽ, ജലധാര app-ൽ നിങ്ങളുടെ account തുടങ്ങാം.",
    "download": "Play Store-ൽ 'ജലധാര Survey Booking' search ചെയ്യൂ… [short pause] install ചെയ്യൂ… എന്നിട്ട് open.",
    "location": "Location allow ചെയ്യൂ… നിങ്ങളുടെ അടുത്തുള്ള experts-നെ കണ്ടെത്താൻ.",
    "login": "പിന്നെ നിങ്ങളുടെ mobile number നൽകൂ… എന്നിട്ട് verification code ഉപയോഗിച്ച് login ചെയ്യൂ.",
    "profile": "നിങ്ങളുടെ പേര് നൽകൂ… എന്നിട്ട് 'Complete and Continue' tap ചെയ്യൂ.",
    "agree": "User agreement വായിച്ച്, tick ചെയ്യൂ… എന്നിട്ട് 'I Agree' tap ചെയ്യൂ.",
    "home": "[warmly] കഴിഞ്ഞു! [short pause] കൃഷി, വീട്, commercial, industrial — ഏതിനായാലും, survey… ഇനി ഇവിടെനിന്ന് book ചെയ്യാം.",
    "notice": "Survey bookings… ഡിസംബർ പതിനഞ്ച് മുതൽ.",
    "cta": "ഇന്നുതന്നെ download ചെയ്യൂ — ജലധാര.",
}

def setup():
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    if not s.get("project_id"):
        r = httpx.post(f"{BASE}/projects", json={"title": "Jaladhaara Survey Booking — Download & Register, Malayalam (9:16)", "mode": "studio",
                       "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}, timeout=60)
        r.raise_for_status(); s["project_id"] = r.json()["data"]["id"]; STATE.write_text(json.dumps(s, indent=2))
    print("project", s["project_id"])

async def take(c, key, n):
    pid = json.loads(STATE.read_text())["project_id"]; text = LINES[key]
    body = {"text": text, "model_id": MODEL, "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}}
    if LANG != "auto": body["language_code"] = LANG
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICE}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180, json=body)
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:400]); sys.exit(1)
    d = r.json(); mp3 = base64.b64decode(d["audio_base64"])
    await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": pid, "voice": "ajay", "lang": LANG})
    p = HERE / "out" / "vo" / f"{key}_{n}.mp3"; p.write_bytes(mp3)
    u = await c.post(f"{BASE}/projects/{pid}/assets/audio", files={"file": (p.name, mp3, "audio/mpeg")}, timeout=120)
    u.raise_for_status(); a = u.json()["data"]
    vo = json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}
    vo.setdefault(key, []).append({"n": n, "id": a["id"], "seconds": a.get("duration_seconds"), "file": p.name, "text": text,
                                   "lang": LANG, "alignment": d.get("alignment") or {}})
    VO.write_text(json.dumps(vo, indent=1, ensure_ascii=False), encoding="utf-8")
    print(key, n, a["id"], a.get("duration_seconds"), flush=True)

async def main(keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys:
            have = len((json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}).get(k, []))
            for n in range(have + 1, have + 1 + takes): await take(c, k, n)

if __name__ == "__main__":
    if sys.argv[1] == "setup": setup()
    else:
        args = sys.argv[2:]; n = 2
        if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
        if "--lang" in args: i = args.index("--lang"); LANG = args[i + 1]; args = args[:i] + args[i + 2:]
        asyncio.run(main(args or list(LINES), n))
