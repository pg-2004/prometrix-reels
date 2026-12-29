---
name: tct-ek-daant-ki-kahani-reel
description: 7th TCT reel (week 3–10 Jan 2027), "Ek daant ki kahani": first TCT reel with no Dr. Tara and no mascots; 3D cutaway tooth, cavity grows by stages; CAST project 9397e61f; v1 26.93 s on 2026-12-29; how the staged Omni clips were made
metadata:
  type: project
---

# TCT "Ek daant ki kahani" (29 Dec 2026)

Folder `clients/TCT/Week - 3-10 jan/Reel - Ek Daant Ki Kahani/`. CAST project 9397e61f. v1 26.93 s, about ₹114.
The teammate asked (29 Dec) for **different ideas: no Dr. Tara, no Smiley, no Blinky** — the Tara-on-the-sofa tips format had been
used for three reels in a row. Four new-format ideas were offered: D1 this reel, D2 "toothbrush ki umar" (bristles splaying over
months), E1 "Inki aankhon se dekhiye" (one living-room frame, cataract / glaucoma / retina effects done in code), E2 "Sirf number
nahi" (eye-check equipment; needs TCT to confirm their machines or send footage). D2, E1, E2 are still unused.

## How it was made (reusable for any "something changes slowly" explainer)
- **Stage stills:** gpt-image made the clean cutaway tooth; each next stage was an edit of the previous one ("add / grow the brown
  decay… change nothing else"), so the tooth, light and framing stay put. Check alignment (bright-area bounding box) before Omni.
- **Stage clips:** Omni frames mode with first frame = stage N and last frame = stage N+1, camera locked: smooth growth, the clips
  join with no visible cut. Holding the last frame is invisible because nothing else moves.
- **Labels** with a pointer line that draws itself to a fixed point on the tooth (possible only because the camera is locked).
- **Dark background:** subtitles white with a shadow; the TCT logo and the colour Prometrix P each on a small white chip.
- **Narrator:** Vanishree (TCT's narrator) with eleven_v3 language_code "hi" on Devanagari Hinglish: word-perfect, 8/8 takes.
- **Clean ending:** the first frame of the first clip, cross-faded in, slow push-in drawn in code (no extra Omni cost).

## E1 "Inki aankhon se dekhiye" (made 29 Dec 2026)
Made from the unused E1 idea above. Notes: `Week - 3-10 jan/Reel - Inki Aankhon Se Dekhiye/Inki Aankhon Se Dekhiye - notes.md`.
- **One locked Omni shot + vision effects in code** works well and is cheap (₹77 for 33 s): first and last frame the same image, so
  one 10 s clip loops cleanly; cataract = blur + desaturate + yellow cast + milky haze + bloom round bright areas; glaucoma = a
  shrinking clear circle with dark, soft edges; diabetic retina = irregular dark patches + central blur. Small "Illustration" note
  on every effect tag (dark ink with a white outline, so it reads on both light wall and dark edges).
- **Voice: Dr. Neeraj's own cloned voice** (`KdfEN0xgjjcg8qq0f1dq`, v3, "hi", stability 0.5): 10/10 takes word for word. He speaks
  faster than Vanishree, so gaps were set from his word timings (0.6–0.8 s), not squeezed.
- **Long renders:** full-res per-frame blurs are slow and the session can close mid-render. Cache the source frames once as a numpy
  memmap and render in parallel parts, then concat (`build.py cache`, `build.py pic_par 8`): 992 frames in under 2 minutes.
