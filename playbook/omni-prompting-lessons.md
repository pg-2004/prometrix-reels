<!-- Gemini Omni 1.2 prompt pitfalls found on real client reels: hex codes become on-screen text, 'no legs' needs strong wording, stray SFX like a cat meow; what worked -->

Found with paid Omni 1.2 clips on 2026-11-20 ([tct-instructions-not-included-reel](../clients/TCT/_notes/tct-instructions-not-included-reel.md)):

- **Hex colour codes in a prompt get printed as text.** "#F4F1EA", "#17857E" and a garbled "#1AF1EA" appeared on the paper in 3 of 7 clips. Describe colours in words ("warm off-white", "teal green") and add "no writing of any kind anywhere, not even colour codes, dates or form fields". A plain sheet still grew a small "Date ___" field once.
- **A floating, legless mascot grows legs** when he stands, panics or freezes ("no legs" alone wasn't enough). "No legs and no feet at all: the bottom of his body is round, and he always hovers… even when startled or frozen" fixed it.
- **An off-screen sound lands on cue.** "[3.5s] A loud, heavy rubber-stamp THUD" with no drawn stamp came out at 3.5–4.1 s every time, often with a small drawn burst. Time the editor overlays from the audio (steepest energy rise), not from the prompt.
- **Stray sound effects happen.** One welcome clip had a cat meow between lines. Gemini 2.5 Flash transcription QA caught it, and answered the same way twice when asked directly. Mute such a span with ffmpeg and upload the copy via `/clips/upload` (free) instead of regenerating.
- **What worked:** "2D cartoon on off-white grid paper, thin even-weight line art, dashed arcs in one spot colour"; flat 2D Smiley and glossy Blinky references both came out as clean 2D. "Keep the top quarter and bottom fifth empty paper" left room for editor graphics.

Found 2026-11-25 on an abstract logo-reveal rebuild ([icon-reveal-rebuild](../playbook/icon-reveal-rebuild.md)):

- **Omni enlarges the subject.** Even with a small centred last frame, pieces and logos came out 2–4× too big, and "capsules" became dozens. What fixed it: "Seen from far away with a locked-off camera. Everything stays small… never wider than one eighth of the frame, about the size of the icon in the last frame", plus counts ("only four capsules").
- **"Springy pop" overshoots.** The tile burst in oversized, then shrank. Use "quickly grows from a little smaller… never larger than in the last frame".
- **"Beam/haze of teal light" became swirling smoke.** "A straight, faint shaft of light like a flashlight beam" plus "No smoke, mist, wisps" fixed it.
- **The end chime comes out loudest.** Name the loudest moment explicitly and say "then it falls almost silent; only a faint, quiet tick when the icon appears".
- Frames → Video from a black first frame to an exact last frame lands the final frame within about 0.1–0.3 s of the timed beat.

Found 2026-11-26 on a top-down desk reel ([rightstep-ten-years-reel](../clients/RightStep/_notes/rightstep-ten-years-reel.md)):
- **The prompt alone doesn't make Omni turn the pencil round to erase.** Asked to "turn the pencil around and rub out", it scrubbed with the point. An end frame with the eraser on the paper (a gpt-image edit) made it flip the pencil, as a twirl.
- **gpt-image edits keep exact framing only when the reference is 2:3**, the output shape. A 9:16 reference got re-composed. Pad the 9:16 frame back to 2:3 with the original side strips, edit, then crop.
- Frames → Video from an erased "before" to a written "after" wrote "4", "east", "Left ventricle", "Science?" and "Maths" correctly, first try.

Found 2026-12-01 on a 9:16 dialogue skit ([vidya-staff-room-reel](../clients/Prometrix/_notes/vidya-staff-room-reel.md)):
- **A prompted gasp can come out silent.** "[1-1.6s] gasps sharply" gave the open-mouthed face at 1.0–1.35 s and no sound. A sigh came out soft (about 16 dB under speech). Check breath beats by measuring, then add an ElevenLabs sound-effects gasp on the face's frames, or boost the clip's own breath.
- Omni wrote every Hinglish line word for word in short single-speaker shots (3–9 s, "Only this one person speaks"). One 3 s take had no speech at all, so retake when that happens. One short take said its one word twice, so trim around a single instance.
- An establishing clip had faint religious chanting in its sound. Mute it and lay the next shot's sound under it (a J-cut).
- **Leave about 0.8 s after the last word.** A 4 s clip with "Hmm", a pause and a line ended mid-word ("…kitni [hai]").
- "Bites his lip, trying not to laugh" came out as an open laugh. Muted, it worked as a giggle he couldn't hold in.
- A gpt-image edit asked to look left still looked right. Mirroring the still was the free fix, and later edits from it kept the side.
- A frozen-room wide shot added stray "ding"s at its start and end. Mute it and lay your own room tone and clock.

See also [omni-real-names-blocked](../playbook/omni-real-names-blocked.md), [trsch-tiru-intro-video](../clients/trsh/_notes/trsch-tiru-intro-video.md) (more Omni lessons).

Found 2026-12-04 on the TCT Ask Your Age reel ([tct-ask-your-age-reel](../clients/TCT/_notes/tct-ask-your-age-reel.md)):
- **A character's voice is not kept between clips.** Blinky (described as "excited, nerdy boyish") came out as a sweet girl voice in a later clip, even with an explicit voice description and him as the only speaker. For recurring mascots, dub every line with one ElevenLabs voice over the mouth movements and mute Omni's speech span.
- **Omni sometimes draws the paper as a sheet on a desk**, giving a dark frame edge even from a clean first frame. Blend a ~34 px edge band back to the paper colour.

Found 2026-12-05 on [pradhan-controls-reel](../clients/Dr.%20Pradhan/_notes/pradhan-controls-reel.md):
- **A real, non-famous person's photo works as a first frame.** Omni kept the doctor's face (a profile with glasses and moustache) through a 10 s push-in. Use the client's own photo whenever the person must be recognisable.
- **A timed camera move can start early.** "[6-10s] camera glides in" began at about 1.5 s, so time the voice to the actual clip.
- **Small objects can change size.** A rice grain placed on a dot grew and turned in the last second. Use the clip up to that point.

**Lip-sync with a real person's cloned voice, without Kling** (2026-12-05, [pradhan-controls-reel](../clients/Dr.%20Pradhan/_notes/pradhan-controls-reel.md)). This worked first try.
1. Make an Omni Frames clip from the person's real photo, with the line in the prompt as Hinglish in Latin letters: `He says, in Hindi…: "…"`. Omni got every word right and the mouth matches its own audio.
2. Run that audio through ElevenLabs speech-to-speech (`/v1/speech-to-speech/{clone}`, `eleven_multilingual_sts_v2`, `remove_background_noise`) to turn it into the clone. It keeps the timing to within 0.02–0.04 s per pause. One of two takes drifted, so compare pause times.
3. Place the converted audio with the same `trim_in` as the picture. In the export it landed 0 ms off.

Notes:
- The converted voice came out about 5 dB quieter than the TTS lines, so set its timeline volume to 1.7.
- STS has no Prometrix row, so it isn't billed (422; logged only).
- The script is `sts.py` in the reel's Working files.
- A frontal talking face from his seated photo stayed his for all 10 s.

Found 2026-12-08 on [konkan-emetro-restaurant-reel](../clients/Konkan/_notes/konkan-emetro-restaurant-reel.md):
- **Omni can cross-dissolve to a new camera angle in the middle of a 4 s clip** (a catering hand-over, about 2.2–2.7 s). Cut the dissolve frames out and join the two angles with a hard cut, which reads as an ordinary edit.
- **Background that a moving subject uncovers can get invented print.** A printed rice sack with a pseudo-label appeared once the vehicle drove off. End the shot before it shows.
- **Gemini called three clips "silent" that had quiet ambience** (about −35 dB mean). Measure the sound with volumedetect before believing it.

Found 2026-12-11 on [edu-reel1-admission-guidance](../clients/Edu-consultancy/_notes/edu-reel1-admission-guidance.md) (a 29 s AI presenter talking to camera):
- **For one presenter longer than 10 s, use Clip 1 + Extend, not separate clips.** Clip 1 (10 s) + Extend 1 (+10 s) + Extend 2 (+9 s) kept the face, the voice and the room identical, and the transcript was word for word. Separate clips risk a different voice in each one (see the TCT Blinky lesson above).
- **Approve Clip 1 before extending.** Every Extend continues from it, so redoing Clip 1 means redoing every Extend.
- **An Extend can run out of time mid-sentence.** Extend 1 stopped before "process". Start the next Extend's script with the missing word; the join was seamless.
- **The last Extend clip holds the whole take** (29.03 s here). Put only that one on the timeline.
- **Prompted "cuts" inside a take came out as smooth camera eases**, and a push-in re-centred a presenter framed left of centre. Lay out the editor graphics on the actual clip, not the plan.
