"""DEMO data for the KreoDerma capture: a fictional clinic, fictional doctors and patients. Nothing here is real.
ROLE env var picks who is signed in (Admin / Doctor / Front Desk)."""
import datetime as dt, os, re

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
NOW = dt.datetime(2026, 12, 10, 11, 20, tzinfo=IST)
TODAY = NOW.date().isoformat()
CREATED = "2025-04-01T09:00:00+05:30"
TENANT = "7e1d0000-0000-4000-8000-00000000d0a1"
ROLE = os.environ.get("ROLE", "Doctor")

def uid(n): return f"00000000-0000-4000-8000-{n:012d}"

CLINIC_NAME = {"sight": "Aarogya Eye Care", "ent": "Aarogya ENT Clinic", "derma": "Aarogya Skin & Hair Clinic"}[os.environ.get("APP", "sight")]
APPNAME = os.environ.get("APP", "sight")
COMPLAINT = {"sight": "Blurred distance vision, 6 months", "ent": "Difficulty hearing in noise, 1 year", "derma": "Acne on face, 3 months"}[APPNAME]
DIAGNOSIS = {"sight": "Myopia with astigmatism, both eyes", "ent": "Moderate sensorineural hearing loss, both ears", "derma": None}[APPNAME]
CLINIC = {"id": uid(1), "name": CLINIC_NAME, "logo_s3_key": None, "logo_url": None,
          "address": "B-14, Sector 18, Noida, Uttar Pradesh 201301", "phone": "+91 98100 00000", "email": "hello@aarogyaskin.example",
          "gstin": None, "invoice_prefix": "ASC/25-26/", "payment_details": "UPI: aarogyaskin@upi", "terms": None,
          "preferences": {}, "created_at": CREATED, "updated_at": CREATED}
LOC = {"id": uid(2), "name": "Sector 18", "address": CLINIC["address"], "phone": CLINIC["phone"], "email": None,
       "payment_details": None, "is_active": True, "created_at": CREATED}
DOCTORS = [
    {"staff_id": uid(11), "kreo_user_id": uid(111), "name": "Dr. Neha Kapoor", "initials": "NK", "speciality": "Dermatologist",
     "treats": "Acne, pigmentation, hair fall, eczema, psoriasis", "qualification": "MBBS, MD (Dermatology)", "registration_number": "DL-A-21457", "consult_fee": 500},
    {"staff_id": uid(12), "kreo_user_id": uid(112), "name": "Dr. Arjun Mehta", "initials": "AM", "speciality": "Dermatologist and cosmetologist",
     "treats": "Lasers, peels, aesthetic procedures, hair restoration", "qualification": "MBBS, MD (Dermatology)", "registration_number": "UP-B-30882", "consult_fee": 400},
]
DOC = {d["staff_id"]: d for d in DOCTORS}
USERS = {"Doctor": (uid(111), "Dr. Neha Kapoor"), "Front Desk": (uid(121), "Pooja Rawat"), "Admin": (uid(131), "Rahul Sethi")}

def me():
    kid, name = USERS[ROLE]; d = DOCTORS[0]
    prof = {k: d[k] for k in ("speciality", "treats", "qualification", "registration_number", "consult_fee")} | {"signature_url": None}
    return {"id": uid(200 + list(USERS).index(ROLE)), "tenant_id": TENANT, "kreo_user_id": kid, "name": name, "role": ROLE,
            "is_active": True, "speaking_language": "en-IN", "doctor_profile": prof if ROLE == "Doctor" else None}

# patients: (n, name, phone, sex, age, blood)
PATIENTS = [(1, "Anjali Verma", "98110 42317", "F", 34, "B+"), (2, "Vikram Singh", "99580 11823", "M", 46, "O+"),
            (3, "Meera Iyer", "98730 55120", "F", 29, "A+"), (4, "Karan Malhotra", "97170 63309", "M", 38, "B+"),
            (5, "Sana Qureshi", "98990 27741", "F", 25, "O-"), (6, "Rahul Bansal", "98102 90456", "M", 52, "AB+"),
            (7, "Priya Nair", "99100 34872", "F", 41, "A-"), (8, "Amit Joshi", "98186 70213", "M", 31, "O+"),
            (9, "Kavya Reddy", "97110 58964", "F", 22, "B-"), (10, "Farhan Ali", "98914 22657", "M", 44, "O+"),
            (11, "Simran Kaur", "98715 43190", "F", 36, "A+"), (12, "Deepak Gupta", "99711 08834", "M", 58, "B+")]
PAT = {p[0]: p for p in PATIENTS}

# today's day list: (patient, doctor, time, minutes, reason, status, token, source, emergency)
TODAY_LIST = [(2, 11, "09:30", 20, "Psoriasis review", "completed", 1, "plan", False),
              (6, 12, "09:45", 30, "Laser hair reduction — session 3", "completed", 2, "booked", False),
              (1, 11, "10:30", 20, COMPLAINT, "in_consultation", 3, "booked", False),
              (8, 12, "10:45", 20, "Hair fall", "waiting", 4, "plan", False),
              (5, 11, "11:15", 20, "Pigmentation on cheeks", "waiting", 5, "phone", False),
              (10, 12, "11:30", 20, "Sudden itchy rash", "waiting", 6, "walk_in", True),
              (3, 11, "12:00", 20, "Mole check", "booked", None, "booked", False),
              (11, 12, "12:30", 30, "Chemical peel — session 2", "booked", None, "phone", False),
              (7, 11, "15:00", 20, "Eczema follow-up", "booked", None, "plan", False),
              (4, 12, "16:00", 20, "Dandruff and scalp itch", "booked", None, "phone", False),
              (12, 11, "17:00", 20, "Wart removal", "booked", None, "booked", False),
              (9, 12, "17:30", 30, "Acne scar treatment", "booked", None, "phone", False)]

