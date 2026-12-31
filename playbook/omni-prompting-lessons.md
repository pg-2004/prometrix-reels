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

Found 2026-12-12 on [doctor-is-in-podcast](../clients/Prometrix/_notes/doctor-is-in-podcast.md) (two real men in one room, from one front-facing image):
- **Never let a real person turn sideways when you only have front photos.** The prompt said the doctor "looks across at" the host; Omni turned him to full profile for 7 of 10 seconds and invented a different man's side face. Say instead: "his face stays turned towards the camera or very slightly to the side, both eyes and both cheeks always visible; he looks across with his eyes only".
- **Check faces up close, not on a contact sheet.** The changed face passed a whole-frame check and the owner caught it. Crop the face every half second next to the original before showing any clip.
- **A locked camera makes a free repair possible.** In a two-shot where nothing moves between the people, one half can come from another moment of the same clip, joined along the still middle. Cutting to a crop of the other person hides the bad stretch.
- **Omni garbles small logos (mugs) after a second or two.** If the object never moves, put the original still back over it with a soft mask.
- **First frame + face photos works, checked with 7 real clips.** In Frames mode, name the photos in the prompt ("his face must match @doctor_front when he faces the camera and @doctor_turned when he turns"), and say they are for the face only and must never be shown. The face then held at 45°, where one front photo alone had failed.
- **Start each new shot from a good frame of that person's earlier shot** (sign and mugs patched sharp from the still). Nobody jumps back to a starting pose, and a two-person talk cuts together like one recording. **Don't chain more than two or three:** see the 14 December lesson below.
- **For a silent listening beat, never mention that someone is talking.** "The host is introducing him" made the guest speak an invented introduction. "Complete silence. Nobody speaks. His lips stay closed" worked.
- **A clip can hide a jump even when told "no cut"** (arms crossed, then hands in the lap one frame later). Step through the first 2 s frame by frame.
- **A real doctor's full name in a spoken line was not blocked** this time.
- **Hindi grammar sneaks in:** "doctors se" came out as "doctoron se".
- **Chained shots get darker.** When each shot starts from the last frame of the one before, Omni deepens the shadows every time: after seven shots the red in dark areas was half of the first shot's. Match every clip back to the first one with a curve learnt on the parts of the room that never move (`clean.py <clip> <camera> <reference clip>` in the podcast's working files).
- **A two-person take can add nonsense after the last line.** The words were exact, then the host mumbled for 1.3 s. Transcribe the whole clip, not only the lines you wanted, and end the shot on the last real word.
- **For a listening cutaway, prompt 1.5 to 2 s of silence at the start of that person's own answer.** It costs about ₹12 and gives a reaction shot in the right light and pose.
- **Ask for a gesture that a graphic can join.** "Thumb and finger making a small round lens shape" came out perfectly beside the eye diagram.

Found 2026-12-14 on [doctor-is-in-podcast](../clients/Prometrix/_notes/doctor-is-in-podcast.md) (part 3, nine takes):
- **Long chains of shots spoil the picture, not only the brightness.** After six or seven shots that each start from the last frame of the one before, the chair turned greenish with a rough pattern and the blue gown went dull. Keep two or three early clean frames per camera and start every shot from one of those. Shots made this way matched the first minute with no visible repair.
- **Free repair for shots that are already spoiled:** `clean2.py` in the podcast's working files. It learns a full colour map from a clean shot of the same camera (room, clothes and skin), and puts the clean chair and pot back wherever nobody covers them. A curve per colour channel was not enough.
- **Give a talking take only as many seconds as its words need.** A 15 s and a 12 s take each dropped one phrase and said another twice. An 8 s take with 25 words, and a 5 s one, came back exact. Count about 3 words a second, plus half a second at each end.
- **A dropped phrase is cheap to save:** record it alone as a 4 s clip (₹28) and play it over the other person listening, or over a graphic.
- **Clothes need their length in words.** "Plain black polo" became short-sleeved halfway through a take. "Long-sleeved, the sleeves reach all the way down to his wrists in every frame" held.
- **Two takes from the same camera can be joined** with a dissolve of 3 or 4 frames when a graphic beside the person stays still.
- **Sized takes from clean frames work.** On the last part, eight of eight takes (4–10 s, 10–26 words each) came back word for word with matching faces at the first attempt.
- **In a two-person take, find out who says each short phrase before splitting the sound.** A short "tab bhi?" after a pause sounded like the start of the other man's reply. The pitch and which mouth moved showed it was the host's.
- **Cut the speech-to-speech input in a pause, never on a word's first sound.** A take cut exactly where "number" began came back as "aur lambar": the clone turned the cut-off "na" into a stray syllable. Starting later dropped the "na" ("umar kam se kam"). Fixed for free by splicing 85 ms of the take's own "na" back in, level-matched (`fix_number.py`). Check such joins in context: transcribe the sentence before plus the joined one, not the joined line alone.

