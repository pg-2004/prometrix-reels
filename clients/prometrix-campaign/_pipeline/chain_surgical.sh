until grep -q ALLDONE run_women.log; do sleep 60; done
bash run_surgical.sh > run_surgical.log 2>&1
