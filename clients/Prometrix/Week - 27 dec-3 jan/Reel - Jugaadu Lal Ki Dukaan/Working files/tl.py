"""Timeline for the Jugaadu Lal reel. Part 1 (0-17.5 s): hook chaos -> freeze-frame + iris -> 7 AM shutter gag -> Instagram gag -> '3 views' phone.
Part 2: Google gag (customer walks past) -> Facebook gag + thumb-photo post -> pamphlets in the wind.
Part 4: FLARE, PULSE, REACH -> 'Aap apna kaam kijiye' -> loop: he hands Prometrix to the panicking bakery owner -> end card (Demo book kijiye).
Part 3: everything at once -> sad night (parrot's blanket) -> phone glows, four light-bots rise, Prometrix logo -> BEACON polishes the board, map pin -> listing card.
python tl.py          -> no narrator (as approved so far)
VO=1 python tl.py     -> adds the optional cartoon narrator (Bunty), items "a_vo_*"; run without VO=1 to take it out again
(uploads local clips, sounds and bursts once; ids kept in state.json)"""
import json, os
from pathlib import Path
import httpx
HERE = Path(__file__).parent; ST = HERE / "state.json"; OUT = HERE / "out"; G = HERE / "graphics"; SFX = HERE / "sfx"
s = json.loads(ST.read_text()); BASE = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
c = httpx.Client(timeout=600)
VO = os.environ.get("VO") == "1"
# picked takes (Sarvam transcripts checked; bunty_l7_1 rejected: said "pamphle")
# script v2 (owner 28 Dec: v1 not impactful): picked takes, all transcribed word-perfect (vo.py keys n*)
VO_PICK = {"n1a": "bunty_n1a_2", "n1b": "bunty_n1b_2", "n3": "bunty_n3_1", "n4": "bunty_n4_1", "n5": "bunty_n5_1", "n6": "bunty_n6_2", "n7": "bunty_n7_1",
           "n8": "bunty_n8_1", "n9": "bunty_n9_1", "n10": "bunty_n10_1", "n11": "bunty_n11_2", "n12": "bunty_n12_2", "n13": "bunty_n13_2", "n14": "bunty_n14_1",
           "n15": "bunty_n15_2", "n16": "bunty_n16_1", "n17": "bunty_n17_1"}   # l10_1 rejected: "Pro Matrix"


def save(): ST.write_text(json.dumps(s, indent=2))


def up_clip(key, path):
    if key in s["clips"]: return s["clips"][key]
    d = c.post(f"{BASE}/clips/upload", files={"file": (path.name, path.read_bytes(), "video/mp4")}).json()["data"]
    s["clips"][key] = d["id"]; save(); print("clip", key); return d["id"]


def up(key, path):
    if key in s["assets"]: return s["assets"][key]
    img = path.suffix == ".png"
    r = c.post(f"{BASE}/assets" if img else f"{BASE}/assets/audio", files={"file": (path.name, path.read_bytes(), "image/png" if img else "audio/mpeg")}); r.raise_for_status()
    s["assets"][key] = r.json()["data"]["id"]; save(); print("asset", key); return s["assets"][key]


for k, f in (("A_freeze", "A_freeze.mp4"), ("A_freeze2", "A_freeze2.mp4"), ("B_iris", "B_iris.mp4"), ("E_phone4", "E_phone.mp4"), ("G_post", "G_post.mp4"), ("N_map", "N_map.mp4"), ("T_end", "T_end.mp4")): up_clip(k, OUT / f)
for n in ("scratch", "rooster", "trombone", "whoosh", "pop", "bonk", "iris", "ding", "dhad", "crickets", "slap", "boing", "magic", "gasp"): up(f"sfx_{n}", SFX / f"el_{n}.mp3")
up("music", OUT / "music_1.mp3"); up("warm", OUT / "warm_music_1.mp3")
up("logo_chip", HERE.parents[4] / "brand" / "prometrix_logo_chip.png")
if VO:
    for k, f in VO_PICK.items(): up(f"vo_{f}", OUT / "vo" / f"{f}.mp3")
