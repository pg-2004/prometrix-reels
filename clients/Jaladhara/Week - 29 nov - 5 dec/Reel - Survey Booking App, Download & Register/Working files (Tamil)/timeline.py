"""Timing table for the Jaladhaara Survey Booking how-to reel, TAMIL version (same stage, screens and look as the Hinglish reel).
Writes stage/data.js. Times are seconds of the animation; screen coordinates are pixels of the 720x1600 screenshots
(w6m = w6 with the phone number blurred).

Every line starts after the one before with the same gap the Hinglish reel used, and every fixed time of the Hinglish table
(step titles, screen fades, the phone's entrance) is now tied to the line it belonged to, so the screens follow the English voice."""
import json
from pathlib import Path
HERE = Path(__file__).parent
PICK = json.loads((HERE / "vo_pick.json").read_text(encoding="utf-8"))
ORDER = ["hook", "download", "location", "login", "profile", "agree", "home", "notice", "cta"]
GAP = {"download": .32, "location": .36, "login": .33, "profile": .35, "agree": .34, "home": .46, "notice": .35, "cta": .51}   # as in Hinglish
START = {"hook": 0.35}
for a, b in zip(ORDER, ORDER[1:]): START[b] = round(START[a] + PICK[a]["seconds"] + GAP[b], 2)
END = round(START["cta"] + PICK["cta"]["seconds"] + 2.33, 1)
S = START
def m(line, word): return round(START[line] + PICK[line]["marks"][word], 2)

