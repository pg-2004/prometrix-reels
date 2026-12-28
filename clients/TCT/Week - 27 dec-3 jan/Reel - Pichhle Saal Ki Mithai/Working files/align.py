"""Word timings (ElevenLabs forced alignment) for each section's Kanika take -> out/words.json.
  python align.py [key ...]"""
import json, sys
from pathlib import Path
from cast_paths import BACKEND
sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv
load_dotenv(BACKEND / ".env")
import httpx
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers

HERE = Path(__file__).parent; WJ = HERE / "out/words.json"
TEXT = {
    "sweets": "पिछले साल दिवाली की मिठाई, शादियों के गुलाब जामुन, न्यू ईयर का केक, आपके दाँत सब याद रखते हैं।",
    "intro": "मिठाई छोड़ने की ज़रूरत नहीं, बस तीन बातें याद रखिए।",
    "t1": "पहली, मीठा खाने के बाद पानी से कुल्ला ज़रूर कीजिए।",
    "t2": "दूसरी, दिन भर थोड़ा थोड़ा मीठा मत खाते रहिए, खाने के साथ ही खा लीजिए।",
    "t3": "तीसरी, दिन में दो बार दो मिनट फ्लोराइड वाले टूथपेस्ट से ब्रश कीजिए।",
    "close": "और नए साल की शुरुआत एक डेंटल चेकअप से कीजिए।",
}
FILE = {"sweets": "kanika_sweets_1.mp3"}
headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
out = json.loads(WJ.read_text(encoding="utf-8")) if WJ.exists() else {}
for k in (sys.argv[1:] or TEXT):
    f = HERE / "out/vo" / FILE.get(k, f"{k}_kanika_1.mp3")
    r = httpx.post(f"{ELEVENLABS_BASE_URL}/forced-alignment", headers=headers, data={"text": TEXT[k]},
                   files={"file": (f.name, f.read_bytes(), "audio/mpeg")}, timeout=300)
    r.raise_for_status()
    out[k] = [[w["text"], round(w["start"], 3), round(w["end"], 3)] for w in r.json()["words"] if w["text"].strip()]
    print(k, " ".join(f"{i}:{w[0]}@{w[1]}-{w[2]}" for i, w in enumerate(out[k])))
WJ.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
