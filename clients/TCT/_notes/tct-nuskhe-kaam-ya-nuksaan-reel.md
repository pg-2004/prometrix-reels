<!-- 4th TCT reel (week 13–20 Dec 2026), Dadi Ke Nuskhe opener "Nuskhe: Kaam ya Nuksaan?"; CAST project 650b356a; v1 81.97 s delivered 2026-12-12; Dr. Tara back as an animated character (owner OK pending) -->

# TCT: "Nuskhe: Kaam ya Nuksaan?" (Dadi Ke Nuskhe opener), 12 Dec 2026

Reel folder: `clients/TCT/Week - 13-20 dec/Reel - Dadi Ke Nuskhe/` (notes file there has the beats, caption, cost, open items).
CAST project `650b356a-97a1-4ca4-837d-fc37637ec428`. Made by the teammate.

## What the teammate wanted (and what went wrong first)
- They gave the structure themselves: Blinky + Smiley hook question → Dr. Tara on a clinic sofa explains → 2–3 researched nuskhe → Blinky + Smiley welcome at the door. **Follow their structure exactly; no skits, no drama.** Two earlier ideas were rejected for being dramatic ("why you need drama all the time?").
- Mascots in the clinic stay **small and in front of Tara**, barely involved.
- They wanted the reel **assembled in the CAST timeline with the TCT logo** (an earlier local-only sample had the logo baked in, which they didn't see in CAST).

## What worked
- **Clinic continuity:** every Tara clip is an Omni Frames clip with **first frame = last frame = `clinic_first.png`** and no @mentions. All 8 clips joined cleanly; a 3-frame crossfade at each join hides the small pose change.
- **One voice for Tara across 8 clips:** Omni gives a new voice per clip. Speech-to-speech of every clip into ElevenLabs **Kanika** (`C2S5J6WvmHnrQWjUu6Rg`, shared library voice, usable by id without adding it) kept words and timing (envelope lag 0.00 s), so lip-sync holds.
- **3D clinic with 2D paper hook/welcome** read fine together (Teeth Whitening was 3D; Ask Your Age was 2D).
- Wall cards on the clinic's empty right wall (x ≈ 0.82): icon, label, coloured stamp that "lands" on the key word. No boxes on footage.
- Subtitles on the light rug: ink `#1A1A18` Hinglish (em 0.05, align bottom, y 0.912) over teal italic English (em 0.036, y 0.952). White text would vanish on that rug.

## Gotchas
- **CAST export fails on this machine** (ffmpeg v9 bundled; `-filter_complex_script` removed). Logged in CAST-ISSUES. Workaround script `Working files/cast_export.py` (in the reel folder): runs CAST's own `render_project` locally with `-/filter_complex`, no DB writes, no upload.
- CAST is at `C:\Users\ryash\OneDrive\Documents\GitHub\CAST` on the teammate's machine; scripts use `Working files/cast_paths.py` (`CAST_BACKEND` overrides).
- CAST allows at most 6 clips generating at once (HTTP 429): queue the 7th after one finishes.
- The welcome clip from `base_door.png` came out with the mascots bigger (Omni pushed in); it matches Ask Your Age's welcome, so it was kept.

## Open
Owner's OK on bringing Dr. Tara back; doctors' sign-off on the three verdicts; disclosure registration numbers; client OK on AI characters.
