"""Builds the TCT "Nuskhe: Kaam ya Nuksaan?" reel's timeline in CAST (project in state.json) and exports it.
Picture: out/pic_full.mp4 (build.py pic). On top, as CAST items: the TCT logo, Hinglish + English subtitles, the
"animated character" label, the disclosure, one voice item per section and the music bed.
  python tl.py upload          -> uploads the picture, the voice files, the bed and the logo (once each)
  python tl.py save [--dry]    -> writes the timeline (out/timeline.json too)
  python tl.py render <name>   -> exports 1080p to out/<name>.mp4"""
import json, subprocess, sys, time
from pathlib import Path
import httpx
from cast_paths import FFMPEG
import build as B

HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; CAST = OUT / "cast"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
def save_state(): ST.write_text(json.dumps(s, indent=2))
INK, TEAL, GREY = "#1A1A18", "#17857E", "#8A867C"
END = round(B.TOTAL / B.FPS, 3)
T = {k: B.BY[k]["t0"] for k in B.BY}
VOICES = ["v_hook"] + [f"v_tara_{k}" for k in B.TARA] + ["v_welcome"]
VOICE_AT = {"v_hook": 0.0, **{f"v_tara_{k}": T[f"tara_{k}"] for k in B.TARA}, "v_welcome": T["welcome"]}
DISCLOSURE = ["[Dr. Neeraj — qualifications · registration no.]", "[Dr. Payal — qualifications · registration no.]",
              "Dr. Tara is an animated character.", "Health awareness only, not a diagnosis. Animation made with AI."]

# subtitles: (section, start, end in the section's own clip time, Hinglish, English); the hook uses reel time
SUBS = [
    ("hook", 1.00, 3.40, "Kya aapko bhi nuskhon pe doubt hota hai?", "Do you also doubt home remedies?"),
    ("hook", 3.85, 5.42, "Chalo, The Caring Touch Clinic mein", "Come, at The Caring Touch Clinic,"),
    ("hook", 5.42, 7.12, "Dr. Tara ke saath samajhte hain…", "let's find out with Dr. Tara…"),
    ("hook", 7.16, 10.0, "…ki nuskhe kaam karte hain, ya nuksaan.", "…if home remedies work, or do harm."),
    ("intro", 0.55, 2.55, "Saare nuskhe galat nahi hote…", "Not every home remedy is wrong…"),
    ("intro", 2.62, 5.0, "…aur saare kaam bhi nahi karte.", "…and not every one works."),
    ("intro", 5.4, 7.6, "Kuch nuksaan bhi kar sakte hain.", "Some can even do harm."),
    ("rose_a", 0.12, 2.72, "Jaise, aankhon mein gulab jal daalna.", "Like putting rose water in your eyes."),
    ("rose_a", 2.72, 4.36, "Aankhon ko thandak toh deta hai…", "It does cool the eyes…"),
    ("rose_a", 4.42, 6.3, "…par bazaar wala ya ghar ka gulab jal", "…but shop-bought or homemade rose water"),
    ("rose_a", 6.3, 7.4, "sterile nahi hota,", "isn't sterile,"),
    ("rose_a", 7.4, 9.0, "infection ka khatra rehta hai.", "so there's a risk of infection."),
    ("rose_b", 0.6, 2.45, "Aur agar aankhein roz dukhti hain", "And if your eyes hurt every day"),
    ("rose_b", 2.45, 3.8, "ya laal rehti hain…", "or stay red…"),
    ("rose_b", 3.85, 6.0, "…toh doctor ko zaroor dikhaiye.", "…please see a doctor."),
    ("clove_a", 0.7, 2.45, "Daant dard mein laung ka tel…", "Clove oil for a toothache…"),
    ("clove_a", 2.45, 4.25, "yeh sach mein thoda kaam karta hai,", "it really does help a little,"),
    ("clove_a", 4.25, 6.2, "dard ko kuch der sunn kar deta hai.", "it numbs the pain for a while."),
    ("clove_a", 6.2, 7.4, "Par zyada ya seedha", "But too much, or put straight"),
    ("clove_a", 7.4, 8.45, "masoodon pe lagaya…", "on the gums…"),
    ("clove_a", 8.45, 10.0, "toh jalan ho sakti hai.", "and it can burn."),
    ("clove_b", 0.5, 2.2, "Aur yeh dard ko chhupata hai,", "And it only hides the pain,"),
    ("clove_b", 2.2, 3.64, "theek nahi karta.", "it doesn't fix it."),
    ("clove_b", 3.64, 5.06, "Dard ki wajah ke liye,", "For the cause of the pain,"),
    ("clove_b", 5.06, 7.0, "dentist ko dikhana zaroori hai.", "you need to see a dentist."),
    ("salt_a", 0.5, 2.5, "Namak ya koyle se daant ragadna…", "Rubbing teeth with salt or charcoal…"),
    ("salt_a", 2.5, 4.05, "daant chamakte lagte hain,", "makes them look shiny,"),
    ("salt_a", 4.05, 5.98, "par yeh ghisne wali cheezein hain.", "but these things are abrasive."),
    ("salt_a", 5.98, 7.48, "Daant ki upar ki parat,", "The tooth's outer layer,"),
    ("salt_a", 7.48, 10.0, "enamel, dheere-dheere ghis jaati hai.", "the enamel, slowly wears away."),
    ("salt_b", 0.5, 2.5, "Masoode peeche hatne lagte hain,", "Gums start to pull back,"),
    ("salt_b", 2.6, 4.4, "thanda-garam lagne lagta hai…", "hot and cold start to sting…"),
    ("salt_b", 4.6, 7.0, "…aur enamel wapas nahi aata.", "…and enamel doesn't grow back."),
    ("close", 0.6, 2.85, "Toh koi bhi nuskha aazmane se pehle…", "So before you try any home remedy…"),
    ("close", 2.95, 5.67, "…ek baar doctor se zaroor poochiye.", "…ask a doctor first."),
]


