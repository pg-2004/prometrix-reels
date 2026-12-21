export COHORT=dental
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PY" health.py ../AI*Dental*/Working*/rec | grep -c BAD
"$PY" process_all.py "Defence Colony" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar"
echo "PROCESS DONE"
"$PY" fix_music.py Dental
"$PY" exclusions.py "Defence Colony" "Greater Kailash" "Green Park" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar"
"$PY" qc.py
echo ALLDONE
