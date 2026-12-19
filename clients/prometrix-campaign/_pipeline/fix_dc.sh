export COHORT=dental
PW="C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe"
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
"$PW" record_all.py "Defence Colony"
echo "DC RECORDED"
# wait for the main Dental run so CAST and the renderer are never used by two jobs at once
until grep -qE "ALLDONE" run_dental.log; do sleep 30; done
"$PY" process_all.py "Defence Colony"
echo "DC PROCESSED"
echo FIXDONE
