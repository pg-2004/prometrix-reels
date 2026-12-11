"""Malayalam timing: where each picked take starts in the CAST timeline, and the subtitles / close / CTA text the strip draws.
  python timeline_ml.py stills <t...>   -> out/band_<t>.png
  python timeline_ml.py render          -> out/anim_ml.mp4
  python timeline_ml.py save            -> writes the Malayalam timeline to the CAST project (Hindi one kept in hindi_backup/)
Timeline time + SHIFT = animation time (the timeline trims the clip's first frame)."""
import asyncio, json, sys
from pathlib import Path
import httpx
import band
HERE = Path(__file__).parent
VO = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
SHIFT = 1 / 30
PICK = {"hook": 1, "download": 1, "launch": 2, "s1": 1, "s2": 1, "s3": 2, "s4": 2, "s5": 1, "otp": 2, "close": 2, "cta": 2}
# the Hindi starts, except s1 (+0.4 s): the Malayalam launch line is 0.33 s longer than its slot and s1 has 1.1 s spare
START = {"hook": 0.317, "download": 6.417, "launch": 12.947, "s1": 17.017, "s2": 23.717, "s3": 27.417, "s4": 32.717,
         "s5": 36.367, "otp": 44.117, "close": 49.317, "cta": 53.217}
TEAL = 'style="color:#7ee3dd;font-style:italic"'
# subtitle chunks: (what is shown, where it starts in the spoken text)
CHUNKS = {
    "hook": [("Groundwater expert ആണോ?", "Groundwater"), ("എങ്കിൽ, Jaladhaara Expert app-ൽ നിങ്ങളുടെ account തുടങ്ങാം.", "എങ്കിൽ")],
    "download": [("Play Store തുറക്കൂ…", "Play"), ("'Jaladhaara Expert' search ചെയ്യൂ,", "'ജലധാര"), ("install ചെയ്യൂ… എന്നിട്ട് open.", "install")],
    "launch": [("Location allow ചെയ്യൂ…", "Location"), ("എന്നിട്ട് 'Sign Up' tap ചെയ്യൂ.", "എന്നിട്ട്")],
    "s1": [("ആദ്യ step — നിങ്ങളുടെ basic വിവരങ്ങൾ:", "ആദ്യ"), ("പേര്, mobile, designation… പിന്നെ password.", "പേര്")],
    "s2": [("രണ്ടാമത് — നിങ്ങളുടെ qualification, experience.", "രണ്ടാമത്")],
    "s3": [("മൂന്നാമത് — certificates, survey equipment…", "മൂന്നാമത്"), ("പിന്നെ നിങ്ങളുടെ survey fee.", "പിന്നെ")],
    "s4": [("നാലാമത് — KYC-ക്ക്, PAN-ഉം Aadhaar-ഉം.", "നാലാമത്")],
    "s5": [("ഒടുവിൽ — നിങ്ങളുടെ service area.", "ഒടുവിൽ"), ("Declarations tick ചെയ്യൂ…", "Declarations"), ("എന്നിട്ട് 'Complete Registration'.", "എന്നിട്ട്")],
    "otp": [("Mobile-ൽ വന്ന OTP നൽകൂ…", "Mobile"), ("എന്നിട്ട് 'Verify and Register'.", "എന്നിട്ട്")],
}
TEXT = {"close": f"കഴിഞ്ഞു! ഇനി survey <span {TEAL}>bookings</span>…<br>നേരെ നിങ്ങളുടെ phone-ൽ.",
        "cta": f"ഇന്നുതന്നെ download ചെയ്യൂ —<br><span {TEAL}>Jaladhaara Expert.</span>"}


def take(k): return next(t for t in VO[k] if t["n"] == PICK[k])


def m(k, key):
    """animation time at which `key` starts being said in line k"""
    t = take(k); s = "".join(t["alignment"]["characters"]); i = s.index(key)
    return round(START[k] + SHIFT + t["alignment"]["character_start_times_seconds"][i], 3)


def subs():
    out, keys = [], list(CHUNKS)
    for li, k in enumerate(keys):
        nxt = START[keys[li + 1]] + SHIFT if li + 1 < len(keys) else START["close"] + SHIFT
        times = [m(k, key) for _, key in CHUNKS[k]]
        for ci, (text, _) in enumerate(CHUNKS[k]):
            on = (START[k] + SHIFT + 0.05) if ci == 0 else times[ci] - 0.12
            off = (times[ci + 1] - 0.12) if ci + 1 < len(times) else nxt - 0.05
            out.append([text, round(on, 3), round(off, 3)])
    out[0][1] = max(out[0][1], m("hook", "Groundwater") - 0.05)
    return out


def data():
    d = band.data(4.9, subs=subs(), text=TEXT, cta_download=m("cta", "download"))
    d["CLOSE"]["txt"] = m("close", "കഴിഞ്ഞു")
    return d


def timeline():
    hindi = json.loads((HERE / "hindi_backup" / "project_197ef676_hindi_timeline.json").read_text(encoding="utf-8"))["data"]["timeline"]
    st = json.loads((HERE / "state.json").read_text())
    pick = json.loads((HERE / "vo_pick.json").read_text(encoding="utf-8"))
    tl = json.loads(json.dumps(hindi))
    tl["video"][0]["clip_id"] = st["anim_ml"]
    bed = [a for a in tl["audio"] if a["id"] == "bed"]
    tl["audio"] = [{"id": f"vo_{k}", "asset_id": pick[k]["id"], "start": START[k], "trim_in": 0.0, "trim_out": round(pick[k]["seconds"], 3),
                    "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k in START] + bed
    return tl


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "subs":
        for s in subs(): print(s)
        print("close", m("close", "കഴിഞ്ഞു"), "cta", m("cta", "download"))
    elif cmd == "stills": asyncio.run(band.stills(data(), sys.argv[2:]))
    elif cmd == "render": asyncio.run(band.render(data()))
    elif cmd == "save":
        pid = "197ef676-f593-4cf4-8bd5-ad94af5bf337"
        r = httpx.put(f"http://localhost:3001/api/reel-lab/projects/{pid}/timeline", json={"timeline": timeline()}, timeout=120)
        print(r.status_code, r.json()["data"].get("duration_seconds"))
