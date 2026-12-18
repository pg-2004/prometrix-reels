<!-- KreoPhysio 16:9 explainer v1 (86 s, ₹7.24) delivered 2026-12-10, project 42f6e5e7; public /kreophysio build run locally; Movement AI left out (no posture photo) -->

The user asked for "the same video for KreoPhysio" right after [kreopms-explainer-video](../../../clients/Kreo/_notes/kreopms-explainer-video.md). Built straight away in the format of [kreodental-explainer-video](../../../clients/Kreo/_notes/kreodental-explainer-video.md) v4.

**Where things are:**
- Folder: `CLIENT\Kreo\Week - 6-13 dec\KreoPhysio Explainer Video (16x9)`. CAST project `42f6e5e7-5bf0-47b1-9fa6-2c4785c12f0a`.
- App: the public build at kreohealth.com/kreophysio/, saved in `Desktop\Kreo\KreoPhysio-build` and served on 127.0.0.1:5183.
- The local `Desktop\Kreo\KreoPhysio-agent` is the user's own old "piyush" branch: **don't touch it**. Read origin/main with `git show` (the SSH key works for this repo).

**What the demo shows:**
- Demo clinic "Aarogya Physio & Rehab".
- Physio fixtures:
  - `PHYSIO` chart (PUT `physio-chart/regions/{id}`, `/rom`, `/special-tests`);
  - `proposed_chart` = {regions, rom, strength, special_tests, unplaced};
  - `SCENE=course` makes `/appointments/{id}/related` return the "Low-back pain" course (8 sittings) for the care pathway card.
- The registration form is taller than KreoDental's (history chips), so field rings moved.
- Pick `.card:has-text('Care pathway')` carefully: the Treatment plan card also contains "Apply a care pathway…".

**Voice:**
- 9 KreoDental takes reused (n1, n3, n4, n5, n9, n10, n11, n12, n8_5).
- New takes: q2_1, q6_1, q7_2, Kanika r1_1. Whisper writes "Kreo Physio" as "Cryo Physio", but the Gemini check says the brand is said right.

**Open:** Movement AI needs a real consented posture photo.

## v2 (2026-12-18): masked before upload
Same privacy fix: numbers blurred in capture, name and number beeped in the voice line (kanika_r1_1). New project `42a67029-fbdb-4b54-83af-d93c342058d2`, ₹0. v1 (project 42f6e5e7) must not be published. See [playbook/pii-in-product-videos.md](../../../playbook/pii-in-product-videos.md).
