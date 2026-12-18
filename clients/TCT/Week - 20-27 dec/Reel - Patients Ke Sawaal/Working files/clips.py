"""Omni clips for the TCT "Patients ke sawaal, Dr. Tara ke jawaab" reel (project in state.json).
The hook starts from base.png (2D paper). Every clinic clip starts AND ends on clinic_first.png, so they join cleanly.
  python clips.py write            -> prompts/<key>.txt
  python clips.py queue [key...]   -> posts the clips (ids in state.json clips[<key>])
  python clips.py fetch [key...]   -> waits and saves out/<key>.mp4"""
import sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

HOOK_STYLE = """Flat cartoon animation on one sheet of plain warm off-white paper, seen straight on and filling the whole frame, lit flat and evenly. Locked-off camera: no zoom, no pan, no camera movement at all. The paper stays completely plain and empty: no lines, no grid, no props, and no writing of any kind anywhere — no text, letters, numbers, labels, captions, logos, watermarks or symbols. The top half of the frame stays empty paper the whole time; all action stays in the lower half, and both characters stay exactly the same size and in the same places as in the first frame, never bigger.

On the left stands Blinky, the eye-care mascot: a round glossy yellow ball body, thick round royal-blue glasses over big white eyes with dark pupils, a few short black hair-tick lines on top, rosy cheeks, short yellow arms with white cartoon gloves, short yellow legs and blue sneakers with white soles. Voice: a friendly, slightly nerdy boyish voice, calm and conversational.

On the right floats Smiley, the dental mascot: a flat 2D puffy ivory-cream cloud with a teal outline, big round dark-teal eyes with white highlights, peach blush cheeks, a wide smile showing two tiny front teeth, and two short stubby cloud arms. He has no legs and no feet: the bottom of his body is round and he always hovers a little above the paper. Voice: soft, warm, cute and gentle.

Keep both characters looking exactly as in the first frame for the whole clip."""

CLINIC_STYLE = """Polished 3D animated family film in a soft clay-render style: rounded shapes, matte surfaces, warm and premium, exactly like the first frame. Locked-off camera: the camera does not move, zoom or cut at all. The whole clip stays in the clinic lounge of the first frame; nothing new appears, and no props are added.

Dr. Tara sits in the middle of the sage-green sofa: a South Asian woman doctor with black hair in a low ponytail, round sage-green glasses, a sage-green lab coat with a small tooth badge, a teal lanyard. When she talks, she talks straight to the camera like a friendly doctor explaining something simple: warm, clear and calm, with natural small hand gestures, a little nod or a smile between phrases. Voice: a warm, bright, clear adult Indian woman speaking natural Delhi Hindi at a normal, easy pace, never slow or sleepy.

Blinky (the small yellow ball with blue glasses, on the left) and Smiley (the small ivory cloud, on the right) sit on the rug in front of her exactly as in the first frame; they stay small and in the same places, with only small movements.

The clip ends exactly on the first frame's pose: Tara's hands back together on her lap, a gentle closed-mouth smile, both mascots still.

No text, writing, letters, numbers, captions, subtitles, logos or watermarks anywhere. No music and no sound effects; only the spoken lines below, each lip-synced to its speaker. Nobody else speaks."""

SMILEY_ASKS = "Smiley's voice: soft, warm, cute and gentle, a little curious."
BLINKY_ASKS = "Blinky's voice: a friendly, slightly nerdy boyish voice, calm and curious."

