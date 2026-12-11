<!-- Edu Consultancy Reel 1 'Can you afford a wrong admission?' made 2026-12-11: 31.5 s AI presenter in one Omni take (clip + 2 extends), PNG overlays, project cd04fe7c, ~₹200; open: AI disclosure, music, client confirmations -->

Made 2026-12-11. The deliverable notes are in [Admission Guidance - notes.md](../Week%20-%206-13%20dec/Reel%20-%20Admission%20Guidance/Admission%20Guidance%20-%20notes.md); the plan is in `Working files/PLAN.md`.

**What it is:** a 31.5 s, 9:16 copy of the client's sample format, done better. An AI presenter speaks to camera; black question pills, yellow-tick chips and course chips appear on the word; the reel ends on a Call/WhatsApp CTA and an end card.

**CAST:** project `cd04fe7c-81eb-4b8f-8dd5-c21f502e7409`. Clip 1 `f518997c…`, the full take (Extend 2) `67fdde30…`. Every id is in `Working files/state.json`.

**What worked:**
- **One continuous take from Clip 1 + 2 Extends** (10 + 10 + 9 s). The face, voice and room stayed identical, and the transcript was word for word. Extend 1 ran out of time before "process"; Extend 2 was told to open with it, and the join is seamless. Use the last Extend clip alone on the timeline: it holds the whole take.
- **Smooth camera moves, not cuts.** The prompted cuts came out as eases (a push-in, then easing back at 10 s). The push-in re-centred him, so the graphics moved to fit: logo top-right, headline card over his shirt (y 0.725), pills stacked on the right beside his head (right edge 0.965, y 0.205–0.445).
- **No phone prop.** He points to the lens on "Call or WhatsApp us".
- **All graphics are PIL-drawn PNGs, 2× size, with rounded corners and a soft shadow**, placed as CAST overlays (`graphics/mkgfx*.py`, `layout.py`, `build2.py`). They pack greedily onto overlay rows by time. A synthesized pop on each pill or chip stands in for the pop-in animation CAST lacks.
- −14.5 LUFS and −1.4 dBFS without a music bed.

**Watch out for:**
- **The reel was delivered without "Some scenes made with AI" on screen**, though the presenter is AI. Add it before posting (end card text, or at least the caption).
- **The course chips were our pick** (B.Tech, MBA, MCA, Degree courses: 4, not the planned 5). Confirm them with the client.
- **There's no music bed.**
- `build2.py` rebuilds the timeline without the watermark overlays (`o_prometrix_wm`, `o_prometrix_wm_card`), so re-run the watermark tool after it.

**Cost:** about ₹200 (₹70 opening + ₹130 extends), against a ₹350 cap.

See [edu-consultancy-client](edu-consultancy-client.md), [omni-prompting-lessons](../../../playbook/omni-prompting-lessons.md).
