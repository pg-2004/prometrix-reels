PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
c(){ for t in 1 2 3; do o=$("$PY" studio.py clip "$@" 2>&1 | grep -v saved | tail -1); echo "$1: $o"; case "$o" in *409*|*ConnectError*) sleep 45;; *) return;; esac; done; }
c p_close prompts/p_close.txt 10 camC3 - $H
c p_thanks prompts/p_thanks.txt 4 camC5 - $H
c d_bye prompts/d_bye.txt 5 camB2 - $D
echo S9DONE