Found 2026-12-15 on [edu-reel2-ask-before-you-pay](../clients/Edu-consultancy/_notes/edu-reel2-ask-before-you-pay.md) (a 29 s presenter take + a closing clip):
- **Omni 1.2 stops extending at 30 s in all** (CAST: `max_extended_seconds=30`). Clip 1 + 2 Extends is the most one take can hold. Put anything longer in a new clip from the same first frame; a wider shot cuts like a second camera, and the voice measured the same (median pitch within 3 Hz).
- **Repeats and stray words happen even at about 2 words a second.** A 10 s clip with 19 words said "exact course" twice, and an Extend added a "so" in a pause. Cut them from pause to pause on 24 fps frames (free). Check with Whisper medium plus a 0.1 s loudness trace: Whisper puts a word after a silence up to about 0.4 s early.
- **The safety filter can block a sales line from a photo-real first frame.** Three Frames clips that paired "one hundred percent free" with "Call or WhatsApp us" (or "message us") were blocked; the same first frame had passed with other lines, and the same words passed in an Extend. "And it's completely free. Talk to us, before you pay." passed. Keep exact offers and numbers on screen. A blocked clip makes no video and CAST doesn't bill it.
- **Finger counts work as prompted**: "holds up four fingers", "lowers three fingers, keeping only his index finger raised", "two fingers", "three fingers".

Found 2026-12-16 on ToClean reel 2 ([to-clean-client](../clients/To%20Clean/_notes/to-clean-client.md)), a wide bathroom shot with the shower coming on:
- **"Uneven, sputtering spray, a few jets go crooked" made the water draw shapes.** It drew a heart in the air at 0.5 s, then two arcs rising like a fountain. The retake said "water falls straight down under gravity, like a weak, patchy rain… The water only ever falls downwards. It never rises, never arcs upwards, makes no fountain, no loops and no shapes in the air", and came out right (thin, weak streams).
- **In a macro close-up the same "crooked jets" wording looked right** (a clogged shower head spitting sideways). Ask for crooked water only where the camera is close to its source.
- **A dry first 1.6 s held as asked** ("[0-1.6s] Completely still and dry. Nothing moves."), which gives a still beat for the voice before the action.
- **gpt-image makes a wall look too short unless the heights are given.** The first bathroom still had the shower head only about one and a half tiles above the tap, and the teammate said "the shower is very low". An edit of the same still with "the camera further back… from just under the ceiling down to the floor… the shower head about 2.1 metres above the floor… the tap at knee height, about 60 cm… the wall between them about two and a half times as tall as from the tap to the floor" kept the same objects and fixed the proportions. Give real heights in metres for anything mounted on a wall.

Found 2026-12-17 on the Konkan NDuro 2.0 boot reel ([konkan-nduro2-boot-reel](../clients/Konkan/_notes/konkan-nduro2-boot-reel.md)):
- **In a prompt, name a reference image by its CAST handle (`@img1`), not by your own key.** "@nduro_ref" was refused with a 422 ("isn't one of this project's images"). A refused clip isn't billed.
- **"Everything goes into the storage space" in one take overfilled it.** The first boot take (6 s) put the bags in sticking out over the rim, rested the seat on top of them and wrote a made-up word on the side panel. Two Frames clips between gpt-image stills fixed it: seat open and empty → the same boot packed with everything below the rim (Pack, 5 s), then from the packed still: the seat closes flush with a thud (Shut, 3 s). Prove a capacity claim with an end frame you've checked.
- **A rear number plate grows fake characters when a vehicle rides away from the camera.** Use the part of the take before the plate turns to the camera, or blur it.
- **Riding shots from one reference kept the rider and the scooter the same in four clips** (gpt-image from the same 2:3 market still, then 4–5 s Frames clips). "No engine sound… a faint quiet electric whir" gave quiet, right-sounding clips.

