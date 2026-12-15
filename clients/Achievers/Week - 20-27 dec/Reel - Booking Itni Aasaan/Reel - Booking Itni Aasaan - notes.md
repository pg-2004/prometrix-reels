# Achievers Studio: "Booking itni aasaan", opening sample v1 (15 Dec 2026)

**File:** `sample v1 - shots A-B (8.3s).mp4`: 9:16, 1080×1920, 30 fps, 250 frames, −14.3 LUFS, peak −1.1 dBFS.
**CAST project:** 5cbf56ec-1305-41d9-8c9c-d24580d7a77e (Reel Lab, "Achievers Studio - Booking Itni Aasaan (9:16)").
**Plan:** `Working files/PLAN.md`.

This is the client's own format: their AI host in their set, speaking Hindi to camera, plain cuts, low music, no on-screen text. It's the same face and set as last week's Studio Host reel, but she now wears a black blazer, black top and beige trousers, an outfit from their own reel DgANIMKs0uU.

| Time | Shot | She says |
|---|---|---|
| 0–3.5 s | A: wide, standing, arms open | "Podcast studio book karna mushkil lagta hai? Bilkul nahi!" |
| 3.5–8.3 s | B: medium close-up, counting one-two-three on her fingers | "Bas WhatsApp pe date, time aur package bataiye. Hum slot confirm kar denge." |

Still to make (after feedback): C, the mic and mugs cutaway; D, seated at the boom mic; E, the wide price line with namaste. That brings it to about 23 s.

## Checks
- Every line was transcribed (Gemini) and is word for word, in the clips, in the Kanika takes and in the export.
- The export's frame count is exact (250).
- No text, logo or Gemini sparkle appears in the picture. The colour Prometrix P is an editor overlay (bottom-right). To remove it, delete the overlay in the Editor tab and export again.

## How it was made
- First frames: gpt-image. fA was made from last week's fA as the reference, with the new outfit. fB was made from fA.
- Clips: Omni 1.2 Frames. cA is 4 s and cB is 6 s. She speaks each line herself, so her lips match.
- One voice: ElevenLabs speech-to-speech to Kanika (`sts.py`). Takes used: sA_1, sB_1.
- Music: music_628139 (Pixabay, already licensed) at 16 %.
- Build: `Working files/tl.py save sample`, then `tl.py render sample_v1`.

## Cost so far: about ₹73 (cap ₹200)
- 2 gpt-images: ₹3.
- Omni, 10 s: about ₹70.
- Speech-to-speech: 4 calls (2 takes × 2 lines, about 266 characters). Not recorded by Prometrix: the cost report returns 422, see CAST-ISSUES 2026-12-12. Reconcile it by hand.

The rest (3 images + Omni 16 s) is about ₹117, which brings the total to about ₹190.

## Open items (client)
- Did they approve last week's Studio Host v1?
- Is WhatsApp the right way to book? The line doesn't say "form" because the website may not be live yet.
- The host is AI-made, re-using their own Gemini host's look.
