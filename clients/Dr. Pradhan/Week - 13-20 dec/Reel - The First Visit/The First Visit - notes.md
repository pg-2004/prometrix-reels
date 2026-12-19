# Dr Aditya Pradhan: "The First Visit" (Pehli Mulaqat) reel, full v3 (19 Dec 2026)

**Files:**
- `The First Visit - full v3 (40.0s) + Prometrix watermark.mp4`: **the final**, with the colour Prometrix "P" in the bottom-right corner.
- `The First Visit - full v3 (40.0s).mp4`: the same, with no watermark.

Both are 9:16, 1080×1920, 40.0 s, 1,201 frames, −14.9 LUFS, peak −1.4 dBFS.

**Changes in v3 (edits made in the CAST editor on 18 Dec, kept as they are):**
- All Hinglish (Latin-letter) subtitle lines are removed. Only the yellow English subtitles remain, bigger (em 0.06, full width).
- The consult subtitle is English only, black, at the bottom, and ends at 19.9 s.
- The end card: the spoken line's subtitles are removed, the role line is bigger, the button moved up to y 0.86, and the small line now runs to two bigger lines.
- The watermark was added with `tools/add_watermark.py` (overlay `o_prometrix_wm`, the Kreo corner).
- Known: from 18 to 20 s, the last word of the full-width consult subtitle ("down.") touches the watermark.

**Changes in v2:** the black "Cancer nikalna hai. Zindagi nahin." card and its voice line are gone. The teammate said it was a one-time slogan, not for every reel. To keep the reel at 40 s, the consult shot is 9 s (was 8), the car 8 s (was 7) and the end card 9.5 s (was 9), all from the same clips. No new generation.

**Covers:**
- `cover.jpg`: full 9:16, the father and son on the sofa, with "Pehli mulaqat mein… hota kya hai?" at the top and his name at the bottom.
- `cover 3x4-safe.jpg`: the same, with the photo moved down so that all text sits inside Instagram's 3:4 grid crop and stays off their faces.


**Idea:** many families put off the first appointment because they fear "the moment we go, they'll say operation". Dr Pradhan answers that the first visit is going through all the reports and explaining everything. The reel is the third in the "family's real question" series, after Who Holds The Controls and The Whole Kidney (planned).

## Caption (suggested)
> "Wahan jaate hi operation bol denge…"
>
> That fear keeps many families from booking the first appointment. At the first visit, Dr Pradhan goes through all your reports and explains: what it is, how far it has gone, and what the ways ahead are. All of it, sitting down, with the family.
>
> Bring everything you have: CT, MRI or ultrasound films and CDs, biopsy reports, recent blood tests, and a list of current medicines.
>
> Dr Aditya Pradhan · Robotic Uro-Oncologist · Shalby International Hospital, Gurugram
> MBBS · MS (General Surgery) · DNB (Urology) · [NMC registration no.]
> Some scenes in this video were made with AI.

Hashtags: #UroOncology #Urology #ProstateCancer #KidneyCancer #BladderCancer #SecondOpinion #Gurugram #Delhi

## What's on screen
| Time | Picture | Voice | On screen |
|---|---|---|---|
| 0–7 s | A father and son on a sofa at home, both faces visible; the father holds a report envelope. AI (Omni), lip-synced. (v3: on-screen text is the yellow English line only.) | Son (Nivaan): "पापा, अपॉइंटमेंट ले लूँ?" Father (Danish Khan): "वहाँ जाते ही… ऑपरेशन बोल देंगे।" | *Papa, appointment le loon?* / *Papa, should I book the appointment?* · *Wahan jaate hi… operation bol denge.* / *The moment we go, they'll say operation.* |
| 7–14 s | **Dr Pradhan, seated, speaks to camera.** His real website photo, animated by AI; lips match the words. | His clone: "पहली मुलाक़ात में… हम आपकी सारी रिपोर्ट्स देखते हैं, और आपको सब समझाते हैं।" | Small, top left: *Dr Aditya Pradhan · Robotic Uro-Oncologist*. Subtitles. |
| 14–23 s | A consultation office, filmed from behind the desk. The father and son listen and nod. In the foreground only a hand (white shirt sleeve) draws a simple kidney outline. AI. | His clone (voice-over): "क्या है, कितना है, और आगे क्या-क्या रास्ते हैं… सब बैठकर।" | Ink and teal subtitles on the grey wall at the top, clear of faces and the drawing. |
| 23–31 s | In the car afterwards. The father is calmer, and the son's hand is on his shoulder. AI, lip-synced. | Father: "चलो… अब समझ आया।" | *Chalo… ab samajh aaya.* / *Okay… now I understand.* |
| 30.5–40 s | **His real photo** at the console, with a slow push-in and navy shading. | His clone: "रिपोर्ट्स लेकर आइए… बैठकर समझेंगे।" | **Dr Aditya Pradhan** · Robotic Uro-Oncologist · Shalby International Hospital, Gurugram. Subtitles. Button **Book an OPD consult**. Small: MBBS · MS · DNB (Urology) · Some scenes made with AI. |

