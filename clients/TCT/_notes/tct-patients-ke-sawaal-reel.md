<!-- 5th TCT reel (week 20–27 Dec 2026), "Patients ke sawaal, Dr. Tara ke jawaab"; CAST project 4ebe86eb; v1 73.23 s on 2026-12-18; same clinic set-up as the Nuskhe reel, 3 Q&As -->

# TCT: "Patients ke sawaal, Dr. Tara ke jawaab", 18 Dec 2026

Reel folder: `clients/TCT/Week - 20-27 dec/Reel - Patients Ke Sawaal/` (notes file there has the beats, caption, cost, open items).
CAST project `4ebe86eb-17a4-4b21-9568-b0191c84579d`. Made by the teammate.

## How we got here
- The teammate rejected a "Dadi Ke Nuskhe episode 2" idea ("doesn't look good"), then picked a plain Q&A format from three options:
  mascots ask real patient questions, Tara answers simply. Again: **no skits**, mascots small in front of Tara.
- They asked for a 10 s opening sample first, then the full reel. The sample ran 14.5 s so it could end on a full sentence.

## What worked (reuse next time)
- **The Nuskhe clinic recipe carried over unchanged:** `clinic_first.png` as first AND last frame of every clinic clip, 3-frame
  crossfades, Kanika STS for Tara. All 7 clinic clips came back on-model and word-perfect on the first try (₹0 retakes).
- **A mascot asking inside a Tara clip:** one Omni clip holds the question and the answer ("Only Smiley speaks here" / "Only Tara
  speaks here" in the timed beat). STS the whole clip twice (mascot voice + Kanika), then join the two at a cut point in the pause
  between the lines (from forced alignment). Lip-sync holds for both.
- **Smiley's voice:** offer two library voices in the sample (Bholu `5krdMTA5HonvWAlY2vSx`, Kiran `ss0PMu3rEfIwrYgOOl5S`); Bholu
  used in v1. Keep it fixed for future TCT reels where Smiley speaks.
- **Reusing our own welcome clip** from the Nuskhe reel saved ₹49; the copied `v_welcome.wav` drops straight in.
- Subtitles from word indices (`tl_full.py`: section, first word, last word) instead of hand times: quick and always in sync.

## Gotchas
- **Stamps over the sofa:** a bare teal outline stamp at y ≈ 0.365 is unreadable on the sage sofa. Give stamps a paper backing
  (fill ~(250, 247, 240, 245)).
- The sample's eye icon has a white rectangle behind its corners; invisible on paper, visible on the clinic wall. `build.py`
  has `icon_eye_clean()` for the wall.
- Wall-card text wider than ~345 px at x 0.82 touches the right edge: cap it.
- Check the cover frame for blinks (Tara blinks often); pick a frame from a 5 fps strip.
- `tools/add_watermark.py --render` uses CAST's Export button (broken here). Add the P without `--render`, export with
  `cast_export.py`, then re-save the clean timeline.

## Open
Doctors approve the three answers; owner's OK on Dr. Tara; disclosure registration numbers; client OK on AI characters.