for n in ("dhad", "dhamm", "bonk", "chapak"): up(f"burst_{n}", G / f"burst_{n}.png")

# ---- picture: (clip key, trim_in, trim_out, transition into it, its length) back to back; a slide overlaps the item before by its length
SL = 0.3; WP = 0.25
VOL = {"B": 0.8, "F": 1.3, "G": 2.0, "H": 0.85, "J": 1.0, "K": 2.0, "L": 0.75, "M": 0.85, "O": 1.0, "P": 1.3, "Q": 1.0, "R": 1.3, "S": 1.0, "T_end": 0.0}   # part 2 clips are quieter; without this the loudness pass pushes part 1 into clipping
FZK = "A_freeze2" if VO else "A_freeze"   # the narrator version holds the freeze 2.0 s so "...यही!" lands as the iris closes
SEG = [("A", 0.0, 3.6, "cut", 0), (FZK, 0.0, 2.0 if VO else 1.292, "cut", 0), ("B_iris", 0.0, 0.5, "cut", 0), ("B", 1.0, 5.6, "cut", 0), ("D", 0.3, 5.0, "cut", 0),
       ("E_phone4", 0.0, 4.0 if VO else 2.792, "cut", 0),      # the phone holds longer under the narrator
       ("F", 0.2, 5.0, "slide_left", SL), ("G", 0.8, 5.03, "cut", 0), ("G_post", 0.0, 2.417, "cut", 0), ("H", 0.0, 5.6, "slide_up", SL),
       ("J", 0.0, 5.6, "cut", 0), ("K", 0.0, 6.04, "fade_black", 0.6), ("L", 0.0, 6.04, "cut", 0), ("M", 0.0, 6.04, "slide_left", SL),
       ("N_map", 0.0, 2.583, "cut", 0),
       ("O", 0.0, 5.03, "slide_left", SL), ("P", 0.0, 5.03, "wipe_left", WP), ("Q", 0.0, 5.03, "wipe_left", WP), ("R", 0.0, 6.04, "crossfade", 0.4),
       ("S", 0.0, 6.04, "slide_left", SL), ("T_end", 0.0, 5.0, "crossfade", 0.4)]
starts, ends, t = {}, {}, 0.0
for k, a, b, _, ov_ in SEG: t = round(t - ov_, 3); starts[k] = t; t = round(t + b - a, 3); ends[k] = t
TOTAL = t
def at(k, src_t):   # reel time of a moment in a clip's own time
    a = next(aa for kk, aa, *_ in SEG if kk == k); return round(starts[k] + src_t - a, 3)

video = [{"id": f"v{i}_{k}", "clip_id": s["clips"][k], "trim_in": a, "trim_out": b, "volume": VOL.get(k, 1.0), "muted": False,
          "transition": {"type": tr, "duration": d_ if d_ else 0.1}} for i, (k, a, b, tr, d_) in enumerate(SEG)]

KICK, LAND, BONK = at("B", 2.2), at("B", 4.5), at("D", 4.2)
DOOR, KEY, SLAP = at("F", 3.75), at("G", 3.85), at("H", 4.5)
P0 = starts["G_post"]
WAKE, LOGO, PIN = at("L", 2.75), at("L", 4.0), at("M", 2.25)
E0 = starts["E_phone4"]; FZ = starts[FZK]


def text(i, txt, a, b, y, em, **kw):
    d = {"id": f"t_{i}", "text": txt, "start": a, "end": b, "x": 0.5, "y": y, "w": 0.9, "em": em, "font": "biryani", "align": "center", "text_align": "center",
         "color": "#FFFFFF", "italic": False, "shadow": True, "stroke": 0.007, "stroke_color": "#2A160C", "background": False, "bg_color": "#000000", "bg_opacity": 0.0, "track": 2}
    d.update(kw); return d


