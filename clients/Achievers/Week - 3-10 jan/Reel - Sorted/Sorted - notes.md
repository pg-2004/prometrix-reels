# Achievers Studio: "Sorted." reel (31 Dec 2026)

**Status (31 Dec): FULL v1 delivered.** `Achievers Studio - Sorted.mp4` and `Achievers Studio - Sorted + Prometrix watermark.mp4` (colour P): 9:16, 26.73 s, 802 frames, −15.1 LUFS, peak −1.3 dBTP. Covers `cover.jpg` / `cover 3x4-safe.jpg` ("Sorted." with the mic as full stop, at 2.2 s). Caption: `Achievers Studio - Sorted.txt`. Opening sample v1 (8.7 s, 261 frames) was approved with "go".

**Export:** CAST's timeline is saved (`tl.py save full`), but `cast_export.py` failed 3 times with `psycopg_pool.PoolTimeout` (CAST-ISSUES 2026-12-31), so the final was mixed with `mix_local.py`: the same timeline in ffmpeg (voice at the same starts, swing sounds 0.5, music 0.14, P 65 px at opacity 0.8).
CAST Reel Lab project `e1c2bf28-b600-4fb9-8ac7-d0257061e623`.

**Idea:** the teammate's reference, @the.lazystudio "Need a logo? Sorted." (instagram.com/reel/DfFEMw3BPui): kinetic type, a pendulum wipes each question into "Sorted." and lands as its full stop. Ours: Achievers blue, Anton, and the pendulum is a yellow podcast mic (it echoes the mic in their logo). Questions short first, then longer (teammate). No footage, no AI people: an HTML canvas stage.

**Voice:** Aarush `PGnJCOJM679NpBwi71JI` (ElevenLabs v3, language_code hi, stability 0.5, no tag), chosen by the teammate from 6 young Hindi male voices matched to the reference's casual, punchy young male voice. "Achhe mics?" in Latin letters came back as "Achemics"; written in Devanagari (अच्छे माइक्स?) both takes were clean.

**Sound:** voice; code-made swish on each swing and a low thud when the mic lands (`sfx.py`); music_628139 at 0.14.

**Build:** `timing.py sample|full` (timing from the picked takes) → `stage/reel.html` (`render(t)`) → `~/pwenv` python `render.py video` → `tl.py` up-*/save → `cast_export.py`.

## Beats (full)
Podcast? · Lights? · Achhe mics? · Camera bhi? · Guest ke saath record karna hai? · Recording ki files usi din chahiye? · Podcast shuru karna hai... par setup nahi hai? — each wiped into "Sorted." by the mic; end: "WhatsApp karo." with the mic as the full stop, then ₹999/hour se and both numbers. Long questions use the full width (smaller type past two lines) and fade as the mic lands, so no tail is left beside "Sorted.".
Takes: q1_2, q2_1, q3d_1, q4_2, q5_2, q6_1, q7_2, end_2. Full mix transcribed (Sarvam): word-perfect.

## Cost
| Item | ₹ |
|---|---|
| Voice audition, 6 voices × 3 lines | 2.58 |
| Aarush, 8 lines × 2 takes + "Achhe mics?" retake × 2 | 2.84 |
| Stage render, sounds, music, CAST export | 0 |
| Full reel: render, sounds, mix | 0 |
| **Total (final)** | **5.42** |

## Open items
- Client to confirm ₹999/hour is still current.
