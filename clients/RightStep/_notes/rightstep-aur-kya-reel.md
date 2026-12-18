<!-- RightStep "Doctor, engineer, CA… aur kya?" reel (2026-12-15, Week 20-27 dec): delivered as a PRESENTER reel (same AI presenter as the Psychometric reel), 24.9 s, ₹207.54; the paper/desk version was dropped by the owner; project 02188b66 -->

**Brief (2026-12-15):** the owner asked what to make for RightStep next week. After reviewing the Psychometric presenter reel (no subtitles, so it's silent for muted viewers; a slow open; one static shot), they picked idea 2: "Doctor, engineer, CA… aur kya?", about 20 s. Plan approved with "go"; cap ₹120.

**Reel folder:** `clients/RightStep/Week - 20-27 dec/Reel - Aur Kya/`. The plan is in `Working files/PLAN.md`; status and cost are in the reel's NOTES files.

**Method (reusable):**
- **Matching stills:** gpt-image makes an empty desk and page (`fB`). Then an edit of that same image adds the hand (`fA`), and fB's pixels are pasted back outside the hand by a difference mask (`plates.py`). Both are cropped to 9:16 before going to Omni, so the framing is exact. Omni Frames fA → fB kept a 0 px shift on every frame.
- **Handwriting:** Windows' `Inkfree.ttf` in ballpoint blue, multiplied into the paper and sitting on the ruled lines that `plates.py` detects (`page.json`). It is hidden under the hand frame by frame (`pic.py occlusion`): a "core" of pixels much more saturated or much darker than the clip's own empty last frame, grown through any clear difference connected to it. Shadows don't hide the ink.
- **Sarvam priya rushes a written list:** "Doctor, Engineer, CA" came out in 1.6 s even with commas. Record each word as its own call ("Doctor…", "Engineer…") and place them with gaps. ElevenLabs v3 pauses by itself, but slower.
- **Muted viewers:** the hook builds in the bottom band word by word as it's spoken, with one text item per step at one size (em 0.07), so the line never wraps or jumps.
- RightStep's "Global Career Library" (rightstep.edumilestones.com/global-career-library/) is an AI search over `backend.php`, not a list. There are no names to quote from it.

**Open (paper version, now dropped):** the client would have checked the example job titles; the AI hand needed "Some scenes made with AI".

See [rightstep-ten-years-reel](rightstep-ten-years-reel.md) (same desk look), [rightstep-psychometric-presenter-reel](rightstep-psychometric-presenter-reel.md).

**2026-12-15, owner's decision: no paper. "Last time a girl was talking and explaining, so this time also same."** For RightStep, the owner wants the **presenter format** (the Psychometric reel's woman, galaxy backdrop, logo top right), not desk or hands-only. The paper sample (₹46.54) was dropped. Plan v2 was approved with a new cap of ₹250 and subtitles on.

**Delivered (full v1):** `RightStep - Aur Kya presenter v1 (24.9s).mp4` plus a watermark version, covers and `Aur Kya - notes.md`. 746 frames, −14.9 LUFS. ₹207.54 in total (Omni 8 + 8 + 7 s = ₹161).
- **Same presenter and voice:** pA from the Psychometric still `fA`, then pB from pA's last frame and pC from pB's last frame. Median pitch 239 / 244 / 254 Hz.
- **Numbers:** Omni said "bees / ek sau saath / teen hazaar" correctly the first time, with the prompt giving each number in Hindi words.
- **Editing:** the framing changes on every cut (1.25× hook, 1.12× turn, 1.0 numbers, 1.12× CTA). The subtitles move lower (y 0.945) in the 1.25× shot, where her clasped hands reach y≈0.85–0.91. See [presenter-reel-edit](../../../playbook/presenter-reel-edit.md).
- **Open:** the client approves the AI presenter (still open from the Psychometric reel) and the wording.
