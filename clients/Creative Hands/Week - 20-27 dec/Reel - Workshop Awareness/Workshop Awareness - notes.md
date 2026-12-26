# Creative Hands: Workshop Awareness reel (24 Dec 2026)

**File:** `Workshop Awareness.mp4`, 38.00 s, 1080x1920, 30 fps, 1,140 frames, -14.0 LUFS, peak -1.5 dBFS. Cover: `cover.jpg`.
**CAST:** Reel Lab project `f9deb0d6-975b-4138-b571-41b7f0a7fac5` (timeline is editable in the editor, `http://localhost:3001/cast/reel-lab`).
**Style:** same type as the owner's reference (@blinks_gram gold-leaf reel): phone-style macro of a hand pressing gold leaf onto crimson velvet, a gold vine and flower grow, pull-back reveal of the finished piece. Our own design, not a copy.

## What is on screen when
| Time | Picture | Voice (Hindi/Hinglish, Kanika) |
|---|---|---|
| 0-8 | hand presses gold leaf, a gold vine grows | 0.4 "रंग, सोने की चमक, और आपके हाथों का हुनर।" |
| 8-16 | second leaf, a gold flower | 8.4 "हर कला की शुरुआत, एक छोटी सी कोशिश से होती है।" |
| 16-24 | pull-back, the board stands up, finished piece | 16.3 "Creative Hands में, बच्चे और बड़े, सब सीखते हैं, और कुछ नया बनाते हैं।" |
| 24-28.5 | hold on the finished piece; text band from 22 s: Workshop / 4th - 6th January 2027 / D-244, Vivek Vihar, Phase-1, Delhi 110095 | 22.0 "Creative Hands की workshop, चार से छह January। D-244, Vivek Vihar, Phase-1।" |
| 28.5-38 | end card: logo, WORKSHOP, dates, address, "For enquiry and booking", button 98106 42551, "Some scenes in this video were made with AI" | 29.8 "Booking और जानकारी के लिए, call करें: नौ आठ एक शून्य छह, चार दो पाँच पाँच एक।" |
Small logo plate top-left from 0 to 28.5 s. Soft chime at the end card. No music (see open items).

## Caption (paste)
Rang, sone ki chamak aur aapke haathon ka hunar ✨
Creative Hands ki art workshop: 4 se 6 January 2027, D-244, Vivek Vihar Phase-1, Delhi 110095.
Enquiry aur booking ke liye call karein: 98106 42551
Some scenes in this video were made with AI.

#CreativeHands #ArtWorkshop #ArtClasses #VivekVihar #DelhiArt #ArtClassesForKids #KidsWorkshop #CraftWorkshop #CreativeKids #NehaJain #EastDelhi #WinterWorkshop
KEYWORDS: art workshop, art classes Vivek Vihar, kids art classes Delhi, craft workshop East Delhi

## CHECK BEFORE POSTING (open items)
1. **What the workshop teaches is unknown.** The reel shows gold-leaf work, and the flyer lists Tanjore (gold foil) but not gold leaf. Confirm the workshop matches, or the picture misleads. If it doesn't, change the picture.
2. Workshop topic, ages, daily timings, fee and seats are not in the reel.
3. Voice is the stock voice **Kanika**, not Neha. Neha's own voice needs a clone and her approval of every word.
4. No music: needs a licensed track and the owner's OK.
5. The craft footage and the finished piece are AI-made (label is on the end card). Client must approve AI footage.
6. Experience years left out (flyer 12, Instagram 14).
7. Prometrix colour "P" watermark: offer a second file (`tools/add_watermark.py`).

## Cost
about ₹240 of the ₹400 cap: clips g1-g3 + reveal (4 x 8 s Omni = about ₹224, of which the dropped watercolour sample c1 = ₹56), 3 stills about ₹5, 10 voice takes about ₹10.

