"""Exports the saved CAST timeline on this machine with CAST's own export code (read only: nothing in CAST or its database changes),
using the local copies of the files that were uploaded. For when S3 is too slow for CAST's export to fetch them.
  python local_render.py <name>   -> out/<name>.mp4 (1080p, the same filter graph, fonts and loudness step as CAST's export)"""
import json, shutil, sys, tempfile, time
from pathlib import Path
HERE = Path(__file__).parent; BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv
load_dotenv(BACKEND / ".env")
import httpx                                                                                    # noqa: E402
from services.reel_render import (AudioSource, ClipSource, FONT_DIR, _stack_sources, ass_font_files, build_ffmpeg_args,  # noqa: E402
                                  finish_audio, output_size, run_ffmpeg)
from services.reel_timeline import caption_events, layout_video, normalize_timeline            # noqa: E402

s = json.loads((HERE / "state.json").read_text()); B = f"http://localhost:3001/api/reel-lab/projects/{s['project_id']}"
st = httpx.get(f"{B}/studio", timeout=60).json()["data"]; raw = httpx.get(f"{B}/timeline", timeout=60).json()["data"]; raw = raw.get("timeline", raw)
clips = {c["id"]: c for c in st["clips"]}; assets = {a["id"]: a for a in st["assets"]}
local = {v: HERE / "out" / f"{k}.mp4" for k, v in s["clips_up"].items()} | {v: HERE / "out" / "lvl" / f"{k}.wav" for k, v in s["audio"].items()} | \
        {s["assets"][k]: HERE / "frames_src" / f"{k}.png" for k in ("name_bar", "subtitle_shade", "prometrix_P_color", "prometrix_P_badge")}
timeline = normalize_timeline(raw, clips, assets); placed, total = layout_video(timeline["video"]); width, height = output_size("16:9", "1080p")
for part in ("video", "audio", "text", "overlay"): print(part, len(raw.get(part) or []), "->", len(timeline[part]))
with tempfile.TemporaryDirectory(prefix="local-render-") as tmp:
    work = Path(tmp); names = {}
    need = [("c", p.item["clip_id"], ".mp4") for p in placed] + [("i", o["asset_id"], ".png") for o in timeline["overlay"]] + [("a", a["asset_id"], ".media") for a in timeline["audio"]]
    for kind, i, ext in need:
        if i not in names:
            if i not in local or not local[i].exists(): sys.exit(f"no local copy of {i} ({assets.get(i, clips.get(i, {})).get('name')})")
            names[i] = f"{kind}{len(names)}{ext}"; shutil.copy(local[i], work / names[i])
    sources = [ClipSource(p, names[p.item["clip_id"]], bool(clips[p.item["clip_id"]].get("has_audio"))) for p in placed]
    audio = [AudioSource(a, names[a["asset_id"]]) for a in timeline["audio"]]
    layers, ass = _stack_sources(timeline, caption_events(timeline, assets, total), names, work, total, width, height)
    ass_file = None
    if ass: ass_file = "subs.ass"; (work / ass_file).write_text(ass, encoding="utf-8")
    (work / "fonts").mkdir()
    for n in ass_font_files(timeline, False): shutil.copy(FONT_DIR / n, work / "fonts" / n)
    args, graph = build_ffmpeg_args(sources, audio, total=total, width=width, height=height, ass_file=ass_file, font_dir="fonts", output="mixed.mov", layers=layers, lossless_audio=True)
    (work / "graph.txt").write_text(graph, encoding="utf-8")
    t0 = time.time(); last = [0]
    def prog(p):
        if p - last[0] >= .1: last[0] = p; print(f"{p:.0%} after {time.time() - t0:.0f} s", flush=True)
    run_ffmpeg(args, cwd=tmp, total=total, on_progress=prog); finish_audio(tmp, "mixed.mov", "out.mp4")
    shutil.copy(work / "out.mp4", HERE / "out" / f"{sys.argv[1]}.mp4"); print("saved", sys.argv[1], round(total, 3), "s in", round(time.time() - t0), "s")
