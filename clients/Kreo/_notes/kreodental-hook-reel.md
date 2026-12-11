<!-- KreoDental (Kreo Health) series plan + hook reel 1 'Gloves on.' made 2026-12-10 (project 6c6b1854, 19.3 s, ₹68.28); product facts from Kreo's own film; dashboard not seen -->

On 2026-12-10 the user asked for a reel series for **KreoDental** (Kreo Health's dental-clinic agent, at kreohealth.com/kreodental), and then for hook reel 1 (15–20 s). Same client as [kreo-sticky-notes-reel](../../../clients/Kreo/_notes/kreo-sticky-notes-reel.md).

**Sources:**
- The dashboard is behind sign-in, and Claude in Chrome wasn't connected (no `mcp__claude-in-chrome__*` tools, no CDP port), so it wasn't seen.
- The public site has no KreoDental page.
- **Best source:** Kreo's own 1:15 film, `CLIENT\Kreo\WhatsApp Video 2026-12-04 at 14.00.58.mp4`, shot at Subha's Dental Zone. Its beats:
  1. voice registration ("nobody types");
  2. consultation recorded with consent, so "the record writes itself";
  3. X-ray in the same record, read by AI;
  4. prescription auto-written, checked before saving;
  5. bill ready at the desk, then WhatsApp.
  - End card: "Run your practice by voice", "Kreo PMS with WhatsApp, from Rs 1,999 per doctor/month", 90135 43543, "Ask for a 2-minute demo".
- Kreo Connect code: `C:\Users\Admin\Desktop\Kreo\Kreo_connect`.
  - It's the hub for four agents: KreoDental (stored id "kerodental"), KreoDerma, KreoPhysio, KreoPMS.
  - KreoDental has a Ringg phone voice agent that books, cancels and moves appointments.
- KreoDental's own repo is now cloned to `Desktop\Kreo\KreoDental-agent` (see [kreodental-explainer-video](../../../clients/Kreo/_notes/kreodental-explainer-video.md)).

**Delivered:** `CLIENT\Kreo\Week - 6-13 dec\Reel - KreoDental Hook\`.
- Reel, notes and cover there; `Working files` holds PLAN.md (series of 5), make.py (montage / wave card / end card / bed), tl.py, prompts and sfx.
- Hands-only AI footage (no faces, following Kreo's rules) and the George v3 voice.
- End card: redrawn logo, "Run your practice by voice.", turquoise CTA pill.

**Open items:**
- KreoDental vs "Kreo PMS" naming.
- The price is left out.
- Confirm the phone number.
- Confirm the voice features are live.
- Reels 2–5 need real screens from a demo clinic: connect Chrome, or get a demo login or screenshots.

**Lesson:** for uploaded 24 fps clips, give 3 spare frames past the last used frame so the trim rule ([reel-export-trim-bug](../../../playbook/reel-export-trim-bug.md)) never runs short. The export came out frame-exact: 580 frames.

**Outcome:** the user rejected this hook (no Gemini footage for Kreo); see [kreodental-explainer-video](../../../clients/Kreo/_notes/kreodental-explainer-video.md).
