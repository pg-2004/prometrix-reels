<!-- VIDYA 'Vidya kaun hai?' staff-room skit reel (9:16, Prometrix), CAST project 9eb369fb; FULL reel v1 (91.8 s) delivered 2026-12-01; demo-VIDYA write cautions -->

A comedy skit ad for Prometrix's VIDYA, based on the user's staff-room idea. The script was written fresh after the research in [ad-script-craft](../../../playbook/ad-script-craft.md).
Folder: `C:\Users\Admin\Desktop\CLIENT\Prometrix\VIDYA Reel - Staff Room\`:
- `VIDYA Staff Room Reel v1.mp4` (91.8 s, 2754 frames, −14 LUFS);
- the cover;
- `Reel notes - caption, beats, open items.txt`;
- the earlier 30 s sample;
- the script and plan.

**Timeline:**
- The sample (beats 1–6) was delivered on 2026-12-01.
- The user said "continue", taken as the go for gate 2.
- The full reel was delivered the same day.

**Open items, as listed in the notes:**
- The AI cast may get Meta's AI label.
- The timetable insert shows the demo week "12–18 Oct 2026".
- The worksheet insert shows the explanation page only. A real AI check needs one photo uploaded to VIDYA's S3, which needs the user's OK.
- The Hindi voice bubble is drawn over the real screen.
- The principal's line ends "Iski salary kitni?", because Omni's 4 s clip cut off "hai".
- The CTA says prometrix.ai; it could be changed to /agent/vidya.

**How it's built (scratch, `scratchpad/staffroom/`):**
- `sr.py` and `sr2.py`: stills and clips.
  - `sr2.py images` runs 2 at a time; 4 in parallel gave "Connection error" 502s.
  - Put the `__main__` block last, or prompts added below it are never used.
- `cut_full.py`: the frame-exact edit.
  - Every video item is muted, with one premixed audio item.
  - Music runs in 3 pieces: it stops at Verma's gasp, again while the principal speaks, and comes back with Meera's reveal. The last piece is placed so the bed's closing chord lands on the end card.
  - Wall-clock ticks are synthesized, because the ElevenLabs sound-effect clock was −43 dBFS noise.
  - A room-tone fill sits under the muted freeze shot; without it the freeze was dead air at −75 dB.
- `insert.py` makes the gate-1 phone inserts.
- `insert2.py` makes phone inserts from phone-width captures:
  - screens slide in;
  - taps, highlight rings and chips;
  - a per-screen camera (`z`, `fy`) keeps the highlighted line mid-frame, above the subtitles;
  - draw a ring's fill before its outline.
- `mcap4.py`: phone-width VIDYA captures, 340×720 CSS @3x, with `.rail{display:none}` so dialogs fit.
- The Hindi chip is rendered in Chrome, because PIL can't shape Devanagari.
- The end card is built in CAST:
  - the blurred, darkened b12 frame as backdrop;
  - logo and byline overlays;
  - serif lines, price and a white CTA button.
  - "→" in Poppins falls back to another font and breaks the button box, so use "·".

**Demo VIDYA caution:**
- "Send UPI link" is not a dialog. It queues a WhatsApp message row in the demo tenant. The demo's WhatsApp isn't connected and the demo backend runs with jobs off.
- I deleted the one I made on 2026-12-01 via `DELETE /whatsapp/messages/{id}`.
- Two older queued rows from the film's captures remain (ids `7254cd6a`, `58f5c198`).
- Roll call / Record payment / Save would write too. Open dialogs and never save.

**Cost:**
- Omni: 117 s, ₹819, but only ₹623 was billed (5 clips unbilled, see [improve-cast-while-making-reels](../../../playbook/improve-cast-while-making-reels.md)).
- Images: ₹42.
- Nivaan's end line: ₹1.4.
- ElevenLabs music and sound effects were called directly and never billed through CAST.
