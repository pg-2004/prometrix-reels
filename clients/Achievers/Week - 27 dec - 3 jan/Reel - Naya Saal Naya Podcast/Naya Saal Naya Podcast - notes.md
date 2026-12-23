# v3: line A lisp fixed (22 Dec 2026)

The teammate heard a lisp on "Naya saal aa raha hai" in v2.

**File:** `Naya Saal Naya Podcast - full v3, Sia, line A lisp fixed (41.8s).mp4`. It is identical to v2 except line A. 1253 frames, −14.6 LUFS, true peak −1.2 dBTP. The v2 file was removed, since v3 replaces it. `Line A - before (v2, lisp) then after (v3).mp3` lets you compare the two.

**Cause:**
- In Omni's own audio, the "s" of "saal" is weak: 2 frames, hiss centred at 5.5 kHz.
- Speech-to-speech dropped it in every voice (Kanika, Sia and all the auditions).
- The take used in v2, sia_sA_1, was also the dullest of all: its only detected "s" was in "resolution", centred at 4.9 kHz.
- In v2's mix, `sibilance.py` found **no** "s" frame in line A at all.

**Fix:**
- Lift the hiss band of Omni's audio before speech-to-speech: `highshelf=f=4000:g=9` → `out/cA_bright.wav`.
- Then run Sia with the same settings: stability 0.3, style 0.5, noise removal on.
- 8 variants were measured (`out/vo/lisp/`). The take used, `sA_fix_2`, has all 5 "s" sounds of the original, including "saal" at 0.98–1.04 s, with the sharpest hiss at 8.5 kHz.
- It's the same timing, so the lips still match, and the words are exact.

**Checks:**
- The full v3 transcript is word for word, clarity 10/10.
- In the mix, line A now has a clear "s" at 0.56 s on the timeline, against none in v2.
- **Gemini can't hear a lisp:** it said "no lisp" for the v2 take too, so judge by ear and `sibilance.py`.
- The other six lines keep their "s" sounds; none were changed.

**Cost:** 10 speech-to-speech calls, logged at ₹0 (422). Nothing else.
**Rebuild:** `tl.py save v2` (vA is now the fixed take; the old one is kept as `vA_lisped`), then `cast_export.py … out/full_v3.mp4`.

---

# v2: energetic voice (22 Dec 2026)

The teammate asked to "change the voice, make it energetic".

**File:** `Naya Saal Naya Podcast - full v2, energetic voice Sia (41.8s).mp4`: the same picture, cuts and end card as v1, 1253 frames, −14.6 LUFS, true peak −1.2 dBTP.

**What changed:**
- **Voice:** **Sia – Excited & Enthusiastic Creator** (ElevenLabs library, `m8xuPUrPnV7Qel198nAA`) replaces Kanika.
  - It's still speech-to-speech over Omni's own lines, so her lips still match.
  - The settings are looser: stability 0.3 and style 0.5, against Kanika's 0.5 and 0.0.
- **Music:** 0.16 → 0.20.
- **Audition:** 7 voices on lines A and E. They're all in `Voice options (Sia, Saira, Anika, Anika HE, Riya, Shreya, Kanika).mp3`, in that order, line A then line E for each, with a 1.2 s gap between voices.
  - Sia had the brightest pitch, with among the widest pitch movement.
  - Saira (`vghiSqG5ezdhd8F3tKAD`) was a close second, lower-pitched.
  - Others tried: Anika `RABOvaPec1ymXz02oDQi`, Anika HE `UbB19hYD8fvYxwJAVTY5`, Riya Rao `xAmuYLyEOAjjvwszDZPp`, Shreya G `RwXLkVKnRloV1UPh3Ccx`, and Kanika at stability 0.3.
  - Swapping to any of these is only speech-to-speech plus an export (₹0 logged), and no new video.
- **Takes:** sia_sA_1, sB_1, sC_2, sD_1, sE_2, sF_2, sG_1. Rejected: sia_sG_2, which said "Ramprasth".
- **Checks:**
  - The whole v2 transcript is word for word, one voice, clarity 10/10.
  - Exactly 1253 frames.
- **Limit:** speech-to-speech keeps Omni's own pace and intonation. A voice swap gives a brighter, livelier voice, but not a faster or more excited performance. For more, the Omni clips would need re-shooting with a high-energy delivery: about ₹300 for all 7 shots, then speech-to-speech again.
- **Rebuild:** `tl.py save v2`, then `cast_export.py … out/full_v2.mp4`. v1 (Kanika) rebuilds with `tl.py save full`.
- **Cost:** ₹0 logged. 28 speech-to-speech calls (14 audition + 14 takes): the Prometrix cost report returns 422. The total is still ₹356.50 plus unlogged speech-to-speech.

---

# Achievers Studio: "Naya Saal, Naya Podcast", full v1 (22 Dec 2026)

**File:** `Naya Saal Naya Podcast - full v1 (41.8s).mp4`: 9:16, 1080×1920, 30 fps, **1253 frames (41.77 s)**, −14.6 LUFS, true peak −1.2 dBTP.
**Covers:** `cover.jpg` (9:16, shot B at 9.2 s) and `cover 3x4-safe.jpg` (the centre 3:4 the grid shows).
**Caption file:** `Achievers Studio - Naya Saal Naya Podcast.txt`, ready to sit beside the MP4 in the owner's `Videos\Achievers Studio\Week 27 Dec - 3 Jan\` folder as `Achievers Studio - Naya Saal Naya Podcast.mp4`.
**CAST project:** 0ad88670-778d-4332-8c05-696a845a6cf4.
**Post:** before 1 Jan.

