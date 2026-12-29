"""Omni clips for the TCT "Inki aankhon se dekhiye" reel (project in state.json). The same living room, camera locked, first and
last frame both = room916, so clips join and loop cleanly. All vision effects are added later in code (build.py).
  python clips.py write            -> prompts/<key>.txt
  python clips.py queue [key...]   -> posts the clips (ids in state.json clips[<key>])
  python clips.py fetch [key...]   -> waits and saves out/<key>.mp4"""
import sys
from pathlib import Path
import studio

HERE = Path(__file__).parent

STYLE = """A calm, photorealistic shot of a warm Indian living room in the evening, seen from the sofa, exactly like the first frame.
Camera: completely locked on a tripod; no zoom, no pan, no tilt, no cuts. Nothing in the room moves position.
Only tiny, natural life: a thin wisp of steam rises slowly from the cup of chai; the table lamp glows softly and steadily; the clouds on the TV landscape drift very slowly; the curtain stirs very slightly. The clip ends exactly on the last frame, which is the same as the first.
No people, no hands, no animals entering the frame.
No text, writing, letters, numbers, labels, logos, channel logos or watermarks anywhere. Silent: no voices, no music, no sound effects."""

CLIPS = {  # key: (seconds, first frame, last frame)
    "r1": (10, "room916", "room916"),
}


def write():
    for k in CLIPS:
        (HERE / "prompts" / f"{k}.txt").write_text(STYLE + "\n", encoding="utf-8")
    print("wrote", len(CLIPS))


def queue(keys):
    for k in keys:
        sec, a, b = CLIPS[k]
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
