<!-- Found 2026-12-22 on Edu Consultancy Reel 3 'Is your admission file ready?': readable printed documents in Omni footage, by drawing generic prop documents, printing them onto a frame as the clip's last frame, chaining clips still to still, and laying a crisp copy over the stack whenever no hand covers it -->

# Readable documents in Omni footage: prop documents on chained stills

Found 2026-12-22 on [edu-reel3-admission-file-ready](../clients/Edu-consultancy/_notes/edu-reel3-admission-file-ready.md). Use it whenever a reel shows paper, cards or screens that must look real (marksheets, certificates, bills, a menu, a prescription), and the hands or objects move over them.

**The problem:** asked for "no writing", Omni gives blank paper, and the teammate rejected it at once ("it should look like marksheet"). Asked for printed paper with no last frame, it writes gibberish.

**The method:**
1. **Draw the documents yourself** (PIL, `graphics/mkdocs.py`): header band, title, field lines, a table, a round seal, a signature, a signer label. Keep them **generic**: no real board, school, seal, logo or person; name fields as dotted blanks. Draw at 2× and keep each one's own layout (an income certificate with the TC's fields looks wrong).
2. **Print it onto a frame** (`graphics/paste_doc.py`): find the blank sheet in the clip's last frame, warp the document into its box, then **multiply** by the sheet's own light map (the frame's sheet divided by paper white). Shadows and desk light stay, so it reads as printed paper.
3. **Chain stills** (`build_stills.py`): each still = the previous still + one more document pasted on top, with a small random shift and rotation (±2°), so the stack grows naturally. Objects that aren't sheets (an ID card, photos) are drawn at their own size and pasted with a soft shadow.
4. **One Frames clip per step, from still k to still k+1** (Omni 1.2, 4–5 s each): "[0–0.4 s] still. [0.4–2.6 s] a hand brings in one printed sheet from the bottom edge and lays it squarely on the stack, pats it once. [2.6–3.4 s] the hand leaves. Then still." All 8 came back right on the first try and **ended on the given still exactly (0 px offset)**, so every cut is on an identical frame.
5. **Crisp overlay:** while the hand is over the paper, Omni redraws the small print and garbles a few words if paused ("Pigsics"). Lay a feathered crop of the still's stack over the paper **only while nothing covers it**: from the moment the clip settles (frame-to-frame change below about 0.3, here 3.65 s into a 4 s clip) until the next sheet reaches the stack (0.5 s into the next clip). Check the switch frames: the header bands must not move, only the text sharpens. Some clips already end with crisp frames (no visible change at all).
6. **Holds:** when a voice line is longer than its clip, put the next still as an image item on the video track (CAST: `{"asset_id", "trim_in": 0, "trim_out"}`) rather than squeezing the line.

**Measure, don't guess:** for each clip, compute the mean difference of every frame to its first and last still, and the frame-to-frame motion (`hands.py` in that reel's `Working files`, grey 180×320). That gives hand-in, settle and hand-out times for the cuts, card pops and overlays.

**Also learned:**
- **CAST caps a transition at half of either neighbour.** A 0.5 s still before a 0.5 s crossfade got only 0.25 s, so the logo left before the fade began. Make a hold at least twice the crossfade.
- **End on the reel's own first frame.** The closing clip (hands close the folder, rest, leave) was given the reel's frame 0 (closed folder) as its last frame and landed on it (mean difference 2.5, the same as the other landings). The story ends where it began: the file is closed and ready. Grab that final frame by number (`select=eq(n\,N)`; `-sseof` returned nothing) for the hold before the end card.
- A phone "scanning" the documents: prompt the phone **back to camera**, so no screen text has to be drawn. Omni added the prompted camera click (−4.8 dB peak); play that clip at half volume.