texts = [text("hook1", "Ek aadmi…", 0.25, FZ, 0.88, 0.085),
         text("hook2", "Ek aadmi.\nPoora business.", FZ, FZ + 0.8, 0.86, 0.09, color="#FFD400"),
         text("time", "Subah 7 baje", starts["B_iris"] + 0.15, KICK - 0.3, 0.075, 0.072, x=0.34, w=0.6, align="top", text_align="left"),
         text("mkt", "Aur marketing?\nWoh bhi khud.", starts["D"] + 0.1, starts["D"] + 1.9, 0.86, 0.075),
         text("ggl", "Google pe?\nDikhte hi nahi.", starts["F"] + SL + 0.1, starts["F"] + 2.7, 0.86, 0.075),
         text("fb", "Facebook bhi khud…", starts["G"] + 0.1, starts["G"] + 2.0, 0.86, 0.075),
         text("ads", "Aur advertising?\nPamphlet!", starts["H"] + SL + 0.1, starts["H"] + 2.2, 0.86, 0.075),
         text("all", "Sab kuch…\nek saath!", starts["J"] + 0.2, starts["J"] + 2.6, 0.86, 0.08),
         text("help", "Business badhana hai…\npar kiski help le?", starts["K"] + 0.9, ends["K"] - 0.1, 0.84, 0.064, w=0.96, color="#FFD400"),
         text("beacon", "BEACON", starts["M"] + SL + 0.1, ends["M"], 0.80, 0.11, color="#5CE1FF"),
         text("beacon2", "Google Business Profile", starts["M"] + SL + 0.1, ends["M"], 0.90, 0.055),
         text("flare", "FLARE", starts["O"] + SL + 0.1, ends["O"], 0.80, 0.11, color="#BFE6FF"),
         text("flare2", "Instagram reels · captions · hashtags", starts["O"] + SL + 0.1, ends["O"], 0.90, 0.042, w=0.98),
         text("pulse", "PULSE", starts["P"] + WP + 0.1, ends["P"], 0.80, 0.11, color="#8FD3FF"),
         text("pulse2", "Facebook posts · scheduling", starts["P"] + WP + 0.1, ends["P"], 0.90, 0.055),
         text("reach", "REACH", starts["Q"] + WP + 0.1, ends["Q"], 0.80, 0.11, color="#4FC3FF"),
         text("reach2", "SEO", starts["Q"] + WP + 0.1, ends["Q"], 0.90, 0.055),
         text("promise", "Aap apna kaam kijiye.\nMarketing hum sambhalenge.", starts["R"] + 1.3, ends["R"] - 0.2, 0.85, 0.058, w=0.98, color="#FFD400"),
         text("jugaad", "Jugaad nahi…\nPrometrix!", starts["S"] + 3.9, ends["S"], 0.84, 0.085),
         text("cta", "  Demo book kijiye  ", starts["T_end"] + 1.1, TOTAL, 0.745, 0.075, w=0.8, color="#FFFFFF", stroke=0.0, shadow=False,
              background=True, bg_color="#16A6D9", bg_opacity=1.0),
         text("url", "prometrix.ai", starts["T_end"] + 1.3, TOTAL, 0.835, 0.06, color="#2A160C", stroke=0.0, shadow=False),
         text("ai", "Animated with AI", starts["T_end"] + 1.3, TOTAL, 0.955, 0.034, color="#6B5A4A", stroke=0.0, shadow=False)]

