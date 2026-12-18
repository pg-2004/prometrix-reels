"""Word timings for the clinic clips (ElevenLabs forced alignment on each clip's Kanika take; STS keeps the clip's timing).
Adds to out/words.json (keeps hook / q1a / welcome already there).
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
    "q1b": "खून अक्सर मसूड़ों की सूजन का पहला निशान होता है, इसलिए डेंटिस्ट को ज़रूर दिखाइए।",
    "q2a": "बच्चों की आँखें पहली बार कब चेक करवाएँ? तीन से पाँच साल की उम्र में, स्कूल शुरू होने से पहले एक बार ज़रूर।",
    "q2b": "और अगर बच्चा टीवी के बहुत पास बैठता है या आँखें सिकोड़ता है तो पहले ही दिखाइए।",
    "q3a": "दाँत का चेकअप और सफ़ाई कितनी बार करवाएँ? सबके लिए एक ही नियम नहीं है, किसी को तीन महीने में, किसी को साल दो साल में।",
    "q3b": "आपके दांत और मसूड़े देखकर डेंटिस्ट बताएंगे कि आपको कब आना है।",
    "close": "आपका भी कोई सवाल हो तो क्लिनिक आकर ज़रूर पूछिए।",
}
headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
out = json.loads(WJ.read_text(encoding="utf-8"))
for k in (sys.argv[1:] or TEXT):
    f = HERE / "out/vo" / f"{k}_kanika_1.mp3"
    r = httpx.post(f"{ELEVENLABS_BASE_URL}/forced-alignment", headers=headers, data={"text": TEXT[k]},
                   files={"file": (f.name, f.read_bytes(), "audio/mpeg")}, timeout=300)
    r.raise_for_status()
    out[k] = [[w["text"], round(w["start"], 3), round(w["end"], 3)] for w in r.json()["words"] if w["text"].strip()]
    print(k, " ".join(f"{i}:{w[0]}@{w[1]}-{w[2]}" for i, w in enumerate(out[k])))
out["welcome"] = [['Welcome', 2.56, 2.98], ['to', 3.04, 3.14], ['The', 3.18, 3.26], ['Caring', 3.36, 3.74], ['Touch!', 3.84, 4.26]]
WJ.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
