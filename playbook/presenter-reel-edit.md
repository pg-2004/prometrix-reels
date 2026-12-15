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