if VO:   # on-screen lines follow script v2
    NEWT = {"t_hook1": ("Owner bhi yahi…\nsalesman bhi yahi…", None), "t_hook2": ("…marketing team\nbhi yahi!", FZ + 1.5),
            "t_mkt": ("Ab Instagram star\nbhi banna hai!", None), "t_ggl": ("Google pe dikhte nahi…\ncustomer padosi ka!", starts["F"] + 3.6),
            "t_fb": ("Facebook post…\nek ungli se!", None), "t_ads": ("Advertising?\nPamphlet… aur hawa!", starts["H"] + 3.9),
            "t_all": ("Akela aadmi…\nkya-kya kare?", starts["J"] + 4.5), "t_help": ("Mehnat poori…\nbusiness wahin ka wahin.", None),
            "t_promise": ("Aap dukaan sambhaliye.\nMarketing hum sambhalenge.", None), "t_jugaad": ("Jugaad band…\nPrometrix shuru!", None)}
    for x in texts:
        if x["id"] in NEWT:
            x["text"], e = NEWT[x["id"]]
            if e: x["end"] = round(e, 3)
    next(x for x in texts if x["id"] == "t_ggl").update(em=0.064, w=0.98)   # 2 lines, not 3
    next(x for x in texts if x["id"] == "t_jugaad")["start"] = round(starts["S"] + 3.5, 3)


def ov(i, key, a, b, x, y, w): return {"id": f"o_{i}", "track": 0, "asset_id": s["assets"][key], "full": False, "start": a, "end": b, "x": x, "y": y, "w": w, "opacity": 1.0}


overlay = [ov("dhad", "burst_dhad", KICK, KICK + 0.45, 0.66, 0.52, 0.42),
           ov("dhamm", "burst_dhamm", LAND, LAND + 0.5, 0.5, 0.74, 0.48),
           ov("bonk", "burst_bonk", BONK, BONK + 0.45, 0.70, 0.50, 0.40),
           ov("key", "burst_bonk", KEY, KEY + 0.4, 0.28, 0.50, 0.36),
           ov("chapak", "burst_chapak", SLAP, SLAP + 0.5, 0.72, 0.17, 0.42),
           ov("logo", "logo_chip", LOGO, ends["L"], 0.5, 0.12, 0.66),
           ov("logo_end", "logo_chip", starts["T_end"] + 0.6, TOTAL, 0.5, 0.22, 0.86)]


def snd(i, key, start, vol=1.0, dur=None, fade_out=0.0, trim_in=0.0):
    return {"id": f"a_{i}", "asset_id": s["assets"][key], "start": round(start, 3), "trim_in": trim_in, "trim_out": round(trim_in + dur, 3) if dur else 30.0,
            "volume": vol, "fade_in": 0.0, "fade_out": fade_out}


