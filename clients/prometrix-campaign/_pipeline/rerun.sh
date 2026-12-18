PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PY" process_all.py "Green Park" "Vasant Vihar"
for l in "Greater Kailash" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension"; do
  echo "== re-export $l"; "$PY" cast_run.py "$l" && echo "OK re-export $l" || echo "FAILED re-export $l"
done
echo ALLDONE
