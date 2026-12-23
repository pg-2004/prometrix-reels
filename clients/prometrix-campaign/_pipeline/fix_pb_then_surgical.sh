until grep -q ALLDONE run_women.log; do sleep 60; done
export COHORT=women
PW="C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe"
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
R="../AI Test clip - Women and Child - Punjabi Bagh/Working files"
rm -rf "$R/rec_raw_markup" && mv "$R/rec" "$R/rec_raw_markup"
"$PW" record_all.py
"$PY" process_all.py "Punjabi Bagh"
"$PY" fix_music.py "Women and Child"
"$PY" exclusions.py "Punjabi Bagh"
"$PY" qc.py
echo PBDONE
bash run_surgical.sh > run_surgical.log 2>&1