## Learned
- Hands-only gold leaf on a velvet board animates very well in Omni 1.2 from a controlled first frame; tell it "the hand stays in frame, never disappears" (the watercolour sample lost the hand).
- Chain clips by the previous clip's last frame (`-sseof -0.1`, -0.05 finds no frame); generate the finished-piece still from the last frame as reference and make the reveal a Frames clip first→last.
- Hindi lines transcribe word for word with Sarvam (`stt_sarvam.py --lang hi-IN`, run Python with `-X utf8`). Edu's `.wav` sound files are not in git, so synthesise a chime locally.

---
# VERSION 2: the full craft process (24 Dec 2026, owner's request)
Owner wanted what the reference shows: **pencil drawing → glue only on the drawing → gold sheet laid on → rubbing with fingers and palm to set it → brushing off the gold dust.** Version 1 above stays as it is.

**Files:** `Workshop Awareness v2 process (Kanika).mp4` (female voice, default) and `... (Nivaan male voice).mp4`, 42.00 s, 1080x1920, 30 fps, 1,260 frames each, -14.1 LUFS, peaks -1.5 / -1.4 dBFS. Cover: `cover v2.jpg`.
**CAST:** new project `0630208c-efa9-4513-a3ea-d84534b8b972` (timeline = Kanika version; rebuild the other with `python tl.py nivaan` in `Working files/v2`). Version 1 project is untouched.

| Time | Picture | Voice (Kanika) |
|---|---|---|
| 0-5 | hand draws a vine, leaves and a flower in white pencil on the red velvet | "सबसे पहले, पेंसिल से डिज़ाइन बनाते हैं।" |
| 5-10 | a brush puts white glue on the pencil lines only | "फिर, सिर्फ़ डिज़ाइन की लाइनों पर, गोंद लगाते हैं।" |
| 10-15 | a thin gold sheet is laid over the drawing | "उस पर, सोने की पतली शीट रखते हैं।" |
| 15-21 | fingers and palm rub the sheet; the sheet is peeled off, the gold design stays, loose gold dust around | "हाथ से हल्का-हल्का रगड़कर, शीट को चिपकाते हैं।" |
| 21-27 | a soft brush sweeps the dust away | "फिर, ब्रश से, सोने की धूल हटाते हैं।" |
| 27-33 | pull-back, the board stands up: finished piece | "तैयार है, सोने की कलाकृति।" |
| 30.5-34.5 | text band: Workshop / 4th - 6th January 2027 / address | "Creative Hands की workshop, चार से छह January, Vivek Vihar में।" |
| 34.5-42 | end card: logo, WORKSHOP, dates, address, button 98106 42551, AI line | "Booking के लिए call करें: नौ आठ एक शून्य छह, चार दो पाँच पाँच एक।" |
Every line of both voices transcribed word for word (`Working files/v2/qc/vo_transcripts.txt`, `export_transcript.txt`).

**Cost of v2: about ₹285** (6 Omni clips at 5-6 s plus one redo of the glue clip ≈ ₹266, 2 stills ≈ ₹3, 24 voice takes ≈ ₹15). **Whole job, v1 + v2: about ₹525** (owner said "no cap" for v2).

**Known small flaws:** the glue shows mainly as the white-loaded brush and thicker lines (clear glue was invisible, so the first glue clip was redone with milky white glue); the reveal clip starts on a macro close-up that still shows a few gold flakes; the gold design Omni grew is fuller than the pencil drawing. Same open items as v1 (what the workshop teaches, Neha's voice, music, AI approval).

**Learned:** show a step the camera can't see by changing its colour (clear glue → milky white); Omni can do a whole craft process when each step is its own 5-6 s clip chained by last frame, the hand told to stay in frame, and "only on the drawing lines" said outright.

**26 Dec 2026: FINAL = v2, Kanika voice, with the Prometrix colour "P" watermark** (`Workshop Awareness v2 process (Kanika) + Prometrix watermark.mp4`, 1,260 frames, -14.1 LUFS, peak -1.5 dBFS). Copied to `Videos\Creative Hands\Week 20 Dec - 27 Dec\Creative Hands - Workshop Awareness.mp4` with its caption. The hold-shot address line was made smaller so the P doesn't touch the postcode. The male-voice file in Videos has no watermark (owner hasn't picked a voice).
