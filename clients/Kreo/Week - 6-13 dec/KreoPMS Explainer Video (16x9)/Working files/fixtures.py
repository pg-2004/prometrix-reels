"""DEMO data for the KreoPMS capture: a fictional clinic, fictional doctors and patients. Nothing here is real.
ROLE env var picks who is signed in (Admin / Doctor / Front Desk)."""
import datetime as dt, os, re

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
NOW = dt.datetime(2026, 12, 10, 11, 20, tzinfo=IST)
TODAY = NOW.date().isoformat()
CREATED = "2025-04-01T09:00:00+05:30"
TENANT = "7e1d0000-0000-4000-8000-00000000d0a1"
ROLE = os.environ.get("ROLE", "Doctor")

def uid(n): return f"00000000-0000-4000-8000-{n:012d}"

CLINIC = {"id": uid(1), "name": "Aarogya Family Clinic", "logo_s3_key": None, "logo_url": None,
          "address": "B-14, Sector 18, Noida, Uttar Pradesh 201301", "phone": "+91 98100 00000", "email": "hello@aarogyaclinic.example",
          "gstin": None, "invoice_prefix": "AFC/25-26/", "payment_details": "UPI: aarogyaclinic@upi", "terms": None,
          "preferences": {}, "created_at": CREATED, "updated_at": CREATED}
LOC = {"id": uid(2), "name": "Sector 18", "address": CLINIC["address"], "phone": CLINIC["phone"], "email": None,
       "payment_details": None, "is_active": True, "created_at": CREATED}