def appt(i, row, date=TODAY):
    p, d, tm, mins, reason, status, token, source, em = row; pt = PAT[p]
    return {"id": uid(5000 + i), "patient_id": uid(1000 + p), "patient_name": pt[1], "patient_phone": pt[2], "patient_number": f"P-{100 + p}",
            "doctor_staff_id": uid(d), "doctor_name": DOC[uid(d)]["name"], "location_id": LOC["id"], "appt_date": date,
            "appt_time": tm + ":00", "duration_minutes": mins, "reason": reason, "status": status, "token": token,
            "arrived_at": f"{date}T{tm}:00+05:30" if status in ("waiting", "in_consultation", "completed") else None,
            "is_emergency": em, "source": source, "cancel_reason": None}

def dob(age): return f"{2026 - age}-06-15"

def patient(n):
    p = PAT[n]
    return {"id": uid(1000 + n), "patient_number": f"P-{100 + n}", "name": p[1], "phone": p[2].replace(" ", ""), "sex": p[3],
            "date_of_birth": dob(p[4]), "dob_is_approximate": True, "abha_id": None, "email": None, "address": "Noida",
            "blood_group": p[5], "allergies": None, "is_archived": False, "created_at": CREATED}

def by_number(m):
    n = int(m.group(1)) - 100
    return (200, patient(n)) if n in PAT else (404, {"detail": "no patient"})

def by_id(m):
    n = int(m.group(1)[-4:]) - 1000
    return (200, patient(n)) if n in PAT else (404, {"detail": "no patient"})

# ---- consultation (Anjali Verma, P-101, appointment 5002) ----
CHART = {"teeth": [{"tooth": "46", "conditions": ["filling"], "note": "Composite, 2023", "findings": [], "pending": []},
                   {"tooth": "18", "conditions": ["missing"], "note": None, "findings": [], "pending": []}]}
CONSULT = {"notes": None, "diagnosis": DIAGNOSIS, "provisional_diagnosis": None}
TRANSCRIPT = ("Doctor: Haan Anjali, batao, kya problem hai? Patient: Face pe pimples hain, teen mahine se. Cheeks aur chin pe zyada, aur dagh bhi reh jaate hain. "
              "Doctor: Dard hota hai? Patient: Thoda, aur oily skin hai. Doctor: Okay. Moderate acne with post-acne marks, oily skin. "
              "We will start a gel at night, a face wash twice a day, and sunscreen in the morning. Come back in four weeks.")
RECORDING_READY = {
    "id": uid(7001), "appointment_id": uid(5002), "status": "ready", "save_audio": True, "chunk_count": 6, "duration_seconds": 96,
    "suggested_notes": ("Pimples on both cheeks and chin for 3 months, oily skin, post-acne marks. Mild pain on pressing the larger ones. "
                        "No known allergies. Advised gentle face wash, night gel, daily sunscreen. Review in 4 weeks."),
    "suggested_diagnosis": "Acne vulgaris, moderate, with post-acne marks",
    "proposed_lines": [
        {"name": "Chemical peel", "tooth": None, "plan_id": None, "plan_name": None, "confidence": "medium", "done_today": False, "sessions": 3, "cost": 1500, "cost_is_each": True}],
    "proposed_medicines": [],
    "proposed_progress": [],
    "proposed_chart": {"lesions": [], "conditions": [], "scores": [], "injections": [], "unplaced": [], "skin_type": None},
    "proposed_alerts": {"allergies": [], "medical_history": [], "current_medicines": []},
    "proposed_prescription": {"instructions": ["Gentle face wash twice a day", "Sunscreen every morning", "Do not squeeze the pimples"], "tests": [], "review_after": "4 weeks"},
    "transcript": TRANSCRIPT, "signed_url": None, "error_message": None}
REC_STATE = {"phase": "recording"}

def recording(phase):
    REC_STATE["phase"] = phase
    if phase == "ready": return 200, RECORDING_READY
    return 200, RECORDING_READY | {"status": phase, "suggested_notes": None, "suggested_diagnosis": None, "proposed_lines": [], "proposed_medicines": [],
                                   "proposed_chart": {"lesions": [], "conditions": [], "scores": [], "injections": [], "unplaced": [], "skin_type": None}, "proposed_prescription": {"instructions": [], "tests": [], "review_after": None}, "transcript": None}

def put_tooth(m, b):
    t = m.group(1); b = b if isinstance(b, dict) else {}
    row = next((x for x in CHART["teeth"] if x["tooth"] == t), None)
    if row is None: row = {"tooth": t, "conditions": [], "note": None, "findings": [], "pending": []}; CHART["teeth"].append(row)
    row["conditions"] = b.get("conditions", row["conditions"]); row["note"] = b.get("note", row["note"])
    return 200, {"tooth": t, "conditions": row["conditions"], "note": row["note"]}

def consultation(m):
    return 200, {"appointment_id": m.group(1), "notes": CONSULT["notes"], "diagnosis": CONSULT["diagnosis"],
                 "provisional_diagnosis": CONSULT["provisional_diagnosis"], "finished_at": None}

def patch_consultation(m, b):
    if isinstance(b, dict): CONSULT.update({k: v for k, v in b.items() if k in CONSULT})
    return consultation(m)

WA_STATUS = {"can_send": True, "can_use_templates": True, "phone_number": {"display_phone_number": "+91 98100 00000", "verified_name": "Aarogya Eye Care",
             "quality_rating": "GREEN", "status": "CONNECTED"}, "templates": {}, "checks": [], "problems": [], "blocked_reason": None,
             "automations_needing_attention": [], "clinic_name": "Aarogya Eye Care", "quiet_hours": {"start": "21:00", "end": "08:00", "enabled": True}}

