"""v4 (2026-12-07): the live CAST timeline (v3, with the user's edits) moved onto the Vanishree picture.
Every text and overlay keeps its place relative to the picture (times go through retime.py's word maps); each voice
item is swapped for Vanishree's take at the same offset into its section. Needs pic.py to see out/retime_v4.json.
  python tl4.py upload      -> uploads Vanishree's takes, out/pic_full4.mp4 and out/bed_v4.wav
  python tl4.py save        -> writes the timeline (also saves out/timeline_live_before_v4.json first)"""
import json, sys
from pathlib import Path
import httpx
HERE = Path(__file__).parent; OUT = HERE / "out"
sys.path.insert(0, str(HERE)); import pic, tl                                   # noqa: E402
assert pic.RETIMED
R = json.loads((OUT / "retime_v4.json").read_text(encoding="utf-8")); OLD_AT, OLD_LEN = R["OLD_AT"], R["OLD_LEN"]
s = tl.s; BASE = tl.BASE
VO_SEC = {"a_hook5": "hook", "a_ask": "ask", "a_d20": "d20", "a_d40": "d40", "a_d50": "d50", "a_d60": "d60", "a_d70": "d70",
          "a_share": "share", "a_end2": "end2"}
SEC_OF = {"hook": "hook", "ask": "intro", "end2": "end"}                     # which section each line sits in


def remap(t):
    """a v3 reel time -> the same moment of the picture in v4"""
    if t >= sum(OLD_LEN.values()) - 1e-6: return pic.FULL_END
    k = [k for k in OLD_AT if t >= OLD_AT[k] - 1e-6][-1]; local = t - OLD_AT[k]
    m = R["SEC_MAP"].get(k)
    if m:
        for (a0, b0), (a1, b1) in zip(m, m[1:]):
            if local <= a1 or (a1, b1) == m[-1]:
                local = b0 + (local - a0) * (b1 - b0) / (a1 - a0); break
    return round(pic.AT[k] + local, 3)


def build(live):
    t = json.loads(json.dumps(live))
    for it in t["text"] + t["overlay"]:
        it["start"], it["end"] = remap(it["start"]), remap(it["end"])
    for it in t["audio"]:
        if it["id"] == "a_bed":
            it["asset_id"] = s["audio"]["bed_v4"]; it["trim_out"] = pic.FULL_END
        elif it["id"] in VO_SEC:
            k = VO_SEC[it["id"]]; sec = SEC_OF.get(k, k); off = it["start"] - OLD_AT[sec]
            it["asset_id"] = s["audio"][f"v4_{k}"]; it["trim_in"] = 0.0; it["trim_out"] = s["audio_dur"][f"v4_{k}"]
            it["start"] = round(pic.AT[sec] + off, 3)
        else:
            raise SystemExit(f"unknown audio item {it['id']}: decide by hand")
    # Alisha paused before "Your check-up list"; Vanishree doesn't, so the second hook line starts on her word (2.33 s)
    by = {i["id"]: i for i in t["text"]}; by["t_h1"]["end"] = 2.3; by["t_h2"]["start"] = 2.33
    v = t["video"]; assert len(v) == 1
    v[0]["clip_id"] = s["clips_up"]["pic_full4"]; v[0]["trim_out"] = pic.FULL_END
    return t


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "upload":
        for k, f in R["NEW"].items():
            if f"v4_{k}" not in s.get("audio", {}): tl.up_audio(OUT / "vo" / f, f"v4_{k}")
        tl.up_audio(OUT / "bed_v4.wav", "bed_v4")
        p = OUT / "pic_full4.mp4"
        d = httpx.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
        s["clips_up"]["pic_full4"] = d["id"]; tl.save_state(); print("clip", d["id"], d.get("duration_seconds"))
    elif c == "save":
        live = httpx.get(BASE, timeout=60).json()["data"]["timeline"]
        (OUT / "timeline_live_before_v4.json").write_text(json.dumps(live, indent=1, ensure_ascii=False), encoding="utf-8")
        new = build(live); (OUT / "timeline_v4.json").write_text(json.dumps(new, indent=1, ensure_ascii=False), encoding="utf-8")
        for k in ("text", "overlay", "audio"):
            for a, b in zip(live[k], new[k]): print(k, a["id"], a.get("start"), "->", b.get("start"), "|", a.get("end"), "->", b.get("end"))
        if "--dry" not in sys.argv:
            r = httpx.put(f"{BASE}/timeline", json={"timeline": new}, timeout=120)
            print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