## Voices
- **Dr Pradhan:** his clone "Pradhan" (`DWhzI4BxthACocpV8wdY`).
  - **The on-camera line (7–14 s):** Omni made him say it on camera. ElevenLabs speech-to-speech turned that speech into his clone with the timing kept, so his lips match (take 2). The conversion added faint breath and hiss in the pauses, so those pauses were muted using the original clip's speech timing.
  - **The other two lines:** `eleven_v3`, with the tags `[calmly]` and `[warmly]`.
- **The son:** Nivaan A (`UksqaCE9jifDW7sC50OM`), library. **The father:** Danish Khan – Calm (`xZp4zaaBzoWhWxxrcAij`), the same voice as in Controls. Both are lip-synced: Omni spoke the lines on camera, and speech-to-speech converted each speaker's part.
- **Checks:**
  - Every take was transcribed; all are word-perfect.
  - Every voice is levelled to about −15 LUFS on the reel. The father's two files are boosted 6 dB, because CAST caps item volume at 2.0.
- **Alternatives:** the other takes are in `Voice options\`.

## Claims, checked against dradityapradhanurologist.com
- **"Bring your reports" (CTA):** the home page FAQ, "What should I bring to a first consultation… Bring any imaging you already have (CT, MRI, ultrasound films and CDs, not just the reports), the histopathology or biopsy slides…".
- **"At the first visit we go through all your reports and explain everything" and "what it is, how far it has gone, what the ways ahead are":** these describe his own consult. The site doesn't say it in these words, so **he must confirm it is true of his OPD** (open item 2).
- **Not claimed:** that he won't advise surgery at the first visit, any timeline, outcomes, "best", or success rates. Recovery is not mentioned, so the "Recovery varies" line is not needed.

## People on screen
- **Dr Pradhan:** only his own website photos. The 7–14 s shot is his seated photo **animated by AI to speak in his cloned voice**. The end card is his console photo, rendered locally with no AI.
- **The father and son:** **AI-generated, fictional people**, with faces visible at the teammate's request. They are a family before and after a visit, never a patient giving a testimonial.
- **The hand in the consult scene:** AI, hand only, with no face.
- Hence the "Some scenes made with AI" line.

## Open items (client and owner)
1. **NMC rule 7.2(b), 6 Oct 2026** (see `playbook/nmc-ai-doctor-rules.md`). The 7–14 s shot is an AI representation of him speaking in his cloned voice. At the teammate's request, it carries no "AI voice" label. The owner must decide, and he must approve this shot before it posts.
2. **He must hear and approve every line in his cloned voice** (3 lines), and confirm that lines 1 and 2 describe his first consult truthfully.
3. **The client's OK** for the AI father and son.
4. **His NMC registration number** for the caption and the end card's disclosure line, which is editable text in CAST.
5. **The CTA:** confirm that "Book an OPD consult" is fine under NMC 2026 guidance on soliciting CTAs.

## Cost
| Item | Cost |
|---|---|
| Omni: hook 8 s, him speaking 8 s, consult 10 s, car 8 s | ₹238.00 |
| Images: 4 first frames | ₹6.00 |
| Clone `eleven_v3` lines, 8 takes (2 of them for the removed slogan line) | ₹3.72 |
| **Logged total** | **₹247.72** |

On top of that, 8 speech-to-speech calls (son, father ×2, Dr Pradhan) were made but logged at ₹0, because of the open CAST issue "speech-to-speech cost report rejected (HTTP 422)". Each was 3–8 s of audio. The owner may need to reconcile these against the ElevenLabs account.

## Files
- **`Working files\`:**
  - `PLAN.md`, `prompts\`, `state.json` (CAST ids), and the first frames (`sofa_first.png`, `consult_first.png`, `car_first.png`)
  - the scripts:
    - `studio.py`: clips and images
    - `vo.py`: clone lines
    - `sts.py`: speech-to-speech, now takes a voice argument
    - `make_local.py`: end card
    - `bed.py`: sound bed
    - `tl.py`: CAST timeline, `save sample|full`. **Doesn't include the 18 Dec editor edits**; those are in `timeline_edited_live.json`
    - `cast_export.py`: local export, because CAST's own export fails with ffmpeg 9 on the teammate's machine
    - `cover.py`: covers
  - media in `out\` and `qc\` is not in git.
- **CAST project:** "Dr Pradhan — The First Visit", `8d3572ae-e462-4a4a-8460-97a13f3967fe`. Every text item is editable in the Editor tab.
