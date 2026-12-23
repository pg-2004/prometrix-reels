# Achievers Studio: "Naya Saal, Naya Podcast", plan v1 (22 Dec 2026)

The teammate chose this idea on 2026-12-22, with **no spending cap** (exact costs are still reported).
Post before 1 Jan: it's for the week of 27 Dec–3 Jan.

**Idea:** a New Year resolution. "Start your podcast or YouTube channel this year; our studio is ready, so you don't have to buy mics or lights."
It keeps the client's own format: their AI woman host speaking Hindi to camera, plain cuts, low music, ending with "Dhanyawaad" and namaste.
As in the Booking v2, it adds the logo top-left and an animated end card.

**New: the real room.** The client sent a photo of the actual studio (`source/real_room.png`). It shows:
- a beige stone-texture wall, white fluted panels and a framed blue-and-gold art print;
- two black velvet shell chairs and grey marble nesting tables on gold legs, with a flower pot;
- a blue acoustic panel on the right and a door on the left.

The photo has no gear in it. The teammate asked to **add everything needed for a podcast**. Everything added is equipment the website says the studio has:
- two Godox octagonal softboxes on stands;
- boom-arm microphones at both chairs;
- a camera on a tripod;
- small clip-on collar mics.

The plastic wrap still on the chair legs is left out. From this reel on, the old AI set (blue wall, orange panels, white armchairs) is dropped.

**Host:** the same face as the earlier host reels (`source/host_ref_booking_fA.png`), with a new outfit: a royal-blue blazer over an ivory top and ivory trousers. The blue is the brand blue, and it stands out on the beige wall.

## Shots (about 41 s of Omni + a 3.5 s end card, trimmed to about 40–43 s)
| # | Shot | She says | Omni |
|---|---|---|---|
| A | Wide, standing between the two chairs, arms open | "Naya saal aa raha hai! Is baar ka resolution kya hai?" | 5 s |
| B | Medium close-up, warm, one hand on her chest | "Agar aap apna podcast ya YouTube channel shuru karna chahte hain, toh yeh saal aapka hai." | 7 s |
| C | Close-up, counting on her fingers | "Na mic khareedna, na lights lagani, na ghar ke shor ki tension." | 5 s |
| D | Cutaway: a softbox, a boom mic and a chair, slow push-in (her voice continues) | "Achievers Studio mein set hamesha ready rehta hai. Lights, mic, sab tayyar." | 5 s |
| E | Seated in a chair at the boom mic | "Silver, Gold aur Platinum: teen packages, sirf nau sau ninyanve rupaye per hour se shuru." | 7 s |
| F | Medium, seated, small open-hand gesture | "Recording ke baad apni files usi din saath le jaiye." | 5 s |
| G | Wide, standing, namaste | "Ramprastha, Ghaziabad. Naye saal ki pehli kahaani, hamare studio mein. Aaj hi slot book kijiye. Dhanyawaad!" | 8 s |
| End | Animated end card (deep blue): the logo, "NAYA SAAL. NAYA PODCAST.", the WhatsApp numbers, the address, and a BOOK YOUR SLOT button | (music only) | local |

## Claims (website draft `Week - 6-13 dec/Reel - Studio/Working files/source/website_draft.html`, plus the client's WhatsApp of 18 Dec)
| Line | Source |
|---|---|
| C: no mics to buy, no lights to set up, no noise at home | "professional lighting, broadcast-grade microphones"; "a clean, quiet room" |
| D: the set is always ready | "The set stays permanently built, so there is no rigging time" |
| E: Silver, Gold, Platinum, from ₹999/hour | the packages section |
| F: take your files the same day | FAQ: "Raw audio and, with Platinum, raw video are handed over at the end of your slot" |
| G, end card: address | C-183, Ground Floor, Main Road, Ramprastha Colony, Ghaziabad 201011 |
| End card: phone | 98990 91521 / 98992 71521 (WhatsApp on the same numbers) |

There is no "best", no guarantee and no fake offer. "Some scenes in this video were made with AI." goes in the caption.

## How it's made
- **Room plate:** gpt-image from the real photo (vertical 9:16), with the gear added and the room kept exactly.
- **Host frames:** gpt-image from a collage (room plate + host face) for A. B, C and E–G come from A, and D from the room plate.
- **Clips:** Omni 1.2 Frames, one per shot. She speaks each line herself, so her lips match.
- **One voice:** ElevenLabs speech-to-speech to Kanika (`sts.py`), 2 takes per line, transcribed.
- **Music:** the licensed Pixabay bed music_628139 at 0.16.
- **Overlays:** the Achievers.Studio logo top-left, and the colour Prometrix P as an editor overlay.
- **Build:** `tl.py`, then `cast_export.py` (this machine's ffmpeg 9 fails CAST's own export).

## Cost (no cap)
| Item | Cost |
|---|---|
| About 8 images | about ₹12 |
| Omni, 41 s | about ₹287 |
| Speech-to-speech | a few rupees, not recorded by Prometrix (CAST-ISSUES 2026-12-12) |
| **Total** | **about ₹300** |
| Opening sample: shots A–B (room plate + 2 frames + Omni 11 s) | about ₹82 |

## Open items (client)
- Do the added softboxes, boom mics and camera look like their real gear? The photo shows none.
- The host is AI-made, re-using their earlier host's look.
- Which number to show first? Both are on the end card.
