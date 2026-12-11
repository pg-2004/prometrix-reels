<!-- Jaladhaara 'Expert app — Download & Register' how-to reel (2026-11-30): 26 real screenshots animated in an HTML phone stage, Nivaan v3 voice, project id, screen order, open items -->

Made 2026-11-30 from 26 phone screenshots the user supplied (720×1600, named 1–26, in `Downloads\WhatsApp Unknown 2026-11-30 at 12.15.52 PM (2)\…`). The user asked for: 9:16, 30–60 s, the download from Play Store plus registration, the VIDYA-style voice, animation and transitions.

- Project `197ef676-f593-4cf4-8bd5-ad94af5bf337`, 57.9 s, 1738 frames, −14.1 LUFS.
- Cost ₹11.32 (22 voice takes); everything else was free.
- Files in `CLIENT\Jaladhara\Week - 29 nov - 5 dec\Reel - Expert App, Download & Register\`: mp4, cover, notes with caption and open items.
- Scripts in `scratchpad/jalaexp/`:
  - `timeline.py`: the single timing table; it writes `stage/data.js` and feeds `bed.py`;
  - `stage/jala.html`;
  - `render.py`;
  - `vo.py`;
  - `tl.py`.

**Method** (reusable for any app how-to from screenshots):
- **Phone stage:** each screenshot is a group of three clipped strips (status bar, content, nav bar), so scrolls move only the content.
- **Scroll offsets:** found by row matching between consecutive shots (scale 180×400, ignore the top 56 px and bottom 40 px; a diff under ~3 means the same page).
- **Clipping:** clip each content strip to its own page rows, or the next shot's status bar shows mid-scroll.
- **Transitions:** launch grows from the tapped point, solid, with rounded corners; nav slides in from the right; fill crossfades.
- **Overlays:** taps and rings use screenshot pixel coordinates; a ring shows only when its screen is settled on top.
- **Top band:** step title, label and a 5-dot progress bar that mirrors the app's wizard.
- **Subtitles:** Roman Hinglish in Instrument Serif.
- **Voice:** Nivaan v3 (see [vidya-explainer-video](../../../clients/Prometrix/_notes/vidya-explainer-video.md)). जलधारा is written in Devanagari for pronunciation.

**Screen order:** the user said "use this sequence", but their numbering jumped around inside the wizard. I used the app's real flow and told them: 1,3,2,4,7,10,5,6,8,9,13,11,12,16,17,15,18,14,20,19,21,22,24,23,25,26.

**Open:**
- Test values are on screen (9999999999, 11/11/11, ABC university, a Noida office address).
- No file-picker screenshots.
- The success check is an overlay, not an app screen.

Earlier Jaladhaara reel: [jaladhaara-two-phones-reel](../../../clients/Jaladhara/_notes/jaladhaara-two-phones-reel.md).
