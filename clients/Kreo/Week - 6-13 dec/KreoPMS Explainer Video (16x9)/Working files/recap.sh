#!/bin/bash
# Re-capture every KreoPMS screen the stage uses, phone numbers / emails blurred (privacy_mask.py).
# Needs the build served:  cd <Desktop>\Kreo\KreoPMS-build && python serve.py   (http://127.0.0.1:5182/pms/; fixtures answer every API call)
cd "$(dirname "$0")"
PY="${PY:-C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe}"; export PYTHONIOENCODING=utf-8
run() { "$PY" cap.py "$@" 2>&1 | grep -E "MASKED|PAGEERROR|Traceback|Error" | sed 's/->.*cap./-> cap /'; }
echo "== desk";     ROLE="Front Desk" run shot dashboard desk_board
echo "== incoming"; ROLE="Front Desk" INCOMING=1 run shot dashboard va_incoming
echo "== reg";      ROLE="Front Desk" run shot dashboard reg_end --steps steps_reg.json
echo "== apt";      ROLE=Admin run shot appointments apt_week --steps steps_apt.json
echo "== patients"; ROLE=Admin run shot patients pr_patients
echo "== patient";  ROLE=Admin run shot patients/P-101 pt_end --steps steps_pt.json
echo "== bill";     ROLE=Admin SCENE=after run shot billing bill_end --steps steps_bill.json
echo "== va";       ROLE=Admin run shot voice-agent va_end --steps steps_va.json
echo "== wa";       ROLE=Admin run shot whatsapp wa_end --steps steps_wa.json
