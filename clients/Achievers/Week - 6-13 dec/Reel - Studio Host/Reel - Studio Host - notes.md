# Achievers Studio: host reel, full v1 (9 Dec 2026)

**File:** `full v1 (23s).mp4`: 9:16, 1080×1920, 23.0 s, −14.8 LUFS. Cover: `cover.jpg`.
**CAST project:** 6519392b-cbc4-456c-a820-973737783d83 (Reel Lab, Clip Studio → Editor tab).

This follows the client's own format: their AI woman host in their set, speaking Hindi to camera, plain cuts, low music, no text.

| Time | Shot | She says |
|---|---|---|
| 0–4.2 s | Wide, standing, arms open | "Podcast shuru karna hai, par studio ka kharcha sun ke ruk gaye?" |
| 4.2–9.5 s | Medium close-up | "Ab rukne ki zaroorat nahi! Achievers Studio mein milega poora professional setup." |
| 9.5–12.7 s | Cutaway: mic, side table, mugs (slow push-in) | (her voice) "Mic, lights, aur ek shaandaar set." |
| 12.7–17.5 s | Seated in the armchair at the boom mic | "Silver package, sirf nau sau ninyanve rupaye ek ghante ke liye." |
| 17.5–23 s | Wide, standing, points to camera, namaste | "Toh der kis baat ki? Aaj hi apna slot book kijiye. Dhanyawaad!" |

## How it was made
- First frames: gpt-image, from the client's own reel frames, with the Gemini ✦ cropped out of the references.
- Clips: Omni 1.2 Frames. She speaks each line herself, so her lips match.
- One voice: each clip's speech converted with ElevenLabs speech-to-speech to Kanika, keeping the timing.
  - Takes used: sA_2, sB_1, sC_2, sD_1, sE_2.
- Music: Pixabay "happy advertising hip hop" (music_628139, licence in `Working files/out/SOURCES.txt`), at 16 %.
- Watermark: the Prometrix white "P" is an **overlay in the CAST editor** (bottom-right, 7.5 % wide, 80 %).
  - To remove it, delete the overlay in the Editor tab and export again. No clips are remade.
- Rebuild: `Working files/tl.py save full` then `tl.py render <name>`.

## Cost: ₹196.50
- 5 gpt-images: ₹7.50.
- Omni 27 s (5 + 6 + 4 + 6 + 6): ₹189.
- Speech-to-speech: not billed (no Prometrix row).

## Open items
- Omni said **"sirf"** (Hindi for "only") instead of "only" in the price line. The meaning is the same. A retake for the exact word costs about ₹42.
- The ₹999 line names Silver only. It doesn't say whether a camera is included (unconfirmed).
- The host is AI-made, re-using their own Gemini host's look.

## Watermark changed (11 Dec 2026)
The white Prometrix "P" was replaced with the colour "P" (the Kreo watermark), bottom-right at x 0.923, y 0.9635, w 0.060, opacity 0.8. `full v1 (23s).mp4` was re-exported with it (690 frames, nothing else changed). `tl.py` now uses the colour mark too.
