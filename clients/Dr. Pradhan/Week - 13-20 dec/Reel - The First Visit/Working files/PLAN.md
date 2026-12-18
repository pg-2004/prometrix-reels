# Dr Aditya Pradhan: "The First Visit" (Pehli Mulaqat) reel plan (18 Dec 2026)

A third reel in the "family's real question" series, after Who Holds The Controls and The Whole Kidney. Those two answer a fear about the operation. This one answers the fear that stops a family from booking at all: "the moment we go, they'll say operation".

## Brief
- **Format:** Instagram and Facebook reel, 9:16, **40–45 s** (the teammate's ask).
- **Goal:**
  - *Know:* the first visit is sitting down with all the reports and having them explained.
  - *Feel:* it's fine to go and ask.
  - *Do:* book an OPD consult and bring the reports.
- **Audience:** men aged 50 and over and their sons and daughters. Hindi, OPD register, English yellow subtitles.
- **Campaign line:** "Cancer nikalna hai. Zindagi nahin."
- **Brand:** navy #122C40, teal #0F6E6A, paper #F4F1EA, one accent per frame; no fear imagery, no procedure, no scans, no patients, no "best", no cure or success-rate claims.
- **The teammate's asks:**
  - the father's and son's **faces are visible**, not hands only;
  - Dr Pradhan's lines are in **his cloned voice** (decided 18 Dec 2026, see the risk note below).

## Beats (about 44 s)

**Changed 18 Dec (v2):** the black campaign-line card is removed (the teammate: "Cancer nikalna hai. Zindagi nahin." was a one-time slogan, not for every reel). The final reel is 40.0 s: hook 7, his line 7, consult 9, car 8, end card 9.5 (0.5 crossfade).
| Time | Picture | Voice | On screen |
|---|---|---|---|
| 0–6 s **HOOK** | AI. A middle-class Delhi living room in daylight. The father (about 62) and son (about 32) sit on a sofa, both faces visible. The son holds a phone and the father a report envelope on his lap. Both are lip-synced. | Son (Nivaan A): "पापा, अपॉइंटमेंट ले लूँ?" Father (Danish Khan): "वहाँ जाते ही… ऑपरेशन बोल देंगे।" | Yellow subtitles: *Papa, should I book the appointment?* / *The moment we go, they'll say operation.* |
| 7–14 s **TURN** | **Him speaking to camera, lip-synced** (changed 18 Dec at the teammate's request: on the still photo his lips didn't move). An Omni Frames clip from his real photo `doc_seated.png`; its speech is turned into his clone by speech-to-speech (take 2, pauses muted), as in Controls v2. | Dr Pradhan (clone): "पहली मुलाक़ात में… हम आपकी सारी रिपोर्ट्स देखते हैं, और आपको सब समझाते हैं।" | Small top-left: *Dr Aditya Pradhan · Robotic Uro-Oncologist* (the teammate had "AI voice" removed from this label). Yellow: *At the first visit, we go through all your reports and explain everything.* |
| 12–22 s **PROOF** | AI, consult room, the camera behind the desk. Father and son sit across it, faces visible, listening and nodding. In the foreground, only a hand drawing a simple kidney outline on plain paper. No white coat in frame, and the word "doctor" stays out of the prompt. | Dr Pradhan: "क्या है, कितना है, और आगे क्या-क्या रास्ते हैं… सब बैठकर।" | Yellow: *What it is, how far it has gone, and what the options are. All of it, sitting down.* |
| 22–30 s **PROMISE** | AI, outside the hospital, or the car. The father is calmer and the son's hand rests on his shoulder. Faces visible, lip-synced. | Father: "चलो… अब समझ आया।" | Yellow: *Okay… now I understand.* |
| 30–34 s | Black. | Dr Pradhan: "कैंसर निकालना है… ज़िंदगी नहीं।" | Big serif: *Cancer nikalna hai. Zindagi nahin.* Yellow: *Remove the cancer. Not the life.* |
| 34–44 s **CTA** | Navy end card: his console photo with a slow push-in, as in Controls. | Dr Pradhan: "रिपोर्ट्स लेकर आइए… बैठकर समझेंगे।" | **Dr Aditya Pradhan** (huge serif) · *Robotic Uro-Oncologist · Shalby International Hospital, Gurugram* · button **Book an OPD consult** · small: *MBBS · MS · DNB (Urology) · [NMC reg. no.] · AI voice · Some scenes made with AI* |

The final timing follows the voice takes. Pauses aren't squeezed, so the reel may run a little over 44 s.

## Claims (from his site, the saved copy in `Week - 6-13 dec\…\source\site\page_home.html`)
- **"Bring your reports":** the site's FAQ, "What should I bring to a first consultation… Bring any imaging you already have (CT, MRI, ultrasound films and CDs, not just the reports), the histopathology or biopsy slides…". It backs the CTA line and "हम आपकी सारी रिपोर्ट्स देखते हैं".
- **"Explain everything", "what the options are":** the site doesn't describe the visit in these words. They describe his own consult, not a medical outcome, but **he must confirm they are true of his OPD** (an open item, along with approving the clone's words).
- **Left out on purpose:** "no operation on the first day" or any promise about what he will or won't advise; timelines; "best"; outcomes.

