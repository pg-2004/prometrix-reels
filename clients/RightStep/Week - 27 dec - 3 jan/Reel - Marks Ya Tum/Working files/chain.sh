#!/bin/bash
# Chains Omni clips: each starts from the previous clip's last frame. bash chain.sh
set -e
PY=/c/Users/ryash/pwenv/Scripts/python.exe
CPY=/c/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Scripts/python.exe
FF=/c/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe
export PYTHONIOENCODING=utf-8 CAST_BACKEND=C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend
for step in "mA mB 8" "mB mC 10" "mC mD 8" "mD mE 8"; do
  set -- $step; prev=$1; key=$2; secs=$3
  $FF -y -loglevel error -sseof -0.1 -i out/$prev.mp4 -update 1 -frames:v 1 last_$prev.png
  $PY studio.py asset last_$prev.png last_$prev
  $PY studio.py clip $key prompts/$key.txt $secs last_$prev
  test -f out/$key.mp4 || { echo "FAILED $key"; exit 1; }
  $FF -y -loglevel error -i out/$key.mp4 -ar 16000 -ac 1 out/$key.wav
  $CPY ../../../../../tools/stt_sarvam.py --lang hi-IN out/$key.wav
done
echo CHAIN DONE