def appointments(q):
    if q.get("patient_id"):
        return [appt(i, r) for i, r in enumerate(TODAY_LIST) if uid(1000 + r[0]) == q["patient_id"]]
    if q.get("date", TODAY) == TODAY or q.get("from"):
        return [appt(i, r) for i, r in enumerate(TODAY_LIST)]
    return []

SUMMARY = {"not_arrived_today": 6, "waiting_today": 3, "in_consultation_today": 1, "completed_today": 2, "cash_today": 3200,
           "upi_today": 4800, "collected_today": 8000, "by_method": {"cash": 3200, "upi": 4800}, "payments_today_count": 3,
           "owed_total": 18400, "unbooked_value": 64500, "unbooked_patient_count": 7}

REG = {"transcript": "Rohan Khanna, forty-one, male. Phone, 98101 55782. Acne on the face, three months. Book him today, quarter past twelve, with Dr. Neha.",
       "fields": {"name": "Rohan Khanna", "age": "41", "sex": "M", "phone": "9810155782", "blood_group": "",
                  "complaint": "Acne on face, 3 months", "appt_date": TODAY, "appt_time": "12:15", "emergency": False,
                  "consult_now": False, "doctor_name": "Dr. Neha Kapoor", "location_name": "Sector 18", "abha_id": "", "email": "",
                  "address": "", "referred_by": "", "referred_by_patient_id": None, "date_of_birth": "", "allergies": "",
                  "medical_history": [], "current_medicines": "", "visit_minutes": 0}}

RX = {"id": uid(7501), "appointment_id": uid(5002), "patient_id": uid(1001), "issuing_doctor_staff_id": uid(11),
      "issuing_doctor_name": "Dr. Neha Kapoor", "chief_complaints": "Acne on face, 3 months", "examination_findings": None,
      "notes": None, "instructions": None, "review_after": None, "review_on": None, "lines": [], "advised_tests": [],
      "editable": True, "template_name": None, "chart_lines": []}

def patch_rx(b):
    b = b or {}
    RX["instructions"] = b.get("instructions", RX["instructions"]); RX["review_after"] = b.get("review_after", RX["review_after"])
    RX["lines"] = [dict({"drug_id": None, "strength": None, "form": None, "frequency": None, "days": None, "timing": None,
                         "dose_times": None, "dose": None, "quantity": None, "then_steps": None, "override_reason": None},
                        **{**l, "id": uid(7100 + i), "allergy_override": bool(l.get("allergy_override"))}) for i, l in enumerate(b.get("lines", []))]
    RX["advised_tests"] = [{"id": uid(7200 + i), "name": n, "status": "advised", "document_id": None} for i, n in enumerate(b.get("advised_tests", []))]
    return 200, RX

# ---------- billing / whatsapp / voice agent (demo) ----------
SCENE = os.environ.get("SCENE", "")
if SCENE == "after":  # Anjali's consultation is over: she is at the desk to pay
    TODAY_LIST[2] = TODAY_LIST[2][:5] + ("completed",) + TODAY_LIST[2][6:]
BILL_DAY = [{"appointment_id": uid(5000), "invoice_id": uid(8000), "status": "issued", "invoice_number": "412",
             "financial_year": "2025-26", "total": 6500, "paid": 6500, "due": 0},
            {"appointment_id": uid(5001), "invoice_id": uid(8001), "status": "issued", "invoice_number": "413",
             "financial_year": "2025-26", "total": 1500, "paid": 1500, "due": 0}]
if SCENE == "after":
    BILL_DAY.append({"appointment_id": uid(5002), "invoice_id": uid(8002), "status": "issued", "invoice_number": "414",
                     "financial_year": "2025-26", "total": 2100, "paid": 0, "due": 2100})
WA_TPL = [{"id": f"t{i}", "name": n, "language": "en", "category": c, "status": "APPROVED", "parameter_format": "POSITIONAL",
           "variables": v, "header": None, "body": b, "footer": "Aarogya Eye Care", "buttons": [], "label": None}
          for i, (n, c, v, b) in enumerate([
    ("appointment_reminder", "UTILITY", ["1", "2", "3"], "Hi {{1}}, a reminder of your visit with {{2}} tomorrow at {{3}}. Reply 1 to confirm."),
    ("appointment_nudge", "UTILITY", ["1", "2"], "Hi {{1}}, see you today at {{2}}."),
    ("appointment_booked", "UTILITY", ["1", "2", "3"], "Hi {{1}}, your visit with {{2}} is booked for {{3}}."),
    ("checkup_recall", "MARKETING", ["1"], "Hi {{1}}, it has been six months since your last check-up. Book a visit and keep your skin healthy."),
    ("patient_documents", "UTILITY", ["1"], "Hi {{1}}, your document from today's visit is attached."),
    ("after_treatment_care", "UTILITY", ["1"], "Hi {{1}}, how are you feeling after today's treatment?"),
    ("follow_up_check", "UTILITY", ["1", "2"], "Hi {{1}}, your next session for {{2}} is due. Shall we book it?"),
    ("missed_visit", "UTILITY", ["1"], "Hi {{1}}, we missed you today. Shall we find a new time?")])]
def camp(i, name, tpl, status, rec, sent, failed, skipped, when):
    return {"id": uid(9100 + i), "name": name, "template_name": tpl, "template_language": "en", "template_category": "MARKETING",
            "template_variables": ["1"], "variables": {}, "header": None, "buttons": [], "audience": {"source": "list", "list_name": name},
            "marketing_confirmed": True, "status": status, "blocked_reason": None, "scheduled_at": when, "started_at": when,
            "finished_at": when if status == "completed" else None, "counts": {"queued": rec - sent - failed - skipped, "sent": sent, "failed": failed, "skipped": skipped},
            "recipients": rec, "created_by_name": "Rahul Sethi", "created_at": when}