DOCTORS = [
    {"staff_id": uid(11), "kreo_user_id": uid(111), "name": "Dr. Neha Kapoor", "initials": "NK", "speciality": "General Physician",
     "treats": "Fever, BP, diabetes, general health", "qualification": "MBBS, MD (Medicine)", "registration_number": "DL-A-21457", "consult_fee": 500},
    {"staff_id": uid(12), "kreo_user_id": uid(112), "name": "Dr. Arjun Mehta", "initials": "AM", "speciality": "Paediatrician",
     "treats": "Children, vaccinations", "qualification": "MBBS, DCH", "registration_number": "UP-B-30882", "consult_fee": 600},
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
TODAY_LIST = [(2, 11, "09:30", 20, "BP review", "completed", 1, "plan", False),
              (6, 11, "09:45", 20, "Diabetes follow-up", "completed", 2, "booked", False),
              (1, 11, "10:30", 20, "Fever and body ache", "in_consultation", 3, "booked", False),
              (8, 11, "10:45", 20, "Thyroid report review", "waiting", 4, "plan", False),
              (5, 11, "11:15", 20, "Migraine", "waiting", 5, "phone", False),
              (10, 12, "11:30", 20, "High fever, 2 years old", "waiting", 6, "walk_in", True),
              (3, 12, "12:00", 20, "Child vaccination", "booked", None, "booked", False),
              (11, 11, "12:30", 20, "Follow-up — cough", "booked", None, "phone", False),
              (7, 11, "15:00", 20, "Annual health check", "booked", None, "plan", False),
              (4, 11, "16:00", 20, "Back pain", "booked", None, "phone", False),
              (12, 11, "17:00", 20, "BP and sugar review", "booked", None, "booked", False),
              (9, 12, "17:30", 20, "Child — ear pain", "booked", None, "phone", False)]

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
CONSULT = {"notes": None, "diagnosis": None, "provisional_diagnosis": None}
TRANSCRIPT = ("Doctor: Haan Anjali, batao, kya ho raha hai? Patient: Lower left side mein dard hai, thanda pani peeti hoon to bahut lagta hai, "
              "aur do din se raat ko bhi. Doctor: Let me check... thirty-six has a deep cavity, very close to the nerve. Thirty-seven also has a "
              "small cavity. We'll take an X-ray, but thirty-six needs a root canal, then a crown. Thirty-seven we'll fill. For the pain, Enzoflam "
              "twice a day after food for three days, and Augmentin 625 twice a day for five days. Any allergies? Patient: No, koi allergy nahi.")
RECORDING_READY = {
    "id": uid(7001), "appointment_id": uid(5002), "status": "ready", "save_audio": True, "chunk_count": 6, "duration_seconds": 96,
    "suggested_notes": ("C/O pain lower left back tooth, sensitive to cold, night pain x 2 days.\n"
                        "O/E: deep caries 36 approaching pulp, TTP +ve. Small occlusal caries 37.\n"
                        "Adv: IOPA 36. Plan: RCT 36 followed by crown. Composite restoration 37."),
    "suggested_diagnosis": "Symptomatic irreversible pulpitis, 36",
    "proposed_lines": [
        {"name": "Root canal treatment", "tooth": "36", "plan_id": None, "plan_name": None, "confidence": "high", "done_today": False, "sessions": 3, "cost": 6500, "cost_is_each": False},
        {"name": "Ceramic crown", "tooth": "36", "plan_id": None, "plan_name": None, "confidence": "high", "done_today": False, "sessions": 2, "cost": 8000, "cost_is_each": False},
        {"name": "Composite restoration", "tooth": "37", "plan_id": None, "plan_name": None, "confidence": "high", "done_today": False, "sessions": 1, "cost": 1500, "cost_is_each": False}],
    "proposed_medicines": [
        {"drug_id": uid(9001), "name": "Enzoflam", "strength": None, "form": "Tablet", "frequency": "BD", "days": 3, "timing": "After food", "dose_times": None, "dose": "1", "then_steps": None},
        {"drug_id": uid(9002), "name": "Augmentin", "strength": "625 mg", "form": "Tablet", "frequency": "BD", "days": 5, "timing": "After food", "dose_times": None, "dose": "1", "then_steps": None}],
    "proposed_progress": [],
    "proposed_chart": [{"tooth": "36", "conditions": ["caries"], "note": "Deep caries, close to pulp"},
                       {"tooth": "37", "conditions": ["caries"], "note": "Small occlusal caries"}],
    "proposed_alerts": {"allergies": [], "medical_history": [], "current_medicines": []},
    "proposed_prescription": {"instructions": ["Avoid chewing on the left side until the root canal is done"], "tests": ["IOPA X-ray, 36"], "review_after": "3 days"},
    "transcript": TRANSCRIPT, "signed_url": None, "error_message": None}
REC_STATE = {"phase": "recording"}

def recording(phase):
    REC_STATE["phase"] = phase
    if phase == "ready": return 200, RECORDING_READY
    return 200, RECORDING_READY | {"status": phase, "suggested_notes": None, "suggested_diagnosis": None, "proposed_lines": [], "proposed_medicines": [],
                                   "proposed_chart": [], "proposed_prescription": {"instructions": [], "tests": [], "review_after": None}, "transcript": None}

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

WA_STATUS = {"can_send": True, "can_use_templates": True, "phone_number": {"display_phone_number": "+91 98100 00000", "verified_name": "Aarogya Family Clinic",
             "quality_rating": "GREEN", "status": "CONNECTED"}, "templates": {}, "checks": [], "problems": [], "blocked_reason": None,
             "automations_needing_attention": [], "clinic_name": "Aarogya Family Clinic", "quiet_hours": {"start": "21:00", "end": "08:00", "enabled": True}}

WEEK_REASONS = ["Fever", "BP review", "Diabetes follow-up", "Child vaccination", "Cough and cold", "Health check", "Thyroid review",
                "Stomach pain", "Allergy", "Follow-up", "Skin rash", "Child — fever"]
def day_list(d):
    """Demo appointments for another day of the week: past days done, later days booked."""
    if d == TODAY: return [appt(i, r) for i, r in enumerate(TODAY_LIST)]
    day = dt.date.fromisoformat(d)
    if day.weekday() == 6: return []  # Sunday closed
    k = day.toordinal(); out = []
    slots = ["09:30", "10:00", "10:30", "11:00", "11:30", "12:00", "12:30", "15:00", "15:30", "16:00", "16:30", "17:00", "17:30"]
    for j, tm in enumerate(slots):
        if (k * 7 + j * 3) % 5 == 0: continue
        pn = (k + j * 5) % 12 + 1; doc = 11 if (k + j) % 3 else 12
        status = "completed" if day < NOW.date() else "booked"
        row = (pn, doc, tm, 20, WEEK_REASONS[(k + j) % len(WEEK_REASONS)], status, None, "booked", False)
        a = appt(0, row, date=d); a["id"] = uid(6000 + (k % 100) * 20 + j); out.append(a)
    return out
PAST_VISITS = {1: [("2026-11-12", "Fever and sore throat", 11), ("2026-09-03", "Annual health check", 11), ("2026-06-21", "Allergy", 11)]}
def appointments(q):
    if q.get("patient_id"):
        pn = int(q["patient_id"][-4:]) - 1000
        out = [appt(i, r) for i, r in enumerate(TODAY_LIST) if r[0] == pn]
        for j, (d, reason, doc) in enumerate(PAST_VISITS.get(pn, [])):
            a = appt(0, (pn, doc, "11:00", 20, reason, "completed", None, "booked", False), date=d); a["id"] = uid(7700 + j); out.append(a)
        return out
    if q.get("date") and q.get("date_to"):
        d0 = dt.date.fromisoformat(q["date"]); d1 = dt.date.fromisoformat(q["date_to"]); out = []
        while d0 <= d1: out += day_list(d0.isoformat()); d0 += dt.timedelta(days=1)
        return out
    return day_list(q.get("date", TODAY))

SUMMARY = {"not_arrived_today": 6, "waiting_today": 3, "in_consultation_today": 1, "completed_today": 2, "cash_today": 3200,
           "upi_today": 4800, "collected_today": 8000, "by_method": {"cash": 3200, "upi": 4800}, "payments_today_count": 3,
           "owed_total": 18400, "unbooked_value": 64500, "unbooked_patient_count": 7}

REG = {"transcript": "Rohan Khanna, forty-one, male. Phone, 98101 55782. Fever and cough, three days. Book him today, quarter past twelve, with Dr. Neha.",
       "fields": {"name": "Rohan Khanna", "age": "41", "sex": "M", "phone": "9810155782", "blood_group": "",
                  "complaint": "Fever and cough, 3 days", "appt_date": TODAY, "appt_time": "12:15", "emergency": False,
                  "consult_now": False, "doctor_name": "Dr. Neha Kapoor", "location_name": "Sector 18", "abha_id": "", "email": "",
                  "address": "", "referred_by": "", "referred_by_patient_id": None, "date_of_birth": "", "allergies": "",
                  "medical_history": [], "current_medicines": "", "visit_minutes": 0}}

RX = {"id": uid(7501), "appointment_id": uid(5002), "patient_id": uid(1001), "issuing_doctor_staff_id": uid(11),
      "issuing_doctor_name": "Dr. Neha Kapoor", "chief_complaints": "Fever and body ache", "examination_findings": None,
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
                     "financial_year": "2025-26", "total": 1100, "paid": 0, "due": 1100})
