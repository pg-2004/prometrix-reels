---
name: tct-pichhle-saal-ki-mithai-reel
description: 6th TCT reel (27 Dec – 3 Jan 2027 week), "Pichhle saal ki mithai" New Year dental check-up; CAST project ab6fb139; v1 41.77 s on 2026-12-26; Tara alone (mascots edited out of the clinic frame); lessons
metadata:
  type: project
---

# TCT "Pichhle saal ki mithai" (26 Dec 2026)

Reel folder: `clients/TCT/Week - 27 dec-3 jan/Reel - Pichhle Saal Ki Mithai/`. CAST project ab6fb139-2b84-47a4-b9d2-2d89879e05cc.
v1 41.77 s, about ₹352. Ideas rejected before this one (so don't offer them again): whitening Q&A on the sofa, eye 20-20-20, eye myths,
"Naye saal ki photo" (photo booth, a man + Tara). The teammate gave the brief: sweets last year → precautions → book at TCT.

## Lessons
- **Tara alone:** a gpt-image edit of `clinic_first.png` ("remove the two small characters… change nothing else") gave a clean
  mascot-free clinic (`clinic_916.png`). gpt-image returns 1024×1536 (2:3): extend to 9:16 by stretching the plain wall at the top
  (no side crop), then use it as first AND last frame of every clinic clip.
- **A product-free scene in the same look:** pass the clinic frame as the reference and say "use the reference only for its rendering
  style"; it gave a matching 3D clay sweets table with no people.
- **Omni repeats words:** t2 said "thoda thoda thoda" (scripted twice). STS keeps Omni's words, so the take had to be redone; the retake
  prompt said `She says "thoda" exactly two times, not three.` and it came out right. Write doubled Hindi words with a space, not a hyphen.
- **Off-screen line in Tara's voice:** ElevenLabs TTS with Kanika (eleven_v3, language_code "hi") matches the STS Kanika clips well.
- **Room for a voice line on an 8 s clip:** play the slow push-in at 1.0625× length (8.5 s) instead of freezing the last frame.
- **Subtitles over a dark table:** the user's black italic serif doesn't read on brown wood; white with a shadow for that section only.
- Number the tips on the wall cards (BAAT 1/2/3) with Tara holding up 1, 2, 3 fingers: it reads as a list without any drama.

## The eye pair: "Delhi ki hawa aur aankhein" (E7, 26 Dec 2026)
Folder `clients/TCT/Week - 27 dec-3 jan/Reel - Delhi Ki Hawa Aur Aankhein/`, CAST project 16d2d08a, v1 38.93 s, about ₹329.
Same set and pipeline (copied scripts; `SAMPLE=1` env var builds the opening sample only). Smoggy-window first frame made the same
way as the sweets table. E8 (diabetes and the retina) and E9 (cataract signs) are still unused ideas.
- **A whole-clip transcript can hide a repeat:** t3 said "bina doctor ki, bina doctor ki salah ke" but Sarvam on the whole clip
  wrote it once. The tell was forced alignment giving "डॉक्टर" 1.1 s. Now: after `align.py`, list any word longer than 0.75 s and
  transcribe a short crop around it.
