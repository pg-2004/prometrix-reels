PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
c(){ "$PY" studio.py clip "$@" 2>&1 | grep -v saved | tail -1; }
c p_stone prompts/p_stone.txt 5 camC5 - $H
c d_stone1 prompts/d_stone1.txt 9 camB - $D
echo S6DONE