WA_CAMPS = [camp(0, "Check-up due — December", "checkup_recall", "completed", 154, 142, 3, 9, "2026-12-08T10:00:00+05:30"),
            camp(1, "Treatment not booked", "follow_up_check", "scheduled", 37, 0, 0, 0, "2026-12-11T11:00:00+05:30")]
WA_SOURCES = {"fields": [{"key": "name", "label": "Patient name"}, {"key": "doctor", "label": "Doctor"}],
              "lists": [{"key": "checkup_due", "label": "Check-up due"}, {"key": "unbooked", "label": "Treatment not booked"},
                        {"key": "missed", "label": "Missed appointment"}, {"key": "all", "label": "All patients"}], "clinic_name": "Aarogya Eye Care"}
VA_AGENTS = [{"id": "ag-riya", "name": "Riya · Front desk", "agent_type": "inbound", "template_name": None, "voice_avatar": None,
              "created_at": "2026-11-02T10:00:00+05:30", "is_archived": False, "phone_number": "+91 120 456 7890"}]
def call(i, pn, direction, status, dur, hhmm, summary, outcome, transcript):
    pt = PAT[pn]
    return {"id": f"call-{i}", "name": pt[1], "mobile_number": "+91 " + pt[2], "agent_id": "ag-riya", "agent_name": "Riya · Front desk",
            "direction": direction, "status": status, "duration": dur, "transcript": transcript, "has_recording": True, "summary": summary,
            "key_points": None, "action_items": None, "sentiment": "positive", "call_outcome": outcome, "classification": outcome,
            "callback_requested": False, "created_at": f"{TODAY}T{hhmm}:00+05:30",
            "patients": [{"id": uid(1000 + pn), "name": pt[1], "patient_number": f"P-{100 + pn}"}]}
VA_CALLS = [
    call(1, 7, "inbound", "completed", 94, "11:12", "Priya Nair asked to move her eczema follow-up. Moved to today 15:00 with Dr. Neha Kapoor.", "Rescheduled",
         [{"role": "bot", "text": "Namaste, Aarogya Eye Care. How can I help?"}, {"role": "user", "text": "I need to move my appointment."}]),
    call(2, 4, "inbound", "completed", 71, "10:41", "Karan Malhotra has an itchy, flaky scalp. Booked today 16:00 with Dr. Arjun Mehta.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Eye Care."}, {"role": "user", "text": "My scalp is very itchy and flaky."}]),
    call(3, 9, "inbound", "completed", 82, "10:05", "Kavya Reddy asked about acne scar treatment. Booked today 17:30 with Dr. Arjun Mehta.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Eye Care."}, {"role": "user", "text": "I want to know about acne scar treatment."}]),
    call(4, 11, "outbound", "completed", 48, "09:40", "Reminder call. Simran Kaur confirmed her 12:30 peel session.", "Confirmed",
         [{"role": "bot", "text": "Hi Simran, a reminder of your peel session today at 12:30."}, {"role": "user", "text": "Yes, I'll be there."}]),
    call(5, 5, "inbound", "completed", 66, "09:12", "Sana Qureshi has dark patches on her cheeks. Booked today 11:15 with Dr. Neha Kapoor.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Eye Care."}, {"role": "user", "text": "I have dark patches on my cheeks."}])]

INCOMING = None
if os.environ.get("INCOMING"):
    INCOMING = {"call_id": "call-9", "caller_name": "Karan Malhotra", "mobile_number": "+91 97170 63309", "agent_name": "Riya · Front desk",
                "started_at": f"{TODAY}T11:21:00+05:30", "patients": [{"id": uid(1004), "name": "Karan Malhotra", "patient_number": "P-104"}]}

def _line(i, src, desc, tooth, amt):
    return {"id": uid(8100 + i), "source_type": src, "treatment_line_id": None, "drug_id": None, "description": desc, "panel_code": None,
            "tooth": tooth, "amount": amt, "discount": 0, "discount_reason": None, "gst_rate": 0, "gst_amount": 0, "line_total": amt,
            "quantity": 1, "doctor_name": "Dr. Neha Kapoor"}
INV = {"id": uid(8002), "appointment_id": uid(5002), "patient_id": uid(1001), "location_id": LOC["id"], "financial_year": "2025-26",
       "invoice_number": "414", "document_type": "plain_bill", "status": "issued", "discount_type": "none", "discount_value": 0, "gst_rate": 0,
       "subtotal": 2100, "discount_total": 0, "tax_total": 0, "total": 2100, "issued_at": f"{TODAY}T11:18:00+05:30", "cancel_reason": None,
       "lines": [_line(0, "consultation", "Dermatology consultation", None, 600), _line(1, "treatment", "Chemical peel (glycolic)", None, 1500)],
       "paid": 0, "due": 2100, "appt_date": TODAY, "appt_time": "10:30:00", "doctor_name": "Dr. Neha Kapoor", "not_on_bill": []}
PAYMENTS = []
def take_payment(b):
    b = b or {}; amt = float(b.get("amount") or 0)
    pay = {"id": uid(8200 + len(PAYMENTS)), "patient_id": uid(1001), "invoice_id": b.get("invoice_id") or INV["id"], "amount": amt,
           "method": b.get("method") or "upi", "reason": None, "taken_by": "Rahul Sethi", "paid_at": f"{TODAY}T11:21:00+05:30",
           "receipt_number": f"R-{231 + len(PAYMENTS)}", "created_at": f"{TODAY}T11:21:00+05:30", "kind": "payment", "location_id": LOC["id"], "plan_id": None}
    PAYMENTS.append(pay); INV["paid"] += amt; INV["due"] = max(0, INV["total"] - INV["paid"])
    for d in BILL_DAY:
        if d["invoice_id"] == INV["id"]: d["paid"], d["due"] = INV["paid"], INV["due"]
    return 200, [pay]
