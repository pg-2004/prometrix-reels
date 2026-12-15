<!-- An animated end card (logo pop, text rising, button) for any reel: CAST overlays can't animate, so render the card locally as a clip that opens on the last shot's next frame, upload it with /clips/upload, cut into it -->

On 2026-12-15 the owner asked for "logo, a little animation and transitions" on the Achievers Studio "Booking itni aasaan" reel.

**The problem:** CAST overlays and texts can't animate (no pop or fade; CAST-ISSUES 2026-12-11). CAST's transitions do work: `cut`, `crossfade`, `fade_black`, `slide_left`, `slide_up`, `wipe_left`. Each one overlaps the item before it by its length, so the reel gets shorter by that much.

**What worked** (`clients/Achievers/Week - 20-27 dec/Reel - Booking Itni Aasaan/Working files/endcard.py` and `tl.py build_v2`):
- Render the end card locally with PIL frames piped to ffmpeg: 1080×1920, 30 fps, plus a silent stereo track. Upload it with `POST /api/reel-lab/projects/{id}/clips/upload` and put it on the timeline as a normal video item.
- Open the card on the **next source frame** after the last shot's final exported frame, then blur and tint it into the brand colour. The cut is then invisible: the person keeps moving into the blur.
  - Check which source frame the export really ends on, by PSNR of the export's last frame against the clip's frames. A shot using 24 fps frames 8–167 ended on frame 166 in the export, so the card opened on 167.
- Animate with easing: a logo pop (scale 0.72→1 with a back-out overshoot, plus fade), a bar wiping out from the centre, text rising 30–40 px while it fades in, and a button pop. It takes about 2 s, then holds.
- End the corner-logo overlay where the card starts, so the logo isn't shown twice.
- **Transitions and voices:** place each voice at its shot's *new* start (after the overlap). Check that the incoming voice starts after the outgoing one ends; move the voice's `trim_in` past breaths. Transitions of 0.3 s felt light. Slides suit "step" content.
- Cost: ₹0. Nothing was generated.
