# Achievers Studio: "Naya Saal, Naya Podcast", opening sample v1 (22 Dec 2026)

**File:** `sample v1 - shots A-B (9.9s).mp4`: 9:16, 1080×1920, 30 fps, 296 frames (9.87 s), −14.9 LUFS, true peak −2.7 dBTP.
**Room image:** `Real room + podcast gear added (AI).png`. This is the client's real room photo, with softboxes, boom mics, a camera on a tripod and collar mics added by gpt-image.
**CAST project:** 0ad88670-778d-4332-8c05-696a845a6cf4 (Reel Lab, "Achievers Studio - Naya Saal Naya Podcast (9:16)").
**Plan:** `Working files/PLAN.md` (7 shots plus an end card, about 40–43 s).

**New:** the reel is set in the **client's real studio room**, from the photo they sent on 22 Dec, not the old AI set (blue wall, orange panels). The host has the same face as their earlier host reels, now in a royal-blue blazer with ivory.

| Time | Shot | She says |
|---|---|---|
| 0–4.2 s | A: wide, standing in front of the marble tables, arms open | "Naya saal aa raha hai! Is baar ka resolution kya hai?" |
| 3.9–9.9 s | B: medium close-up, hand on her chest, then pointing to the viewer (0.3 s crossfade in) | "Agar aap apna podcast ya YouTube channel shuru karna chahte hain, toh yeh saal aapka hai." |

Overlays: the Achievers.Studio logo top-left and the colour Prometrix P bottom-right. Both are editor overlays, so either can be deleted in the Editor tab.

## Checks
- **Transcribed (Gemini):** the Omni clips, the Kanika takes and the export are all word for word, one voice, clarity 10/10.
- **Frames:** exactly 296.
- **Contact sheet** (`Working files/qc/sample_v1_sheet.jpg`): no stray text, logo or sparkle, and the face stays consistent.
- **Takes used:** sA_1 and sB_2. Rejected: sA_2, which was flatter, and sB_1, which sounded slightly synthetic.

## How it was made
1. **Room plate `fR`:** gpt-image from the client's photo (`source/real_room.png`), vertical, with the gear added and the room kept as it is.
2. **Frame `fA`:** gpt-image from a **collage** reference, `source/collage_A.png`: the room plate on the left, the old host's head and waist on the right. CAST's image endpoint takes one reference, and a collage carries both the room and the face. `fB` was made from `fA`.
3. **Clips:** Omni 1.2 Frames, cA 5 s and cB 7 s. She speaks each line herself.
4. **Voice:** ElevenLabs speech-to-speech to Kanika (`sts.py`, run with CAST's venv Python).
5. **Music:** music_628139 at 0.16. It's the same licensed Pixabay bed as the earlier Achievers reels, copied from project 5cbf56ec read-only.
6. **Build:** `tl.py save sample`, then `<CAST venv python> cast_export.py <project> <absolute path>/out/sample_v1.mp4`. CAST's own Export fails on this machine's ffmpeg 9.

## Cost so far: ₹88.50 (no cap)
| Item | Cost |
|---|---|
| 3 gpt-images | ₹4.50 |
| Omni, 12 s | ₹84 |
| Speech-to-speech, 4 calls (288 characters) | logged at ₹0: the Prometrix cost report returns 422 (CAST-ISSUES 2026-12-12) |

**Remaining for the full reel (C–G):** 5 frames (about ₹7.50) and about 30 s of Omni (about ₹210). The full reel comes to **about ₹306**.

## Open items (client)
- Do the added softboxes, boom mics and camera look like their real gear? The room photo had none.
- The host is AI-made. Their OK is needed, as on the earlier host reels.
- The end card will show 98990 91521 / 98992 71521 (WhatsApp on both) and C-183, Ground Floor, Main Road, Ramprastha Colony, Ghaziabad 201011, as the client sent on 18 Dec.