Set in the **client's real studio room** (their photo, with the podcast gear added by AI). It's the same host face as their earlier host reels, in a royal-blue blazer. Their format is kept (Hindi to camera, low music, "Dhanyawaad" + namaste), plus the logo top-left, short transitions and an animated end card, as in Booking v2.

| Time | Shot | She says |
|---|---|---|
| 0–4.2 s | A: wide, arms open | "Naya saal aa raha hai! Is baar ka resolution kya hai?" |
| 3.9–9.9 s | B: medium close-up (0.3 s crossfade in) | "Agar aap apna podcast ya YouTube channel shuru karna chahte hain, toh yeh saal aapka hai." |
| 9.9–14.5 s | C: close-up, counting on her fingers (cut) | "Na mic khareedna, na lights lagani, na ghar ke shor ki tension." |
| 14.2–19.2 s | D: cutaway, push-in on the boom mic and chair, her voice over it (slide left) | "Achievers Studio mein set hamesha ready rehta hai. Lights, mics, sab tayyar." |
| 18.9–25.1 s | E: seated in the armchair at the mic (slide left) | "Silver, Gold aur Platinum: teen packages, sirf nau sau ninyanve rupaye per hour se shuru." |
| 25.1–29.4 s | F: medium, seated (cut) | "Recording ke baad apni files usi din saath le jaiye." |
| 29.4–37.3 s | G: wide, presenting the set, then namaste (cut) | "Naye saal ki pehli kahaani, hamare studio mein. Ramprastha, Ghaziabad. Aaj hi slot book kijiye. Dhanyawaad!" |
| 37.3–41.8 s | Animated end card (deep blue) | (music) Logo, "NAYA SAAL. NAYA PODCAST.", "PODCAST STUDIO ON RENT", WhatsApp/Call 98990 91521 \| 98992 71521, the address, a BOOK YOUR SLOT button, and "Some scenes made with AI" |

Overlays: the Achievers.Studio logo (top-left, 0–37.3 s) and the colour Prometrix P (bottom-right, the whole reel). Both are editor overlays and can be deleted in the Editor tab.

## Checks
- **Transcript (Gemini):** the whole export is word for word, one voice, clarity 10/10. Every clip and every Kanika take was also transcribed on its own.
- **Frames:** exactly 1253. The cuts land where `tl.py` says.
- **Contact sheet** (`Working files/qc/full_v1_sheet.jpg`, 20 frames): no stray text or sparkle, the face stays consistent, and the namaste lands at the end of G.
- **Claims:** everything is from the website draft and the client's WhatsApp (see `Working files/PLAN.md`). "Mics" is the studio's two boom mics. No "best", no offers.
- **Takes used:** sA_1, sB_2, sC_2, sD_2, sE_1, sF_2, sG_2.
- **Rejected:**
  - sD_1 sounded robotic;
  - the first cD clip's first syllable started at 0.00 s and sounded clipped, so it was retaken as cD2;
  - frame fF's face drifted, so it was remade as fF2 from a collage.
- **"mics":** Omni said "mics" for "mic" in both D takes. It's kept, because it's true and natural.

## How it was made
See `Working files/PLAN.md` and the sample section below.
- **Frames:**
  - fC from fB;
  - fD from the room plate fR;
  - fE and fG from fA;
  - fF2 from a collage of fE and fB's face.
- **Clips:** Omni 1.2 Frames: cC 5 s, cD2 6 s, cE 7 s, cF 5 s, cG 8 s. cD (6 s) was not used.
- **End card:** `endcard.py`, 135 frames. It starts on cG's 24 fps frame 188, the frame after the last one the timeline uses.
- **Rebuild:** `tl.py save full`, then `<CAST venv python> cast_export.py <project> <absolute path>/out/full_v1.mp4`.

## Cost: ₹356.50 in all (no cap)
| Item | Cost |
|---|---|
| 9 gpt-images | ₹13.50 |
| Omni, 49 s (including the cD retake) | ₹343 |
| Speech-to-speech, 14 calls (1074 characters) | logged at ₹0: the Prometrix cost report returns 422 (CAST-ISSUES 2026-12-12). Reconcile it by hand. |

## Instagram caption
```
Naya saal, naya podcast! 🎙️

Is saal apna podcast ya YouTube channel shuru karna hai? Na mic khareedna, na lights lagani, na ghar ke shor ki tension. Achievers Studio mein set hamesha ready rehta hai.

✅ Silver, Gold aur Platinum packages, ₹999/hour se shuru
✅ Professional lighting, mics aur AC studio
✅ Recording ke baad apni files usi din saath le jaiye

📍 C-183, Ground Floor, Main Road, Ramprastha Colony, Ghaziabad 201011
📞 WhatsApp / Call: 98990 91521 | 98992 71521

Naye saal ki pehli kahaani, hamare studio mein. Aaj hi slot book kijiye!

Some scenes in this video were made with AI.

#AchieversStudio #PodcastStudio #PodcastStudioOnRent #Ghaziabad #Ramprastha #GhaziabadCreators #NewYear2027 #StartAPodcast #YouTubeCreator #PodcastIndia #ContentCreatorIndia
```

## Open items (client)
- **AI host:** the host is AI-made and needs the client's OK.
- **Added gear:** do the added softboxes, boom mics and camera look like their real gear?
- **Prices:** are the prices from the website draft still current?
- **Owner's library:** this machine has no `C:\Users\Admin\Desktop\CLIENT\Videos`, so the owner copies the MP4 and the .txt there.

---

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
