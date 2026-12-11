<!-- RightStep Advisor 'Ghar Wali Lines' reel (2026-11-27, v3 with logo 2026-11-28): hands-only + narrator; project id, brand facts (logo, #5877D1, website), open items -->

The script ("held for Week 3", 40–45 s) wants the client's real counsellor on camera in her own approved words. I declined to generate an AI counsellor: viewers would take that face as the person answering their comments, and Meta labels realistic AI people. The user said "go" to a **hands-only version with a narrator voice** on the same desk as [rightstep-ten-years-reel](../../../clients/RightStep/_notes/rightstep-ten-years-reel.md).

Made 2026-11-27:
- Project `05159eed-d0db-49ca-872a-8f5b30b4e360`, 43.9 s, 1318 frames.
- Cost ₹139.39: 5 Omni clips (₹126), 3 images, ElevenLabs v3 voice ₹8.89.
- Files in `CLIENT\Achievers\Week - 29 nov - 5 dec\Reel - Ghar Wali Lines (held for Week 3)\`.

**Method:**
- **Voice:** stock "Sarah" (EXAVITQu4vr4xnSDxMaL) won a blind Gemini check over Bella and Alice for native Hindi. Style "warm, calm, conversational". The text is Devanagari, with English words left in Latin.
- **Captions:** Roman Hinglish text items timed from the voiceover asset's `cues`, which the studio payload returns at the top level as `cues`.
- **Pacing:** pauses were squeezed to 0.2 s by splitting each VO into trimmed audio items.
- **Cards:** exact faces and indigo stamps were multiplied into the photographed blank cards, so they're lit by the card's own shading. Each card is an Omni flip from blank to face, in Frames mode.
- **Push-ins:** the slow push-in with a stamp slam was rendered in PIL+ffmpeg and uploaded via `/clips/upload`, because the editor can't animate a still. The cut lands on the stamp's impact, which hides the hand's jump.
- **End card:** a dimmed, blurred copy of the four-card shot (Gemini disliked the plain black card).

**v2, same day, after the user's feedback.** The user said some voice words were unclear or rushed, and at the change from Line 1 to Line 2 the text appeared "like magic".
- **Voice:** switched to Sarvam "priya" at pace 1.1. The API was called directly, because `sarvam_service` fixes pace at 1.0. It was the slowest and clearest of 4 takes.
- **Pauses:** shortened only when over 0.3 s, keeping 0.2 s of tail.
- **No extra commas:** Sarvam pauses at every comma, so commas added for pacing sound wrong.
- **"economics":** written in Devanagari (इकोनॉमिक्स) so it isn't rushed.
- **Card changes:** a 0.4 s slide_left (new CAST transition).
- **Result:** v5 is 47.5 s, 1424 frames. Total spend ₹141.65.
- **Captions without cues:** times came from pause boundaries plus 10 ms energy dips for word starts. Gemini's word timestamps were unreliable.
- **Push-ins:** the clips must be longer than the longest push segment, or the editor clamps the trim and the reel comes out short. Re-rendered at 13 s.

**Frame lesson:** an uploaded 30 fps clip exports N frames with trim `N/30 + 0.001`. A trim past the clip's end is clamped silently and loses frames ([reel-export-trim-bug](../../../playbook/reel-export-trim-bug.md)).

**v3, 2026-11-28 (user: "use the logo, improve accordingly" with the logo PDF + website):** free edit, no generations.
- Brand facts: logo `CLIENT\Achievers\logo right step final.pdf` (blue square #5877D1 with white RS + footprint, black bar "RIGHT STEP" in serif); website `CLIENT\Achievers\Righ step website.txt` = rightstep.edumilestones.com. The site says "Right Step Advisors", "Since 2004", "20 Career Clusters, 160+ Career Paths, 3000+ Occupations", counsellor Puneet; CTA "Start Career Assessment". Name differs from the script's "RightStep Advisor"; the reel shows only the logo + URL.
- Logo PNG with shadow padding (visible = 760/840 of the overlay w) uploaded as `@rs_logo`; top-right (x 0.875, y 0.088, 0.2 wide visible) until the end card, then 0.36 wide centred.
- Applied [reel-craft-user-style](../../../playbook/reel-craft-user-style.md): subtitles white `times` em 0.056 at y 0.9, x 0.46 (the resting hand's edge slants from x≈0.78 at y 0.85 to ≈0.86 at y 0.93, so centred subtitles grazed it), hand-set 2-line breaks, punchline lines bold; hook white serif below the cards; end card = logo, serif line, brand-blue CTA button, URL; +0.8 s hold → 48.3 s, 1448 frames.
- Builder `scratchpad/gharlines/tl3.py`; files "…v3.mp4" + "Cover v3…jpg" + updated notes in the client folder.
- Gemini claimed every subtitle was "0.6 s early"; measured audio showed −43 dB before each and speech within 0.15 s — a sampling artefact. Its "grazes the fingers" note was real.

**Open:**
- The counsellor approves the wording and checks every career named.
- The caption promises on-camera answers, so the real shoot is needed.
- Caption/hashtag name vs the client's real handle; subtitles low enough that IG's caption may cover them on some phones.
