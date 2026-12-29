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
    "l1": "यह एक छोटा सा दाग है, और अभी कोई दर्द नहीं।",
    "l2": "फिर यह अंदर बढ़ता है, और ठंडा मीठा लगने लगता है।",
    "l3": "और जब दर्द होने लगता है, तब तक यह अक्सर काफ़ी अंदर पहुँच चुका होता है।",
    "l4": "इसलिए दर्द का इंतज़ार मत कीजिए, चेकअप में ही पकड़ लीजिए।",
}
FILE = {k: f"vanishree_{k}_1.mp3" for k in TEXT}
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
