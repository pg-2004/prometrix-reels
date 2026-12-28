"""Omni clips for the TCT "Delhi ki hawa aur aankhein" reel (project in state.json).
smog starts from smog_916.png; every clinic clip starts AND ends on clinic_916.png (Tara alone), so they join cleanly.
  python clips.py write            -> prompts/<key>.txt
  python clips.py queue [key...]   -> posts the clips (ids in state.json clips[<key>])
  python clips.py fetch [key...]   -> waits and saves out/<key>.mp4"""
import sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

SMOG = """Polished 3D animated family film in a soft clay-render style, exactly like the first frame: inside a warm, simple home, looking at a large window; outside, flat rooftops with water tanks, distant buildings and bare trees fade into thick grey-brown winter smog under a pale, dim orange sun. Folded glasses and a small potted plant on the white sill.
Camera: one very slow, smooth push-in towards the window for the whole clip; no cuts, no pans, no tilts.
Small gentle movements only: the smog outside drifts slowly sideways, the haze thickens a little, the plant's leaves stir very slightly.
Nothing new appears: no people, no hands, no characters, no birds, no vehicles. The glasses and the plant keep their shape and place.
No text, writing, letters, numbers, signs, logos or watermarks anywhere. Silent: no voices, no music, no sound effects."""

CLINIC_STYLE = """Polished 3D animated family film in a soft clay-render style: rounded shapes, matte surfaces, warm and premium, exactly like the first frame. Locked-off camera: the camera does not move, zoom or cut at all. The whole clip stays in the clinic lounge of the first frame; nothing new appears, and no props are added. Nobody else is in the room.

Dr. Tara sits alone in the middle of the sage-green sofa: a South Asian woman doctor with black hair in a low ponytail, round sage-green glasses, a sage-green lab coat with a small tooth badge, a teal lanyard. She talks straight to the camera like a friendly doctor explaining something simple: warm, clear and calm, with natural small hand gestures, a little nod or a smile between phrases. Voice: a warm, bright, clear adult Indian woman speaking natural Delhi Hindi at a normal, easy pace, never slow or sleepy.

The clip ends exactly on the first frame's pose: Tara's hands back together on her lap, a gentle closed-mouth smile.

No text, writing, letters, numbers, captions, subtitles, logos or watermarks anywhere. No music and no sound effects; only Tara's spoken line below, lip-synced. Nobody else speaks."""

CLIPS = {  # key: (seconds, first-frame key, style, timed beat)
    "smog": (6, "smog", SMOG, ""),
    "intro": (6, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.2s] Tara looks at the camera with a caring face, then smiles a little and opens one hand, saying in Hindi, calm and clear: "Aisi hawa mein... aankhon ke liye bas teen baatein yaad rakhiye."
[5.2-6s] She settles back into the first frame's pose."""),
    "t1": (7, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.3s] Tara holds up one finger, then gently waves her hand side to side in a kind "no", and says in Hindi, calm and clear: "Pehli... aankhein mat ragadiye. Saaf, thande paani se halke se dhoiye." She does not touch her eyes.
[6.3-7s] She settles back into the first frame's pose."""),
    "t2": (6, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.2s] Tara holds up two fingers, then lightly touches the frame of her own glasses with one hand, and says in Hindi, friendly and clear: "Doosri... bahar nikalte waqt chashma ya sunglasses pehniye."
[5.2-6s] She settles back into the first frame's pose."""),
    "t3": (7, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.3s] Tara holds up three fingers, then raises one open palm in a gentle, caring "careful" gesture, and says in Hindi, calm and serious but kind: "Teesri... bina doctor ki salah ke koi bhi eye drops mat daaliye." She says the line once, straight through, without repeating any words.
[6.3-7s] She settles back into the first frame's pose."""),
    "close": (7, "clinic", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.3s] Tara looks straight at the camera with a warm, caring smile and says in Hindi, gently: "Laali ya jalan kuch din mein theek na ho... toh aankhon ki jaanch zaroor karwaiye."
[6.3-7s] She settles back into the first frame's pose with a small nod."""),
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
