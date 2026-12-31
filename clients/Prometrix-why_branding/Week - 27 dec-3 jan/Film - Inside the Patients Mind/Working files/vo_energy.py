"""Energetic delivery (owner 30 Dec: Abbott's voice is fine, but the reading "feels sleepy, too lazy"; wants energetic, exciting,
commanding). Same words as script_lines.json; only emphasis (CAPS), punctuation and short per-sentence v3 tags change.
  python vo_energy.py <voice> <key> [--n 2]  -> out/vo/<voice>_<key>_<n>.mp3 (+ alignment in vo.json). Billed via credit_service."""
import asyncio, base64, json, os, re, sys
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402
HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]; TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {"abbottE": "AtEtJxZcH8TRn1nNhXol",   # Abbott
          # round 3 (owner 30 Dec: "any energetic voice ... news channel person type")
          "castlemore": "XjLkpWUlnhS8i7gGz3lZ", "daniel_news": "3WqHLnw80rOZqJzW9YRB", "robby": "vl67BWhZHh0QyG35TvXt",
          "pulse": "mhgBlD8CmCSdwLDOIJpA", "aaditya": "LQbs67CHbe7cOBfXGskQ"}
TEXT = {
 "s0": "[excited] Patients DON'T choose a doctor the way most doctors THINK they do! "
       "[confident] In this series, we look at TWELVE principles from psychology and marketing research. "
       "They explain HOW patients choose a doctor, WHY they come to trust one, and WHAT makes them remember and return! "
       "[excited] For each principle, we'll show what it means for YOUR practice, and how your online presence can help.",
 "s1": "[confident] Most patients CAN'T tell whether a diagnosis was right, or an operation was well done. They don't have the training. "
       "So, without realising it, they answer an EASIER question. [curious] Did this doctor LISTEN to me? Did I UNDERSTAND what was said? Did the clinic feel well run? "
       "[confident] Psychologists call this: substitution. For a doctor, it means your brand is EVERYTHING patients can see and judge. "
       "[excited] Today, much of that is ONLINE: your Google profile, your website, the way you explain a condition in a short video. "
       "Patients see ALL of this before they EVER meet you!",
}
def words(s): return re.sub(r"\[[^\]]*\]", "", s).lower().replace("\u2019", "'").split()
S = json.loads((HERE / "script_lines.json").read_text(encoding="utf-8"))
for k, t in TEXT.items():   # guard: same words as the approved script
    a = [re.sub(r"[^a-z0-9']", "", w) for w in words(t)]; b = [re.sub(r"[^a-z0-9']", "", w) for w in words(S[k]["vo"])]
    assert a == b, (k, [x for x in zip(a, b) if x[0] != x[1]][:5])

async def main(voice, key, n):
    VID = VOICES[voice]
    d = json.loads(LOG.read_text(encoding="utf-8")); have = len(d.get(f"{voice}_{key}", []))
    async with httpx.AsyncClient() as c:
        for i in range(have + 1, have + 1 + n):
            r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VID}/with-timestamps", params={"output_format": "mp3_44100_128"},
                             headers=_get_headers(), timeout=300,
                             json={"text": TEXT[key], "model_id": "eleven_v3", "language_code": "en", "voice_settings": {"stability": 0.0, "similarity_boost": 0.8}})
            if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
            j = r.json(); p = VOD / f"{voice}_{key}_{i}.mp3"; p.write_bytes(base64.b64decode(j["audio_base64"]))
            cost = await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(TEXT[key]),
                                                   endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
            d = json.loads(LOG.read_text(encoding="utf-8")); d.setdefault(f"{voice}_{key}", []).append({"n": i, "file": p.name, "chars": len(TEXT[key]), "text": TEXT[key], "alignment": j.get("alignment")})
            LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8"); print(p.name, len(TEXT[key]), "chars", cost, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]; n = 2
    if "--n" in a: i = a.index("--n"); n = int(a[i + 1]); a = a[:i] + a[i + 2:]
    asyncio.run(main(a[0], a[1], n))
