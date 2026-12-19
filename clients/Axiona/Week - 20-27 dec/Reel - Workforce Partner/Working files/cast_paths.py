"""Where CAST lives on this machine. Set CAST_BACKEND to override; otherwise the first existing known path is used."""
import os
from pathlib import Path
_CANDIDATES = [os.environ.get("CAST_BACKEND"), "d:/My Agent/CAST/backend",
               "C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend"]
BACKEND = next((Path(p) for p in _CANDIDATES if p and Path(p).exists()), Path(_CANDIDATES[1]))
_bins = BACKEND / "venv/Lib/site-packages/imageio_ffmpeg/binaries"
FFMPEG = str(next(iter(sorted(_bins.glob("ffmpeg-win-x86_64-*.exe"))), "ffmpeg"))
FONTS = BACKEND.parent / "src/assets/fonts"
