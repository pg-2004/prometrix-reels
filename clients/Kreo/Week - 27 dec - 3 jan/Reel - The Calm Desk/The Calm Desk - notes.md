# Kreo: "The Calm Desk" (9:16), notes

Idea by the teammate (31 Dec 2026). Rush hour at an Indian clinic; the receptionist speaks every task to Kreo and stays calm; a receptionist from another clinic asks how; she reveals KreoHealth. Plan: [Working files/PLAN.md](Working%20files/PLAN.md).
CAST project: **"Kreo: The Calm Desk (9:16)"** `60af5043-a290-4e9c-b63b-48b751555cdb`.

Go given by the teammate, with no cap, on 31 Dec 2026. **Still open: the owner lifting the "no AI footage for Kreo" rule (10 Dec) for this reel, and Kreo's OK on AI people.**

## Opening sample v1 (18.1 s), 31 Dec 2026
Files: `Kreo The Calm Desk - opening sample v1 (18s).mp4`, the same + Prometrix watermark, `cover.jpg`.

| Reel time | Shot | On screen | Voice |
|---|---|---|---|
| 0–5.0 s | Omni c1: crowded waiting room, slow push-in to the desk | *11 AM. Monday.* / *Rush hour.* | room murmur |
| 5.0–8.4 s | Omni c2: the receptionist dictates to her monitor (its screen is never shown) | *Rohan Khanna, 41, male.* | Kanika (STS over Omni's line) |
| 8.4–16.5 s | Real KreoPMS **Register patient** window (PMS explainer captures, phone blurred): "Speak the whole form at once… Listening", then the form filled and booked; chip ✓ *Registered · Booked 12:15 PM* | her line continues as subtitles | "…Fever and cough, three days. Book him today, quarter past twelve, with Doctor Neha." |
| 16.5–18.1 s | Back to c2: she turns to the patient with a small nod | — | — |

- **What she says matches the real screen.** KreoPMS's voice registration takes one sentence and fills the form **and** books the visit. Her line is the fixture's transcript minus the phone number.
- QC: 543 frames at 30 fps (18.1 s); −14.4 LUFS; peak −1.4 dBFS. Sarvam transcript of the final mix: "Rohan Khanna 41 male, fever and cough 3 days, Book him today quarter past 12 with Dr. Neha." (word for word). There's no text in the Omni footage, and the clip sound has no stray voices.
- The listening screen shows the app's own example hint ("Rahul Sharma, 34…"). It's real UI, left as is.

## Cost (opening sample)

| Item | ₹ |
|---|---|
| First frames s1, s2 (gpt-image) | 1.50 + 1.50 |
| Omni c1, 6 s | 42.00 |
| Omni c2, 10 s | 70.00 |
| Speech-to-speech, Kanika, 2 takes (both word for word) | logged ₹0 (422, CAST-ISSUES 2026-12-12); approx. ₹2 |
| Insert render, music bed, CAST exports (3) | 0 |
| **Total** | **₹115 logged + approx. ₹2 = approx. ₹117** (no cap) |

## Methods and lessons
- Omni lip-sync + one voice: Omni speaks the exact English dictation (word for word, first take), then `sts.py … kanika` keeps the timing, so the lips still match. The voice track sits on the timeline at c2's own offset (`trim_in` = c2 trim).
- J-cut to the real screen in the middle of her sentence (between "male." and "Fever"). The voice carries the cut, and the screen shows the result as she finishes.
- `insert.py`: the 9:16 insert renderer. The modal is cropped from the 3200×1800 capture; the window grows from the listening height (1015 px) to the filled height (1632 px), as the real modal does, so the dashboard never shows behind it. Zoom stays at 0.85 or less, or the strip's left edge is cut.
- Two `studio.py clip` runs at once **race on state.json** (c1's id was lost; restored by hand). Run them one after another, or re-check state.json.
- The shared CAST database refused connections ("too many clients already") for about 4 minutes. The export succeeded on the 4th retry, a minute apart (CAST-ISSUES 2026-12-31).
