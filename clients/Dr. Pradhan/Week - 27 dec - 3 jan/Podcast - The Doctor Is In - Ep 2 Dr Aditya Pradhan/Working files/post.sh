# usage: bash post.sh <key> <pradhan|piyush|none> "<line>"   (hd upscale, wav, 2 STS takes, offline Hindi read of both)
export PATH="C:/Users/Admin/AppData/Local/Temp/claude/s/974200786719/scratchpad/bin:$PATH"; export PYTHONIOENCODING=utf-8
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; STT="C:/Users/Admin/Desktop/CLIENT/_tools/sttenv/Scripts/python.exe"; K=$1; W=$2; L=$3
ffmpeg -loglevel error -y -i out/$K.mp4 -an -vf "scale=1920:1080:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -r 24 out/${K}_hd.mp4
[ "$W" = none ] && { echo "$K hd done"; exit 0; }
ffmpeg -loglevel error -y -i out/$K.mp4 -vn -ac 1 -ar 44100 -c:a pcm_s16le out/$K.wav
"$PY" sts.py out/$K.wav $K $W "$L" --n 2 | tail -2
for n in 1 2; do ffmpeg -loglevel error -y -i out/vo/${K}_$n.mp3 out/vo/${K}_$n.wav; echo "== $K take $n"; "$STT" ../../../../../tools/stt.py --lang hi out/vo/${K}_$n.wav 2>&1 | tail -3; done
