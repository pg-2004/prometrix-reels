"""Runs CAST's own export (services.reel_render.render_project) for a project, locally and read-only:
- ffmpeg 7+/9 dropped -filter_complex_script, so it is passed as -/filter_complex (same graph file);
- no render state is written and nothing is uploaded: the finished out.mp4 is copied to argv[2].
  python cast_export.py <project_id> <out.mp4>   (give an ABSOLUTE out path: the script chdirs into CAST/backend first)"""
import os, sys, shutil
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend")); sys.path.insert(0, str(BACKEND)); os.chdir(BACKEND)
from dotenv import load_dotenv; load_dotenv(BACKEND / ".env")
from services import reel_render as R
from services.reel_project_store import get_db_connection, _schema
R.set_render_state = lambda *a, **k: None
orig = R.run_ffmpeg
def run(args, **kw):
    args = list(args)
    if "-filter_complex_script" in args: args[args.index("-filter_complex_script")] = "-/filter_complex"
    try: return orig(args, **kw)
    except RuntimeError:
        print(open(Path(kw["cwd"]) / "ffmpeg.log", encoding="utf-8", errors="replace").read()[-2000:]); raise
R.run_ffmpeg = run
class Done(Exception): pass
def grab(project_id, folder, name, path, mime):
    shutil.copy(path, sys.argv[2]); raise Done()
R.upload_reel_lab_path = grab
pid = sys.argv[1]
with get_db_connection() as c:
    with c.cursor() as cur:
        cur.execute(f'SELECT workspace_id::text AS w, brand_id::text AS b FROM "{_schema()}".reel_project WHERE id = %s::uuid', (pid,)); row = cur.fetchone()
w, b = (row["w"], row["b"]) if isinstance(row, dict) else row
try: R.render_project(pid, w, b, "1080p", "local")
except Done: print("exported", sys.argv[2])
