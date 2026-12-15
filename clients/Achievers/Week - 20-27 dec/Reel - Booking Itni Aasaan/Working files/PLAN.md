# Achievers Studio: "Booking itni aasaan", plan v1 (15 Dec 2026)

The owner said "go" on 2026-12-15. This reel is in the client's own format, as in [achievers-studio-host-reels](../../../_notes/achievers-studio-host-reels.md): their AI woman host in their set, speaking Hindi to camera, plain cuts, low music, no on-screen text, ending with "Dhanyawaad" and folded hands.

**Idea:** last week's reel answered "it's too expensive". This one answers "booking a studio sounds like a hassle", using the "How it works" steps from their website draft.

**Look:** the same host face and the same set as last week. The outfit changes to a black blazer over a black top with beige trousers, as in their own reel DgANIMKs0uU, so the feed doesn't repeat the maroon cardigan.

## Shots (about 23 s, 9:16)
| Time | Shot | She says | Omni |
|---|---|---|---|
| 0–3.5 s | A: wide, standing between the softboxes, arms open | "Podcast studio book karna mushkil lagta hai? Bilkul nahi!" | 4 s |
| 3.5–8 s | B: medium close-up, counting on her fingers | "Bas WhatsApp pe date, time aur package bataiye. Hum slot confirm kar denge." | 5 s |
| 8–11.5 s | C: cutaway of the boom mic, side table and "A" mugs, slow push-in (her voice continues) | "Aap aaiye, hum mic lagayenge, levels set karenge." | 4 s |
| 11.5–16 s | D: seated in the armchair at the boom mic | "Aur aap record karke apni files saath le jaiye." | 5 s |
| 16–23 s | E: wide, standing, points to the viewer, then folds her hands | "Achievers Studio, sirf nau sau ninyanve rupaye per hour se shuru. Aaj hi slot book kijiye. Dhanyawaad!" | 7 s |

## Claims (all from the website draft, `Week - 6-13 dec/Reel - Studio/Working files/source/website_draft.html`)
- "We come back to you on WhatsApp or email with confirmation": line 2. Their Instagram also says "DM for more information". The line says WhatsApp, not "form", because the website may not be live yet.
- "We seat you, fit the mics and set levels before your hour starts": line 3.
- "Record your episode and take the raw audio and video files with you": line 4. It says "files", not "video", because Silver includes raw audio only and the camera comes with Platinum.
- "From ₹999/hour": line 5.

## How it's made (same as Studio Host)
- **First frames:** gpt-image, using last week's host frame (`ref_prev_fA.png`) as the reference, with the new outfit.
- **Clips:** Omni 1.2 Frames, one per shot. She speaks each line herself, so her lips match.
- **One voice:** ElevenLabs speech-to-speech to Kanika (`sts.py`), keeping the timing.
- **Music:** music_628139 (already licensed) at 0.16.
- **Watermark:** the colour Prometrix P as an editor overlay.
- **Build:** `tl.py`.

## Cost and cap
- 5 first frames: about ₹7.50.
- Omni 25 s: about ₹175.
- **Total: about ₹183. Cap: ₹200.** Any retake beyond the cap needs the owner's OK.
- **Opening sample:** shots A–B, about ₹66 (2 images + Omni 9 s). Stop there for the owner's feedback.

## Open items (client)
- Did they approve last week's Studio Host v1?
- Is "WhatsApp" the right way to book? Is 98990 91521 the right number? The number is not shown on screen, as in their own reels.
- The host is AI-made, re-using their own Gemini host's look.
