# KreoPMS explainer (16:9): plan v1 (10 Dec 2026)

Same method and look as the approved KreoDental explainer v4:
- an intro, then **real KreoPMS screens** in an HTML stage;
- no AI footage;
- Nivaan narrating, with one even pace;
- music only at 0.35, no tap/pop sounds;
- the Prometrix colour "P" as an editor overlay.

## Where the screens come from
- **KreoPMS's real app**: the public build that kreohealth.com/pms/ serves to every browser (downloaded 10 Dec), run on this machine at 127.0.0.1:5182.
  - There's no sign-in and no live data.
  - All API calls are answered with **made-up demo data**.
  - Every other host is blocked.
- Demo clinic: **"Aarogya Family Clinic"**, Noida, a general clinic (KreoPMS isn't only for dentists).
  - Dr. Neha Kapoor (General Physician) and Dr. Arjun Mehta (Paediatrician).
  - Fictional patients with general complaints (fever, BP review, child vaccination, diabetes follow-up…).

## Story (~80 s, the order a real clinic day runs)
| # | Part | Real screen | Narration (Nivaan; receptionist = Kanika) |
|---|---|---|---|
| 0 | Intro | KreoHealth logo builds → the 6 agents → **KreoPMS** lifts out → "Your whole clinic, in one place." | "At Kreo Health, we build AI that doesn't just think… it acts." (reused take) · "And one of them runs your whole clinic. Kreo PMS." · "Patients, visits, bills… all in one place." |
| 1 | 01 · The day | Today board: Not arrived / Waiting / With the doctor / To pay / Done | "Every morning starts here. Who's waiting… who's with the doctor… who still has to pay." |
| 2 | 02 · New patient | New patient → mic → receptionist speaks once → form fills itself | "A new patient? Your front desk says it once…" · Kanika: "Rohan Khanna, forty-one, male… fever and cough, three days… Book him today, quarter past twelve, with Doctor Neha." · "…and the form fills itself." |
| 3 | 03 · Appointments | Week calendar, colour per doctor and status | "Every visit, by day, week or month." |
| 4 | 04 · Patient record | The patient's page: visits, vitals, lab reports, documents | "And every patient's full story… one click away." |
| 5 | 05 · Billing | Checkout → UPI → "collected" → Day-end collection | "Bills are paid in one tap… and the day's collection adds up on its own." |
| 6 | 06 · WhatsApp + phone | Automations / messages, then the Voice Agent call summary | "Reminders go out on WhatsApp… and when the phone rings, the Voice Agent books the visit." |
| 7 | Close | Line, then KreoPMS logo by KreoHealth | "So your front desk runs itself… and your team stays with your patients." |

Each claim is checked against the KreoPMS build before recording, e.g. that Day-end collection, the vitals and lab reports, and a Voice Agent booking all exist in it. Anything that isn't there gets cut.

## Cost
Voice only: about ₹12–18 (2 takes per new line, plus the receptionist). No video or image generation.

## Open items
- The KreoPMS logo comes from the app's own sidebar (no separate logo file).
- An end card with a CTA (phone, "Kreo PMS · ₹… per doctor/month") stays out until Kreo confirms it.
