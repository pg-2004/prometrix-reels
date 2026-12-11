<!-- Konkan GreenCo Andaaz E-Metro reel, started 2026-12-03: 'Poora din chalega?' one-day-on-one-charge plan; folder, sources, spec facts, open items -->

On 2026-12-03 the user asked for a 40–45 s reel on the Andaaz E-Metro. It's an L5 passenger electric 3-wheeler (driver + 3) that Konkan GreenCo sells as the authorised Andaaz dealer in Goa. Plan v1 is in `C:\Users\Admin\Desktop\CLIENT\Konkan\Week - 6-13 dec\Working files\PLAN.md`. The folder was moved there after delivery. The user said "go" the same day.

**Sources:**
- `konkangreenco.in/andaaz`. Brand colours from the site's `:root`: navy #0e2a47, teal #0f9e8e, lime #c9f24d. The phone is +91 77092 63457; the head office is Geras Imperium Premio, Panelim.
- The spec sheet (screenshots the user sent from the site's modal; "as per the Andaaz brochure"):
  - Range 180+ km @ GVW, 50 km/h forward (19 km/h reverse), 0–20 km/h in 15 s.
  - Motor: SRM, 48 V, 4 kW rated (8 kW peak).
  - Gradeability 17°.
  - Battery: 51.2 V 232 Ah LFP, 11.73 kWh; charging takes 5–6 h on a 48 V / 50 A off-board charger.
  - Warranty 3 years / 1 lakh km; hydraulic brakes; ground clearance 160 mm.
  - White body with a blue canopy.
- `Working files\brand\`: `emetro_cutout.png` (site cut-out, 691×461 RGBA) and `konkan_full_logo.png` (1773×512).
- The site's "6% / ₹999 EMI as low as" applies to the whole Andaaz range and isn't confirmed for the E-Metro, so it isn't used.
- Web search found no official Andaaz page for the E-Metro.

**Open items:** high-res brochure images; whether test drives are offered; the finance offer; client OK for AI people; illustrative day km.

See [konkan-one-plug-reel](../../../clients/Konkan/_notes/konkan-one-plug-reel.md), [video-director-method](../../../playbook/video-director-method.md).

**Opening sample v1 (2026-12-03, 15.6 s, ₹99.24):** Reel Lab project `8f0621cb-f4fc-462b-9292-86f11cace189`.
- **First frames:** gpt-image from `brand/emetro_ref_2x3.png` (the cut-out on a 2:3 white canvas) kept the vehicle faithful. Later frames used `fH` as the reference so the driver stays the same.
- **Clips (Omni Frames):** cH hook (friend says "Electric? Poora din chalega yeh?" at 1.7–3.9 s; the reel starts it at 0.8 s), cM market, cC hill. All first takes.
- **Fixes:** cM drew a yellow sticker with gibberish characters on the side panel, which `pic.clean_sticker` fills from the panel above and below. The cC slope looks gentle.
- **Voice:** ElevenLabs v3, Hindi in Devanagari. All four auditioned voices (Jeevan, Bunty, Ishan, Sarah) were word-perfect; Bunty `nwj0s2LU9bDWRKND5yzA` was picked for energy.
- **Scripts:** `pic.py` (title card with the cut-out, 180 count-up, km card, wipes), `bed.py`, `tl.py`, `vo.py`, `check.py`, `describe.py`, `studio.py`.
- **Export:** −14.1 LUFS, 467 frames.

**Full v1 delivered on 2026-12-03:** now at `CLIENT\Konkan\Week - 6-13 dec\Andaaz E-Metro reel.mp4`, with a cover jpg and a notes file.
- That mp4 is the user's own re-export of 2026-12-05.
- Its one change from out/full_v4 is the title card's range fine print. It is much bigger and reads: "Range as per the Andaaz brochure, at full load. Real-world range varies."
- Make fine print that readable from now on.
- **Timing:** 45.0 s, −14.1 LUFS, 1349 frames (the known 1-frame trim bug).
- **Cost:** ₹226.16 in total (Omni 30 s ₹210, 7 images ₹10.50, voice ₹5.66). Prometrix returned 502 on 6 eleven_v3 reports, about ₹1.60 unbilled.
- **Clips (all first takes):**
  - cB, afternoon: Omni invented shop signs in pseudo-Kannada. `pic.dof` blurs the background above the canopy line and to the right of the windscreen.
  - cE, dusk.
  - cN, night plug-in: Omni put its own camera cut in at about 1.9 s, which reads as an edit.
  - cF, callback.
- **Cards** (`pic.py`):
  - title: count-up to 180+;
  - spec: one fact at a time — 50 km/h, 3 years / 1 lakh km, easy finance;
  - end card: light, with the logo big. The call button is a pill baked into the picture, because CAST's text background box drew dotted edges; the number stays editable.
- **Fine print** (CAST texts, added after Gemini flagged the claims): the range is "as per the brochure, at full load"; warranty and finance are "subject to terms". The km card says "illustrative".
- **Open:** AI people OK, real day km, the finance offer, test drives, high-res brochure images, the generic look of the charger.

**Superseded 2026-12-08:** the client sells the E-Metro to businesses (restaurants, hotels), not as a passenger auto, so the user wants it remade for commercial use. See [konkan-emetro-restaurant-reel](../../../clients/Konkan/_notes/konkan-emetro-restaurant-reel.md).