def appt_by_id(m):
    for i, r in enumerate(TODAY_LIST):
        if uid(5000 + i) == m.group(1): return 200, appt(i, r)
    return 404, {"detail": "not in demo fixtures"}
PROCS = [{"id": uid(8300 + i), "name": n, "price": pr, "is_active": True} for i, (n, pr) in enumerate(
    [("Dermatology consultation", 600), ("Chemical peel (glycolic)", 1500), ("Laser hair reduction", 2500), ("Mole removal", 1800), ("PRP for hair", 3500), ("Acne scar microneedling", 3000)])]
CALL_DETAIL = {
 "transcript": [{"role": "bot", "text": "Namaste, Aarogya Eye Care. This is Riya. How can I help you?"},
                {"role": "user", "text": "Hi, my scalp is very itchy and flaky. Can I see a doctor today?"},
                {"role": "bot", "text": "I'm sorry to hear that. Dr. Arjun Mehta, our dermatologist, has a slot today at 4 pm. Shall I book it?"},
                {"role": "user", "text": "Yes, 4 is fine."},
                {"role": "bot", "text": "Done. You're booked today at 4 pm with Dr. Arjun Mehta. You'll get a WhatsApp confirmation."}],
 "summary": "Karan Malhotra has an itchy, flaky scalp. Booked today at 4:00 pm with Dr. Arjun Mehta; WhatsApp confirmation sent.",
 "key_points": ["Itchy, flaky scalp", "Wanted to be seen today", "Accepted the 4:00 pm slot"],
 "action_items": ["Appointment booked: today 16:00, Dr. Arjun Mehta", "Confirmation sent on WhatsApp"]}
def call_detail(m):
    for c in VA_CALLS:
        if c["id"] == m.group(1):
            d = dict(c)
            if c["id"] == "call-2": d.update(CALL_DETAIL)
            return 200, d
    return 404, {"detail": "not in demo fixtures"}

def auto(kind, mode, tpl, sent, sched, days=None, hours=None, at=None):
    return {"kind": kind, "enabled": True, "timing": {"mode": mode, "days": days, "hours": hours, "at": at}, "template_name": tpl,
            "template_language": "en", "template_category": "UTILITY", "template_variables": ["1"], "variables": {}, "header": None, "buttons": None,
            "needs_attention": None, "counts": {"sent_today": sent, "scheduled": sched}, "updated_at": "2026-11-20T10:00:00+05:30"}
WA_AUTOS = [auto("reminder_1", "days_before", "appointment_reminder", 0, 14, days=1), auto("booking_confirmation", "immediate", "appointment_booked", 6, 0),
            auto("reminder_2", "hours_before", "appointment_nudge", 9, 3, hours=2), auto("prescription_after_save", "immediate", "patient_documents", 4, 0),
            auto("bill_after_payment", "immediate", "patient_documents", 3, 0), auto("after_visit", "hours_after", "after_treatment_care", 2, 1, hours=4),
            auto("missed_appointment", "hours_after", "missed_visit", 0, 0, hours=2)]
for a in WA_AUTOS:
    if a["kind"] == "missed_appointment": a["enabled"] = False
WA_SETTINGS = {"quiet_start": "21:00", "quiet_end": "08:00", "quiet_enabled": True, "blocked_reason": None}
def wamsg(i, pn, src, kind, tpl, status, hhmm, camp=None):
    pt = PAT[pn]
    return {"id": f"m{i}", "source": src, "campaign_id": uid(9100) if camp else None, "campaign_name": camp, "automation_kind": kind,
            "appointment_id": None, "patient_id": uid(1000 + pn), "phone": "+91 " + pt[2], "name": pt[1], "template_name": tpl, "status": status,
            "send_after": f"{TODAY}T{hhmm}:00+05:30", "sent_at": f"{TODAY}T{hhmm}:05+05:30" if status == "sent" else None, "reason": None,
            "error": None, "created_by_name": None, "created_at": f"{TODAY}T{hhmm}:00+05:30"}
WA_MSGS = [wamsg(1, 1, "automation", "bill_after_payment", "patient_documents", "sent", "11:21"),
           wamsg(2, 1, "automation", "prescription_after_save", "patient_documents", "sent", "11:19"),
           wamsg(3, 4, "automation", "booking_confirmation", "appointment_booked", "sent", "10:42"),
           wamsg(4, 3, "automation", "reminder_2", "appointment_nudge", "sent", "10:00"),
           wamsg(5, 9, "automation", "booking_confirmation", "appointment_booked", "sent", "10:06"),
           wamsg(6, 6, "automation", "bill_after_payment", "patient_documents", "sent", "10:12"),
           wamsg(7, 2, "automation", "prescription_after_save", "patient_documents", "sent", "10:05"),
           wamsg(8, 11, "automation", "reminder_2", "appointment_nudge", "sent", "10:30"),
           wamsg(9, 7, "automation", "reminder_2", "appointment_nudge", "scheduled", "13:00"),
           wamsg(10, 12, "automation", "reminder_2", "appointment_nudge", "scheduled", "15:00")]
WA_PREVIEW = {"will_receive": 142, "skipped": [{"phone": "+91 98100 00000", "name": "Rakesh Arora", "reason": "Opted out of WhatsApp"}] * 3,
              "first": {"name": "Meera Iyer", "values": {"1": "Meera"}}}

