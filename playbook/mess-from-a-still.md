<!-- Learned 2026-12-14 on the ToClean welcome reel: make an AI clip's mess (spills, prints, drops) clear and timed by editing its last frame and laying only the difference over the footage; the same still starts the cleaning shot -->

Found on the ToClean welcome reel ([to-clean-client](../clients/To%20Clean/_notes/to-clean-client.md)), where the hook is three small household messes.

**Problem:** Omni made the actions well (a tadka, a muddy puppy, a splash, all first takes), but the mess itself came out faint: three dal drops, a few pale paw prints. The story depends on the mess being seen.

**Fix (about ₹1.50 a shot, no new clip):**
1. Take the clip's last frame and pad it back to 2:3 with the first frame's own side strips. gpt-image keeps the framing only at 2:3 (see [omni-prompting-lessons](omni-prompting-lessons.md)).
2. Make a gpt-image edit: "Keep this photo exactly as it is … change one thing only: add …" with a count and a size ("about thirty drops, most as small as a lentil"). The edit lined up with the frame to the pixel.
3. The difference between the edit and the clean frame, masked to where the mess may appear, splits into separate blobs (drops, prints). Lay each blob over the footage at its own time:
   - drops land in turn, the far ones later; the bigger ones fly from the pan along an arc for 0.3 s;
   - a paw print appears once the puppy's lowest paw has passed it, and is hidden under his moving body with a mask from the frame difference.
4. **The same edited still is the first frame of the cleaning shot** (cloth over the hob, mop over the prints), so the place, the light and the mess match exactly.

`mess()`, `drops()`, `prints()` in that reel's `Working files/pic.py`.

**Also from this reel:**
- **Real packshots composited into AI rooms** need three things before they look like they sit there: a wide soft shadow falling away from the window, a tight dark contact shadow, and a soft faded reflection (blurred, about 24% at the base). Without them a viewer, and Gemini, calls the products "floating".
- **A product photo with misprints on its label:** keep the product name sharp and blur only the small print, by position, not the whole label.
- **One poster series, one camera:** when a client's posters show the same bottle in the same place (four scents), crop them label on label and cut on the beat. The bottle stays still and the world around it changes.
- **Gemini as a critic is useful on a downscaled export**: "list visual faults with times, and the weakest moment". Check each point at full size before acting on it.

**Found 2026-12-16 on ToClean reel 2 (the shower filter):**
- **A how-to demo can be gpt-image stills chained from one another** instead of an Omni clip: each still is an edit of the one before ("Keep this exact photo… change one thing: …"), so camera, wall and hands stay put. Three steps cut on a metal click each, with a small push-in per still, read clearly as an install, for ₹4.50 instead of about ₹42. Use it when the budget is tight or the hands' motion (screwing, twisting) is hard for Omni.
- **"Explain a number" with a drawn exploded view:** on "eleven-layer", the real product photo goes soft and dim and 11 drawn discs fly out of it into a numbered stack, then fold back in (`layers_on()` in that reel's `pic.py`). Keep the drawing neutral and unnamed unless the client gives the real parts. Fade the discs out before the photo sharpens again, or a ghost of the stack shows on the sharp photo.
- **Check fonts for ₹.** Young Serif (the ToClean serif) has no ₹ glyph; Poppins does.
