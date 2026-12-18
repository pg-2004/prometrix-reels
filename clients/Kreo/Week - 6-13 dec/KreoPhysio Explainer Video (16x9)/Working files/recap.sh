#!/bin/bash
# Re-capture every KreoPhysio screen the stage uses, phone numbers / emails blurred (privacy_mask.py).
# Needs the build served:  cd <Desktop>\Kreo\KreoPhysio-build && python serve.py   (http://127.0.0.1:5183/kreophysio/; fixtures answer every API call)
cd "$(dirname "$0")"
PY="${PY:-C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe}"; export PYTHONIOENCODING=utf-8
run() { "$PY" cap.py "$@" 2>&1 | grep -E "MASKED|PAGEERROR|Traceback|Error" | sed 's/->.*cap./-> cap /'; }
VISIT="patients-consult/P-101/chair?visit=00000000-0000-4000-8000-000000005002"
echo "== desk";     ROLE="Front Desk" run shot dashboard desk_board
echo "== incoming"; ROLE="Front Desk" INCOMING=1 run shot dashboard va_incoming
echo "== reg";      ROLE="Front Desk" run shot dashboard reg_end --steps steps_reg.json
echo "== consult";  ROLE=Doctor run shot "$VISIT" consult_final --steps steps_rec.json
echo "== course";   ROLE=Doctor SCENE=course run shot "$VISIT" course_final --steps steps_course.json
echo "== bill";     ROLE=Admin SCENE=after run shot billing bill_end --steps steps_bill.json
echo "== va";       ROLE=Admin run shot voice-agent va_end --steps steps_va.json
echo "== wa";       ROLE=Admin run shot whatsapp wa_end --steps steps_wa.json