def inv_sheet():
    pt = patient(1)
    return 200, {"clinic_name": CLINIC["name"], "clinic_logo_url": None, "clinic_address": CLINIC["address"], "clinic_phone": CLINIC["phone"],
        "clinic_email": None, "clinic_gstin": None, "clinic_terms": None, "doctor_signature_url": None, "doctor_name": "Dr. Neha Kapoor",
        "doctor_qualification": "MBBS, MD (Dermatology)", "doctor_registration_number": "DL-A-21457", "patient_name": pt["name"], "patient_number": pt["patient_number"],
        "patient_sex": pt.get("sex"), "patient_date_of_birth": pt.get("date_of_birth"), "patient_dob_is_approximate": True, "patient_phone": pt["phone"],
        "invoice_number": INV["invoice_number"], "financial_year": "2025-26", "document_type": "plain_bill", "status": "issued", "appt_date": TODAY,
        "appt_time": "10:30:00", "issued_at": INV["issued_at"],
        "lines": [{"description": l["description"], "tooth": l["tooth"], "code": None, "amount": l["amount"], "discount": 0, "discount_reason": None,
                   "gst_rate": 0, "gst_amount": 0, "line_total": l["line_total"], "doctor_name": "Dr. Neha Kapoor", "quantity": 1, "place": l["tooth"]} for l in INV["lines"]],
        "payments": [{"amount": x["amount"], "method": x["method"], "reason": None, "paid_at": x["paid_at"], "receipt_number": x["receipt_number"]} for x in PAYMENTS],
        "discount_type": "none", "discount_value": 0, "gst_rate": 0, "subtotal": INV["subtotal"], "discount_total": 0, "tax_total": 0,
        "total": INV["total"], "paid": INV["paid"], "due": INV["due"], "printed_at": None, "template": None, "values": None, "sheet_edits": None}

def _les(i, view, region, x, y, concern, kind, mm):
    return {"id": f"les-{i}", "code": f"L{i}", "view": view, "region": region, "x": x, "y": y, "size_mm": mm, "concern": concern,
            "lesion_type": kind, "ai_flagged": False, "label": None, "note": None}
SKIN = {"skin_type": None, "lesions": [], "conditions": [], "injections": [], "actions": {}}
if APPNAME == "derma":   # fictional acne review (Six Clinics reel): papules on both cheeks + chin, one mole to monitor
    SKIN["lesions"] = [_les(1, "anterior", "face", 55.5, 43.5, "new", "Papule", 3), _les(2, "anterior", "face", 64.5, 43.0, "new", "Papule", 3),
                       _les(3, "anterior", "face", 60.0, 48.5, "benign", "Comedone", 2), _les(4, "anterior", "chest", 66.0, 78.0, "watch", "Mole", 4)]
EMPTY_M = {"rom": [], "strength": [], "tests": []}
PHYSIO = {"regions": [], "measures": {"rom": [], "strength": [], "tests": []}, "previous": EMPTY_M,
          "precautions": [{"id": uid(9300), "text": "Diabetes (type 2)", "level": "amber"}], "actions": [], "pending_findings": []}
LABELS = {"lumbar": "Lower back", "gluteal_r": "Right buttock", "gluteal_l": "Left buttock", "knee_r": "Right knee", "knee_l": "Left knee"}
def put_region(m, b):
    b = b or {}; reg = m.group(1)
    row = next((r for r in PHYSIO["regions"] if r["region"] == reg), None)
    if row is None:
        row = {"id": uid(9400 + len(PHYSIO["regions"])), "region": reg, "region_label": LABELS.get(reg, reg), "joint": "lumbar", "status": "pain",
               "nprs": None, "note": None, "first_appointment_id": uid(5002), "created_at": f"{TODAY}T11:19:00+05:30", "updated_at": f"{TODAY}T11:19:00+05:30"}
        PHYSIO["regions"].append(row)
    for k in ("status", "nprs", "note"):
        if k in b: row[k] = b[k]
    return 200, row
def measure_base(i, b, kind):
    return {"id": uid(9500 + i), "appointment_id": uid(5002), "appointment_date": TODAY, "joint": b.get("joint", "lumbar"), "side": b.get("side", "c"),
            "source": b.get("source", "recording"), "staff_name": "Dr. Neha Kapoor", "created_at": f"{TODAY}T11:19:00+05:30", "updated_at": f"{TODAY}T11:19:00+05:30"}
def put_rom(b):
    b = b or {}; row = measure_base(len(PHYSIO["measures"]["rom"]), b, "rom") | {"movement": b.get("movement", "Flexion"), "degrees": b.get("degrees", 40), "norm": 60}
    PHYSIO["measures"]["rom"].append(row); return 200, row
def put_test(b):
    b = b or {}; row = measure_base(50 + len(PHYSIO["measures"]["tests"]), b, "test") | {"test": b.get("test", "SLR"), "result": b.get("result", "pos"), "note": None}
    PHYSIO["measures"]["tests"].append(row); return 200, row

def related(m):
    if os.environ.get("SCENE") == "course" and m.group(1) == uid(5002):
        dates = [TODAY, "2026-12-12", "2026-12-15", "2026-12-17", "2026-12-19", "2026-12-22", "2026-12-24", "2026-12-26"]
        sit = [{"appointment_id": uid(5002) if i == 0 else uid(7900 + i), "appt_date": d, "number": i + 1,
                "status": "in_consultation" if i == 0 else "booked"} for i, d in enumerate(dates)]
        return 200, {"courses": [{"id": uid(7950), "name": "Low-back pain", "origin_appointment_id": uid(5002), "sittings": sit}],
                     "appointment_ids": [s["appointment_id"] for s in sit]}
    return 200, {"courses": [], "appointment_ids": []}

