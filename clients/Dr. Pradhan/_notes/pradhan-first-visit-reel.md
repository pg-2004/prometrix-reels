<!-- Dr Pradhan 'The First Visit' (Pehli Mulaqat) reel, made 2026-12-18 by the teammate: project 8d3572ae, AI father and son with faces, him lip-synced in his clone, 40.0 s, ₹247.72 -->

Made on 2026-12-18 by the teammate's Claude. It is the third reel in the "family's real question" series, after [pradhan-controls-reel](pradhan-controls-reel.md). Files are in `Week - 13-20 dec\Reel - The First Visit\`. The full plan is in `Working files\PLAN.md`, and the delivery notes are in `The First Visit - notes.md`.

**Idea:** the son asks "पापा, अपॉइंटमेंट ले लूँ?". The father says "वहाँ जाते ही… ऑपरेशन बोल देंगे।". Dr Pradhan answers: at the first visit he goes through all the reports and explains. Then come the consult room, the car afterwards ("चलो… अब समझ आया।"), and the end card with "रिपोर्ट्स लेकर आइए… बैठकर समझेंगे।".

**The teammate's choices (18 Dec), which differ from the earlier reels:**
- **The father's and son's faces are visible**, not hands only. They are AI, fictional, and need the client's OK.
- **Dr Pradhan's lines are in his clone.** The teammate chose this over his own phone recording, despite NMC 7.2(b).
- **"AI voice" removed** from his on-screen label. The end card keeps "Some scenes made with AI". This is an open item for the owner.
- **No "Cancer nikalna hai. Zindagi nahin." card.** v1 had it; the teammate had it removed: "it was a 1 time slogan not for every reel". Don't add it to new Dr Pradhan reels unless asked.
- **His lips must move when he speaks.** On a still photo with a voice-over, the teammate asked "why are the lips not moving?". The fix: an Omni clip from `doc_seated.png`, then speech-to-speech, as in Controls v2.

**What worked:**
- **The same faces in all three scenes:** sofa, consult room and car. Each new first frame was generated with `sofa_first` as the reference image.
- **Both people lip-synced from one Omni clip,** with each speaker's part converted into their own voice: Nivaan A for the son, Danish Khan for the father. Omni got every line right first time.
- **The consult shot:** the camera behind the desk, the family facing it, and only a hand in a white shirt sleeve drawing a bean shape. With no "doctor" in the prompt, there was no white coat and no stethoscope. The drawing came out clean, with no letters.
- **Subtitles on the consult shot:** the hand and paper fill the bottom, so the subtitles go on the grey wall at the top (y ≈ 0.09), in ink and teal, smaller (em 0.042) so they stay above their heads.
- **The 3:4-safe cover:** move the photo down 260 px so the title clears their faces.

**Edits in the CAST editor (18 Dec), the final v3:** every Hinglish (Latin-letter) subtitle line was deleted. Only the yellow English lines stayed, made bigger (em 0.06, w 1.0). The consult line moved to the bottom in black; the end card's spoken-line subtitles went; its role line got bigger and the button moved up. **For the next Dr Pradhan reel, start with English subtitles only, big, at the bottom.** The final file carries the colour P watermark.

**Machine notes (teammate):** CAST's export fails with ffmpeg 9, so use `cast_export.py`, which is copied from the TCT Nuskhe reel. CAST caps item volume at 2.0, so the father's files are boosted 6 dB. Lessons for every client are in [omni-prompting-lessons](../../../playbook/omni-prompting-lessons.md) (2026-12-18).

**Result:** full v2 is 40.0 s, 1,201 frames, −14.9 LUFS, peak −1.4 dBFS, with every voice line word-perfect. The logged cost is ₹247.72 (Omni ₹238 for 34 s, images ₹6, clone ₹3.72). 8 speech-to-speech calls are unlogged, because of the 422 CAST issue.

**Open items:** NMC 7.2(b) and the removed AI label (owner); his approval of the 3 clone lines and that they describe his OPD truthfully; the client's OK for the AI faces; his NMC registration number; the CTA under NMC 2026.
