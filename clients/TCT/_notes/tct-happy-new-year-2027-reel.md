---
name: tct-happy-new-year-2027-reel
description: 10th TCT reel (1 Jan 2027), 10 s "Happy New Year 2027" greeting by Blinky and Smiley; CAST project de842198; one Omni clip, first take, about ₹71.5; how a one-clip mascot greeting is made cheaply
metadata:
  type: project
---

# TCT "Happy New Year 2027" (1 Jan 2027)

Folder `clients/TCT/Week - 27 dec-3 jan/Reel - Happy New Year/` (the notes file there has the beats, caption, cost, open items).
CAST project `de842198-b6ea-4b20-9257-79aceb40e45f`. 10.00 s, 300 frames, about ₹71.5 (Omni ₹70 + STS ~₹1.5). Owner's brief, owner's cap ₹150.

## Recipe for a short mascot greeting (reuse for Diwali, Holi, Independence Day…)
- **First frame:** `base.png` (Blinky + Smiley on paper, from Patients Ke Sawaal) plus festive props drawn in PIL
  (`make_first.py`: paper bunting, confetti). Keep the top third empty for the drawn title.
- **One 10 s Omni clip, first frame only.** No last frame is needed when nothing joins to it. The prompt names the props with counts and
  colours in words, says the flags and confetti carry no writing, and gives timed beats with one line per mascot. First take came back
  on-model with the three lines word for word.
- **Voices:** speech-to-speech of the whole clip into Teddy (Blinky) and Bholu (Smiley), joined in the silences. Lag 0 ms.
- **Title "Happy New Year / 2027" drawn into the picture** (CAST overlays can't animate; a pop needs drawing). The title says Blinky's
  line, so that line gets no subtitle.
- **Confetti through the subtitle band:** give CAST texts a paper-coloured outline (`stroke 0.006`, `#F2EFE7`). They stay readable and
  it doesn't look like a box.
- **Loudness:** a short voice clip with a bed measured −16.6 LUFS; a peak limiter on the voice (ceiling −2.6 dBFS) brought the mix to
  −14.0 LUFS / −1.4 dBTP.