# ---- KreoSight eye exam (fictional values, Six Clinics reel, 22 Dec 2026) ----
def _eye(ucva, bcva, near, iop, sph, cyl, axis):
    z = lambda: {"sph": None, "cyl": None, "axis": None}
    return {"ucva": ucva, "bcva": bcva, "pinhole": None, "near": near, "iop": iop, "sph": sph, "cyl": cyl, "axis": axis, "add": None,
            "prism": None, "note": None, "near_glass": "N6", "iop_nct": iop, "iop_applanation": None, "iop_schiotz": None,
            "ar_undilated": z(), "ar_dilated": z(), "pog": z(), "add_near": z(), "fundus": "WNL", "convergence": "Normal", "pupil": "Reacting"}
EYE = {"od": _eye("6/18", "6/6", "N8", 14, -1.5, -0.5, 180), "os": _eye("6/24", "6/6", "N8", 15, -1.75, 0, None),
       "iop_method": "nct", "iop_time": "11:05", "glasses_type": "distance", "lens_advice": "Anti-glare", "ipd_mm": 62, "print_glasses": True,
       "note": None, "history": {"presenting": "Blurred distance vision, 6 months", "ocular": None, "medical": None, "surgical": None, "allergy": None},
       "plan": {"prognosis": None, "next_visit": None, "procedure_advice": None, "investigation_advice": None, "treatment_advice": None,
                "glass_rx": "Distance glasses, full time", "next_visit_plan": "Review in 1 year"}}
# ---- KreoENT clinical record (same /eye-exam endpoint, ENT shape; fictional) ----
def _ear(ac, bc):
    return {"pinna": "Normal", "eac": "Clear", "tm": "Intact, normal", "middle_ear": "Normal", "rinne": "Positive", "abc": "Reduced", "tympanogram": "Type A",
            "speech_srt": None, "speech_sds": None, "oae": None, "bera": None, "bera_result": None,
            "ac": dict(zip(["250", "500", "1000", "2000", "4000", "8000"], ac)), "bc": dict(zip(["250", "500", "1000", "2000", "4000"], bc)),
            "ext_nose": None, "septum": None, "turbinate": None, "meatus": None}
ENT = {"right": _ear([25, 30, 35, 40, 45, 50], [20, 25, 30, 35, 40]), "left": _ear([25, 30, 35, 45, 50, 55], [20, 25, 30, 40, 45]),
       "weber": "Central", "throat": {"oral_cavity": None, "tonsils": None, "pharynx": None, "larynx": None, "neck": None},
       "print_glasses": True, "note": None,
       "history": {"presenting": "Difficulty hearing in noise, 1 year", "ent": None, "medical": None, "surgical": None, "allergy": None},
       "plan": {"prognosis": None, "next_visit": None, "procedure_advice": None, "investigation_advice": None, "treatment_advice": None,
                "hearing_aid_rx": "RIC · both ears · trial", "next_visit_plan": "Hearing review in 3 months"}}
if APPNAME == "ent": EYE = ENT
def eye_exam(m): return 200, {"appointment_id": m.group(1), "updated_at": "2026-12-10T11:12:00+05:30", "editable": True, "data": EYE}
def put_eye(m, b):
    if isinstance(b, dict): EYE.update(b.get("data", b))
    return eye_exam(m)