audio = [snd("m1", "music", 0.0, 0.15, dur=FZ - 0.02, fade_out=0.05),                 # music cut dead by the record scratch
         snd("scratch", "sfx_scratch", FZ - 0.05, 0.65, dur=0.9),
         snd("pop", "sfx_pop", FZ + 0.02, 0.6),
         snd("iris", "sfx_iris", FZ + 0.75, 0.4),
         snd("rooster", "sfx_rooster", starts["B_iris"] - 0.05, 0.75),
         snd("m2", "music", starts["B_iris"] + 0.9, 0.15, dur=E0 - starts["B_iris"] - 0.9, fade_out=0.15, trim_in=8.0),
         snd("dhad", "sfx_dhad", KICK - 0.02, 0.55),
         snd("bonk", "sfx_bonk", BONK - 0.02, 0.9),
         snd("ding", "sfx_ding", E0 + 0.05, 0.7),
         snd("pop2", "sfx_pop", E0 + 1.0, 0.6),
         snd("trombone", "sfx_trombone", E0 + 0.55, 0.85, dur=ends["E_phone4"] - E0 - 0.55, fade_out=0.25),
         # part 2
         snd("wh1", "sfx_whoosh", starts["F"] - 0.05, 0.5),
         snd("m3", "music", starts["F"] + 0.1, 0.36, dur=P0 - starts["F"] - 0.1, fade_out=0.1, trim_in=24.0),
         snd("boing", "sfx_boing", DOOR + 0.15, 0.7),
         snd("key", "sfx_bonk", KEY - 0.02, 0.6),
         snd("ding2", "sfx_ding", P0 + 0.03, 0.7),
         snd("crickets", "sfx_crickets", P0 + 0.25, 1.2, dur=0.95, fade_out=0.15),
         snd("pop3", "sfx_pop", P0 + 1.15, 0.6),
         snd("wh2", "sfx_whoosh", starts["H"] - 0.05, 0.7),
         snd("m4", "music", starts["H"] + 0.2, 0.34, dur=TOTAL - starts["H"] - 0.2, fade_out=0.4, trim_in=40.0),
         snd("slap", "sfx_slap", SLAP - 0.03, 0.9),
         # part 3: fast music under the chaos, silence at night, the warm theme from the phone's glow
         snd("m5", "music", starts["J"], 0.36, dur=ends["J"] - starts["J"], fade_out=0.5, trim_in=60.0),
         snd("warm", "warm", at("L", 1.0), 0.32, dur=TOTAL - at("L", 1.0), fade_out=0.6),
         snd("magic", "sfx_magic", at("L", 1.3), 0.6),
         snd("gasp", "sfx_gasp", WAKE - 0.02, 0.55),
         snd("pop4", "sfx_pop", LOGO, 0.7),
         snd("wh3", "sfx_whoosh", starts["M"] - 0.05, 0.45),
         snd("ding3", "sfx_ding", starts["N_map"] + 0.4, 0.7),
         # part 4
         snd("wh4", "sfx_whoosh", starts["O"] - 0.05, 0.6), snd("wh5", "sfx_whoosh", starts["P"] - 0.05, 0.5), snd("wh6", "sfx_whoosh", starts["Q"] - 0.05, 0.5),
         snd("wh7", "sfx_whoosh", starts["S"] - 0.05, 0.5),
         snd("pop5", "sfx_pop", starts["T_end"] + 0.6, 0.7), snd("pop6", "sfx_pop", starts["T_end"] + 1.1, 0.6),
         snd("magic2", "sfx_magic", starts["T_end"] + 0.55, 0.4)]