Found 2026-12-18 on [pradhan-first-visit-reel](../clients/Dr.%20Pradhan/_notes/pradhan-first-visit-reel.md) (two AI people with visible faces, plus Dr Pradhan speaking):
- **Two people lip-synced from one Omni clip.** Prompt each line with its own time span and "Only his mouth moves". Split the clip's audio in the pause between the speakers, then convert each part into its own voice by speech-to-speech. Each part keeps its timing, so place it at the clip time it was cut from. Omni said both lines word-perfect, first try.
- **The same faces across scenes:** generate each new scene's first frame with the first scene's frame as the reference image (`studio.py gen <key> <prompt> sofa_first`), and repeat the description of each person in the prompt. All three scenes kept both faces.
- **Speech-to-speech adds faint breath and hiss in the pauses** (about −40 dB where Omni's clip was at −52). Mute those spans using the original clip's silence times: `volume='if(between(t,a,b)+…,0,1)':eval=frame`.
- **CAST caps a timeline item's volume at 2.0** (`reel_timeline._clamp`). A quiet take that needs more gain must be boosted in the file itself, e.g. `volume=6dB,alimiter=limit=0.84`.
- **Level the voices per file before you export.** CAST's export limits peaks to about −1.5 dBFS, so turning everything up doesn't reach −14 LUFS: the loud lines just hit the limiter. Measure each picked take's LUFS and set its volume so it lands near −15 on the reel. Speech-to-speech outputs came out 4–8 dB under the TTS lines.


**A real client room plus an AI host, with a one-reference image endpoint** (2026-12-22, Achievers "Naya Saal, Naya Podcast"):
1. **Room plate.** Send the client's real room photo as the reference and say "keep the room exactly…", listing every real object, then "add: …" for the props, with counts and positions. gpt-image kept the walls, art and furniture, made the frame vertical from a landscape photo, and dropped clutter such as the plastic wrap on chair legs.
2. **Host.** CAST's `/assets/generate` takes **one** reference, so give it a **collage**: room plate on the left, the person's head to waist on the right with a white gutter. Prompt: "the left panel is a room, the right panel is a woman (ignore the background behind her); make the woman from the right panel standing in the room from the left panel". The face and room were right on the first try.
3. **Face drift.** A seated close-up made from a wide frame drifted (rounder, older face). Remaking it from a collage of the scene plus an earlier close-up of her face fixed it. Use a collage whenever a new framing needs the face held.

Omni changed "mic" to "mics" in a list ("Lights, mic, sab tayyar") on two takes in a row. Accept a harmless plural when it's still true, or write the plural yourself.

**Speech-to-speech can lisp when the source "s" is weak** (2026-12-22, Achievers Naya Saal v2, [achievers-studio-host-reels](../clients/Achievers/_notes/achievers-studio-host-reels.md)). Omni's own voice said the "s" of "saal" softly. ElevenLabs speech-to-speech dropped it in every voice tried, and the teammate heard a lisp on "Naya saal".
- **Fix:** before the conversion, lift the source's hiss band: `ffmpeg -i clip.wav -af "highshelf=f=4000:g=9,alimiter=limit=0.95" clip_bright.wav`. Then make 2–3 takes, because whether the "s" survives varies from take to take.
- **Check:** `sibilance.py` (in that reel's Working files) lists every "s" (frames where 4–11 kHz dominates) and its sharpness. Compare each take with the source; a lost or dull (< ~6 kHz) "s" will sound lisped.
- **Gemini doesn't hear lisps.** It rated the lisped take "no lisp, 10/10", so measure instead.

Found 2026-12-24 on [pradhan-prostate-or-cancer-reel](../clients/Dr.%20Pradhan/_notes/pradhan-prostate-or-cancer-reel.md):
- **The safety filter blocked a married couple in a bedroom** from a first frame with the man in a sleeveless vest and the woman lying in bed. Re-made with both fully dressed (kurta-pyjama; salwar kameez with a shawl, sitting up against the headboard) and "an ordinary family mood": passed first try. For any bed scene, keep people sitting up and fully covered. A blocked clip isn't billed.
- **One portrait photo can give two angles.** A close crop of the same photo (head and chest) as a second first frame, cut against the wide one, reads as a two-camera interview, and Omni kept the face in both. Saying "his arms stay folded the whole time" stopped it inventing writing under the coat badge when the arms moved.
- **Dark subtitles on a light, busy background** (a white coat with a blue collar and a badge): ink text with a thin white outline (`stroke 0.005`, `stroke_color #FFFFFF`) reads on all of it. Yellow can't be read on white.

## Omni can repeat a word in the spoken line (TCT "Pichhle saal ki mithai", 26 Dec 2026)
- The line "din bhar thoda-thoda meetha…" came back as "thoda thoda thoda". Speech-to-speech keeps Omni's words, so a later voice
  swap can't fix it: transcribe every clip's raw audio before converting it, and redo the clip if a word is added or missing.
- The retake worked with the doubled word written with a space and one plain sentence after the line:
  `She says "thoda" exactly two times, not three.`
- A second case (TCT E7, same day): "bina doctor ki, bina doctor ki salah ke". Sarvam on the whole clip wrote the phrase once; only
  the forced alignment showed it (one word 1.1 s long). Check every aligned word longer than about 0.75 s with a short crop.
  The retake added `She says the line once, straight through, without repeating any words.` and came out clean.

## 3D medical animation explainers (no people) — 2026-12-30
Found on [pradhan-kidney-stone-reel](../clients/Dr.%20Pradhan/_notes/pradhan-kidney-stone-reel.md) (6 clips, all usable first time):
- Make **one base still** (gpt-image: "translucent glass-like human torso … faint cyan-teal light lines … deep dark navy space … only the
  urinary system glowing warm coral red … no skin, no face, no blood … no writing of any kind"), then make **every other 3D first frame with
  that still as the reference** and the same style sentence at the top. The shots then match without any colour work.
- Continue a move by starting the next clip from the previous clip's own frame (extract at the cut point, upscale to 1080×1920).
- Omni animates simple physical processes well when each is one sentence of cause and effect: "rings of light pulse from the dome … focus on
  the stone … it crumbles into tiny grains like sand which drift down the tube"; "the scope travels up inside the tube until its tip reaches the
  stone … small bright sparks … the stone breaks". Say what stays put ("the dome stays where it is", "the scope moves only inside the tube").
- gpt-image moderation blocks needles entering a body even in glass; a "thin straight beam of light … no sharp objects" passes.

## A real doctor standing straight, with hand gestures — 2026-12-30
- First frame: "stands perfectly straight and upright, facing the camera squarely, head level, shoulders level … no lean and no turn of the body.
  His arms rest naturally straight down by his sides" (folded arms read as turned and closed).
- Omni prompt: "he uses natural, calm hand gestures at chest height: he raises his hands, opens his palms on the important words, gently counts or
  shapes a small size with his fingers, then lowers them again", and for the last beat "lowers his hands". Lips stayed in sync after speech-to-speech.

Found 2026-12-31 on [kreo-calm-desk-reel](../clients/Kreo/_notes/kreo-calm-desk-reel.md):
- **The safety filter blocked a spoken dictation line** twice (unbilled, no reason given): first with a full name ("Anjali Verma, paid by UPI…"), then without the name ("Paid by UPI. Send her bill on WhatsApp."). "Consultation done. Send her bill on WhatsApp." passed at once from the same first frame. An earlier name line ("Rohan Khanna, forty-one, male…") had passed. Keep payment wording off the spoken line and show it on screen instead. If a line is blocked, change one thing at a time.
- **Running `studio.py clip` in parallel races on state.json:** each process saves its own copy, so clip ids get lost. Log each run's output and rebuild state.json from the logs, or run them one after another.
- A first frame taken from the previous clip's last frame (`-sseof -0.1`) gives a seamless cut on the character's own motion.

**Found 2026-12-31 on ToClean reel 4 (first-person cleaning checklist):**
- **Product in an AI hand without a fake label:** write "a fine mist of cleaning spray comes in from the right edge of the frame (the bottle itself stays out of frame)". Omni kept the bottle out in all four spray clips (only a plain nozzle peeked in for a moment). Show the real packshot as a composited card instead.
- **POV chores read well from a first frame with the hand already in it** (the left hand holding a yellow cloth at the bottom edge): spray → wipe → clean surface came out right on the first take for hob, tiles and tap.
- **Liquid poured into water** turns into a stylised, jellyfish-like swirl after about 2 s. Use only the pour.
- A scrub clip from the previous clip's last frame (extract it with ffmpeg `-ss <dur-0.08>`, upload, use as the first frame) keeps the foam and tiles continuous across the cut.