ROUTES = [
    ("GET", r"/appointments/([0-9a-f-]{36})/eye-exam", lambda m, q, b: eye_exam(m)),
    ("PUT", r"/appointments/([0-9a-f-]{36})/eye-exam", lambda m, q, b: put_eye(m, b)),
    ("GET", r"/appointments/[0-9a-f-]{36}/eye-exam/previous", lambda m, q, b: (200, None)),
    ("GET", r"/patients/[0-9a-f-]{36}/xrays", lambda m, q, b: (200, [])),
    ("PUT", r"/patients/[0-9a-f-]{36}/chart/teeth/(\d+)", lambda m, q, b: put_tooth(m, b)),
    ("POST", r"/appointments/[0-9a-f-]{36}/voice-command", lambda m, q, b: (200, {"transcript": "", "reply": "", "actions": []})),
    ("GET", r"/appointments/([0-9a-f-]{36})/consultation", lambda m, q, b: consultation(m)),
    ("PATCH", r"/appointments/([0-9a-f-]{36})/consultation", lambda m, q, b: patch_consultation(m, b)),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording", lambda m, q, b: recording("recording")),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}/chunk", lambda m, q, b: recording("recording")),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}/finish", lambda m, q, b: recording("processing")),
    ("GET", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}", lambda m, q, b: recording("ready")),
    ("GET", r"/appointments/([0-9a-f-]{36})/related", lambda m, q, b: related(m)),
    ("GET", r"/appointments/[0-9a-f-]{36}/related/medicines", lambda m, q, b: (200, [])),
    ("GET", r"/patients/[0-9a-f-]{36}/chart", lambda m, q, b: (200, CHART)),
    ("GET", r"/patients/[0-9a-f-]{36}/history/visits", lambda m, q, b: (200, {"items": [], "total": 0})),
    ("GET", r"/patients/[0-9a-f-]{36}/panel", lambda m, q, b: (200, None)),
    ("GET", r"/patients/[0-9a-f-]{36}/plans", lambda m, q, b: (200, [])),
    ("GET", r"/patients/[0-9a-f-]{36}/treatment-lines", lambda m, q, b: (200, [])),
    ("GET", r"/patients/([0-9a-f-]{36})/whatsapp-prefs", lambda m, q, b: (200, {"patient_id": m.group(1), "opted_out": False, "marketing_consent": True})),
    ("POST", r"/patients/[0-9a-f-]{36}/prepare-records", lambda m, q, b: (200, {"document_ids": [], "xray_upload_ids": []})),
    ("GET", r"/plan-templates", lambda m, q, b: (200, [])),
    ("GET", r"/whatsapp/status", lambda m, q, b: (200, WA_STATUS)),
    ("GET", r"/whatsapp/prescription-pdfs-due", lambda m, q, b: (200, [])),
    ("GET", r"/voice-agent/events", lambda m, q, b: (200, [])),
    ("GET", r"/patients/by-number/P-(\d+)", lambda m, q, b: by_number(m)),
    ("GET", r"/patients/(" + uid(0)[:-12] + r"\d{12})", lambda m, q, b: by_id(m)),
    ("GET", r"/patients/[0-9a-f-]{36}/dental-profile", lambda m, q, b: (200, {"medical_history": [], "current_medicines": None, "referred_by": None})),
    ("POST", r"/patients/registration/transcribe-extract", lambda m, q, b: (200, REG)),
    ("GET", r"/appointments/[0-9a-f-]{36}/prescription", lambda m, q, b: (200, RX)),
    ("PATCH", r"/appointments/[0-9a-f-]{36}/prescription", lambda m, q, b: patch_rx(b)),
    ("GET", r"/dashboard/desk-today", lambda m, q, b: (200, {"before_they_leave": [], "tomorrow_booked_count": 7})),
    ("GET", r"/panels", lambda m, q, b: (200, [])),
    ("GET", r"/billing/day", lambda m, q, b: (200, BILL_DAY)),
    ("GET", r"/whatsapp/campaigns", lambda m, q, b: (200, WA_CAMPS)),
    ("GET", r"/whatsapp/sources", lambda m, q, b: (200, WA_SOURCES)),
    ("GET", r"/whatsapp/templates(/defaults|/all)?", lambda m, q, b: (200, WA_TPL)),
    ("GET", r"/voice-agent/agents", lambda m, q, b: (200, VA_AGENTS)),
    ("GET", r"/voice-agent/calls/today", lambda m, q, b: (200, {"calls": VA_CALLS, "truncated": False})),
    ("GET", r"/appointments/([0-9a-f-]{36})", lambda m, q, b: appt_by_id(m)),
    ("GET", r"/patients/([0-9a-f-]{36})/billing", lambda m, q, b: (200, {"patient_id": m.group(1), "balance": INV["due"], "credit": 0, "invoices": [INV], "payments": PAYMENTS})),
    ("GET", r"/procedures", lambda m, q, b: (200, PROCS)),
    ("POST", r"/appointments/[0-9a-f-]{36}/invoice", lambda m, q, b: (200, INV)),
    ("POST", r"/invoices/[0-9a-f-]{36}/issue", lambda m, q, b: (200, INV)),
    ("POST", r"/patients/[0-9a-f-]{36}/payments", lambda m, q, b: take_payment(b)),
    ("GET", r"/voice-agent/calls/(call-\d+)", lambda m, q, b: call_detail(m)),
    ("GET", r"/whatsapp/automations", lambda m, q, b: (200, WA_AUTOS)),
    ("GET", r"/whatsapp/settings", lambda m, q, b: (200, WA_SETTINGS)),
    ("GET", r"/whatsapp/messages", lambda m, q, b: (200, {"items": WA_MSGS, "total": 26, "page": 1, "page_size": 50})),
    ("POST", r"/whatsapp/campaigns/preview", lambda m, q, b: (200, WA_PREVIEW)),
    ("GET", r"/invoices/[0-9a-f-]{36}/sheet", lambda m, q, b: inv_sheet()),
    ("POST", r"/whatsapp/media", lambda m, q, b: (200, {"link": "https://example.invalid/bill.pdf", "id": "media-1", "file_name": "bill.pdf", "mime_type": "application/pdf", "size": 48211})),
    ("POST", r"/whatsapp/bill-after-payment", lambda m, q, b: (200, wamsg(20, 1, "automation", "bill_after_payment", "patient_documents", "sent", "11:21"))),
    ("POST", r"/patients/[0-9a-f-]{36}/documents", lambda m, q, b: (200, {"id": uid(8400), "kind": "bill", "file_name": "bill-414.pdf", "url": None, "created_at": f"{TODAY}T11:21:00+05:30"})),
    ("GET", r"/patients/[0-9a-f-]{36}/clinical-profile", lambda m, q, b: (200, {"medical_history": [], "current_medicines": None, "referred_by": None, "allergies": None})),
    ("GET", r"/users/me", lambda m, q, b: (200, me())),
    ("GET", r"/patients/[0-9a-f-]{36}/skin-chart", lambda m, q, b: (200, SKIN)),
    ("GET", r"/patients/[0-9a-f-]{36}/skin-chart/scores", lambda m, q, b: (200, [])),
    ("GET", r"/patients/[0-9a-f-]{36}/skin-images", lambda m, q, b: (200, [])),
    ("GET", r"/clinic-settings", lambda m, q, b: (200, CLINIC)),
    ("GET", r"/locations", lambda m, q, b: (200, [LOC])),
    ("GET", r"/doctors", lambda m, q, b: (200, DOCTORS)),
    ("GET", r"/dashboard/summary", lambda m, q, b: (200, SUMMARY)),
    ("GET", r"/appointments", lambda m, q, b: (200, appointments(q))),
]

def answer(method, path, q, body):
    for m, rx, fn in ROUTES:
        if m == method:
            mt = re.fullmatch(rx, path)
            if mt: return fn(mt, q, body)
    return 404, {"detail": "not in demo fixtures"}
