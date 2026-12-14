"""Word timings for each Tara clip and the welcome (ElevenLabs forced alignment on the clip's final voice take).
  python align.py   -> out/words.json  {key: [[word, start, end], ...]}"""
import json, os, sys
from pathlib import Path
from cast_paths import BACKEND
sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv
load_dotenv(BACKEND / ".env")
import httpx
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers

HERE = Path(__file__).parent
TEXT = {
    "tara_intro": "सारे नुस्खे गलत नहीं होते और सारे नुस्खे काम भी नहीं करते, कुछ नुकसान भी कर सकते हैं।",
    "tara_rose_a": "जैसे, आँखों में गुलाब जल डालना। आँखों को ठंडक तो देता है, पर बाज़ार वाला या घर का गुलाब जल स्टेराइल नहीं होता, इन्फेक्शन का खतरा रहता है।",
    "tara_rose_b": "और अगर आँखें रोज़ दुखती हैं या लाल रहती हैं, तो डॉक्टर को ज़रूर दिखाइए।",
    "tara_clove_a": "दाँत दर्द में लौंग का तेल, यह सच में थोड़ा काम करता है, दर्द को कुछ देर सुन्न कर देता है, पर ज़्यादा या सीधा मसूड़ों पे लगाया तो जलन हो सकती है।",
    "tara_clove_b": "और यह दर्द को छुपाता है, ठीक नहीं करता। दर्द की वजह के लिए डेंटिस्ट को दिखाना ज़रूरी है।",
    "tara_salt_a": "नमक या कोयले से दाँत रगड़ना, दाँत चमकते लगते हैं, पर ये घिसने वाली चीज़ें हैं। दाँत की ऊपर की परत, इनेमल, धीरे-धीरे घिस जाती है।",
    "tara_salt_b": "मसूड़े पीछे हटने लगते हैं, ठंडा-गरम लगने लगता है और इनेमल वापस नहीं आता।",
    "tara_close": "तो कोई भी नुस्खा आज़माने से पहले एक बार डॉक्टर से ज़रूर पूछिए।",
    "welcome": "Welcome to The Caring Touch!",
}
AUDIO = {k: HERE / "out/vo" / (f"{k}_kanika_1.mp3" if k.startswith("tara") else "welcome_teddy_1.mp3") for k in TEXT}

headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
out = {}
for k, t in TEXT.items():
    r = httpx.post(f"{ELEVENLABS_BASE_URL}/forced-alignment", headers=headers, data={"text": t},
                   files={"file": (AUDIO[k].name, AUDIO[k].read_bytes(), "audio/mpeg")}, timeout=300)
    r.raise_for_status()
    out[k] = [[w["text"], round(w["start"], 3), round(w["end"], 3)] for w in r.json()["words"] if w["text"].strip()]
    print(k, len(out[k]), out[k][0][1], out[k][-1][2])
(HERE / "out/words.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
