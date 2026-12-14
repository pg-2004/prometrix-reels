"""Dr. Tara's clinic clips for the TCT "Nuskhe: Kaam ya Nuksaan?" reel. Every clip starts AND ends on clinic_first.png
(Omni Frames, first = last frame, no @mentions), so the clips join without a jump and Tara never drifts.
  python tara_clips.py write            -> prompts/tara_<key>.txt
  python tara_clips.py queue [key...]    -> posts the clips (ids in state.json clips[tara_<key>])
  python tara_clips.py fetch [key...]    -> waits and saves out/tara_<key>.mp4"""
import json, sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

STYLE = """Polished 3D animated family film in a soft clay-render style: rounded shapes, matte surfaces, warm and premium, exactly like the first frame. Locked-off camera: the camera does not move, zoom or cut at all. The whole clip stays in the clinic lounge of the first frame; nothing new appears, and no props are added.

Dr. Tara sits in the middle of the sage-green sofa: a South Asian woman doctor with black hair in a low ponytail, round sage-green glasses, a sage-green lab coat with a small tooth badge, a teal lanyard. She talks straight to the camera like a friendly doctor explaining something simple: warm, lively and clear, with natural small hand gestures, a little nod or a smile between phrases. Voice: a warm, bright, clear adult Indian woman speaking natural Delhi Hindi at a normal, lively pace, never slow or sleepy.

Blinky (the small yellow ball with blue glasses) and Smiley (the small ivory cloud) sit on the rug in front of her exactly as in the first frame, facing her and listening; they stay small and in the same places, with only tiny reactions. They never speak.

The clip ends exactly on the first frame's pose: Tara's hands back together on her lap, a gentle closed-mouth smile, both mascots still.

No text, writing, letters, numbers, captions, subtitles, logos or watermarks anywhere. No music and no sound effects; only Tara's voice, lip-synced. Nobody else speaks."""

CLIPS = {  # key: (seconds, timed action + line)
    "intro": (8, """[0-0.5s] Still, as in the first frame.
[0.5-7s] Tara opens her hands a little, palms up, as if weighing two things, and says in Hindi: "Saare nuskhe galat nahi hote... aur saare nuskhe kaam bhi nahi karte. Kuch... nuksaan bhi kar sakte hain." On "nuksaan" she raises her eyebrows gently.
[7-8s] She settles back into the first frame's pose."""),
    "rose_a": (9, """[0-0.4s] Still, as in the first frame.
[0.4-8.3s] Tara points lightly with one hand up towards the empty wall on her left side (the right side of the frame), then turns back to the camera and says in Hindi: "Jaise, aankhon mein gulab jal daalna. Aankhon ko thandak toh deta hai... par bazaar wala ya ghar ka gulab jal sterile nahi hota, infection ka khatra rehta hai." Blinky gives a small surprised nod.
[8.3-9s] She settles back into the first frame's pose."""),
    "rose_b": (6, """[0-0.3s] Still, as in the first frame.
[0.3-5.4s] Tara leans forward slightly, caring and serious, and says in Hindi: "Aur agar aankhein roz dukhti hain ya laal rehti hain... toh doctor ko zaroor dikhaiye."
[5.4-6s] She settles back into the first frame's pose."""),
    "clove_a": (10, """[0-0.4s] Still, as in the first frame.
[0.4-9.3s] Tara points lightly up towards the empty wall on her left side (the right side of the frame), then back to the camera with a fair, honest smile, and says in Hindi: "Daant dard mein laung ka tel... yeh sach mein thoda kaam karta hai, dard ko kuch der sunn kar deta hai. Par zyada ya seedha masoodon pe lagaya, toh jalan ho sakti hai." Smiley nods.
[9.3-10s] She settles back into the first frame's pose."""),
    "clove_b": (7, """[0-0.3s] Still, as in the first frame.
[0.3-6.4s] Tara shakes her head gently and says in Hindi: "Aur yeh dard ko chhupata hai, theek nahi karta. Dard ki wajah ke liye, dentist ko dikhana zaroori hai."
[6.4-7s] She settles back into the first frame's pose."""),
    "salt_a": (10, """[0-0.4s] Still, as in the first frame.
[0.4-9.3s] Tara points lightly up towards the empty wall on her left side (the right side of the frame), then back to the camera, a little more serious but still kind, and says in Hindi: "Namak ya koyle se daant ragadna... daant chamakte lagte hain, par yeh ghisne wali cheezein hain. Daant ki upar ki parat, enamel, dheere-dheere ghis jaati hai." Smiley looks surprised.
[9.3-10s] She settles back into the first frame's pose."""),
    "salt_b": (7, """[0-0.3s] Still, as in the first frame.
[0.3-6.4s] Tara says in Hindi, calmly and clearly: "Masoode peeche hatne lagte hain, thanda-garam lagne lagta hai... aur enamel wapas nahi aata."
[6.4-7s] She settles back into the first frame's pose."""),
    "close": (6, """[0-0.3s] Still, as in the first frame.
[0.3-5.3s] Tara smiles warmly at the camera and says in Hindi: "Toh koi bhi nuskha aazmane se pehle... ek baar doctor se zaroor poochiye." She gives a small encouraging nod at the end.
[5.3-6s] She settles back into the first frame's pose."""),
}


def write():
    for k, (sec, beat) in CLIPS.items():
        (HERE / "prompts" / f"tara_{k}.txt").write_text(STYLE + "\n\n" + beat + "\n", encoding="utf-8")
    print("wrote", len(CLIPS))


def queue(keys):
    for k in keys:
        sec, _ = CLIPS[k]
        body = {"mode": "frames", "prompt": (HERE / "prompts" / f"tara_{k}.txt").read_text(encoding="utf-8").strip(),
                "duration_seconds": sec, "first_frame_asset_id": studio.s["assets"]["clinic_first"],
                "last_frame_asset_id": studio.s["assets"]["clinic_first"]}
        r = studio.httpx.post(f"{studio.BASE}/clips", json=body, timeout=120)
        if r.status_code >= 400: print(k, r.status_code, r.text[:400]); continue
        studio.s.setdefault("clips", {})[f"tara_{k}"] = r.json()["data"]["id"]; studio.save(); print("queued", k, sec)


if __name__ == "__main__":
    c, keys = sys.argv[1], sys.argv[2:] or list(CLIPS)
    if c == "write": write()
    elif c == "queue": queue(keys)
    elif c == "fetch":
        for k in keys: studio.fetch(f"tara_{k}")
