PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
c(){ "$PY" studio.py clip "$@" 2>&1 | grep -v saved | tail -1; }
c d_stone2 prompts/d_stone2.txt 10 camB2 - $D
c p_dobara prompts/p_dobara.txt 5 camC6 - $H
c d_stone3 prompts/d_stone3.txt 10 camB - $D
c p_rob prompts/p_rob.txt 7 camC5 - $H
c d_rob1 prompts/d_rob1.txt 7 camB2 - $D
c d_rob2 prompts/d_rob2.txt 9 camB - $D
c p_close prompts/p_close.txt 10 camC3 - $H
c p_thanks prompts/p_thanks.txt 4 camC5 - $H
c d_bye prompts/d_bye.txt 5 camB2 - $D
echo S7DONE