WA_TPL = [{"id": f"t{i}", "name": n, "language": "en", "category": c, "status": "APPROVED", "parameter_format": "POSITIONAL",
           "variables": v, "header": None, "body": b, "footer": "Aarogya Family Clinic", "buttons": [], "label": None}
          for i, (n, c, v, b) in enumerate([
    ("appointment_reminder", "UTILITY", ["1", "2", "3"], "Hi {{1}}, a reminder of your visit with {{2}} tomorrow at {{3}}. Reply 1 to confirm."),
    ("appointment_nudge", "UTILITY", ["1", "2"], "Hi {{1}}, see you today at {{2}}."),
    ("appointment_booked", "UTILITY", ["1", "2", "3"], "Hi {{1}}, your visit with {{2}} is booked for {{3}}."),
    ("checkup_recall", "MARKETING", ["1"], "Hi {{1}}, it has been six months since your last check-up. Book a visit and keep your smile healthy."),
    ("patient_documents", "UTILITY", ["1"], "Hi {{1}}, your document from today's visit is attached."),
    ("after_treatment_care", "UTILITY", ["1"], "Hi {{1}}, how are you feeling after today's treatment?"),
    ("follow_up_check", "UTILITY", ["1", "2"], "Hi {{1}}, your next sitting for {{2}} is due. Shall we book it?"),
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
                        {"key": "missed", "label": "Missed appointment"}, {"key": "all", "label": "All patients"}], "clinic_name": "Aarogya Family Clinic"}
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
    call(1, 7, "inbound", "completed", 94, "11:12", "Priya Nair asked to move her health check. Moved to today 15:00 with Dr. Neha Kapoor.", "Rescheduled",
         [{"role": "bot", "text": "Namaste, Aarogya Family Clinic. How can I help?"}, {"role": "user", "text": "I need to move my health check-up."}]),
    call(2, 4, "inbound", "completed", 71, "10:41", "Karan Malhotra has back pain. Booked today 16:00 with Dr. Neha Kapoor.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Family Clinic."}, {"role": "user", "text": "I've had back pain for a week."}]),
    call(3, 9, "inbound", "completed", 82, "10:05", "Kavya Reddy's son has ear pain. Booked today 17:30 with Dr. Arjun Mehta.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Family Clinic."}, {"role": "user", "text": "My son has ear pain since last night."}]),
    call(4, 11, "outbound", "completed", 48, "09:40", "Reminder call. Simran Kaur confirmed her 12:30 follow-up.", "Confirmed",
         [{"role": "bot", "text": "Hi Simran, a reminder of your follow-up today at 12:30."}, {"role": "user", "text": "Yes, I'll be there."}]),
    call(5, 5, "inbound", "completed", 66, "09:12", "Sana Qureshi has a migraine. Booked today 11:15 with Dr. Neha Kapoor.", "Booked",
         [{"role": "bot", "text": "Namaste, Aarogya Family Clinic."}, {"role": "user", "text": "I have a bad headache since morning."}])]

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
       "subtotal": 1100, "discount_total": 0, "tax_total": 0, "total": 1100, "issued_at": f"{TODAY}T11:18:00+05:30", "cancel_reason": None,
       "lines": [_line(0, "consultation", "Consultation", None, 500), _line(1, "other", "CBC blood test", None, 350),
                 _line(2, "other", "Widal test", None, 250)],
       "paid": 0, "due": 1100, "appt_date": TODAY, "appt_time": "10:30:00", "doctor_name": "Dr. Neha Kapoor", "not_on_bill": []}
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
    [("Consultation", 500), ("CBC blood test", 350), ("Widal test", 250), ("ECG", 400), ("Dressing", 200), ("Vaccination", 900)])]
