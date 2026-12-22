<!-- Achievers Studio rejected the creative Cooker reel (2026-12-09); they want reels exactly like their own: one AI woman host in their set speaking Hindi to camera, no text -->

On 2026-12-09 the user said Achievers Studio didn't like the "Cooker Ki Seeti" reel ([achievers-studio-reel](../../../clients/Achievers/_notes/achievers-studio-reel.md)). The user called them non-creative and non-social-media. They want reels of the same type as the ones they post themselves on @achievers.studio, 20–25 s long.

**Why:** the client judges by their own format, not by ad craft. My usual style rules ([reel-craft-user-style](../../../playbook/reel-craft-user-style.md), [ad-script-craft](../../../playbook/ad-script-craft.md)) don't apply to this client's reels.

**How to apply:** copy their format exactly.
- One AI woman host (Gemini-made; ✦ watermark) in their set: a blue wall with prints, orange fluted panels, two white armchairs, a gold side table with "A" mugs, Godox softboxes, boom mics.
- She speaks Hindi straight to camera, cheerful and promotional.
- 4–5 static shots, wide → medium → close-up → wide, plus a mic/mug cutaway.
- Light upbeat music, low. No captions, logo, phone or price text.
- She ends with "Dhanyawaad" and folded hands.

**Their reels:** downloaded with headless Chrome. The tools are `source/grab.py` (logs the fbcdn .mp4 responses) and `source/fetch.py` (strips bytestart/byteend, downloads, joins video + audio). Files and Gemini breakdowns are in `CLIENT\Achievers\Week - 6-13 dec\Reel - Studio Host\Working files\source\client_reels\`.

**Plan v1:** `…\Reel - Studio Host\Working files\PLAN.md`.
- 22 s, 9:16, 5 shots.
- One voice via ElevenLabs STS (Kanika).
- ~₹170; the sample is shots 1–2 for ~₹70.
- **Status (2026-12-09):** sample v1, shots 1–2, delivered as `…\Reel - Studio Host\sample v1 - shots 1-2 (9.5s).mp4`.
  - Project 6519392b; ₹80 so far (2 gpt-images + Omni 5 s + 6 s; STS unbilled).
  - **FULL v1 delivered 2026-12-09:** `…\Reel - Studio Host\full v1 (23s).mp4` (690 frames, −14.8 LUFS), notes beside it.
    - ₹196.50 total (5 images, Omni 27 s).
    - Takes: sA_2, sB_1, sC_2, sD_1, sE_2.
    - Open: Omni said "sirf" instead of "only" in the price line (Sarvam confirmed it); a retake is ~₹42 if the user wants the exact word.
    - Omni's off-screen cutaway VO speaks slowly (the 3-word line filled 1.27–3.95 s of a 4 s clip).
  - Build: `Working files\tl.py` (up-audio/up-image/save/render; the SHOTS dict holds clip, voice, first 24 fps frame, and 30 fps frame count as a multiple of 5). Takes picked: sA_2, sB_1. Music: music_628139 at 0.16.

**Watermark (user rule, 2026-12-09):** no Gemini ✦ anywhere.
- Crop it out of the references and say "no watermark/sparkle" in the prompts.
- Put the Prometrix white "P" (`brand/prometrix_P_watermark_white.png`, CAST asset img4) on as an **editor overlay**, so the user can delete it without remaking the video.
- Placement: full reel, x 0.885, y 0.918, w 0.075, opacity 0.8.
- It's faint over the white armchairs.

**Second host reel, "Booking itni aasaan" (2026-12-15).** The owner said "go" on a booking-steps angle (the website's "How it works"). Files are in `clients/Achievers/Week - 20-27 dec/Reel - Booking Itni Aasaan/`; project 5cbf56ec. Opening sample v1 (shots A–B, 8.3 s) delivered; the owner said go, and **full v1 was delivered the same day**: `full v1 (22.7s).mp4`, 680 frames, −14.3 LUFS, about ₹189.50 (5 images + Omni 26 s; speech-to-speech unbilled). Takes: sA_1, sB_1, sC_1, sD_1, sE_2.
- **New outfit, same host:** gpt-image with last week's fA as the only reference, and the prompt "change only her clothes". This kept the face and set exactly and swapped in their black-blazer look. It's cheap variety for a feed that repeats one host.
- Omni gave both lines word for word on the first try, with natural pace. Ask for "at a natural pace" and give the clip about 1 s of slack (a 13-word line fit a 6 s clip with speech at 0.48–4.96 s).
- The line says "WhatsApp" rather than "form", because their website may not be live yet.
- The New Year idea "Naye saal, naya podcast" is held for the owner to bring up next week.
- The cutaway was new (boom mic + a plain collar-mic transmitter on the side table, which fits the Gold package's Hollyland mics) so the feed doesn't repeat last week's mugs shot. Saying "no writing of any kind anywhere" kept the props blank.
- Omni's off-screen voice in a cutaway was at a normal pace this time (a 7-word line filled 0–3.85 s of a 4 s clip) after asking for "a natural, lively pace".
- **v2 (same day, owner's request):** the brand logo top-left, 0.3 s transitions (crossfade, slide left, slide left, crossfade) and an animated 3.5 s end card. `full v2 - logo, transitions, end card (26s).mp4`, ₹0 extra. v1 (the client's own plain style) is kept. Method: [animated-end-card-clip](../../../playbook/animated-end-card-clip.md).

**Third host reel, "Naya Saal, Naya Podcast" (2026-12-22, teammate, no cap).** Files are in `clients/Achievers/Week - 27 dec - 3 jan/Reel - Naya Saal Naya Podcast/`; project 0ad88670. Opening sample v1 (shots A–B, 9.9 s, 296 frames) delivered; ₹88.50 so far.
- **The client sent a photo of their real studio room** (`Working files/source/real_room.png`). It shows:
  - a beige stone-texture wall, white fluted panels and a gold-and-blue deer art print;
  - two black velvet shell chairs and grey-marble nesting tables on gold legs;
  - a blue acoustic panel on the right and a door on the left.

  It had no gear in it. **Use this room from now on, not the old AI set** (blue wall, orange panels, white armchairs).
- **Real room + gear:** gpt-image with the real photo as the reference, "keep the room exactly… add two octagonal softboxes, boom mics in front of each chair, a camera on a tripod, collar mics on the table". It kept the room very well, in vertical format (`fR.png`, CAST asset fR). Reuse fR as the plate for later reels.
- **Putting the host into the room:** CAST's image endpoint takes **one** reference, so give it a **collage**: room plate left, host head-to-waist right, "the woman from the right panel standing in the room from the left panel; ignore the background behind her". The face came out the same on the first try.
- **Contact details, confirmed by the client on WhatsApp, 18 Dec:**
  - phone/WhatsApp 98990 91521 and 98992 71521;
  - address: C-183, Ground Floor, Main Road, Ramprastha Colony, Ghaziabad 201011.
- Two `studio.py clip` runs in parallel overwrote each other's `state.json`, and one clip id was lost and put back by hand. `save()` now merges with the file on disk.
- **Full v1 delivered the same day:** `Naya Saal Naya Podcast - full v1 (41.8s).mp4`.
  - 1253 frames, −14.6 LUFS, ₹356.50 in all (9 images, Omni 49 s).
  - 7 shots plus a 4.5 s end card with both numbers, the address and "Some scenes made with AI".
  - Takes: sA_1, sB_2, sC_2, sD_2, sE_1, sF_2, sG_2.
  - The caption file `Achievers Studio - Naya Saal Naya Podcast.txt` is in the reel folder, for the owner's Videos library.
  - Omni says "mics" for "mic" in a list (kept).
  - G's speech starts at 0.10 s, so use a hard cut into it, not a crossfade.
  - Reusable for the next reel: the room plate `fR` (empty room with gear) and `fA` (host, royal-blue blazer) in project 0ad88670.
- **v2, energetic voice (same day):** the teammate asked "change the voice, make it energetic".
  - Sia (`m8xuPUrPnV7Qel198nAA`) by speech-to-speech at stability 0.3 / style 0.5; music up to 0.20.
  - 7 voices were auditioned (file in the reel folder). Gemini rated every one 7–8 for energy, so it couldn't pick; pitch spread and brightness (`Working files/pitch_stats.py`) separated them.
  - Speech-to-speech can't add energy beyond Omni's own delivery. For a bigger jump, re-shoot Omni with "high-energy, excited" acting.
  - ElevenLabs allows 5 requests at a time on this account (429 `concurrent_limit_exceeded`), so run at most 5 speech-to-speech jobs in parallel.
- **v3 (same day):** the teammate heard a lisp on "Naya saal" in v2. Speech-to-speech had dropped the weak "s" of "saal" from Omni's audio. The fix was to brighten the source (high shelf +9 dB from 4 kHz) and re-run speech-to-speech; take `sA_fix_2` was used. `full v3` replaces v2. Method in [omni-prompting-lessons](../../../playbook/omni-prompting-lessons.md).