PHONE = m("hook", "jala") + 0.97                                  # Hinglish: the phone rose 0.97 s after the name
EVENTS = [
    {"to": "w1", "type": "show", "at": PHONE},
    {"to": "w2", "type": "fill", "at": m("download", "install") + 0.27, "dur": 0.3},          # Install -> Uninstall / Open
    {"to": "w4", "type": "launch", "at": m("download", "open") + 0.3, "dur": 0.55, "from": [522, 760]},
    {"to": "w3", "type": "fade", "at": m("location", "allow") + 0.32, "dur": 0.3},              # the app's prompt -> Android's
    {"to": "w5", "type": "fade", "at": S["login"] - 0.45, "dur": 0.4},
    {"to": "w6m", "type": "nav", "at": m("login", "login") + 0.2, "dur": 0.45},
    {"to": "w7", "type": "nav", "at": m("profile", "complete") + 0.45, "dur": 0.45},
    {"to": "w8", "type": "nav", "at": m("agree", "iagree") + 0.4, "dur": 0.45},
    {"to": "w9", "type": "fill", "at": S["notice"] - 0.4, "dur": 0.3},
]
TAPS = [
    ["w1", 360, 760, m("download", "install") + 0.05], ["w2", 522, 760, m("download", "open") + 0.05],
    ["w4", 360, 1280, m("location", "allow") + 0.08], ["w3", 360, 1272, m("location", "so") + 0.35],
    ["w5", 360, 1018, m("login", "verification") + 0.2], ["w6m", 360, 1232, m("profile", "complete") + 0.1],
    ["w7", 70, 1306, m("agree", "tick") + 0.05], ["w7", 360, 1444, m("agree", "iagree") + 0.05],
    ["w8", 360, 1480, m("home", "book") + 0.05],
]
TICKS = [["w7", 70, 1306, m("agree", "tick") + 0.08]]           # the agreement checkbox gets its tick when tapped
RINGS = [
    ["w1", 14, 486, 706, 700, m("download", "name") - 0.2, m("download", "name") + 1.2],
    ["w5", 80, 842, 640, 942, m("login", "mobile"), m("login", "mobile") + 1.6],
    ["w6m", 76, 806, 644, 904, m("profile", "name"), m("profile", "name") + 1.5],
    ["w7", 22, 1278, 700, 1380, m("agree", "tick") - 0.35, m("agree", "iagree") - 0.4],
    ["w8", 34, 708, 350, 862, m("home", "agri"), m("home", "house") - 0.05],
    ["w8", 370, 708, 690, 862, m("home", "house"), m("home", "comm") - 0.05],
    ["w8", 34, 882, 350, 1038, m("home", "comm"), m("home", "ind") - 0.05],
    ["w8", 370, 882, 690, 1038, m("home", "ind"), m("home", "ind") + 0.85],
    ["w9", 26, 176, 694, 262, m("notice", "survey") - 0.1, END],
]
TITLES = [
    ["Download the app", "STEP 1 OF 4", S["download"] - 0.15, S["location"] - 0.1, 1],
    ["Allow location & log in", "STEP 2 OF 4", S["location"] - 0.1, S["profile"] - 0.15, 2],
    ["Your profile", "STEP 3 OF 4", S["profile"] - 0.15, S["agree"] - 0.15, 3],
    ["Accept the agreement", "STEP 4 OF 4", S["agree"] - 0.15, S["home"] - 0.45, 4],
    ["You're in!", "WELCOME", S["home"] - 0.45, S["cta"] - 0.2, 5],
]
SUBS = [   # Tamil script; English app words in Latin; the brand in Latin so people can type it into Play Store
    ["உங்க நிலத்துல groundwater survey பண்ணணுமா?", S["hook"] + 0.6, m("hook", "so") - 0.1],
    ["அப்போ, Jaladhaara app-ல உங்க account-ஐ ஆரம்பிக்கலாம்.", m("hook", "so") - 0.1, S["download"] - 0.05],
    ["Play Store-ல 'Jaladhaara Survey Booking'-ன்னு search பண்ணுங்க…", S["download"], m("download", "tap") - 0.15],
    ["install பண்ணுங்க… அப்புறம் open.", m("download", "tap") - 0.15, S["location"] - 0.05],
    ["Location allow பண்ணுங்க…", S["location"], m("location", "so") - 0.1],
    ["அப்போதான் உங்க பக்கத்துல இருக்கிற experts கிடைப்பாங்க.", m("location", "so") - 0.1, S["login"] - 0.05],
    ["அப்புறம் உங்க mobile number-ஐ போடுங்க…", S["login"], m("login", "get") - 0.25],
    ["verification code வெச்சு login பண்ணுங்க.", m("login", "get") - 0.25, S["profile"] - 0.05],
    ["உங்க பேரை போடுங்க…", S["profile"], m("profile", "then") - 0.2],
    ["அப்புறம் 'Complete and Continue' tap பண்ணுங்க.", m("profile", "then") - 0.2, S["agree"] - 0.05],
    ["User agreement-ஐ படிச்சு, tick பண்ணுங்க…", S["agree"], m("agree", "then") - 0.2],
    ["அப்புறம் 'I Agree' tap பண்ணுங்க.", m("agree", "then") - 0.2, S["home"] - 0.05],
    ["அவ்வளவுதான்! விவசாயம், வீடு, commercial, industrial —", S["home"], m("home", "now") - 0.3],
    ["எதுவா இருந்தாலும், survey…", m("home", "now") - 0.3, m("home", "here") - 0.2],
    ["இனிமே இங்கேயே book பண்ணலாம்.", m("home", "here") - 0.2, S["notice"] - 0.1],
]
CLOSE = {"bas": S["notice"]}                                     # the phone steps back; the date line plays big
CTA = {"at": S["cta"] - 0.15, "download": m("cta", "download"), "name": m("cta", "jala")}
TEXT = {
    "hookQ": "Groundwater survey?",
    "hookJ": "Book it on <b style=\"color:#7ee3dd;font-weight:800\">Jaladhaara</b><br>— here's how to sign up",
    "close": "Survey bookings —<br><span style=\"color:#7ee3dd\">டிசம்பர் 15 முதல்.</span>",
    "cta": "இன்னைக்கே download<br>பண்ணுங்க — <span style=\"color:#7ee3dd;font-style:italic\">Jaladhaara.</span>",   # two lines: Tamil runs wide
    "eLab": "FIND IT ON GOOGLE PLAY", "btn": "Download Jaladhaara", "chip": "Survey bookings open 15 Dec 2026",
}
STEP_ON = S["download"] - 0.15
DATA = {"END": END, "EVENTS": EVENTS, "TAPS": TAPS, "TICKS": TICKS, "RINGS": RINGS, "TITLES": TITLES, "SUBS": SUBS, "SUCCESS": 999,
        "CLOSE": CLOSE, "CTA": CTA, "HOOK": {"q": m("hook", "groundwater") - 0.3, "join": m("hook", "jala") - 0.1, "phone": PHONE},
        "STEPS": 4, "TEXT": TEXT, "STEP_ON": STEP_ON}
if __name__ == "__main__":
    (HERE / "stage" / "data.js").write_text("window.DATA = " + json.dumps(DATA, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("data.js written; end", END, "| start", START, "| phone", round(PHONE, 2), "| cta", CTA)
