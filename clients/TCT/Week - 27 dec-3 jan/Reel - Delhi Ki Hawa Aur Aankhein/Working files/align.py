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
    "smog": "सर्दियों में दिल्ली की हवा, आँखों में जलन, पानी, लाली?",
    "intro": "ऐसी हवा में आँखों के लिए बस तीन बातें याद रखिए।",
    "t1": "पहली, आँखें मत रगड़िए, साफ़ ठंडे पानी से हल्के से धोइए।",
    "t2": "दूसरी, बाहर निकलते वक्त चश्मा या सनग्लासेस पहनिए।",
    "t3": "तीसरी, बिना डॉक्टर की सलाह के कोई भी आई ड्रॉप्स मत डालिए।",
    "close": "लाली या जलन कुछ दिन में ठीक ना हो तो आँखों की जाँच ज़रूर करवाइए।",
}
FILE = {"smog": "kanika_smog_1.mp3"}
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
