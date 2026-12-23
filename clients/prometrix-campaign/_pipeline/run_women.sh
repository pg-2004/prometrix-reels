export COHORT=women
PW="C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe"
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PW" record_all.py
echo "RECORDINGS DONE"
"$PY" process_all.py
echo "PROCESS DONE"
"$PY" fix_music.py "Women and Child"
"$PY" exclusions.py "Defence Colony" "Greater Kailash" "Green Park" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar"
"$PY" qc.py
echo ALLDONE