CALL_DETAIL = {
 "transcript": [{"role": "bot", "text": "Namaste, Aarogya Family Clinic. This is Riya. How can I help you?"},
                {"role": "user", "text": "Hi, I've had back pain for a week. Can I see a doctor today?"},
                {"role": "bot", "text": "I'm sorry to hear that. Dr. Neha Kapoor has a slot today at 4 pm. Shall I book it?"},
                {"role": "user", "text": "Yes, 4 is fine."},
                {"role": "bot", "text": "Done. You're booked today at 4 pm with Dr. Neha Kapoor. You'll get a WhatsApp confirmation."}],
 "summary": "Karan Malhotra has had back pain for a week. Booked today at 4:00 pm with Dr. Neha Kapoor; WhatsApp confirmation sent.",
 "key_points": ["Back pain for a week", "Wanted to be seen today", "Accepted the 4:00 pm slot"],
 "action_items": ["Appointment booked: today 16:00, Dr. Neha Kapoor", "Confirmation sent on WhatsApp"]}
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
        "doctor_qualification": "BDS, MDS", "doctor_registration_number": "DL-A-21457", "patient_name": pt["name"], "patient_number": pt["patient_number"],
        "patient_sex": pt.get("sex"), "patient_date_of_birth": pt.get("date_of_birth"), "patient_dob_is_approximate": True, "patient_phone": pt["phone"],
        "invoice_number": INV["invoice_number"], "financial_year": "2025-26", "document_type": "plain_bill", "status": "issued", "appt_date": TODAY,
        "appt_time": "10:30:00", "issued_at": INV["issued_at"],
        "lines": [{"description": l["description"], "tooth": l["tooth"], "code": None, "amount": l["amount"], "discount": 0, "discount_reason": None,
                   "gst_rate": 0, "gst_amount": 0, "line_total": l["line_total"], "doctor_name": "Dr. Neha Kapoor", "quantity": 1, "place": l["tooth"]} for l in INV["lines"]],
        "payments": [{"amount": x["amount"], "method": x["method"], "reason": None, "paid_at": x["paid_at"], "receipt_number": x["receipt_number"]} for x in PAYMENTS],
        "discount_type": "none", "discount_value": 0, "gst_rate": 0, "subtotal": INV["subtotal"], "discount_total": 0, "tax_total": 0,
        "total": INV["total"], "paid": INV["paid"], "due": INV["due"], "printed_at": None, "template": None, "values": None, "sheet_edits": None}