## AI vs real
- **Real:** his two site photos (the turn and the end card), rendered locally with no AI on his face. All type is composited.
- **AI (Omni 1.2 Frames, from controlled first frames):**
  - hook, sofa, about 8 s (trimmed to about 6);
  - consult room, about 10 s;
  - outside or the car, about 8 s.
- **Faces stay the same:** one generated still of the father and son is the first frame of the hook. The consult and outside first frames are made from it as a reference, and I check them side by side before animating.
- **AI people:** a fictional father and son, never a patient giving a testimonial. They need **the client's OK** (repo rule), and the end card says "Some scenes made with AI".

## Voice
- **How the lip-sync works:** Omni speaks the line on camera from a Hinglish prompt in Latin letters. Each speaker's span of that audio goes through ElevenLabs speech-to-speech (`sts.py`) into the chosen voice, so the timing and lips still match.
  - Son: **Nivaan A** (`UksqaCE9jifDW7sC50OM`), library.
  - Father: **Danish Khan – Calm** (`xZp4zaaBzoWhWxxrcAij`), the same as in Controls.
- **Dr Pradhan:** his clone `DWhzI4BxthACocpV8wdY`, `eleven_v3`, short tag `[calmly]` or `[warmly]`. 2 takes per line, each transcribed.
- **Risk note (NMC 6 Oct 2026, rule 7.2(b)):** a cloned voice of a real doctor is risky (`playbook/nmc-ai-doctor-rules.md`). The teammate chose the clone. Before it posts it needs his **written OK for every word** and the "AI voice" label on the end card. That lowers the risk; it doesn't remove it. His own phone recording of the 4 lines can replace the clone at any time, for free.
- **Sound:** living-room room tone, a soft pen scratch on paper, outdoor ambience, a quiet bed made in-house (`bed.py`); −14 LUFS, peak under −1 dBFS.

## Opening sample first (about 11–12 s: the HOOK and the TURN)
1. Generate the sofa first frame (2 options, about ₹3) and check the faces.
2. Make the Omni hook clip, 8 s (about ₹56), and check its sound for stray voices.
3. Speech-to-speech for son and father, 2 takes each (about ₹6). Transcribe.
4. Clone line for the turn, 2 takes (about ₹2). Transcribe.
5. Render his photo push-in locally (free), lay out the timeline in a **new Reel Lab project**, then export and QC.

**Sample cost: about ₹70.**

## Cost estimate (full reel)
| Item | Cost |
|---|---|
| Omni, about 26 s at ₹7/s | ₹182 |
| First frames, about 6 images at ₹1.5 | ₹9 |
| Voice (clone lines, speech-to-speech) | about ₹25 |
| **Total** | **about ₹216** |

A cap of **₹300** covers one retake for face consistency.

## Open items
0. **NMC 7.2(b), for the owner:** the turn is now an AI lip-synced clip of him in his cloned voice, and the "AI voice" label was removed from it at the teammate's request. The end card still says "Some scenes made with AI". He must approve this clip and its words before it posts.
1. The client's OK for AI-generated father and son faces.
2. His written approval of every word in his cloned voice, and confirmation that the turn and proof lines describe his OPD truthfully.
3. His NMC registration number for the end card and caption.
4. Whether "Book an OPD consult" is fine under NMC 2026 guidance on soliciting CTAs.
