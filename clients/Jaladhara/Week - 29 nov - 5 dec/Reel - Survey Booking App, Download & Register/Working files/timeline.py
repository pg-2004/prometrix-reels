"""Timing table for the Jaladhaara Survey Booking how-to reel (same stage as the Expert reel). Writes stage/data.js.
Times are seconds of the animation; screen coordinates are pixels of the 720x1600 screenshots (w6m = w6 with the phone number blurred)."""
import json
from pathlib import Path
HERE = Path(__file__).parent
PICK = json.loads((HERE / "vo_pick.json").read_text(encoding="utf-8"))
START = {"hook": 0.35, "download": 7.75, "location": 14.8, "login": 19.0, "profile": 24.6, "agree": 29.15, "home": 33.4,
         "notice": 41.3, "cta": 44.4}
END = 49.0
def m(line, word): return round(START[line] + PICK[line]["marks"][word], 2)

EVENTS = [
    {"to": "w1", "type": "show", "at": 5.4},
    {"to": "w2", "type": "fill", "at": m("download", "install") + 0.27, "dur": 0.3},          # Install -> Uninstall / Open
    {"to": "w4", "type": "launch", "at": m("download", "open") + 0.3, "dur": 0.55, "from": [522, 760]},
    {"to": "w3", "type": "fade", "at": m("location", "allow") + 0.32, "dur": 0.3},              # the app's prompt -> Android's
    {"to": "w5", "type": "fade", "at": 18.55, "dur": 0.4},
    {"to": "w6m", "type": "nav", "at": m("login", "login") + 0.2, "dur": 0.45},
    {"to": "w7", "type": "nav", "at": m("profile", "Complete") + 0.45, "dur": 0.45},
    {"to": "w8", "type": "nav", "at": m("agree", "I Agree") + 0.4, "dur": 0.45},
    {"to": "w9", "type": "fill", "at": 40.9, "dur": 0.3},
]
TAPS = [
    ["w1", 360, 760, m("download", "install") + 0.05], ["w2", 522, 760, m("download", "open") + 0.05],
    ["w4", 360, 1280, m("location", "allow") + 0.08], ["w3", 360, 1272, m("location", "ताकि") + 0.35],
    ["w5", 360, 1018, m("login", "verification") + 0.2], ["w6m", 360, 1232, m("profile", "Complete") + 0.1],
    ["w7", 70, 1306, m("agree", "tick") + 0.05], ["w7", 360, 1444, m("agree", "I Agree") + 0.05],
    ["w8", 360, 1480, m("home", "book") + 0.05],
]
TICKS = [["w7", 70, 1306, m("agree", "tick") + 0.08]]           # the agreement checkbox gets its tick when tapped
RINGS = [
    ["w1", 14, 486, 706, 700, m("download", "खोजिए") - 0.2, m("download", "खोजिए") + 1.2],
    ["w5", 80, 842, 640, 942, m("login", "mobile"), m("login", "mobile") + 1.6],
    ["w6m", 76, 806, 644, 904, m("profile", "नाम"), m("profile", "नाम") + 1.5],
    ["w7", 22, 1278, 700, 1380, m("agree", "tick") - 0.35, m("agree", "I Agree") - 0.4],
    ["w8", 34, 708, 350, 862, m("home", "खेती"), m("home", "घर") - 0.05],
    ["w8", 370, 708, 690, 862, m("home", "घर"), m("home", "commercial") - 0.05],
    ["w8", 34, 882, 350, 1038, m("home", "commercial"), m("home", "industrial") - 0.05],
    ["w8", 370, 882, 690, 1038, m("home", "industrial"), m("home", "industrial") + 0.85],
    ["w9", 26, 176, 694, 262, m("notice", "Survey") - 0.1, END],
]
TITLES = [
    ["Download the app", "STEP 1 OF 4", 7.6, 14.7, 1],
    ["Allow location & log in", "STEP 2 OF 4", 14.7, 24.45, 2],
    ["Your profile", "STEP 3 OF 4", 24.45, 29.0, 3],
    ["Accept the agreement", "STEP 4 OF 4", 29.0, 32.95, 4],
    ["You're in!", "WELCOME", 32.95, 44.2, 5],
]
SUBS = [
    ["Apni zameen par groundwater survey karwana hai?", START["hook"] + 0.6, m("hook", "तो चलिए") - 0.1],
    ["Toh chaliye… Jaladhaara app par, aapka account banaate hain.", m("hook", "तो चलिए") - 0.1, START["download"] - 0.05],
    ["Play Store par 'Jaladhaara Survey Booking' khojiye…", START["download"], m("download", "install") - 0.25],
    ["install kijiye… aur open.", m("download", "install") - 0.25, START["location"] - 0.05],
    ["Location allow kijiye…", START["location"], m("location", "ताकि") - 0.1],
    ["taaki aapke paas ke experts mil sakein.", m("location", "ताकि") - 0.1, START["login"] - 0.05],
    ["Phir apna mobile number daaliye…", START["login"], m("login", "verification") - 0.4],
    ["aur verification code se login kijiye.", m("login", "verification") - 0.4, START["profile"] - 0.05],
    ["Apna naam bhariye… aur 'Complete and Continue'.", START["profile"], START["agree"] - 0.05],
    ["User agreement padhiye, tick kijiye… aur 'I Agree'.", START["agree"], START["home"] - 0.05],
    ["Bas! Kheti, ghar, commercial ya industrial —", START["home"], m("home", "survey") - 0.3],
    ["apni zameen ka survey… ab yahin se book hoga.", m("home", "survey") - 0.3, START["notice"] - 0.1],
]
CLOSE = {"bas": START["notice"]}                                 # the phone steps back; the date line plays big
CTA = {"at": START["cta"] - 0.15, "download": m("cta", "download"), "name": m("cta", "जलधारा")}
TEXT = {
    "hookQ": "Groundwater survey?",
    "hookJ": "Book it on <b style=\"color:#7ee3dd;font-weight:800\">Jaladhaara</b><br>— here's how to sign up",
    "close": "Survey booking —<br><span style=\"color:#7ee3dd;font-style:italic\">15 December se shuru.</span>",
    "cta": "Aaj hi download kijiye —<br><span style=\"color:#7ee3dd;font-style:italic\">Jaladhaara.</span>",
    "eLab": "FIND IT ON GOOGLE PLAY", "btn": "Download Jaladhaara", "chip": "Survey bookings open 15 Dec 2026",
}
DATA = {"END": END, "EVENTS": EVENTS, "TAPS": TAPS, "TICKS": TICKS, "RINGS": RINGS, "TITLES": TITLES, "SUBS": SUBS, "SUCCESS": 999,
        "CLOSE": CLOSE, "CTA": CTA, "HOOK": {"q": m("hook", "groundwater") - 0.3, "join": m("hook", "जलधारा") - 0.1, "phone": 5.4},
        "STEPS": 4, "TEXT": TEXT, "STEP_ON": 7.6}
if __name__ == "__main__":
    (HERE / "stage" / "data.js").write_text("window.DATA = " + json.dumps(DATA, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("data.js written; end", END, "| cta", CTA)
