<!-- RightStep 'Three Doors' reel (2026-12-02) built around the user's 'Three streams. Nothing to choose by.' poster: project 167474f8, method (poster plates + word reveal), cost ₹94 -->

**Brief (2026-12-02):** the user gave an AI poster: a boy from behind facing SCIENCE, COMMERCE and HUMANITIES doors, with the headline "Three streams. Nothing to choose by." and the subline "Career assessment, then a counsellor, so the stream has a basis." They asked for a 20–25 s 9:16 reel about stream confusion after Class 10. The plan was approved with "go", then the 11 s sample with "go".

**Result:**
- Project `167474f8-3f7b-487b-86ac-a1f2ad05d9c5`, 24.5 s, 734 frames, −14 LUFS.
- Files in `CLIENT\Achievers\Week - 29 nov - 5 dec\Reel - Three Doors\`.

**Cost ₹94.26:**
- Omni ₹91 (5 s plus 8 s; Omni 1.2 costs about ₹7/s, more than my ₹75 estimate);
- image ₹1.50;
- ElevenLabs ₹1.76;
- Sarvam unbilled.

**Method** (reusable whenever a client gives a poster with baked-in text):
- **Extend and remove text:** one gpt-image edit on a 2:3 canvas (poster at 864 wide, edge-padded margins). It removed the text and extended to 9:16, and the framing stayed exact.
- **Merge back the original:** the original poster pixels were pasted back over everything except the text area. That gives two plates, `plate_clean` and `plate_text`, which differ only in the text.
- **Word reveal:** per-word connected-component masks (scipy) cross-fade from the clean plate to the text plate with a 14 px rise. The poster's own letters "write themselves" on the wall, synced to the narrator.
- **Clips:** Omni Frames clips from the clean plate with a locked camera. The text is composited over the clip frames, so it stays on the wall while the boy moves.
- **Matching sharpness:** the still was softened through 720p so it matches the clips. There is a 5-frame crossfade at the clip→still cut.
- **Scripts:** `mid.py` (picture), `bed.py` (numpy music bed), `tl.py` (CAST timeline), `vo.py`, `check.py`, `studio.py`.
- **Tools venv:** `CLIENT\_tools\pwenv` now also has scipy and pymupdf.
- **Turn shot:** he walks *towards* the doors and the cut comes before he enters any, so no stream is favoured.

**Open:** the boy is AI and needs the client's OK; the wording needs the client's OK.

See [rightstep-ghar-wali-lines-reel](../../../clients/RightStep/_notes/rightstep-ghar-wali-lines-reel.md), [reel-craft-user-style](../../../playbook/reel-craft-user-style.md).
