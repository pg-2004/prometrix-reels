# Achievers Studio: "Sorted." reel (31 Dec 2026)

**Status:** opening sample v1 delivered (`sample v1 - first 3 swings (8.7s).mp4`, 261 frames, −14.9 LUFS, peak −1.4 dBTP, with the colour P). Waiting for the teammate's "go" on the full reel.
CAST Reel Lab project `e1c2bf28-b600-4fb9-8ac7-d0257061e623`.

**Idea:** the teammate's reference, @the.lazystudio "Need a logo? Sorted." (instagram.com/reel/DfFEMw3BPui): kinetic type, a pendulum wipes each question into "Sorted." and lands as its full stop. Ours: Achievers blue, Anton, and the pendulum is a yellow podcast mic (it echoes the mic in their logo). Questions short first, then longer (teammate). No footage, no AI people: an HTML canvas stage.

**Voice:** Aarush `PGnJCOJM679NpBwi71JI` (ElevenLabs v3, language_code hi, stability 0.5, no tag), chosen by the teammate from 6 young Hindi male voices matched to the reference's casual, punchy young male voice. "Achhe mics?" in Latin letters came back as "Achemics"; written in Devanagari (अच्छे माइक्स?) both takes were clean.

**Sound:** voice; code-made swish on each swing and a low thud when the mic lands (`sfx.py`); music_628139 at 0.14.

**Build:** `timing.py sample|full` (timing from the picked takes) → `stage/reel.html` (`render(t)`) → `~/pwenv` python `render.py video` → `tl.py` up-*/save → `cast_export.py`.

## Cost
| Item | ₹ |
|---|---|
| Voice audition, 6 voices × 3 lines | 2.58 |
| Aarush, 8 lines × 2 takes + "Achhe mics?" retake × 2 | 2.84 |
| Stage render, sounds, music, CAST export | 0 |
| **Total so far** | **5.42** |

## Open items
- Teammate's "go" for the full reel (questions 4–7 and the "WhatsApp karo." end card with ₹999/hour and both numbers).
- Client to confirm ₹999/hour is still current.