def med(name, strength, form, freq, days, timing, dose_times):
    return {"name": name, "strength": strength, "form": form, "frequency": freq, "days": days, "timing": timing, "dose_times": dose_times,
            "dose": "1", "then_steps": None, "allergy_override": False, "override_reason": None}
CBC_SUMMARY = ("- Haemoglobin 12.6 g/dL: normal\n- White cells 11,400 /µL: slightly high, fits a recent infection\n"
               "- Platelets 2.4 lakh /µL: normal\n- Nothing urgent; repeat only if the fever returns")
def visit_record(m):
    pid, aid = m.group(1), m.group(2)
    pn = int(pid[-4:]) - 1000; j = int(aid[-4:]) - 7700
    visits = PAST_VISITS.get(pn, [])
    if not (0 <= j < len(visits)): return 404, {"detail": "not in demo fixtures"}
    d, reason, doc = visits[j]
    row = {"appointment_id": aid, "appt_date": d, "appt_time": "11:00:00", "status": "completed", "doctor_name": DOC[uid(doc)]["name"],
           "location_name": LOC["name"], "reason": reason, "headline": "Viral pharyngitis" if j == 0 else "Healthy",
           "has_medicines": True, "has_xrays": False, "has_tests": j == 0, "has_documents": j == 0, "has_recording": j == 0,
           "invoice_total": 850 if j == 0 else 1800, "invoice_paid": 850 if j == 0 else 1800, "invoice_id": uid(8500 + j)}
    rec = {"visit": row, "cancel_reason": None, "diagnosis": row["headline"], "provisional_diagnosis": None,
           "notes": "Fever 2 days, sore throat, no breathlessness. Throat congested, chest clear." if j == 0 else "Routine check. All normal.",
           "treatment_done": [], "progress": [], "xrays": [], "recordings": [], "chart_events": [],
           "vitals": {"bp_systolic": 128, "bp_diastolic": 84, "pulse": 92, "temperature_f": 100.6, "spo2": 98, "rbs": 142, "resp_rate": 18,
                      "weight_kg": 61, "height_cm": 162},
           "prescription": {"issuing_doctor_name": "Dr. Neha Kapoor", "instructions": "Warm salt-water gargles. Plenty of fluids.", "review_after": "5 days",
                            "lines": [med("Paracetamol", "650 mg", "Tablet", "TDS", 3, "After food", "1-1-0-1"),
                                      med("Azithromycin", "500 mg", "Tablet", "OD", 3, "After food", "1-0-0-0")],
                            "advised_tests": [{"id": uid(8600), "name": "CBC", "status": "received", "document_id": uid(8700)}]} ,
           "documents": [{"id": uid(8700), "doc_type": "lab_report", "original_filename": "CBC report - Anjali Verma.pdf", "content_type": "application/pdf",
                          "size_bytes": 182344, "uploaded_at": "2026-11-13T10:05:00+05:30", "uploaded_by_name": "Pooja Rawat", "summarisable": True,
                          "summary": CBC_SUMMARY, "summary_generated_at": "2026-11-13T10:06:00+05:30", "summary_status": None, "linked": True}] if j == 0 else [],
           "invoice": {"id": uid(8500 + j), "invoice_number": str(300 + j), "financial_year": "2026-27", "status": "issued",
                       "total": row["invoice_total"], "paid": row["invoice_total"], "due": 0}}
    return 200, rec

