PY="D:/My Agent/CAST/backend/venv/Scripts/python.exe"; D="doctor_front,doctor_turned,doctor_side"; H="host_front,host_turned,host_side"
c(){ "$PY" studio.py clip "$@" 2>&1 | grep -v saved | tail -1; }
# new segment first
c p_prev prompts/p_prev.txt 4 camC5 - $H
c d_prev prompts/d_prev.txt 4 camB2 - $D
c p_bph prompts/p_bph.txt 9 camC6 - $H
c d_bph1 prompts/d_bph1.txt 10 camB - $D
c d_bph2 prompts/d_bph2.txt 7 camB2 - $D
c p_ilaaj prompts/p_ilaaj.txt 3 camC3 - $H
c d_bph3a prompts/d_bph3a.txt 5 camB - $D
c d_bph3b prompts/d_bph3b.txt 9 camB2 - $D
c p_listen3 prompts/p_listen3.txt 6 camC5 - $H
# serious redo of the earlier host health clips
c p_q1s prompts/p_q1s.txt 8 camC6 - $H
c p_listen1s prompts/p_listen1s.txt 4 camC5 - $H
c p_q2s prompts/p_q2s.txt 5 camC5 - $H
c p_q3s prompts/p_q3s.txt 3 camC3 - $H
c p_listen2s prompts/p_listen2s.txt 5 camC6 - $H
c p_psas prompts/p_psas.txt 6 camC3 - $H
c p_psa2s prompts/p_psa2s.txt 4 camC6 - $H
echo S5DONE
