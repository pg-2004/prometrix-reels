export COHORT=dental
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
for l in "Defence Colony" "Greater Kailash" "Green Park" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar"; do
  echo "== $l"
  ( cd "../AI Test clip - Dental - $l/Working files" && "$PY" ../../_pipeline/timeline.py rec "$l" | tail -1 ) && "$PY" cast_run.py "$l" | tail -2 && echo "OK $l" || echo "FAILED $l"
done
"$PY" fix_music.py Dental
"$PY" qc.py
echo ALLDONE
