PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
c(){ for t in 1 2 3; do o=$("$PY" studio.py clip "$@" 2>&1 | grep -v saved | tail -1); echo "$1: $o"; case "$o" in *409*|*ConnectError*) sleep 45;; *) return;; esac; done; }
c p_dobara prompts/p_dobara.txt 5 camC6 - $H
c d_stone3 prompts/d_stone3.txt 10 camB - $D
echo S10DONE
