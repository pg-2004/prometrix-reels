<!-- RightStep "Doctor, engineer, CA… aur kya?" reel (started 2026-12-15, Week 20-27 dec): hands-only desk, the site's 20/160+/3000+ numbers; project 02188b66; method (handwriting composited under the hand), voice notes -->

**Brief (2026-12-15):** the owner asked what to make for RightStep next week. After reviewing the Psychometric presenter reel (no subtitles, so it's silent for muted viewers; a slow open; one static shot), they picked idea 2: "Doctor, engineer, CA… aur kya?", about 20 s. Plan approved with "go"; cap ₹120.

**Reel folder:** `clients/RightStep/Week - 20-27 dec/Reel - Aur Kya/`. The plan is in `Working files/PLAN.md`; status and cost are in the reel's NOTES files.

**Method (reusable):**
- **Matching stills:** gpt-image makes an empty desk and page (`fB`). Then an edit of that same image adds the hand (`fA`), and fB's pixels are pasted back outside the hand by a difference mask (`plates.py`). Both are cropped to 9:16 before going to Omni, so the framing is exact. Omni Frames fA → fB kept a 0 px shift on every frame.
- **Handwriting:** Windows' `Inkfree.ttf` in ballpoint blue, multiplied into the paper and sitting on the ruled lines that `plates.py` detects (`page.json`). It is hidden under the hand frame by frame (`pic.py occlusion`): a "core" of pixels much more saturated or much darker than the clip's own empty last frame, grown through any clear difference connected to it. Shadows don't hide the ink.
- **Sarvam priya rushes a written list:** "Doctor, Engineer, CA" came out in 1.6 s even with commas. Record each word as its own call ("Doctor…", "Engineer…") and place them with gaps. ElevenLabs v3 pauses by itself, but slower.
- **Muted viewers:** the hook builds in the bottom band word by word as it's spoken, with one text item per step at one size (em 0.07), so the line never wraps or jumps.
- RightStep's "Global Career Library" (rightstep.edumilestones.com/global-career-library/) is an AI search over `backend.php`, not a list. There are no names to quote from it.

**Open:** the client checks the example job titles and the Hinglish wording. The AI hand needs "Some scenes made with AI" on the end card.

See [rightstep-ten-years-reel](rightstep-ten-years-reel.md) (same desk look), [rightstep-psychometric-presenter-reel](rightstep-psychometric-presenter-reel.md).
