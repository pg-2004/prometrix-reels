<!-- Editing a one-presenter Omni reel (chained Frames clips): change the framing on every cut, move subtitles with the framing, build the picture locally and keep texts in CAST; ffmpeg end-of-clip frame loss. RightStep 2026-12-15 -->

Learned on RightStep "aur kya?" (2026-12-15, [rightstep-aur-kya-reel](../clients/RightStep/_notes/rightstep-aur-kya-reel.md)), a 25 s reel made from three chained Omni clips of one presenter.

**Change the framing on every cut.** Chained Frames clips start on the last frame of the clip before, but you always trim the silences at each end, so there is a small jump at each cut.
- A punch-in that changes at each cut makes the jump read as an edit: 1.25× for the hook, 1.12×, 1.0, 1.12×.
- Crop from 720×1280, anchored about 12% from the top so her head stays in, then scale to 1080×1920.
- 1.25× is the most a 720p Omni clip takes before it goes soft.
- A tight hook also fixes the "same wide shot for 40 s" problem of a single-presenter reel.

**Subtitles move with the framing.** In a punch-in her clasped hands drop to y≈0.85–0.91, right where the bottom-band subtitles sit (0.885). Put that shot's subtitles at y≈0.945, and check every framing on a contact sheet.

**Build the picture locally, keep the words in CAST.**
- Render shots, punch-ins and the animated end card into one 30 fps clip with her voice (`pic2.py`). Upload it with `/clips/upload`, then add subtitles, numbers and logo as CAST text and overlay items. The owner can still edit every word in the editor.
- This also sidesteps the Omni 24 fps trim bug ([reel-export-trim-bug](reel-export-trim-bug.md)): the uploaded clip is 30 fps, trimmed at N/30 + 0.001.
- **ffmpeg loses the last frame at a clip's end.** `trim` → `fps=30` drops the final output frame when the shot runs to within a frame of the source's end. Put `tpad=stop_mode=clone:stop_duration=0.3` before the scale/fps. Without it the body came out 655 frames instead of 656 and the end-card frame grab failed.

**Numbers spoken by Omni:** write them in the line as Hindi words ("bees", "ek sau saath", "teen hazaar"), and add a sentence saying they are said in Hindi words with the value in brackets. All three came out right first time. Show the figure itself on screen (bold serif, em 0.15, label under it at 0.07).

See [animated-end-card-clip](animated-end-card-clip.md), [reel-craft-user-style](reel-craft-user-style.md), [omni-prompting-lessons](omni-prompting-lessons.md).

## A presenter reel from one client photo (Axiona Consulting, 2026-12-19)
When a client sends a person's photo for a reel, that person **presents the whole reel** (the user's correction: "she is the command of the video").
- **Start every clip from the original photo**, not from the last frame of the clip before. Chaining drifts the face, and a real person's likeness matters more than continuity. The framing change at each cut hides the pose reset.
- **Voice:** Omni speaks the line with the lip movement, then speech-to-speech (`sts.py`) converts it into one voice, keeping the timing. Measured in the export, the offset was 0 ms on all five clips. For a real person the final must be **their own clone**: until then, use a marked stand-in and don't post it.
- **Hands vs text:** tight framing (1.22×) pushes waist-level gestures into the bottom text band. Use wide while they gesture and tight when they nod. For a long list (six services), ease them into a **framed portrait inset** (70 %, under the logo) and put the list in the clean band below.
- **Sound:** a drum hit on a word's first syllable masks it. Place hits about 0.16 s before the word.
- **Animation:** CAST text can't animate (CAST-ISSUES, 11 Dec entry). When the user asks for animation and transitions, bake the text and logo into the picture: `fx.py` in the reel's Working files has rise, glow, numeral pop with a rule, caps reveal, light sweep, a button pop with sheen, and gold-edged diagonal wipes. The cost: the words can't be edited in the CAST editor.
- Render speed: frame-by-frame PIL at 1080×1920 takes about 0.7 s per frame (about 15 min for 42 s). Check stills first, and run full renders in the background.
