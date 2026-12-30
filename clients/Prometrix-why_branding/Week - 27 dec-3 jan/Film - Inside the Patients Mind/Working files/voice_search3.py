"""Third voice search (owner 30 Dec: "any energetic voice ... news channel person type"). Free metadata only.
  python voice_search3.py -> out/voice_search3.json"""
import os, sys, json
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv; load_dotenv(BACKEND / ".env")
import httpx
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers
TERMS = ["news", "news anchor", "newscaster", "anchor", "breaking news", "news reporter", "broadcaster", "journalist", "headline", "presenter"]
seen = {}
with httpx.Client(timeout=60) as h:
    for t in TERMS:
        for acc in (None, "indian"):
            q = dict(search=t, language="en", page_size=20, sort="usage_character_count_1y")
            if acc: q["accent"] = acc
            for v in h.get(f"{ELEVENLABS_BASE_URL}/shared-voices", headers=_get_headers(), params=q).json().get("voices", []):
                if v["voice_id"] in seen: continue
                seen[v["voice_id"]] = {k: v.get(k) for k in ["voice_id", "name", "gender", "age", "accent", "use_case", "descriptive", "usage_character_count_1y", "description", "preview_url"]} | {"term": t}
Path("out/voice_search3.json").write_text(json.dumps(seen, indent=1), encoding="utf-8")
for v in sorted(seen.values(), key=lambda v: -(v["usage_character_count_1y"] or 0)):
    print(f'{v["voice_id"]} | {v["name"][:44]:44} | {v["gender"]} {v["age"]} {v["accent"]} {v["descriptive"]} {v["use_case"]} | {(v["usage_character_count_1y"] or 0)//1000000}M | {(v["description"] or "")[:80]!r}')
