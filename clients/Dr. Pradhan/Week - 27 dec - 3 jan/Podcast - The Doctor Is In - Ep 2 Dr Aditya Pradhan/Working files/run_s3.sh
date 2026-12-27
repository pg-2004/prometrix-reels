PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
"$PY" studio.py clip p_q2 prompts/p_q2.txt 5 camC2 - $H 2>&1 | tail -2
"$PY" studio.py clip d_smoke prompts/d_smoke.txt 9 camB - $D 2>&1 | tail -2
"$PY" studio.py clip p_q3 prompts/p_q3.txt 3 camC - $H 2>&1 | tail -2
"$PY" studio.py clip d_tests prompts/d_tests.txt 8 camB2 - $D 2>&1 | tail -2
"$PY" studio.py clip p_listen2 prompts/p_listen2.txt 5 camC2 - $H 2>&1 | tail -2
"$PY" studio.py clip p_psa prompts/p_psa.txt 6 camC - $H 2>&1 | tail -2
"$PY" studio.py clip d_psa1 prompts/d_psa1.txt 7 camB2 - $D 2>&1 | tail -2
"$PY" studio.py clip d_psa2 prompts/d_psa2.txt 10 camB - $D 2>&1 | tail -2
"$PY" studio.py clip p_psa2 prompts/p_psa2.txt 4 camC2 - $H 2>&1 | tail -2
"$PY" studio.py clip d_psa3 prompts/d_psa3.txt 9 camB2 - $D 2>&1 | tail -2
"$PY" studio.py clip d_psa4 prompts/d_psa4.txt 8 camB - $D 2>&1 | tail -2
echo S3DONE
