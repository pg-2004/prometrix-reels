"""v3 (2026-12-07): the user's own edited timeline (out/timeline_user_2026-12-07.json) moved onto the longer picture —
the welcome is 6.5 s (was 4.03) and the end card 6.2 s (was 4.2). Everything before the welcome keeps its time; what is
tied to the end card moves with it. Needs state clips_up.pic_full3 and audio.bed_full3 (tl.py upload-pic / upload-bed).
  python tl3.py save"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; OUT = HERE / "out"
sys.path.insert(0, str(HERE)); import pic                                       # noqa: E402
s = json.loads((HERE / "state.json").read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
OLD_END_AT = 61.57                                                              # where the end card started in v2


def build():
    t = json.loads((OUT / "timeline_user_2026-12-07.json").read_text(encoding="utf-8")); t = t.get("timeline", t)
    end, e = pic.FULL_END, pic.AT["end"]; d = round(e - OLD_END_AT, 3)
    by = {i["id"]: i for k in ("video", "audio", "overlay", "text") for i in t.get(k, [])}
    by["v_pic"]["clip_id"] = s["clips_up"]["pic_full3"]; by["v_pic"]["trim_out"] = end
    by["a_bed"]["asset_id"] = s["audio"]["bed_full3"]; by["a_bed"]["trim_out"] = end
    by["a_end2"]["start"] = round(by["a_end2"]["start"] + d, 3)
    by["o_logo"]["end"] = round(by["o_logo"]["end"] + d, 2)                     # the small logo stays up to the end card
    for k in ("o_disclosure_cover", "t_disclosure"):
        by[k]["start"] = round(by[k]["start"] + d, 2); by[k]["end"] = end
    # t_w1 ("Welcome to The Caring Touch!") keeps its time: it follows Blinky's line, which has not moved
    return t


if __name__ == "__main__":
    tl = build(); (OUT / "timeline_v3.json").write_text(json.dumps(tl, indent=2, ensure_ascii=False), encoding="utf-8")
    if sys.argv[1:] == ["save"]:
        r = httpx.put(f"{BASE}/timeline", json={"timeline": tl}, timeout=120)
        print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
