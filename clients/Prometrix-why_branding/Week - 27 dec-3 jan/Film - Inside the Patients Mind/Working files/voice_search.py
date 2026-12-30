"""Search ElevenLabs' shared voice library (free, no generation). python voice_search.py"""
import os, sys, json
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv; load_dotenv(BACKEND / ".env")
import httpx
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers
Q = [dict(search="authoritative", gender="male", language="en"), dict(search="leader", gender="male", language="en"),
     dict(search="CEO", language="en"), dict(search="keynote", language="en"), dict(search="commanding", gender="male", language="en"),
     dict(search="deep confident", gender="male", language="en", accent="indian"), dict(search="narrator", gender="male", language="en", accent="indian"),
     dict(search="documentary", gender="male", language="en"), dict(search="confident", gender="female", language="en", accent="indian")]
seen = {}
with httpx.Client(timeout=60) as h:
    for q in Q:
        r = h.get(f"{ELEVENLABS_BASE_URL}/shared-voices", headers=_get_headers(), params={**q, "page_size": 12, "sort": "usage_character_count_1y"})
        for v in r.json().get("voices", []):
            if v["voice_id"] in seen: continue
            seen[v["voice_id"]] = 1
            print(f'{v["voice_id"]} | {v["name"][:40]:40} | {v.get("gender")} {v.get("age")} {v.get("accent")} | use {v.get("usage_character_count_1y",0)//1000000}M | {(v.get("description") or "")[:110]!r}')
    print("=== own/premade")
    for v in h.get(f"{ELEVENLABS_BASE_URL}/voices", headers=_get_headers()).json()["voices"]:
        l = v.get("labels") or {}
        if l.get("gender") == "male" or "male" in json.dumps(l): print(f'{v["voice_id"]} | {v["name"][:40]:40} | {v.get("category")} | {l}')
