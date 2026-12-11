<!-- Client TRSCH (Tirath Ram Shah Charitable Hospital): two Tiru videos made in CAST Clips + Editor on 2026-11-16 (16:9 Prometrix intro; 9:16 'Apna Parivar, Since 1955' Punjabi reel); project ids, assets, lessons, open items -->

Client brief: `C:\Users\Admin\Desktop\CLIENT\trsh\` (Prometrix proposal PDF, the "First Moments" pitch deck with the campaign "Apna Parivar, Since 1955", Tiru sheets, `logo.jpg` 213×140 only). The user's chosen Tiru is the soft-3D sparrow with a **green** scarf and yellow heart (the PDF's older flat Tiru has a navy scarf). The brand kit is navy #2A176F + red. The user likes getting the video plus two .txt files (Omni prompts, spoken dialogue) in the client folder.

**Video 1** (2026-11-16): project `135238f3-3d85-4a4c-bf25-fba8c37501b2`, "TRSCH — Tiru welcomes Prometrix AI", 16:9, 82.2 s, 8 Hinglish Ingredients clips. 109 s billed (₹763). On 2026-11-17 the user asked for v2: fewer icons in 0:45–1:10 and expectations phrased as benefits ("more business, better brand"). I remade shots 5–7 (one ring of light instead of orbiting icons; no floating cards; Tiru counts pehli…chauthi). The expectations are now an editor list that builds up right of Tiru. That's 47 s more billed. v2 is 84.0 s. Files: `TRSCH_Tiru_welcomes_Prometrix_v1.mp4` and `_v2.mp4`, `_script.md`, `TRSCH_Tiru_prompts.txt` (the user renamed it from `_Omni_prompts`), `TRSCH_Tiru_dialogue.txt`. The user prefers clean, uncluttered visuals over many model-drawn icons.

**Video 2** (2026-11-16): project `335eeaca-f0ae-454a-9870-455b7dac615f`, "TRSCH — Apna Parivar, Since 1955 (Reel)", 9:16, 59.0 s. Tiru narrates from a neem tree at one green door (a generated `@door` image) while a Punjabi family passes through: 1962, 1994, a "1 in 4 subsidised" beat, 2026 with four generations. It uses Punjabi lines, English subtitles and a trilingual end card. 78 s of Omni (₹546) plus one image (₹3.90). Files: `TRSCH_Apna_Parivar_Since_1955_Reel_v1.mp4`, `TRSCH_Apna_Parivar_Omni_prompts.txt`, `TRSCH_Apna_Parivar_dialogue.txt`.

Learned:
- Omni drops a phrase before an ellipsis, drops a spoken year, or swaps an opening line for "Hmm" when the action says "thoughtfully". Give each line its own timed beat.
- "cinematic" gets letterbox bars.
- Omni ignored "black-and-white with only the phulkari in colour". The look came from ffmpeg `colorhold=color=0xD8281A:similarity=0.12` plus a saturation boost, and the graded clip went in through `/clips/upload`.
- Tiru drifts to person size unless told "no bigger than a person's hand".
- Frames → Video from a previous clip's last frame keeps the family on-model, but a character already in that frame gets duplicated unless the prompt says that exact one moves.
- CAST fonts have no Gurmukhi. Headless Chrome with Nirmala UI renders it to a PNG for an image card.
- Gemini QA transcription catches dropped words; its same/different-voice verdicts flip with framing.

Open:
- No music bed in either video.
- The user hasn't listened to voice consistency.
- The pitch deck says to get a legal check before using Dr. Rajendra Prasad's name or photo. Video 1 shows his name on screen.
- The deck wants native review of all Punjabi.

See [omni-real-names-blocked](../../../playbook/omni-real-names-blocked.md), [reel-export-trim-bug](../../../playbook/reel-export-trim-bug.md), [tct-teeth-whitening-reel](../../../clients/TCT/_notes/tct-teeth-whitening-reel.md).
