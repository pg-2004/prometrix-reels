#!/bin/bash
# Re-capture every KreoDental screen the stage uses, with phone numbers / emails blurred (privacy_mask.py).
# Needs the frontend running:  cd <Desktop>\Kreo\KreoDental-agent\frontend && npx vite --port 5181 --host 127.0.0.1   (frontend only, never their backend)
# The roles / scenes below are what the original captures used (read from each screen's header, 18 Dec 2026).
cd "$(dirname "$0")"
PY="${PY:-C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe}"; export PYTHONIOENCODING=utf-8
run() { "$PY" cap.py "$@" 2>&1 | grep -E "MASKED|PAGEERROR|Traceback|Error" | sed 's/->.*cap./-> cap /'; }
echo "== desk";     ROLE="Front Desk" run shot dashboard desk_board
echo "== incoming"; ROLE="Front Desk" INCOMING=1 run shot dashboard va_incoming
echo "== reg";      ROLE="Front Desk" run shot dashboard reg_end --steps steps_reg.json
echo "== consult";  ROLE=Doctor run shot "patients-consult/P-101/chair?visit=00000000-0000-4000-8000-000000005002" consult_final --steps steps_rec.json
echo "== bill";     ROLE=Admin SCENE=after run shot billing bill_end --steps steps_bill.json
echo "== va";       ROLE=Admin run shot voice-agent va_end --steps steps_va.json
echo "== wa";       ROLE=Admin run shot whatsapp wa_end --steps steps_wa.json
