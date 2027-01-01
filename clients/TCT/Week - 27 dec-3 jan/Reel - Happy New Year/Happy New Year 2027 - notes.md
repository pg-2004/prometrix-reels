# TCT: "Happy New Year 2027" greeting reel, v1 (1 Jan 2027)

**File:** `Happy New Year 2027 - v1.mp4`. 9:16, 1080×1920, 10.00 s, 300 frames, −14.0 LUFS, true peak −1.4 dBFS.
`Happy New Year 2027 - v1 + Prometrix watermark.mp4` is the same video with the colour Prometrix "P" bottom-right.

**Brief (owner, 1 Jan 2027):** a 10 s reel from TCT with Blinky and Smiley wishing a Happy New Year. Post on 1 Jan.

## What's on screen when
| Time | Picture | Voice | Text |
|---|---|---|---|
| 0–1.0 s | Blinky and Smiley on the paper under the bunting, confetti falling; both hop with arms up | | TCT logo top-left; small "Animated characters · Made with AI" top-right (whole reel) |
| 1.0–2.9 s | Both land, arms up | Blinky (Teddy): "Happy New Year!" | "Happy New Year" fades in, big teal "2027" pops (drawn, with a chime) |
| 3.4–6.2 s | Smiley bobs towards the camera | Smiley (Bholu): "Naye saal mein muskuraate rahiye!" | *Naye saal mein muskuraate rahiye!* / *Keep smiling in the new year!* |
| 6.35–8.25 s | Blinky taps his glasses | Blinky (Teddy): "Aur saaf dekhte rahiye!" | *Aur saaf dekhte rahiye!* / *And keep seeing clearly!* |
| 8.35–10 s | Both wave | music | **The Caring Touch** / *Dental & Eye Care · New Rajinder Nagar, New Delhi* |

No health claims, no CTA (a greeting only).

## How it was made
- **CAST project:** "TCT — Happy New Year 2027 (10 s)", id `de842198-b6ea-4b20-9257-79aceb40e45f`. The timeline holds the uploaded
  picture, the TCT logo, subtitles, end lines, AI label, the voice track and the music bed, all editable in the CAST editor.
  The clean timeline is saved there; the watermark copy was exported with `tools/add_watermark.py`, then the clean timeline was saved back.
- **Omni 1.2 Flash, one 10 s clip** (frames mode, first frame only): `Working files/first.png` = `base.png` from Patients Ke Sawaal +
  paper bunting + confetti (`make_first.py`). Prompt: `Working files/prompts/hny.txt`. On-model, no drawn text, first take.
- **Voices:** Omni's own lines (word for word on Sarvam), then speech-to-speech over the whole clip: Teddy `XjGYkUkzth8BPs29fmcV`
  (Blinky) and Bholu `5krdMTA5HonvWAlY2vSx` (Smiley), joined in the pauses at 2.9 s and 6.2 s (`build.py audio`). Lag 0 ms, so the
  lip-sync holds. Takes: teddy_1 used (teddy_2 also right); bholu_1 used; **bholu_2 rejected** ("muskura bhi rahiye").
- **Drawn locally:** "Happy New Year / 2027" pop-in (`build.py pic`), music bed (C–G–Am–F plucks, chime on the pop, ducked under the voices).
- Export: `cast_export.py` (CAST's own render, local). QC: contact sheet, 300 frames, −14.0 LUFS, −1.4 dBTP, every line transcribed.

## Cost (shared wallet)
| Item | Cost |
|---|---|
| First frame, title graphics, music, covers, exports | ₹0 |
| Omni clip, 10 s (first take, no retakes) | ₹70 (wallet log) |
| ElevenLabs speech-to-speech, 4 calls × 10 s | ~₹1.5 (approx.; STS isn't priced in CAST's log, see CAST-ISSUES) |
| **Total** | **about ₹71.5** (cap ₹150) |

## Caption (Instagram)
Naye saal ki pehli muskaan aapke naam! 🎉 Happy New Year 2027 from The Caring Touch 🦷👓

Smiley aur Blinky ki taraf se do chhoti si wishes:
😁 Naye saal mein muskuraate rahiye.
👓 Aur saaf dekhte rahiye.

💬 2027 mein aap apni health ke liye kaunsi ek achhi aadat shuru karenge? Comment mein batayein.
💾 Save kijiye, aur 📤 apni family aur doston ko Happy New Year bhejiye.

The Caring Touch · Dental & Eye Care · New Rajinder Nagar, New Delhi
Smiley and Blinky are animated characters. Some scenes in this video were made with AI.

#HappyNewYear #HappyNewYear2027 #NewYear2027 #NewYear #NewYearWishes #DentalCare #EyeCare #Smile #KeepSmiling #HealthyTeeth #HealthyEyes #OralHealth #EyeHealth #Dentist #EyeClinic #NewYearGreetings #NayaSaal #Delhi #DelhiDentist #NewRajinderNagar #TheCaringTouch #DentalAndEyeCare #ReelsIndia #AnimatedReel #NewYearReel

KEYWORDS: Happy New Year 2027, new year wishes, dental and eye care Delhi, keep smiling, healthy teeth, healthy eyes, dentist New Rajinder Nagar, eye clinic New Rajinder Nagar, naya saal, The Caring Touch, new year greeting reel

## Open items before posting
1. The client OKs the AI characters (standing open item).
2. Post today (1 Jan): the reel says "2027" and "Happy New Year".
