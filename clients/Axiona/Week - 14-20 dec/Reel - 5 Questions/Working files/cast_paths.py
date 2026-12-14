"""Where CAST lives on this machine. Set CAST_BACKEND to override (the owner's machine: d:/My Agent/CAST/backend)."""
import os
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend"))
_bins = BACKEND / "venv/Lib/site-packages/imageio_ffmpeg/binaries"
FFMPEG = str(next(iter(sorted(_bins.glob("ffmpeg-win-x86_64-*.exe"))), "ffmpeg"))
