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
VO_PICK = {"l1": "bunty_l1_2", "l2": "bunty_l2_2", "l3": "bunty_l3_1", "l4": "bunty_l4_1", "l5": "bunty_l5_2", "l6": "bunty_l6_1", "l7": "bunty_l7_2",
           "l8": "bunty_l8_2", "l9": "bunty_l9_1", "l10": "bunty_l10_2", "l11": "bunty_l11_2",
           "l12": "bunty_l12_1", "l13": "bunty_l13_2", "l14": "bunty_l14_2", "l15": "bunty_l15_2", "l16": "bunty_l16_2", "l17": "bunty_l17_2"}   # l10_1 rejected: "Pro Matrix"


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


for k, f in (("A_freeze", "A_freeze.mp4"), ("B_iris", "B_iris.mp4"), ("E_phone4", "E_phone.mp4"), ("G_post", "G_post.mp4"), ("N_map", "N_map.mp4"), ("T_end", "T_end.mp4")): up_clip(k, OUT / f)
for n in ("scratch", "rooster", "trombone", "whoosh", "pop", "bonk", "iris", "ding", "dhad", "crickets", "slap", "boing", "magic", "gasp"): up(f"sfx_{n}", SFX / f"el_{n}.mp3")
up("music", OUT / "music_1.mp3"); up("warm", OUT / "warm_music_1.mp3")
up("logo_chip", HERE.parents[4] / "brand" / "prometrix_logo_chip.png")
if VO:
    for k, f in VO_PICK.items(): up(f"vo_{f}", OUT / "vo" / f"{f}.mp3")
for n in ("dhad", "dhamm", "bonk", "chapak"): up(f"burst_{n}", G / f"burst_{n}.png")

# ---- picture: (clip key, trim_in, trim_out, transition into it, its length) back to back; a slide overlaps the item before by its length
SL = 0.3; WP = 0.25
VOL = {"B": 0.8, "F": 1.3, "G": 2.0, "H": 0.85, "J": 1.0, "K": 2.0, "L": 0.75, "M": 0.85, "O": 1.0, "P": 1.3, "Q": 1.0, "R": 1.3, "S": 1.0, "T_end": 0.0}   # part 2 clips are quieter; without this the loudness pass pushes part 1 into clipping
SEG = [("A", 0.0, 3.6, "cut", 0), ("A_freeze", 0.0, 1.292, "cut", 0), ("B_iris", 0.0, 0.5, "cut", 0), ("B", 1.0, 5.6, "cut", 0), ("D", 0.3, 5.0, "cut", 0),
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
E0 = starts["E_phone4"]; FZ = starts["A_freeze"]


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


audio = [snd("m1", "music", 0.0, 0.32, dur=FZ - 0.02, fade_out=0.05),                 # music cut dead by the record scratch
         snd("scratch", "sfx_scratch", FZ - 0.05, 0.65, dur=0.9),
         snd("pop", "sfx_pop", FZ + 0.02, 0.6),
         snd("iris", "sfx_iris", FZ + 0.75, 0.4),
         snd("rooster", "sfx_rooster", starts["B_iris"] - 0.05, 0.75),
         snd("m2", "music", starts["B_iris"] + 0.9, 0.28, dur=E0 - starts["B_iris"] - 0.9, fade_out=0.15, trim_in=8.0),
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
    tweak("iris", start=round(FZ + 0.85, 3), volume=0.3)
    tweak("rooster", start=round(starts["B_iris"] - 0.3, 3), trim_out=0.75, volume=0.6, fade_out=0.15)
    tweak("trombone", start=round(E0 + 2.9, 3), trim_out=2.0, volume=0.75, fade_out=0.6)
    def vo(i, key, start, vol=1.0, trim_in=0.0, trim_out=30.0):
        return {"id": f"a_vo_{i}", "asset_id": s["assets"][f"vo_{VO_PICK[key]}"], "start": round(start, 3), "trim_in": trim_in, "trim_out": trim_out,
                "volume": vol, "fade_in": 0.0, "fade_out": 0.0}
    audio += [vo("l1a", "l1", 0.35, trim_out=2.60),                      # "ये हैं जुगाड़ू लाल। एक आदमी..."
              vo("l1b", "l1", FZ + 0.12, trim_in=2.65),                  # "...पूरा business!" on the freeze-frame, after the scratch
              vo("l2", "l2", starts["B_iris"] + 0.4),                    # "सुबह सात बजे..." ends before the kick
              vo("l3", "l3", starts["D"] + 0.1),
              vo("l4", "l4", E0 + 0.05),                                 # "तीन views... और एक comment (bubble pops). मम्मी का।" then the trombone
              vo("l5", "l5", starts["F"] + 0.9),
              vo("l6", "l6", starts["G"] + 0.15),
              vo("l7", "l7", starts["H"] + SL + 0.1, vol=0.85),
              vo("l8", "l8", starts["J"] + 0.2),                         # "फ़ोन, customer, cooker... सब एक साथ!"
              vo("l9", "l9", starts["K"] + 1.0),                         # "Business बढ़ाना है... पर किसकी help लें?" in the night silence
              vo("l10", "l10", LOGO - 1.44),                             # "तभी..." on the wake-up cut, "Prometrix" as the logo pops
              vo("l11", "l11", starts["M"] + SL + 0.3),
              vo("l12", "l12", starts["O"] + 0.1),                       # FLARE (4.7 s line, starts as its scene slides in)
              vo("l13", "l13", starts["P"] + 0.35),                      # PULSE
              vo("l14", "l14", starts["Q"] + 0.4),                       # REACH
              vo("l15", "l15", starts["R"] + 1.3),                       # "आप अपना काम कीजिए... marketing हम संभालेंगे।"
              vo("l16", "l16", starts["S"] + 3.8),                       # "जुगाड़ नहीं... Prometrix!" as the bots pop out for her
              vo("l17", "l17", starts["T_end"] + 1.0, trim_in=0.96)]     # only "आज ही demo book कीजिए!" (the "Prometrix." before it doubled l16), with the button                  # "BEACON संभालता है आपकी Google Business Profile."

tl = {"version": 2, "video": video, "text": texts, "audio": audio, "overlay": overlay, "captions": {"enabled": False, "asset_id": None, "style": "clean", "font": "poppins"}}
r = c.put(f"{BASE}/timeline", json={"timeline": tl}); r.raise_for_status(); d = r.json()["data"]
print("duration", d.get("duration_seconds"), "expected", TOTAL, "| starts", starts, "| door", DOOR, "key", KEY, "slap", SLAP)