if VO:
    MD = 0.75                                                    # music a little lower under the narrator
    next(v for v in video if v["id"] == "v0_A")["volume"] = 0.6   # the hook's ringtones masked "...लाल"
    for a_ in audio:
        if a_["id"] in ("a_m1", "a_m2", "a_m3", "a_m4"): a_["volume"] = round(a_["volume"] * MD, 3)
    def tweak(i, **kw): next(a_ for a_ in audio if a_["id"] == f"a_{i}").update(kw)
    tweak("iris", start=round(FZ + 1.45, 3), volume=0.3)                      # iris now closes 1.5-2.0 s into the freeze
    audio[:] = [a_ for a_ in audio if a_["id"] != "a_rooster"]                  # no room for it under "...marketing team bhi yahi!"; the "Subah 7 baje" label stays
    tweak("trombone", start=round(E0 + 3.0, 3), trim_out=1.5, volume=0.75, fade_out=0.5)
    def vo(i, key, start, vol=1.0, trim_in=0.0, trim_out=30.0):
        return {"id": f"a_vo_{i}", "asset_id": s["assets"][f"vo_{VO_PICK[key]}"], "start": round(start, 3), "trim_in": trim_in, "trim_out": trim_out,
                "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
    audio += [vo("n1a", "n1a", 0.35),                                     # "Owner भी यही... salesman भी यही..."
              vo("n1b", "n1b", FZ + 0.1),                                   # "और marketing team भी... यही!" ("यही" at 1.76 s = as the iris closes)
              vo("n3", "n3", starts["D"] + 0.1),                            # "अब Instagram star भी बनना है!"
              vo("n4", "n4", E0 + 0.05),                                    # "तीन views... और तीनों मम्मी के!" then the trombone
              vo("n5", "n5", starts["F"] + SL + 0.2),                       # "Google पे दिखते नहीं... तो customer पड़ोसी का!" (ends as her door shuts)
              vo("n6", "n6", starts["G"] + 0.15),                           # "Facebook post... एक उँगली से!"
              vo("n7", "n7", starts["H"] + SL + 0.1, vol=0.85),             # "और advertising? Pamphlet... और हवा!" ("हवा" as the papers whirl)
              vo("n8", "n8", starts["J"] + 0.2),                            # "फ़ोन, customer, cooker... अकेला आदमी, क्या-क्या करे?"
              vo("n9", "n9", starts["K"] + 0.8),                            # "मेहनत पूरी... फिर भी business वहीं का वहीं। किसकी help लें?"
              vo("n10", "n10", LOGO - 1.776),                               # "तभी... entry हुई Prometrix की!" ("Prometrix" as the logo pops)
              vo("n11", "n11", starts["M"] + SL + 0.3),                     # BEACON
              vo("n12", "n12", starts["O"] + 0.1),                          # FLARE
              vo("n13", "n13", starts["P"] + 0.35),                         # PULSE
              vo("n14", "n14", starts["Q"] + 0.4),                          # REACH
              vo("n15", "n15", starts["R"] + 1.3),                          # "आप दुकान संभालिए... marketing हम संभालेंगे।"
              vo("n16", "n16", starts["S"] + 3.5),                          # "जुगाड़ बंद... Prometrix शुरू!"
              vo("n17", "n17", starts["T_end"] + 1.0)]                      # "आज ही demo book कीजिए... prometrix dot AI पे!"

if VO:   # mix v3 (owner 28 Dec: "animation loud, voiceover low, music -10%"); set clip by clip from measured loudness
    VOL3 = {"A": 0.05, "A_freeze2": 0.35, "B_iris": 0.4,                                   # owner's own edits in the CAST editor
            "B": 0.4, "D": 0.46, "F": 0.52, "G": 0.5, "H": 0.48, "J": 0.61, "L": 0.45, "M": 0.49, "O": 0.86, "P": 1.11, "Q": 0.52, "R": 0.79, "S": 0.9}  # each clip ~9 dB under the narrator
    for v in video:
        k = v["id"].split("_", 1)[1]
        if k in VOL3: v["volume"] = VOL3[k]
    VOV = {"n1a": 0.94, "n1b": 1.41, "n3": 0.99, "n4": 1.38, "n5": 1.24, "n6": 1.38, "n7": 1.04, "n8": 1.3, "n9": 1.33, "n10": 1.35, "n11": 1.32,
           "n12": 1.12, "n13": 1.22, "n14": 1.23, "n15": 1.55, "n16": 1.22, "n17": 1.19}   # every line to the same loudness (-14 LUFS take level)
    for a_ in audio:
        if a_["id"].startswith("a_vo_"): a_["volume"] = VOV[a_["id"][5:]]
        if a_["id"] in ("a_m1", "a_m2", "a_m3", "a_m4", "a_m5", "a_warm"): a_["volume"] = round(a_["volume"] * 0.9 * 1.25, 3)   # music -10% vs the voice (which went up ~25%)
    tweak("scratch", volume=0.05); tweak("trombone", volume=0.4)
    next(x for x in texts if x["id"] == "t_cta")["text"] = "Demo book kijiye"

tl = {"version": 2, "video": video, "text": texts, "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
if VO and os.environ.get("HEAD", "1.15") != "1":   # owner 29 Dec: first 15 s (up to the phone insert) at 1.15x; HEAD=1 turns it off
    import speedhead; speedhead.apply(tl, starts["E_phone4"], float(os.environ.get("HEAD", "1.15")))
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print("duration", d.get("duration_seconds"), "expected", TOTAL, "| starts", starts, "| door", DOOR, "key", KEY, "slap", SLAP)
