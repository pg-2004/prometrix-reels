"""Voice for the RAG explainer (side project). ElevenLabs v3, Nivaan A, Hindi in Devanagari with English words in Latin,
language_code hi, stability 0.0, one short tag on every line (one tone through the film). Billed via credit_service.
  CAST venv python vo.py [key...] [--n 2]   -> out/vo/<key>_<n>.mp3, alignment + billed cost in vo.json"""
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
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICE, STAB, TAG = "UksqaCE9jifDW7sC50OM", 0.0, "[excited] "                   # Nivaan A
LINES = {
    "l01": "पाँच सौ page की PDF डाली... और तीन second में answer?",
    "l02": "वो भी page number के साथ। ये होता कैसे है?",
    "l03": "सच ये है, AI पूरी PDF पढ़ती ही नहीं। वो उसे छोटे टुकड़ों में तोड़ती है, और सिर्फ़ पाँच पढ़ती है।",
    "l04": "पर छह सौ में से सही पाँच कौन से... ये पता कैसे चलता है?",
    "l05": "इसको कहते हैं रैग। पहले ढूँढो, फिर जवाब लिखो।",
    "l06": "और इसके पीछे हैं छह steps.",
    "l07": "Step one. Upload होते ही server PDF से text निकालता है। और अगर page scanned photo है, तो OCR उस photo को पढ़ के text बना देता है।",
    "l08": "Step two. ये text छोटे pieces में काटा जाता है, इन्हें chunks कहते हैं। एक chunk, लगभग चार सौ words. और हर cut थोड़े overlap के साथ, ताकि कोई line बीच में ना टूटे।",
    "l09": "पाँच सौ pages... around छह सौ chunks.",
    "l10": "Step three. हर chunk जाता है एक embedding model में, और बाहर आते हैं पंद्रह सौ छत्तीस numbers. ये numbers words नहीं, मतलब पकड़ते हैं।",
    "l11": "इसलिए, claim कब तक करना है, और, कितने दिन में report करना है... words अलग, पर numbers पास-पास।",
    "l12": "Step four. सारे chunks के numbers, page number के साथ, एक vector database में save होते हैं। और ये सब upload के time पे ही हो जाता है।",
    "l13": "Step five. अब आप सवाल पूछते हो। आपका सवाल भी numbers में बदलता है, और database ढूँढता है, कौन से chunks इसके सबसे close हैं।",
    "l14": "छह सौ से एक-एक करके compare? नहीं। एक index, कुछ hops में, top पाँच ढूँढ लेता है। Milliseconds में।",
    "l15": "Step six. ये पाँच chunks और आपका सवाल मिल के बनते हैं एक prompt: सिर्फ़ इस context से जवाब दो। और LLM, जो answer लिखने वाला model है, बस यही prompt पढ़ता है।",
    "l16": "इसलिए answer आता है... page number के साथ।",
    "l17": "पर अगर search गलत chunk ले आए? सवाल accident का था, chunk theft का मिला। तो answer भी गलत।",
    "l18": "इसको fix कैसे करोगे? Comment में बताओ। और ये reel उस दोस्त को भेजो, जो हर PDF AI को देके सोचता है... हो गई पढ़ाई।",
}


def load():
    return json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}


def log(key, entry):
    d = load(); d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


async def take(c, key, n):
    text = TAG + LINES[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICE}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=300,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "hi",
                           "voice_settings": {"stability": STAB, "similarity_boost": 0.8}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    cost = await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                           endpoint="/reel-lab/assets/voiceover (script)", metadata={"project": "side: RAG explainer", "voice": "nivaan"})
    log(key, {"n": n, "file": p.name, "chars": len(text), "cost_inr": cost, "text": text, "alignment": d.get("alignment")})
    print(p.name, len(text), "chars", f"Rs {cost:.2f}", flush=True)
    return cost


async def main(keys, takes):
    tot = 0.0
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = len(load().get(k, []))
            for n in range(h + 1, h + 1 + takes): tot += await take(c, k, n)
    print(f"billed this run: Rs {tot:.2f}")


if __name__ == "__main__":
    args = sys.argv[1:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(args, n))
