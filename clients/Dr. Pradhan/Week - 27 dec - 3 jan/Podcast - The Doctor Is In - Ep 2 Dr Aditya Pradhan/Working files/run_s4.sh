PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; H="host_front,host_turned,host_side"
"$PY" studio.py clip p_q1b prompts/p_q1b.txt 8 camC3 - $H 2>&1 | tail -2
"$PY" studio.py clip p_listen1b prompts/p_listen1b.txt 4 camC4 - $H 2>&1 | tail -2
"$PY" studio.py clip p_q2b prompts/p_q2b.txt 5 camC4 - $H 2>&1 | tail -2
"$PY" studio.py clip p_listen2b prompts/p_listen2b.txt 5 camC3 - $H 2>&1 | tail -2
"$PY" studio.py clip p_psa2b prompts/p_psa2b.txt 4 camC3 - $H 2>&1 | tail -2
echo S4DONE
