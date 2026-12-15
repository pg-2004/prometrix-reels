<!-- Edu Consultancy Reel 2 'Ask before you pay' made 2026-12-15 by the teammate: 34.7 s checklist reel, same AI presenter, take of 29 s + closing wide clip, 2 silent jump cuts, Google blocked 3 '100% free + call us' closings, project 8514b9a8, ~₹260 -->

Made 2026-12-15 by the teammate. The deliverable notes are in [Ask Before You Pay - notes.md](../Week%20-%2015-21%20dec/Reel%20-%20Ask%20Before%20You%20Pay/Ask%20Before%20You%20Pay%20-%20notes.md); the plan is in `Working files/PLAN.md`.

**What it is:** a 34.7 s, 9:16 checklist reel. The Reel 1 presenter gives 4 questions to ask before paying any admission fee (approval, total fee, refund rule, right for you), counting on his fingers. Then come "We check it with you", "completely free", a Call/WhatsApp chip and an end card that carries "Some scenes made with AI".

**CAST:** project `8514b9a8-827b-42f9-a4f7-36ab8a526d22`. Every id is in `Working files/state.json`.

**What worked:**
- **Reusing Reel 1's `first_frame.png`** gave the same face and room for free. The presenter is becoming the brand's recurring face.
- **Finger counts land.** "holds up four fingers", "keeping only his index finger raised", "two fingers", "three fingers" all came out as prompted. The number card pops on the same word.
- **Cards in the bottom band (y 0.875)**, not Reel 1's 0.725: he centres himself after the push-in, and the finger gestures fill y 0.56–0.81.
- **A closing wide clip from the same first frame** cuts like a second camera, and its voice measured the same as the take (median pitch 145 vs 148 Hz).
- 1042 of 1042 frames, −14.6 LUFS, with `cast_export.py` (CAST's export run locally).

**Watch out for:**
- **Omni repeats or adds words even at about 2 words per second.** "exact course" was said twice, and a stray "so" appeared in a pause. Both were cut out for free, from pause to pause on 24 fps frames, as small jump cuts. Transcribe with the medium model and read the loudness trace; Whisper's word times can be about 0.3 s early after a silence.
- **Omni stops extending at 30 s.** Plan the take at 25–28 s of speech and put the rest in a separate clip.
- **Google's safety filter blocked 3 closing clips** whose lines paired "one hundred percent free" with "Call or WhatsApp/message us", from a photo-real first frame. Reel 1 said the same words in an Extend (no image) without trouble. "And it's completely free. Talk to us, before you pay." passed first time. Keep the exact claim and number on screen. Blocked clips aren't billed.
- `tl_full.py` rebuilds the timeline without the watermark, so re-run `tools/add_watermark.py` after it.

**Open:** AI presenter OK from the client, "We check it with you" confirmed as their service, music bed.

**Cost:** about ₹260 (Clip 1 ₹70, Extends ₹70 + ₹63, closing ₹56) against a ₹300 cap.

See [edu-consultancy-client](edu-consultancy-client.md), [edu-reel1-admission-guidance](edu-reel1-admission-guidance.md), [omni-prompting-lessons](../../../playbook/omni-prompting-lessons.md).
