"""Omni clips for the TCT "Pichhle saal ki mithai" reel (project in state.json).
sweets starts from sweets_916.png; every clinic clip starts AND ends on clinic_916.png (Tara alone), so they join cleanly.
  python clips.py write            -> prompts/<key>.txt
  python clips.py queue [key...]   -> posts the clips (ids in state.json clips[<key>])
  python clips.py fetch [key...]   -> waits and saves out/<key>.mp4"""
import sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

SWEETS = """Polished 3D animated family film in a soft clay-render style, exactly like the first frame: a warm festive Indian dining table with five sweets (laddoos on a brass plate with a small lit clay diya, a bowl of gulab jamun in syrup, a bowl of gajar ka halwa with almonds, a fruit cake with one slice cut, a few gold-foil chocolates with confetti).
Camera: one very slow, smooth push-in towards the sweets for the whole clip; no cuts, no pans, no tilts.
Small gentle movements only: the diya flame flickers softly, a thin wisp of steam rises from the halwa, the syrup on the gulab jamuns glistens, one or two confetti pieces settle on the table.
Nothing new appears: no people, no hands, no characters, no extra food. Every sweet keeps its shape, count and place.
No text, writing, letters, numbers, labels, logos or watermarks anywhere. Silent: no voices, no music, no sound effects."""

CLINIC_STYLE = """Polished 3D animated family film in a soft clay-render style: rounded shapes, matte surfaces, warm and premium, exactly like the first frame. Locked-off camera: the camera does not move, zoom or cut at all. The whole clip stays in the clinic lounge of the first frame; nothing new appears, and no props are added. Nobody else is in the room.

Dr. Tara sits alone in the middle of the sage-green sofa: a South Asian woman doctor with black hair in a low ponytail, round sage-green glasses, a sage-green lab coat with a small tooth badge, a teal lanyard. She talks straight to the camera like a friendly doctor explaining something simple: warm, clear and calm, with natural small hand gestures, a little nod or a smile between phrases. Voice: a warm, bright, clear adult Indian woman speaking natural Delhi Hindi at a normal, easy pace, never slow or sleepy.

The clip ends exactly on the first frame's pose: Tara's hands back together on her lap, a gentle closed-mouth smile.

No text, writing, letters, numbers, captions, subtitles, logos or watermarks anywhere. No music and no sound effects; only Tara's spoken line below, lip-synced. Nobody else speaks."""

CLIPS = {  # key: (seconds, first-frame key, style, timed beat)
    "sweets": (8, "sweets", SWEETS, ""),
    "intro": (6, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.2s] Tara smiles, opens both hands a little and says in Hindi, warm and reassuring: "Mithai chhodne ki zaroorat nahi... bas teen baatein yaad rakhiye."
[5.2-6s] She settles back into the first frame's pose."""),
    "t1": (6, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.2s] Tara holds up one finger, then makes a small gentle gesture, and says in Hindi, calm and clear: "Pehli... meetha khaane ke baad, paani se kulla zaroor kijiye."
[5.2-6s] She settles back into the first frame's pose."""),
    "t2": (8, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-7.2s] Tara holds up two fingers, then shakes her head gently and smiles, saying in Hindi, calm and easy: "Doosri... din bhar thoda thoda meetha mat khaate rahiye. Khaane ke saath hi kha lijiye." She says "thoda" exactly two times, not three.
[7.2-8s] She settles back into the first frame's pose."""),
    "t3": (7, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.3s] Tara holds up three fingers, then mimes brushing her teeth for a moment with one hand, and says in Hindi, clear and friendly: "Teesri... din mein do baar, do minute, fluoride wale toothpaste se brush kijiye."
[6.3-7s] She settles back into the first frame's pose."""),
    "close": (6, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.3s] Tara looks straight at the camera with a warm, open smile and says in Hindi, gently inviting: "Aur naye saal ki shuruaat... ek dental check-up se kijiye."
[5.3-6s] She settles back into the first frame's pose with a small nod."""),
}


def write():
    for k, (_, _, style, beat) in CLIPS.items():
        (HERE / "prompts" / f"{k}.txt").write_text(style + ("\n\n" + beat if beat else "") + "\n", encoding="utf-8")
    print("wrote", len(CLIPS))


def queue(keys):
    for k in keys:
        sec, first, _, _ = CLIPS[k]
        body = {"mode": "frames", "prompt": (HERE / "prompts" / f"{k}.txt").read_text(encoding="utf-8").strip(),
                "duration_seconds": sec, "first_frame_asset_id": studio.s["assets"][first]}
        if first == "clinic": body["last_frame_asset_id"] = studio.s["assets"]["clinic"]
        r = studio.httpx.post(f"{studio.BASE}/clips", json=body, timeout=120)
        if r.status_code >= 400: print(k, r.status_code, r.text[:400]); continue
        studio.s.setdefault("clips", {})[k] = r.json()["data"]["id"]; studio.save(); print("queued", k, sec)


if __name__ == "__main__":
    c, keys = sys.argv[1], sys.argv[2:] or list(CLIPS)
    if c == "write": write()
    elif c == "queue": queue(keys)
    elif c == "fetch":
        for k in keys: studio.fetch(k)
