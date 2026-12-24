#!/bin/bash
# usage: step.sh <prev-clip> <new-clip> <secs> ; needs prompts/<new>_*.txt ; chains from <prev>'s last frame
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; FF="D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
P=$1; N=$2; S=$3
"$FF" -v error -y -sseof -0.1 -i out/$P.mp4 -frames:v 1 stills/${P}_last.png && "$PY" studio.py asset stills/${P}_last.png ${P}_last
"$PY" studio.py clip $N $(ls prompts/${N}_*.txt) $S ${P}_last
"$FF" -v error -y -i out/$N.mp4 -vf "fps=1.6,scale=216:-1,tile=8x1" -frames:v 1 qc/${N}_sheet.png; "$FF" -i out/$N.mp4 -map 0:v:0 -f null - 2>&1 | grep -o "frame= *[0-9]*" | tail -1