def history_visits(m):
    pid = m.group(1); pn = int(pid[-4:]) - 1000; rows = []
    for j in range(len(PAST_VISITS.get(pn, []))):
        code, rec = visit_record(re.match(r"(.*)/(.*)", f"{pid}/{uid(7700 + j)}"))
        if code == 200: rows.append(rec["visit"])
    return 200, {"items": rows, "total": len(rows)}

ROUTES = [
    ("PUT", r"/patients/[0-9a-f-]{36}/chart/teeth/(\d+)", lambda m, q, b: put_tooth(m, b)),
    ("POST", r"/appointments/[0-9a-f-]{36}/voice-command", lambda m, q, b: (200, {"transcript": "", "reply": "", "actions": []})),
    ("GET", r"/appointments/([0-9a-f-]{36})/consultation", lambda m, q, b: consultation(m)),
    ("PATCH", r"/appointments/([0-9a-f-]{36})/consultation", lambda m, q, b: patch_consultation(m, b)),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording", lambda m, q, b: recording("recording")),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}/chunk", lambda m, q, b: recording("recording")),
    ("POST", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}/finish", lambda m, q, b: recording("processing")),
    ("GET", r"/appointments/[0-9a-f-]{36}/consultation/recording/[0-9a-f-]{36}", lambda m, q, b: recording("ready")),
    ("GET", r"/appointments/[0-9a-f-]{36}/related", lambda m, q, b: (200, {"courses": [], "appointment_ids": []})),
    ("GET", r"/appointments/[0-9a-f-]{36}/related/medicines", lambda m, q, b: (200, [])),
    ("GET", r"/patients/[0-9a-f-]{36}/chart", lambda m, q, b: (200, CHART)),
    ("GET", r"/patients/([0-9a-f-]{36})/history/visits", lambda m, q, b: history_visits(m)),
    ("GET", r"/patients/[0-9a-f-]{36}/history/other-departments", lambda m, q, b: (200, [])),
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
    ("GET", r"/patients/[0-9a-f-]{36}/dental-profile", lambda m, q, b: (200, {"medical_history": ["Diabetes (type 2)"], "current_medicines": "Metformin 500", "referred_by": None})),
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
    ("GET", r"/patients", lambda m, q, b: (200, {"items": [patient(n) for n in range(1, 11)], "total": 1248, "page": 1, "page_size": 10})),
    ("GET", r"/patients/[0-9a-f-]{36}/clinical-profile", lambda m, q, b: (200, {"medical_history": ["Diabetes (type 2)"], "current_medicines": "Metformin 500", "referred_by": None})),
    ("GET", r"/patients/([0-9a-f-]{36})/history/visits/([0-9a-f-]{36})", lambda m, q, b: visit_record(m)),
    ("GET", r"/users/me", lambda m, q, b: (200, me())),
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
