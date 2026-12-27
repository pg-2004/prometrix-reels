"""v2 voice: one request per SCENE paragraph (never per line). ElevenLabs v3 with timestamps, billed via CAST credit_service.
  python vo2.py <voice> <scene ...> [--n 1] [--stab 0.0]   -> out/vo/<voice>_<scene>_<n>.mp3, alignment in vo2.json"""
import asyncio, base64, json, os, re, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402
HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo2.json"
PID = json.loads((HERE.parent / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {"mcv": "uju3wxzG5OhpWcoi3SMy", "nathaniel": "z7i51AlFqQJ8JzM16o7e", "bradford": "NNl6r8mD7vthiJatiJt1", "james": "EkK5I93UQWFDigLMpZcX",
          "george": "JBFqnCBsd6RMkjVDRZzb", "marcus": "F3hPNAbHQ6mTZdjfgZdb", "don": "JJCR1UICgHnHljtvu5uF", "severin": "ib8aaABAPZQpTo6hx8Jr", "georgef": "8g3yRGGwQdZMjSh79Uz4", "noxpion": "fcIq3w0vHfdGR6gA3DHr"}
def scenes():
    """S01..S21 narration from STORYBOARD.md: the tag after the heading + the quoted '>' lines."""
    out = {}; txt = (HERE / "STORYBOARD.md").read_text(encoding="utf-8")
    for m in re.finditer(r"^\*\*(S\d\d) [^\n]*?`(\[[^`]+\])`\s*\n((?:>.*\n?)+)", txt, re.M):
        body = " ".join(l[1:].strip() for l in m.group(3).strip().splitlines())
        out[m.group(1)] = f"{m.group(2)} {body}"
    return out
SC = scenes()
SC["AUD"] = "[excited] Then comes the idea that makes this book different from every other book on war! [emphatic] To fight and conquer in all your battles is NOT supreme excellence. [intense] Supreme excellence is breaking the enemy's resistance... without fighting. [confident] Best? Ruin their plan. Next? Break their alliances. Then, beat their army. And worst of all... attack a walled city. [powerful] The real masters? Their rivals gave up before it ever came to a fight!"
SC["OPEN"] = " ".join(SC[k] for k in ["S01", "S02", "S03", "S04"])
def log(key, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
async def take(c, voice, key, n, stab):
    text = SC[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[voice]}/with-timestamps", params={"output_format": "mp3_44100_192"},
                     headers=_get_headers(), timeout=300,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "en", "voice_settings": {"stability": stab, "similarity_boost": 0.8}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "stab": stab, "text": text, "alignment": d.get("alignment")}); print(p.name, len(text), flush=True)
async def main(voice, keys, n, stab):
    async with httpx.AsyncClient() as c:
        for k in keys:
            have = len(json.loads(LOG.read_text(encoding="utf-8")).get(f"{voice}_{k}", [])) if LOG.exists() else 0
            for i in range(have + 1, have + 1 + n): await take(c, voice, k, i, stab)
if __name__ == "__main__":
    a = sys.argv[2:]; n = 1; stab = 0.0
    if "--n" in a: i = a.index("--n"); n = int(a[i + 1]); a = a[:i] + a[i + 2:]
    if "--stab" in a: i = a.index("--stab"); stab = float(a[i + 1]); a = a[:i] + a[i + 2:]
    if sys.argv[1] == "show": [print(k, "|", v) for k, v in SC.items()]; sys.exit()
    asyncio.run(main(sys.argv[1], a, n, stab))
