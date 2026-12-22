<!-- RightStep "Marks ne stream chuni… ya tumne?" presenter reel (2026-12-22, Week 27 Dec – 3 Jan): 43.9 s, ₹308, project 4d04f911; 5 chained Omni clips, all words right first time -->

**Brief (2026-12-22):** the teammate asked for a RightStep reel idea. I picked marks versus fit (not done before; Class 10 boards are coming), in the owner's presenter format. The teammate asked for about 40 s, said "no cap", and wanted a 10 s sample first. Then "go ahead make the full 40 sec".

**Reel folder:** `clients/RightStep/Week - 27 dec - 3 jan/Reel - Marks Ya Tum/`. The plan, prompts and scripts are in `Working files/`; the caption, timings and checks are in `Marks Ya Tum - notes.md`.

**Delivered:** full v1, 43.9 s, 1318 frames, −14.1 LUFS, plus a watermark version and covers. ₹308 (Omni 10 + 8 + 10 + 8 + 8 s at ₹7/s).

**What worked (reusable):**
- **Chaining five Omni clips** from `presenter_fA` → the last frame of each clip (`chain.sh`) kept the same face and voice across 44 s. Every clip ended with her hands clasped at the waist ("still" in the last timed beat), so the cuts line up.
- **Every word was right on the first take**, in all 5 clips: "pachaanve percent" written in Hindi words, "eighth, ninth, tenth" asked for as English words, "bees" and "teen hazaar" written in Hindi words.
- **Cuts in her pauses** (silencedetect, −35 dB / 0.18 s) with a framing change on every cut: 1.25 / 1.12 / 1.0 / 1.12 / 1.0 / 1.25 / 1.12.
- **Splitting a long line by word:** a 60 ms dip from silencedetect at −30 dB, checked by running Sarvam on cut-outs of increasing length ("kaunsa career path" ends at 7.9 s).
- **Subtitle width:** at em 0.068, about 26 characters is the safe limit for one line; "Ye line har ghar mein sunte hain." (33) only just fits. Break longer lines by hand. A cover title at 92 px bold for 22 characters nearly touched the edges; 82 px fits.
- **Wording kept honest:** the site says the 8th–10th assessment "will help you to find out most suitable career path and subjects", so she says "samajhne mein madad karta hai", not "batata hai".
- **CAST shows no per-clip cost** in `/studio`. The cost is worked out as ₹7/s, which matches Aur Kya's billed ₹56 per 8 s.

**Open:** the client approves the AI presenter and the wording. The teammate sends the final file to the owner for `Videos\RightStep\Week 27 Dec - 3 Jan\`.

See [rightstep-aur-kya-reel](rightstep-aur-kya-reel.md), [rightstep-psychometric-presenter-reel](rightstep-psychometric-presenter-reel.md).
