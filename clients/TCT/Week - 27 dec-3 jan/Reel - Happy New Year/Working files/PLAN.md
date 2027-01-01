# TCT: "Happy New Year 2027" greeting reel (plan v1, 1 Jan 2027)

**Brief (owner, 1 Jan 2027):** a 10 s reel from TCT in which Blinky and Smiley wish everyone a Happy New Year.
**Slot:** today, 1 Jan 2027 (week 27 Dec – 3 Jan). 9:16, Instagram/Facebook. Hinglish, with English subtitles.
**Style:** the mascots' 2D paper look from Ask Your Age and Patients Ke Sawaal (`base.png`), with festive touches.
No Dr. Tara, no skit, no health claims. A warm greeting only.

## Idea
Both mascots stand on the paper under a string of paper bunting. Confetti falls and they jump with joy.
Each wishes the viewer something that fits their job: Smiley (teeth) "keep smiling", Blinky (eyes) "keep seeing clearly".
They wave goodbye under a big "2027" and the TCT logo.

## Timed beats (10 s)
| Time | Picture | Voice | On screen (composited, exact) |
|---|---|---|---|
| 0–2.5 s | First frame (`first.png`): mascots under the bunting. Both jump up, arms raised, confetti falls. | Blinky: "Happy New Year!" | "Happy New Year" (serif, ink) + big "2027" (teal serif) pop in at the top. TCT logo top-left. |
| 2.5–5.5 s | Smiley bobs up and looks at the camera. | Smiley: "Naye saal mein muskuraate rahiye!" | Bottom: *Naye saal mein muskuraate rahiye!* / teal English: *Keep smiling in the new year!* |
| 5.5–8 s | Blinky taps his glasses and grins. | Blinky: "Aur saaf dekhte rahiye!" | *Aur saaf dekhte rahiye!* / *And keep seeing clearly!* |
| 8–10 s | Both wave at the camera and settle back into the first-frame pose. | (music only) | Logo grows, "Dental & Eye Care · New Rajinder Nagar, New Delhi". Small "Animated characters · Some scenes made with AI". |

Subtitles follow TCT's usual style on paper: ink serif Hinglish over a teal italic English line (yellow doesn't read on cream paper).

## AI vs local
- **Omni 1.2 Flash, one 10 s clip**, frames mode, first frame = last frame = `first.png`, no @mentions (so it starts exactly on the frame). "No writing of any kind anywhere", top half stays empty paper, characters keep their size.
- **Voices:** Omni speaks the three lines, then speech-to-speech keeps the lip-sync: Blinky → **Teddy** (`XjGYkUkzth8BPs29fmcV`), Smiley → **Bholu** (`5krdMTA5HonvWAlY2vSx`), joined in the pauses (the Patients Ke Sawaal recipe). Two takes each, transcribed.
- **Local (₹0):** first frame (done: `first.png`, `preview.png`), "2027", logo, subtitles, end text, a light festive music bed with a confetti "pop" (numpy), mix at about −14 LUFS.
- **CAST:** a new Reel Lab project, "TCT — Happy New Year 2027". The texts and logo go in the CAST timeline so they can be edited there.
- Watermarked copy with the colour Prometrix P, as usual.

## Cost
| Item | Estimate |
|---|---|
| Omni 10 s clip | ₹70 |
| Speech-to-speech, 2 voices × 2 takes | ~₹3 |
| First frame, texts, music, export | ₹0 |
| **Total** | **about ₹73** (about ₹143 if the clip needs one retake) |

**Suggested cap: ₹150.**

## Sample
For a 10 s reel the one Omni clip is the sample. After "go": generate the clip and send it raw with the voices. After an OK, finish the texts, music, QC and delivery (₹0).

## Open items
- The client's OK on AI characters (standing open item from earlier TCT reels).
- Post today (1 Jan).
