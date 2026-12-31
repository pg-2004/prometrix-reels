"""Local stand-in for cast_export.py when CAST's export can't reach its database: the same timeline as tl.py build(kind),
mixed with ffmpeg (stage clip, voice takes at their starts, swing sounds 0.5, music 0.14 with fades, colour P 65 px wide, opacity 0.8,
bottom-right as in add_watermark.py), loudness to -14 LUFS.  python mix_local.py <kind> <out.mp4>"""
import json, subprocess, sys
from pathlib import Path
from cast_paths import FFMPEG as FF
HERE = Path(__file__).parent; kind, out = sys.argv[1], sys.argv[2]; WM = "--nowm" not in sys.argv
P = json.loads((HERE / "out" / f"plan_{kind}.json").read_text()); END = round(round((P["end"] - 0.05) * 30) / 30, 4)
inp = ["-i", str(HERE / "out" / f"stage_{kind}.mp4"), "-i", str(HERE / "brand" / "prometrix_P_color.png"),
       "-i", str(HERE / "out" / f"sfx_{kind}.wav"), "-i", str(HERE / "source" / "music_628139.mp3")]
fc = ["[1:v]scale=65:-1,format=rgba,colorchannelmixer=aa=0.8[wm]", "[0:v]trim=0:%s,setpts=PTS-STARTPTS[v0]" % END,
      "[v0][wm]overlay=x=W*0.923-w/2:y=H*0.9635-h/2[v]" if WM else "[v0]null[v];[wm]nullsink",
      "[2:a]volume=0.5,atrim=0:%s[sx]" % END,
      "[3:a]atrim=0:%s,volume=0.14,afade=t=in:d=0.3,afade=t=out:st=%s:d=0.6[mu]" % (END, END - 0.6)]
mix = ["[sx]", "[mu]"]
for n, (k, t) in enumerate(P["vo"]):
    inp += ["-i", str(HERE / "out" / "vo" / f"{k}.mp3")]; i = 4 + n
    fc.append(f"[{i}:a]aresample=48000,adelay={int(t*1000)}:all=1[vo{n}]"); mix.append(f"[vo{n}]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,atrim=0:{END},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
subprocess.run([FF, "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("wrote", out, END)
