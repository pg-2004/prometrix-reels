<!-- KreoDental 16:9 explainer made the VIDYA way (HTML stage + real screens, NO AI footage) after the user rejected the Omni hook; project 6f5cbcf0; real frontend run locally with demo fixtures -->

On 2026-12-10 the user **rejected** the AI-footage hook ([kreodental-hook-reel](../../../clients/Kreo/_notes/kreodental-hook-reel.md)): "I dont want gemini generation in video." They want Kreo videos made like the VIDYA/Prometrix explainers ([vidya-explainer-video](../../../clients/Prometrix/_notes/vidya-explainer-video.md)): an intro, then an explainer on **real screenshots** of the product, in 16:9.

**Why:** they trust real product screens over AI people for Kreo.
**How to apply:** for Kreo videos, use no Omni/Gemini footage unless the user asks for it again. Use an HTML stage (`render(t)`), rendered frame by frame through Playwright into ffmpeg, uploaded as one clip to CAST, with VO, pad and sfx as audio items.

**Where things are:**
- Folder: `CLIENT\Kreo\Week - 6-13 dec\KreoDental Explainer Video (16x9)\` (`Working files`: PLAN.md, cap.py, fixtures.py, steps_*.json, stage/opening.html, render.py, bed.py, tl.py, vo.py, vo_words.json).
- CAST project `6f5cbcf0-8496-4e22-b41f-33f80d448152`.
- Screens come from KreoDental's **real frontend**: cloned from `git@github.com:KREOhealth/KreoDental-agent.git` (SSH works, no gh) to `Desktop\Kreo\KreoDental-agent`, run with `npx vite --port 5181` in `frontend`. Playwright answers every `/kreodental/api/v1` call from `fixtures.py` (fictional clinic "Aarogya Dental Studio", Dr. Neha Kapoor, 12 patients) and blocks all other hosts.
- **Never run their backend:** it writes to Kreo's live shared Supabase patient table.
- `cap.py` steps support `box` (it saves element boxes to cap/boxes.json, used for the stage's rings and taps).
- A 404 from the fixtures shows a "not in demo fixtures" toast in captures, so add the route.

**Opening sample (parts 0–2, 72 s):**
- Intro: KreoHealth logo builds, then four agent cards narrow to KreoDental, then "Run your whole practice by voice."
- Front desk: voice registration, with Kanika as the receptionist.
- Consultation: recording writes the notes, diagnosis, chart and priced plan.
- Narration: Nivaan v3.
- Full film (X-ray, Rx, billing, WhatsApp, Voice Agent, reports, CTA) waits for the user's OK.

**Delivered 2026-12-10:** `opening sample v1 (72s).mp4`, with a notes file and a cover, in the explainer folder. Voice cost ₹13.94 (20 takes; billed with project_id "pending"). Waiting on the user's OK before the full film.
**Lesson:** a whoosh placed on a VO word hides consonants: Whisper heard "plans" for "hands". Keep transition whooshes clear of narration starts.

**v2 (2026-12-10, user feedback on v1):** `opening sample v2 (61s).mp4`, same project, nothing new paid.
- The user deleted the sfx track ("too much tung tung": tap clicks, ring plucks, pops) and set the music to 0.35. **Don't add tap/ring/pop sfx to Kreo stage videos;** music bed only.
- "Pacing slow after the intro": tightened with `pace.py` (inner silences > 0.42 s → 0.26 s, atempo 1.08) plus `warp.py`, a piecewise old→new time map. The stage runs `render(t) = renderOld(inv(t))`, so the timing table didn't need rewriting. Explainer 45.9 → 34.6 s.
- **Kreo's 6 agents** (dashboard order, from the user's screenshot): KreoENT, KreoSight (eye care), KreoDerma, KreoPhysio, KreoDental, KreoPMS. All ₹4,999; most cards say "No description".
- **Watermark:** on light backgrounds use the colour Prometrix "P" (`brand/prometrix_P_color.png`) as an editor overlay: full video, x 0.957, y 0.935, w 0.034, opacity 0.8 (16:9).

**v3 (2026-12-10, 81.3 s, +₹10.20; total ₹24.14):** the user asked to add Billing, WhatsApp and Voice Agent. Delivered as `explainer v3 (81s).mp4`.
- New fixtures:
  - billing: `SCENE=after` makes Anjali's visit completed with a ₹2,300 bill. Checkout → UPI → Payment shows "₹2,300 collected", then "Bill sent on WhatsApp".
  - WhatsApp: automations, messages, campaigns.
  - Voice Agent: calls, the call detail, and `INCOMING=1` for the live banner.
- **The WhatsApp template picker only lists Kreo's generic names** (`checkup_recall`, `appointment_reminder`, `patient_documents`… see `templateSet.ts`) or `kreodental_*`.
- **`/voice-agent/events` must be held open** in `cap.py` (no fulfill), or the page says "Connecting…". `cap.py` now loads with `wait_until="load"` because of that.
- Stage: new parts are in "old" time, 64.0–92.6; the close is shifted by XC = 28.6. `warp.py` paces them like the rest.
- **Lesson:** v3 Nivaan sounded choppy on a long list line ("answers, books the visit… and writes down every call", naturalness 5/10). A conversational question form ("And the phone? It's covered too…") scored 7/10.

**v4 (2026-12-10, 84.0 s, +₹1.62; total ₹25.76):** the user said the intro felt slow and the explainer too fast after it ("make both 0.75"), and the ending felt weird: slow, with a different tone.
- Fix: **one pacing rule for every line.** `pace.py` with SPEED=1.0, MAXSIL 0.45, KEEP 0.34 into `out/vo_p3`. `warp.py` now warps the intro too (lead 0.8 s; gap = max(0.4, 0.4 + 0.5·(g − 0.4))). Upload keys use `p3_`.
- Intro 18.1 → 14.7 s; explainer 55.2 → 62.1 s.
- **Lesson:** never speed up only part of a film; the user notices the mismatch. And a `[softly]` tag on the last line changes Nivaan's tone; keep `[warmly]` like the rest (n8_5).

## v5 (2026-12-18): masked after YouTube removal
YouTube removed v4 on 2026-12-17 (non-public personal information: phone numbers next to names, medical tag, a spoken name and number). v5 = every phone number blurred in the capture, the name and ten digit words beeped in the voice line, new Reel Lab project `36ceaa73-4936-45ff-beab-dc856537eb3a`, ₹0. Names left visible (fictional). Full method: [playbook/pii-in-product-videos.md](../../../playbook/pii-in-product-videos.md); reel notes: `explainer v5 - notes.md`. **Never publish v3/v4.**
