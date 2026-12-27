export PATH="C:/Users/Admin/AppData/Local/Temp/claude/s/974200786719/scratchpad/bin:$PATH"
# usage: bash lvl.sh key take
ffmpeg -loglevel error -y -i out/vo/$1_$2.mp3 -af "highpass=f=70,loudnorm=I=-19:TP=-3:LRA=7,aecho=0.85:0.9:18|31:0.10|0.06" -ar 44100 -ac 1 -c:a pcm_s16le out/lvl/$1.wav
echo "$1 take $2 leveled"