CLIPS = {  # key: (seconds, first-frame key, style, timed beat)
    "hook": (8, "base", HOOK_STYLE, """[0-0.6s] Both stand still exactly as in the first frame, then Blinky leans slightly towards the camera.
[0.6-3.4s] Blinky looks straight at the camera with a friendly, curious face, raises one gloved hand palm-up, and says in Hindi, calmly, like talking to a friend: "Daanton aur aankhon ke kuch sawaal... jo sab poochhte hain." Smiley listens, nodding a little.
[3.4-3.7s] Blinky turns his head towards Smiley.
[3.7-7.5s] Smiley bobs up gently, looks at the camera and waves one cloud arm forward in a "come along" gesture, saying warmly in Hindi: "Chalo, The Caring Touch Clinic mein... Doctor Tara se jawaab lete hain." Blinky nods along.
[7.5-8s] Both settle back into exactly the pose of the first frame, smiling.
Only these two lines are spoken, in Hindi with a natural Delhi accent, lip-synced to the speaking character. No narrator, no other voices.
Sound: only the two voices. No music, no sound effects."""),
    "q1a": (10, "clinic_first", CLINIC_STYLE, SMILEY_ASKS + """
[0-0.4s] Still, as in the first frame.
[0.4-3.6s] Smiley bobs up a little, turns his face up towards Tara and asks in Hindi, curious and a little worried: "Brush karte waqt masoodon se khoon aaye... toh kya karein?" Tara looks down at him kindly and listens. Only Smiley speaks here.
[3.6-4.0s] Tara looks up to the camera.
[4.0-9.4s] Tara says in Hindi, calm and reassuring, with a small hand gesture: "Brush karna band mat kijiye. Naram brush se, halke haath se... din mein do baar." Smiley nods. Only Tara speaks here.
[9.4-10s] Everyone settles back into the first frame's pose."""),
    "q1b": (7, "clinic_first", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.4s] Tara leans forward slightly, caring and clear, and says in Hindi: "Khoon aksar masoodon ki sujan ka pehla nishaan hota hai... isliye dentist ko zaroor dikhaiye." Only Tara speaks.
[6.4-7s] She settles back into the first frame's pose."""),
    "q2a": (10, "clinic_first", CLINIC_STYLE, BLINKY_ASKS + """
[0-0.4s] Still, as in the first frame.
[0.4-3.4s] Blinky shuffles forward a little, pushes his glasses up, turns his face up towards Tara and asks in Hindi, curious: "Bachchon ki aankhein pehli baar kab check karwaayein?" Tara looks down at him kindly and listens. Only Blinky speaks here.
[3.4-3.8s] Tara looks up to the camera.
[3.8-9.4s] Tara says in Hindi, calm and clear, counting gently on her fingers: "Teen se paanch saal ki umar mein, school shuru hone se pehle... ek baar zaroor." Blinky nods. Only Tara speaks here.
[9.4-10s] Everyone settles back into the first frame's pose."""),
    "q2b": (7, "clinic_first", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.4s] Tara leans forward slightly, caring and clear, and says in Hindi: "Aur agar bachcha TV ke bahut paas baithta hai, ya aankhein sikodta hai... toh pehle hi dikhaiye." Only Tara speaks.
[6.4-7s] She settles back into the first frame's pose."""),
    "q3a": (10, "clinic_first", CLINIC_STYLE, SMILEY_ASKS + """
[0-0.4s] Still, as in the first frame.
[0.4-3.2s] Smiley bobs up a little, turns his face up towards Tara and asks in Hindi, curious: "Daant ka check-up aur safaai... kitni baar karwaayein?" Tara looks down at him kindly and listens. Only Smiley speaks here.
[3.2-3.6s] Tara looks up to the camera.
[3.6-9.4s] Tara says in Hindi, calm and easy, with an open-palm gesture: "Sabke liye ek hi niyam nahi hai. Kisi ko teen mahine mein, kisi ko saal-do saal mein." Smiley nods. Only Tara speaks here.
[9.4-10s] Everyone settles back into the first frame's pose."""),
    "q3b": (7, "clinic_first", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-6.4s] Tara smiles and says in Hindi, warm and clear, with a small nod: "Aapke daant aur masoode dekh kar... dentist batayenge ki aapko kab aana hai." Only Tara speaks.
[6.4-7s] She settles back into the first frame's pose."""),
    "close": (6, "clinic_first", CLINIC_STYLE, """[0-0.3s] Still, as in the first frame.
[0.3-5.4s] Tara looks straight at the camera with a warm, open smile and says in Hindi, gently inviting: "Aapka bhi koi sawaal ho... toh clinic aakar zaroor poochiye." Blinky and Smiley wave a little at the camera. Only Tara speaks.
[5.4-6s] Everyone settles back into the first frame's pose."""),
}


def write():
    for k, (_, _, style, beat) in CLIPS.items():
        (HERE / "prompts" / f"{k}.txt").write_text(style + "\n\n" + beat + "\n", encoding="utf-8")
    print("wrote", len(CLIPS))


def queue(keys):
    for k in keys:
        sec, first, _, _ = CLIPS[k]
        body = {"mode": "frames", "prompt": (HERE / "prompts" / f"{k}.txt").read_text(encoding="utf-8").strip(),
                "duration_seconds": sec, "first_frame_asset_id": studio.s["assets"][first]}
        if first == "clinic_first": body["last_frame_asset_id"] = studio.s["assets"]["clinic_first"]
        r = studio.httpx.post(f"{studio.BASE}/clips", json=body, timeout=120)
        if r.status_code >= 400: print(k, r.status_code, r.text[:400]); continue
        studio.s.setdefault("clips", {})[k] = r.json()["data"]["id"]; studio.save(); print("queued", k, sec)


if __name__ == "__main__":
    c, keys = sys.argv[1], sys.argv[2:] or list(CLIPS)
    if c == "write": write()
    elif c == "queue": queue(keys)
    elif c == "fetch":
        for k in keys: studio.fetch(k)