def reel_time(sec, t):
    if sec == "hook": return t
    k = f"tara_{sec}"; b = B.BY[k]; t = max(b["off"], min(t, b["off"] + b["n"] / B.FPS))
    return B.at(k, t)


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": round(a, 3), "end": round(b, 3), "x": 0.5, "y": y, "w": 0.92, "em": em, "font": "times",
         "align": "bottom", "text_align": "center", "color": INK, "italic": False, "shadow": False, "stroke": 0.0,
         "stroke_color": "#000000", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 0}
    d.update(kw); return d


def build():
    video = [{"id": "v_pic", "clip_id": s["clips_up"]["pic_full"], "trim_in": 0.0, "trim_out": round(END + 0.001, 3),
              "volume": 1.0, "muted": True, "transition": {"type": "cut", "duration": 0}}]
    txt = []
    prev_end = {}
    for n, (sec, a, b, hi, en) in enumerate(SUBS):
        ra, rb = reel_time(sec, a), reel_time(sec, b)
        txt.append(text(f"s{n:02d}", hi, ra, rb, 0.912, 0.05, track=0))
        txt.append(text(f"e{n:02d}", en, ra, rb, 0.952, 0.036, color=TEAL, italic=True, track=1))
    tw = T["welcome"]; ww = B.WORDS["welcome"]
    txt.append(text("welcome", "Welcome to The Caring Touch!", tw + ww[0][1] - 0.1, T["end"], 0.93, 0.06, track=0))
    txt.append(text("animated", "Animated character", T["tara_intro"], T["welcome"], 0.022, 0.028, color=GREY,
                    italic=True, track=2, align="top", text_align="left"))
    txt.append(text("disclosure", "\n".join(DISCLOSURE), T["end"] + 1.0, END, 0.955, 0.024, font="poppins", color=GREY, w=0.94, track=0))
    overlay = [
        {"id": "o_logo", "asset_id": s["assets"]["logo"], "start": 0.0, "end": round(T["welcome"], 3), "full": False,
         "x": 0.5, "y": 0.062, "w": 0.25, "opacity": 1.0, "track": 3},
        {"id": "o_logo_welcome", "asset_id": s["assets"]["logo"], "start": round(T["welcome"], 3), "end": round(T["end"], 3), "full": False,
         "x": 0.5, "y": 0.135, "w": 0.4, "opacity": 1.0, "track": 3},
        {"id": "o_logo_end", "asset_id": s["assets"]["logo"], "start": round(T["end"], 3), "end": END, "full": False,
         "x": 0.5, "y": 0.27, "w": 0.52, "opacity": 1.0, "track": 3},
    ]
    aud = [{"id": f"a_{k}", "asset_id": s["audio"][k], "start": round(VOICE_AT[k], 3), "trim_in": 0.0, "trim_out": s["audio_dur"][k],
            "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0} for k in VOICES]
    aud.append({"id": "a_bed", "asset_id": s["audio"]["bed"], "start": 0.0, "trim_in": 0.0, "trim_out": s["audio_dur"]["bed"],
                "volume": 1.0, "fade_in": 0.0, "fade_out": 0.0})
    return {"version": 2, "video": video, "text": txt, "audio": aud, "overlay": overlay, "captions": {"enabled": False}}


def dur(p):
    out = subprocess.run([FFMPEG, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, sec = out.split("Duration: ")[1].split(",")[0].split(":"); return round(int(h) * 3600 + int(m) * 60 + float(sec), 3)


def up_audio(h, path, key):
    a = h.post(f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "audio/wav")}, timeout=300).json()["data"]
    s.setdefault("audio", {})[key] = a["id"]; s.setdefault("audio_dur", {})[key] = dur(path); save_state(); print(key, a["id"], s["audio_dur"][key])


if __name__ == "__main__":
    c = sys.argv[1]
    with httpx.Client(timeout=300) as h:
        if c == "upload":
            if "logo" not in s["assets"]:
                p = HERE / "brand" / "logo.png"
                s["assets"]["logo"] = h.post(f"{BASE}/assets", files={"file": (p.name, p.read_bytes(), "image/png")}).json()["data"]["id"]; save_state()
            for k in VOICES + ["bed"]:
                up_audio(h, CAST / f"{k}.wav", k)
            p = OUT / "pic_full.mp4"
            d = h.post(f"{BASE}/clips/upload", files={"file": (p.name, p.read_bytes(), "video/mp4")}, timeout=900).json()["data"]
            s.setdefault("clips_up", {})["pic_full"] = d["id"]; save_state(); print("clip", d["id"], d.get("duration_seconds"))
        elif c == "save":
            t = build(); (OUT / "timeline.json").write_text(json.dumps(t, indent=1, ensure_ascii=False), encoding="utf-8")
            print(len(t["text"]), "texts", len(t["audio"]), "audio", len(t["overlay"]), "overlays, end", END)
            if "--dry" not in sys.argv:
                r = h.put(f"{BASE}/timeline", json={"timeline": t})
                print(r.status_code, r.json()["data"].get("duration_seconds") if r.status_code == 200 else r.text[:400])
        elif c == "render":
            print(h.post(f"{BASE}/render", json={"quality": "1080p"}).status_code); t0 = time.time()
            while True:
                time.sleep(6)
                try: d = h.get(f"{BASE}/render").json()["data"]
                except httpx.HTTPError: continue
                if d.get("status") in ("done", "failed"):
                    print(int(time.time() - t0), d.get("status"), d.get("duration_seconds"), d.get("error"))
                    if d.get("final_video_url"): (OUT / f"{sys.argv[2]}.mp4").write_bytes(httpx.get(d["final_video_url"], timeout=600).content)
                    break
