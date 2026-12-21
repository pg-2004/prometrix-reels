export COHORT=eyeent
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PY" process_all.py
echo "PROCESS DONE"
"$PY" fix_music.py "Eye and ENT"
"$PY" exclusions.py "Defence Colony" "Greater Kailash" "Green Park" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar"
"$PY" qc.py
echo ALLDONE
