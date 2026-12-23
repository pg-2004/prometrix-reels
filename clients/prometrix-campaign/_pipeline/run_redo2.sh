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
export COHORT=women;    clean "Women and Child" "Greater Kailash" "Panchsheel Park"; "$PY" process_all.py "Greater Kailash" "Panchsheel Park"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
export COHORT=surgical; clean Surgical "Safdarjung Enclave"; "$PY" process_all.py "Safdarjung Enclave"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
export COHORT=eyeent;   clean "Eye and ENT" "Safdarjung Enclave"; "$PY" process_all.py "Safdarjung Enclave"; "$PY" exclusions.py "${ALL[@]}"; "$PY" qc.py
echo ALLDONE
