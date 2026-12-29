"""Omni clips for the TCT "Ek daant ki kahani" reel (project in state.json). Each clip goes from one decay stage to the next
(first frame = stage N, last frame = stage N+1, both 9:16), with the camera locked, so the clips join cleanly.
  python clips.py write            -> prompts/<key>.txt
  python clips.py queue [key...]   -> posts the clips (ids in state.json clips[<key>])
  python clips.py fetch [key...]   -> waits and saves out/<key>.mp4"""
import sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

STYLE = """A premium 3D medical illustration of one molar tooth shown as a cutaway (white enamel shell, cream-yellow dentine, pink-red pulp with a thin nerve, pink gum), on a dark teal studio background, exactly like the first frame.
Camera: completely locked; no zoom, no pan, no rotation, no cuts. The tooth does not move, turn or change shape.
Only the decay changes, slowly and smoothly, as described below, ending exactly on the last frame. A soft studio highlight drifts very slowly across the glossy enamel.
Calm and clinical, not scary: no blood, no cracks, nothing breaking.
No text, writing, letters, numbers, labels, arrows, logos or watermarks anywhere. Silent: no voices, no music, no sound effects."""

CLIPS = {  # key: (seconds, first stage, last stage, what changes)
    "c1": (5, "s0", "s1", "Over the first half of the clip, a small light-brown spot slowly appears on the top-left of the white enamel and stays there; it stays only in the outer white layer."),
    "c2": (5, "s1", "s2", "The small brown spot slowly grows deeper, through the white enamel and down into the cream dentine as a brown cone, stopping before the pink pulp."),
    "c3": (5, "s2", "s3", "The brown cone slowly grows further down until it just touches the pink pulp; the pulp slowly turns a little redder, with a faint warm glow."),
}


def write():
    for k, (_, _, _, change) in CLIPS.items():
        (HERE / "prompts" / f"{k}.txt").write_text(STYLE + "\n\n" + change + "\n", encoding="utf-8")
    print("wrote", len(CLIPS))


def queue(keys):
    for k in keys:
        sec, a, b, _ = CLIPS[k]
        body = {"mode": "frames", "prompt": (HERE / "prompts" / f"{k}.txt").read_text(encoding="utf-8").strip(),
                "duration_seconds": sec, "first_frame_asset_id": studio.s["assets"][a], "last_frame_asset_id": studio.s["assets"][b]}
        r = studio.httpx.post(f"{studio.BASE}/clips", json=body, timeout=120)
        if r.status_code >= 400: print(k, r.status_code, r.text[:400]); continue
        studio.s.setdefault("clips", {})[k] = r.json()["data"]["id"]; studio.save(); print("queued", k, sec)


if __name__ == "__main__":
    c, keys = sys.argv[1], sys.argv[2:] or list(CLIPS)
    if c == "write": write()
    elif c == "queue": queue(keys)
    elif c == "fetch":
        for k in keys: studio.fetch(k)
