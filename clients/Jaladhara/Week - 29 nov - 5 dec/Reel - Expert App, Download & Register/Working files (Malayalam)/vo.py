"""Malayalam narration for the Jaladhaara Expert reel (ElevenLabs v3, Creative), billed via credit_service.
  python vo.py audition <voice_key>...      -> out/vo/aud_<voice>.mp3 (the hook line)
  python vo.py take <voice_key> <line>... [--n 2]  -> out/vo/<line>_<n>.mp3, alignment kept in vo.json
  python vo.py upload                       -> uploads the picks in vo_pick.json to the CAST project
Each Hindi line had a slot in the original timeline; a Malayalam line must fit its slot (WINDOW) so the taps still land."""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VO = HERE / "vo.json"; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True)
PID = "197ef676-f593-4cf4-8bd5-ad94af5bf337"
BASE = f"http://localhost:3001/api/reel-lab/projects/{PID}"
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
MODEL = "eleven_v3"
VOICES = {   # native Malayalam voices from the ElevenLabs library
    "ajay": "yK5OyHRDkLof80lsqkUP",       # Ajay - Engaging Malayalam tone (male, informative)
    "amal": "9vXHtvwThRIkqqC4GqoK",       # Amal Suresh - Calm (male, explanation videos)
    "abhilash": "TyWXr0PTH6rgkJ5wKSZe",   # Abhilash S - Fun, Encouraging Friend (male)
    "sunaina": "8VTILyp3oibFrXwPpZJQ",    # Sunaina - Relatable Reels Creator (female)
}
# English UI words stay in Latin (as Malayalis say them); the brand in Malayalam script so it is said right
LINES = {
    "hook": "[warmly] Groundwater expert ആണോ? [short pause] എങ്കിൽ, ജലധാര Expert app-ൽ നിങ്ങളുടെ account തുടങ്ങാം.",
    "download": "Play Store തുറക്കൂ… 'ജലധാര Expert' search ചെയ്യൂ, install ചെയ്യൂ… എന്നിട്ട് open.",
    "launch": "Location allow ചെയ്യൂ… എന്നിട്ട് 'Sign Up' tap ചെയ്യൂ.",
    "s1": "ആദ്യ step — നിങ്ങളുടെ basic വിവരങ്ങൾ: പേര്, mobile, designation… പിന്നെ password.",
    "s2": "രണ്ടാമത് — നിങ്ങളുടെ qualification, experience.",
    "s3": "മൂന്നാമത് — certificates, survey equipment… പിന്നെ നിങ്ങളുടെ survey fee.",
    "s4": "നാലാമത് — KYC-ക്ക്, PAN-ഉം Aadhaar-ഉം.",
    "s5": "ഒടുവിൽ — നിങ്ങളുടെ service area. Declarations tick ചെയ്യൂ… എന്നിട്ട് 'Complete Registration'.",
    "otp": "Mobile-ൽ വന്ന OTP നൽകൂ… എന്നിട്ട് 'Verify and Register'.",
    "close": "[warmly] കഴിഞ്ഞു! ഇനി survey bookings… നേരെ നിങ്ങളുടെ phone-ൽ.",
    "cta": "ഇന്നുതന്നെ download ചെയ്യൂ — ജലധാര Expert.",
}
# where each Hindi line started in the timeline, and how long its slot was (to the next line / the end)
START = {"hook": 0.317, "download": 6.417, "launch": 12.947, "s1": 16.617, "s2": 23.717, "s3": 27.417, "s4": 32.717,
         "s5": 36.367, "otp": 44.117, "close": 49.317, "cta": 53.217}
END = 57.933
_k = list(START); WINDOW = {k: round((START[_k[i + 1]] if i + 1 < len(_k) else END) - START[k], 2) for i, k in enumerate(_k)}


async def tts(c, voice, text):
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[voice]}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": MODEL, "language_code": "ml", "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:400]); sys.exit(1)
    d = r.json()
    await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice, "lang": "ml"})
    return base64.b64decode(d["audio_base64"]), d.get("alignment") or {}


def seconds(al):
    e = al.get("character_end_times_seconds") or [0]; return round(e[-1], 2)


async def audition(voices):
    async with httpx.AsyncClient() as c:
        for v in voices:
            mp3, al = await tts(c, v, LINES["hook"]); (VOD / f"aud_{v}.mp3").write_bytes(mp3)
            print(v, seconds(al), "s (Hindi slot", WINDOW["hook"], ")", flush=True)


async def takes(voice, keys, n):
    vo = json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}
    async with httpx.AsyncClient() as c:
        for k in keys:
            have = len(vo.get(k, []))
            for j in range(have + 1, have + 1 + n):
                mp3, al = await tts(c, voice, LINES[k]); p = VOD / f"{k}_{j}.mp3"; p.write_bytes(mp3)
                vo.setdefault(k, []).append({"n": j, "voice": voice, "file": p.name, "text": LINES[k], "seconds": seconds(al), "alignment": al})
                VO.write_text(json.dumps(vo, indent=1, ensure_ascii=False), encoding="utf-8")
                print(k, j, seconds(al), "slot", WINDOW[k], "OVER" if seconds(al) > WINDOW[k] else "", flush=True)


def upload():
    pick = json.loads((HERE / "vo_pick.json").read_text(encoding="utf-8"))
    with httpx.Client(timeout=120) as c:
        for k, p in pick.items():
            if p.get("id"): continue
            f = VOD / p["file"]
            a = c.post(f"{BASE}/assets/audio", files={"file": (f"ml_{f.name}", f.read_bytes(), "audio/mpeg")}).json()["data"]
            p["id"], p["seconds"] = a["id"], a.get("duration_seconds"); print(k, a["id"], a.get("duration_seconds"))
    (HERE / "vo_pick.json").write_text(json.dumps(pick, indent=1, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "audition": asyncio.run(audition(args or list(VOICES)))
    elif cmd == "take":
        n = 2
        if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
        asyncio.run(takes(args[0], args[1:] or list(LINES), n))
    elif cmd == "upload": upload()
    elif cmd == "windows": print(WINDOW)
