PW="C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe"
PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"
ALL=("Defence Colony" "Greater Kailash" "Green Park" "Hauz Khas" "Janakpuri" "Panchsheel Park" "Pitampura" "Punjabi Bagh" "Rajouri Garden" "Safdarjung Enclave" "Saket" "South Extension" "Vasant Vihar")
clean() {
  fo="$1"; shift
  for l in "$@"; do
    d="../AI Test clip - $fo - $l"
    rm -f "${d:?}"/*.mp4 "${d:?}"/*.jpg
    rm -rf "${d:?}/Working files/state.json" "${d:?}/Working files/out" "${d:?}/Working files/qc" "${d:?}/Working files/rec/plan_1080x1920.json" "${d:?}/Working files/rec/texts.json"
  done
}
d="../AI Test clip - Surgical - South Extension/Working files"; mv "${d:?}/rec" "${d:?}/rec_one_name"
export COHORT=surgical; "$PW" record_all.py
S=("Defence Colony" "Hauz Khas" "Panchsheel Park" "Punjabi Bagh" "Safdarjung Enclave" "Saket" "South Extension")
clean Surgical "${S[@]}"; "$PY" process_all.py "${S[@]}"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
echo SURGICAL-REDONE
export COHORT=women
W=("Greater Kailash" "Janakpuri" "Panchsheel Park" "Rajouri Garden" "Safdarjung Enclave" "Vasant Vihar")
clean "Women and Child" "${W[@]}"; "$PY" process_all.py "${W[@]}"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
echo WOMEN-REDONE
export COHORT=eyeent
E=("Defence Colony" "Greater Kailash" "Hauz Khas" "Safdarjung Enclave" "South Extension")
clean "Eye and ENT" "${E[@]}"; "$PY" process_all.py "${E[@]}"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
echo ALLDONE
