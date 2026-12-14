# bash check.sh <clip key> : wav, words, where the sound is, and a contact sheet
export PYTHONIOENCODING=utf-8; PY="d:/My Agent/CAST/backend/venv/Scripts/python.exe"; k=$1
ffmpeg -y -loglevel error -i out/$k.mp4 -ac 1 -ar 44100 out/wav/$k.wav </dev/null
"$PY" ../../../../../tools/stt_sarvam.py --lang hi-IN out/wav/$k.wav
ffmpeg -hide_banner -nostats -i out/wav/$k.wav -af silencedetect=noise=-42dB:d=0.2 -f null - </dev/null 2>&1 | grep -oE "silence_(start|end): [0-9.]+" | tr '\n' ' '; echo
ffmpeg -y -loglevel error -i out/$k.mp4 -vf "fps=2,scale=480:-1,tile=5x5" -frames:v 1 qc/$k.png </dev/null
