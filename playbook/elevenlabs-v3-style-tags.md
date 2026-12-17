<!-- ElevenLabs v3 reads a long [style] tag aloud; keep CAST voiceover styles short. Bill is the best stock voice for grave Hindi narration -->

Found 2026-11-25 making the Dr Pradhan narration ([pradhan-drawer-reel](../clients/Dr.%20Pradhan/_notes/pradhan-drawer-reel.md)). CAST sends a voiceover style to ElevenLabs v3 as one leading tag `[style] text` (`reel_voiceover.spoken_request`; used by One Go and, since that day, the editor).

- A **long style gets spoken**. "[slow, deep, emotional Hindi storytelling narrator, like a heartfelt Indian public-service ad; warm and grave, soft-spoken, with gentle pauses]" was half performed and half read out ("…warm and grave, soft-spoken, with gentle pauses…") in 7 of 8 lines, which turned 2 s lines into 8 s files. **"slow, deep, emotional storyteller"** (33 chars, no semicolon) was clean every time. A style length way over the text's own timing is the tell. Check by transcribing (Gemini) before using.
- Stock voices only: `voice_access` allows the stock catalog plus the workspace's own clones; no ElevenLabs library voices. For grave Hindi narration (Devanagari text), **Bill (pqHfZKP75CvOlQylNhV4)** beat George on equal terms in a blind Gemini check (native Hindi 9/10, delivery 9/10). Brian's audition accidentally ran on Flash without the style, so Brian wasn't fairly tested.
- v3 narrates slowly: about 3 s for a short Hindi line with "…" pauses. Pace the pictures to the lines.

**How to apply:** keep styles to a few comma-separated words. A guard in `reel_voiceover` is a candidate fix: a shorter limit, or detecting a spoken tag from the alignment. See [improve-cast-while-making-reels](../playbook/improve-cast-while-making-reels.md).

**2026-12-07 (TCT Ask Your Age):** an upbeat tag doesn't make a slow voice faster. `[cheerful]` made Alisha (ftDdhf…) *slower*. In list lines, each colon or comma (e.g. "Eyes: pressure, and dryness") turns into a ~0.5 s pause. A client called 1.67 words/s "slow and dull". Aim for about 2+ w/s in reels. Vanishree (TmPeb2hSxdVrThJLywkg) is crisp, quick Indian English, and every take was clear.

**2026-12-17 (Konkan NDuro 2.0):** v3 said the brand "Lectrix" as "Electric" in both Devanagari "लेक्ट्रिक्स" and Latin "Lectrix". "लेक-ट्रिक्स" (with a hyphen) was heard as "Lectrix" alone but still as "इलेक्ट्रिक्स" in the mix. When a brand name sounds like a common word, keep it on screen and out of the voice. Also: "फ्री" came back once as "प्री"; transcribe every take.
