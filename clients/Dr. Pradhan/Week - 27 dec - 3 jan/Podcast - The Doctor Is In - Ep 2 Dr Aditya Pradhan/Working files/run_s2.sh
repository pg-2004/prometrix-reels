PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PY" studio.py clip d_blood1 prompts/d_blood1.txt 8 camB2 - doctor_front,doctor_turned,doctor_side 2>&1 | tail -2
"$PY" studio.py clip d_blood2 prompts/d_blood2.txt 10 camB2 - doctor_front,doctor_turned,doctor_side 2>&1 | tail -2
"$PY" studio.py clip p_listen1 prompts/p_listen1.txt 4 camC2 - host_front,host_turned,host_side 2>&1 | tail -2
echo S2DONE
