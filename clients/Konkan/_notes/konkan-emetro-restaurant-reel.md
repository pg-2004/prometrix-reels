<!-- Konkan Andaaz E-Metro remade for restaurants: 'Ek gaadi. Saare kaam.' full v1 49 s delivered 2026-12-08 (project dd7a8321, ₹223.60); vehicle/AI-people OK still open -->

On 2026-12-08 the user said Konkan GreenCo sells the Andaaz E-Metro for commercial use (restaurants, hotels and the like), not as a passenger auto. So the passenger reel ([konkan-andaaz-emetro-reel](../../../clients/Konkan/_notes/konkan-andaaz-emetro-reel.md)) is to be remade.

**The ask:** show the E-Metro doing a restaurant's work, carrying food, milk crates, vegetable crates, bread and other supplies.

**Plan v1:** `CLIENT\Konkan\Week - 6-13 dec\Andaaz E-Metro restaurant reel\Working files\PLAN.md`.
- **Idea:** "Ek gaadi. Saare kaam." The owner's 6 AM list is the hook, then 5 supply runs, then a closing-time joke ("Charge khatam?" / "Gaadi ka nahi… mera!").
- **Reused from the first reel:** the night clip cN, its cards and three voice takes.
- **Estimate:** ~₹218, with an opening sample of ~₹90.
- **Status:** the user said "ok" (go) on 2026-12-08: E-Metro as planned, reusing the night clip.

**Opening sample v1 (2026-12-08, 16.7 s, ₹96.20):**
- **File:** `Andaaz E-Metro restaurant reel - opening sample v1 (17s).mp4` in the reel folder.
- **Reel Lab project:** `dd7a8321-e067-43d6-9621-0567c9c911e5`. Ids are in Working files `state.json`.
- **Clips:** cK hook, cR1 milk, cR2 bread. All first takes, made with Omni Frames from gpt-image first frames that used the first reel's `fH` as the reference.
- **Hook timing:** the owner's line ends at 4.15 s, so the hook runs 4.5 s.
- **New pieces:** the run chip (clock, "Run N", five dots) replaces the km card. Fine print is em 0.04 (the user's size). The voice takes are bunty_r1_1 and bunty_r2_1.
- **Cost:** ₹96.20 in total (Omni 13 s ₹91, 3 images ₹4.50, 4 voice takes ₹0.70).
- **QC:** 500 frames (the known trim bug), −14.1 LUFS.
- **Next:** on the same day the user said "complete the reel", so the full reel was made without further review.

**Full v1 delivered 2026-12-08:** `Andaaz E-Metro restaurant reel - full v1 (49s).mp4`, with a cover jpg and a notes file (caption, open items).
- **Timing:** 49.1 s, −14.1 LUFS, peak −1.3 dBFS, 1472 frames (the trim bug). It came out longer than the plan's 46.5 s, because the hook and the joke need room.
- **Cost:** ₹223.60 in total (Omni 30 s ₹210, 7 images ₹10.50, 12 voice takes ₹3.10). All 7 clips were first takes.
- **New clips:** cR3 vegetables, cR4 catering, cR5 stock + drive-off, cJ joke. The joke was word-perfect first take, with the right voices and lips.
- **Fix in cR4:** Omni cross-dissolved to a second angle at 2.17–2.71 s. Those frames are cut out, and the two angles join with a hard cut.
- **Fix in cR5:** Omni drew a printed rice sack (yellow pseudo-label) from 3.25 s, so the shot ends at 3.2 s.
- **Scripts:** `pic.py` (cut in `SHOTS`), `tl.py` (imports pic for times), `bed.py`, `vo.py`, `studio.py`, `check.py`, `describe.py`.
- **Still open:** the client's OK on the vehicle (the site calls the E-Metro passenger), AI people, and the reused night clip.

**Flagged to the user:** Konkan's own site lists the E-Metro under "Passenger Range" (D+3). Its "Commercial Range" has the goods loaders CXE (closed body), CXH (open cargo) and Bull Li, plus the CXD garbage tipper. The site never mentions restaurants or hotels. The client should confirm that the E-Metro is the vehicle to show carrying goods.

**Site facts read 2026-12-08:**
- Finance partners: IndusInd, Shriram Finance, SBI.
- Service line: 1800 102 1009.
- Enquiry wording: "passenger service, cargo or waste collection".
- The address now includes "Kadamba Plateau".

See [video-director-method](../../../playbook/video-director-method.md), [reel-craft-user-style](../../../playbook/reel-craft-user-style.md).
