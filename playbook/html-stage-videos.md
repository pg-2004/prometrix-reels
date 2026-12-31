# HTML-stage videos: explainers and how-tos built from real product screens

This is how the Kreo explainers (KreoDental, KreoPhysio, KreoPMS), the VIDYA explainer and the Jaladhaara app how-to reels were made. **No Omni and no AI footage.**
- The picture is a web page that animates the **real screens** of the product.
- Chrome records it frame by frame.
- The ElevenLabs voice, a music bed and the watermark are laid on in CAST's editor, which also exports.

## When to choose it (decide this yourself, without being asked)

Pick the HTML stage when the video is about **software or an app**: a product explainer, a "how to download and register" reel, a feature tour, or a brand film for Prometrix or one of its agents. The owner has said:
- Kreo: **"I don't want Gemini generation in video."** Use real screens, never AI people. See `clients/Kreo/_notes/kreodental-explainer-video.md`.
- Prometrix's own site: no AI people, the logo opens, then problem → answer beats on real UI, with a warm human voice. See `clients/Prometrix/_notes/prometrix-brand-video-style.md`.

Pick Omni (AI footage) for services and real-world businesses: a clinic, a restaurant, an EV, a studio. Mixing the two is fine.

## Examples to copy (complete build files are in this repo)

| Film | Folder (`Working files/`) | What it shows |
|---|---|---|
| KreoDental explainer v4 (16:9, 84 s): **the best and most complete one** | `clients/Kreo/Week - 6-13 dec/KreoDental Explainer Video (16x9)/` | logo intro, agent cards, real app screens with taps, rings and a voice chip; billing, WhatsApp, Voice Agent; pacing tools |
| KreoPhysio and KreoPMS explainers (16:9, 86 s) | `clients/Kreo/Week - 6-13 dec/KreoPhysio …` and `… KreoPMS …` | the same method on a public app build (no source code) |
| Jaladhaara Survey Booking how-to (9:16), in 7 languages | `clients/Jaladhara/Week - 29 nov - 5 dec/Reel - Survey Booking App, Download & Register/Working files*/` | phone-shaped stage, client screenshots, step title and progress dots, one folder per language |
| Jaladhaara Expert, Malayalam (9:16) | `…/Reel - Expert App, Download & Register/Working files (Malayalam)/` | redrawing a bottom band (`band.html`) over a finished video |

The VIDYA explainer's build files were lost. Its full script and storyboard survive at `clients/Prometrix/VIDYA Explainer Video (16x9)/`, and the method is in `clients/Prometrix/_notes/vidya-explainer-video.md`.

## The pipeline (Kreo explainer files)

1. **Plan** (`PLAN.md`): the beats in the order a real working day runs, the voice lines, which screen each line shows, and the cost (voice only, usually ₹15–30). Wait for **"go"**. Make an opening sample (about 60 s) first.
2. **Get the real screens, with demo data only:**
   - **App you have source for** (KreoDental): clone it, run only the frontend (`npx vite --port 5181` in `frontend`). **Never run their backend:** it writes to live patient data.
   - **App with no repo access** (KreoPhysio, KreoPMS): the public built app, downloaded with curl, is in `clients/Kreo/_apps/` and is served by its `serve.py` (KreoPMS on 127.0.0.1:5182/pms/, KreoPhysio on 5183).
   - **The capture:** `cap.py` opens the app in Chrome with Playwright, answers every API call from `fixtures.py` (a fictional clinic, fictional people), **blocks every outside host**, and takes 2× screenshots into `cap/`. A `steps_*.json` file clicks, fills and waits through a flow, and `box` saves element boxes into `cap/boxes.json`, used for the stage's rings and taps.
   - **App with only client screenshots** (Jaladhaara): use the screenshots the client gave (`src/`), in the app's real wizard order.
   - **VIDYA:** a demo tenant of the real product, never live data.
   - **Always:** fictional names, phones and emails, and no real patients or students.
3. **Voice** (`vo.py`): ElevenLabs `eleven_v3`, `with-timestamps`. Voice IDs are in `playbook/voices.md` (Nivaan for Kreo and VIDYA). Make 2 takes per line, transcribe each and pick one. The word times go to `vo_words.json`.
4. **Pace** (`pace.py`, `warp.py`): trim long silences, using **one pacing rule for the whole film** (the owner notices if only part is sped up). `warp.py` maps old time to new, so the stage's timing table needn't be rewritten.
5. **Stage** (`stage/opening.html` + `warp.js`): one HTML page with a `render(t)` function driven by a timing table `T`, set from the voice's word times.
   - It draws the logo build, headlines (English headline plus a serif sub line), the real screen in a window with camera moves, taps, rings, voice chip and waveform.
   - Fonts come from Google Fonts (Archivo, Inter, Instrument Serif, IBM Plex Mono), so **you need internet while rendering**.
6. **Render** (`render.py`):
   - `python render.py stills 3 12.5 40`: check 10–15 stills first.
   - `python render.py video <seconds> <name>`: drives `render(t)` frame by frame at 30 fps in Chrome (`channel="chrome"`) into ffmpeg H.264, writing `out/<name>.mp4`.
7. **Music bed** (`bed.py` / `bed_v2.py`): a soft pad made with numpy. The owner's rules for Kreo:
   - music only, at volume 0.35;
   - **no tap, ring or pop sound effects** ("too much tung tung");
   - keep whooshes away from the start of a voice line.

   ElevenLabs Music (used for VIDYA) needs the owner's OK.
8. **Assemble in CAST** (`tl.py`): upload the stage clip and the voice takes to a new Reel Lab project, then build the timeline:
   - one video item, muted;
   - the voice items at their times;
   - the pad;
   - the watermark overlay (colour P: x 0.957, y 0.935, w 0.034, opacity 0.8 on 16:9).

   Save and export, then count the frames and check loudness (about −14 LUFS). Because the timeline is in CAST, the owner can still edit it in the editor.
9. **Deliver:** the MP4, a cover, and a notes file (what's on screen when, voice, cost, open items). Put lessons into the client's `_notes/`.

## Setup on a new machine

- **Google Chrome** installed. Playwright drives the system Chrome.
- **A Playwright Python environment:** `python -m venv pwenv`, then `pwenv\Scripts\pip install playwright httpx numpy`. No browser download is needed with `channel="chrome"`. Run `render.py` and `cap.py` with `pwenv\Scripts\python.exe`.
- **Node.js** (`npx vite`), only for apps run from source.
- **ffmpeg:** the scripts use CAST's bundled one (`backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/…`). Fix the path if CAST isn't at `D:\My Agent\CAST`.
- **Access to the product:**
  - The KreoDental source is `git@github.com:KREOhealth/KreoDental-agent.git` (the GitHub account needs access).
  - KreoPhysio and KreoPMS are public builds, already in `clients/Kreo/_apps/`.
  - For other Kreo agents (KreoDerma, KreoSight, KreoENT), save the public build the same way.
  - VIDYA needs the VIDYA code and a local demo tenant (ask the owner).

## Lessons the owner taught

- Keep one even pace and one tone through the whole film. A `[softly]` tag on the last line changed the voice's tone, so keep `[warmly]` throughout.
- Long list lines sound choppy. A conversational question works better ("And the phone? It's covered too…").
- Every feature shown must really exist in the app. Flag website claims the app doesn't have (VIDYA's "AI doubt resolution").
- The real screens are the proof: show the actual flow (tap → result), not a mock-up.

## Lessons from the Prometrix DM ad (9:16, 19 Dec 2026)

See `clients/Prometrix/_notes/dm-ad-customer-kahan-dhundta.md`.

- **9:16 phone stages: zoom once, then scroll inside the screen.** Moving the phone to follow content pushes it under the top-left logo. Fix the phone top at about y 200 at 1.2×, and scroll the screen's content instead. Add a white status-bar strip that fades in when the content scrolls, so nothing slides under the notch.
- **Keep the screen's active content in the top ~1000 px** of a 1212 px screen. Below that, a navy bottom fade gives the CAST serif lines a clean band.
- **Build a grid of every screen from stills.** `render.py thumbs` renders each screen at its final state and screenshots `#screen`, with the fades and labels hidden, into `stage/img/g*.png`. Run it before the video render.
- **Transcribing a mix:** start the window at least a second before the line. A window cut right at the first syllable made Sarvam hear "Prometrix" as "Pro Matrix", while the same mix with lead-in read correctly.

## Lessons from Inside the Patient's Mind (16:9 film, 28 Dec 2026)

See `clients/Prometrix-why_branding/_notes/`.

- **Cues come from the voice, not hand-typed times.** `make_timing.py` places whisper word times (`stt_words.json`) by the VO placements in `tl.py` and writes `stage/words.js`. The stage calls `cue("did this doctor")`, so a new voice or take re-times the whole film by itself.
- **No per-frame film grain.** Fresh random noise every frame made a 76 s clip **604 MB** (CAST's upload failed with a 500). PNG screenshots of noisy frames also made the render take hours. A temporal denoise (`hqdn3d=4:3:9:7`, CRF 18) rescued that clip at 48 MB.
- **Render with JPEG screenshots in resumable 10 s chunks** (`render.py video` writes `out/chunks/<name>/NNN.mp4` and joins them). About 0.11 s a frame against several times that with PNG. One render died silently at 61 % under `| tail`, which hid the exit code, so always count the frames before uploading.
- **Particle head:** sample points inside an SVG profile (`Path2D` + `isPointInPath`) plus points along its outline. They fly in from random positions, and a camera push through them reads as flying into the mind. Fade points as they grow and cap glow radii, or the frame washes out grey.
- **Long films (7–8 min) in one stage:** keep the main page for the intro and principle 1, and put every later scene in `stage/scenes.js` as `{dom(t), canvas(t, ctx)}` objects. Each scene is cued only from its own voice section (`SECTIONS` in `words.js`), so re-timing one section never shifts another. Make the scene's root `display:none` when it is off: a hidden parent does **not** hide children set to `visibility:visible`, and leftovers from one scene showed up in the next.
- **Check every cue before rendering:** `render.py check` renders every 0.25 s without screenshots and lists phrases not found inside their own section. Hyphenated words are one cue word (`plain-language`, `peak-end`), and apostrophes count (`doctors'`).
- **Placeholder timing before the voice is approved:** `make_timing.py` estimates word times for unvoiced sections (letters per word plus punctuation pauses, calibrated on the real takes, pace 0.92). The whole film can be built and reviewed silent; the real takes re-time it later.
- **CAST upload limits:** audio up to **40 MB** (a 7.5 min WAV is 87 MB, so send 320 kbps MP3); videos up to **150 MB** (`CAST_REEL_VIDEO_UPLOAD_MAX_BYTES`) and **600 s**. A 7.5 min 1080p stage was 174 MB at CRF 16 and fit at CRF 18.

## Lessons from Creative Hands "Gallery Spin" (9:16 art portfolio reel, 29 Dec 2026)

See `clients/Creative Hands/Week - 27 dec - 3 jan/Reel - Gallery Spin/` (notes and `Working files/`). It is an HTML stage for a real-world business, built from the client's own artwork, with no AI.

- **Logo build from a flat logo file:** `cut_logo.py` keys out the white and cuts the logo into parts. Each pixel goes to the first part that claims it, so the parts stack back into the exact logo. Fill in whatever sits behind other parts (the palette behind the brush) or it shows holes while they fly in. Keep solid light areas opaque.
- **Beat grid first:** start the music at a bar line (kicks from the 35–160 Hz onset envelope) so every cue is `bt(n) = n × beat`. Then the logo parts, ring steps, swaps and tags all land on the beat.
- **3D ring without WebGL:** each card is a DOM element placed by JS on a circle (`x = R·sin φ·s`, back cards higher and smaller, `perspective() rotateY`). Step one card per 2 beats, easing into each stop.
- **CSS `mask-image: url()` needs http**, not `file://`: `render.py` serves `stage/` from a local `ThreadingHTTPServer`.
- **Measure layout only when visible** (a `display:none` parent gives width 0). Run any layout function after the fonts have loaded.
- **Re-render only changed chunks:** delete the affected `out/chunks/<name>/NNN.mp4` and run again.
- **Cover:** `render.py cover <t>` renders the frame with the bottom line fully written, so a mid-animation export frame isn't used.

## Lessons from the RAG explainer (9:16 side project, 30 Dec 2026)

See `side-projects/Reel - AI Aapki PDF Kaise Padhti Hai (RAG)/`. It's a format remake of an Instagram tech explainer, done as an HTML stage with an ElevenLabs voice.

- **"Make this exact reel" from someone else's account:** keep the format (structure, order of scenes, look, pacing), but write our own script and on-screen words, swap in our own example (their HR policy became a car-insurance policy), use a generic chat UI instead of a real product's logo, and drop their handle. Watch the reference by seeking a Chrome `<video>` with JS every 3 s and zooming screenshots (the reel's audio can't be heard this way, so the script has to be ours anyway).
- **3D without WebGL on a 2D canvas:** a `pr(p)` that yaws, pitches and divides by depth (focal ~1150) plus camera keyframes `[t, yaw, pitch, dist, target]` eased between cues was enough for vectors from an origin, a wireframe database cube, 600 clustered points, a query arrow, nearest-neighbour lines and index hops. Sort points by depth, size them by `F/depth`, skip anything closer than 0.6.
- **Cue words in Devanagari work:** `cue('l14', 'पाँच')` matches the ElevenLabs alignment words directly; `render.py check` lists any misses.
- **Audio maths on a full-length track:** `np.convolve` with a 0.3 s window over 128 s of 44.1 kHz audio ran for more than 5 minutes; use a cumulative-sum moving average (`movavg` in `mix.py`), which takes milliseconds. Loudness: a voice with sharp peaks loses about 1 dB to the limiter, so loop measure → gain → look-ahead limit (−2 dBFS) until within 0.15 dB of −14 LUFS. `loudnorm` single-pass and `alimiter` both landed about 1 dB short.
- **PowerShell:** don't name a helper `R`; it's the `Invoke-History` alias, and every call fails. Do multi-string replacements in a small Python script.
- **Same voice, new style:** a second stage page (`stage/whiteboard.html`) reads the same `words.js`, so a full restyle costs ₹0 and keeps every cue in sync. `render.py` picks the page with `STAGE=whiteboard.html` and the frame rate with `FPS=60`.
- **Whiteboard sketch engine (canvas only):** `wob(id, pts)` densifies a polyline with seeded wobble (cached per id, so the strokes don't shimmer between frames); `stroke(id, pts, prog)` draws only the first part of it, so it draws itself; `write()` reveals handwriting with a clip; highlighter swipes use `multiply`; sticky notes drop in with a back-ease. A marker pen is drawn at the tip of the stroke being drawn (keep `ctx.getTransform()` with the tip so it follows strokes inside a phone or sticky). In this style, use a 2D "meaning map" instead of 3D.
- **60 fps:** about 2× the render time (~17 min for 128 s of the DOM stage, less for canvas only) and about 1.2× the file size. **Mux without `-shortest`:** it trimmed the last 2 frames. `apad` + `-shortest` with a copied video stream never ended. Pad the audio in numpy to exactly the video's length instead (`video_len()` in `mix.py`).

## Lessons from Edu "The Admission Maze", 3D HTML (9:16, 31 Dec 2026)

See `clients/Edu-consultancy/Week - 27 dec-3 jan/Reel - Admission Maze/Working files/html/`. It replaced an Omni reel (a toy pawn in a tabletop maze) with a real-time **Three.js** scene, because the camera was locked and only one object moved. Remaking it cost ₹0 and avoided Omni sliding the pawn through walls.

- **When a "miniature world" reel can be HTML:** the camera is locked (or moves along a planned path), the objects are simple (walls, pawns, buildings, lamps) and the motion is exact (a route through corridors). Code beats Omni there: no retries, exact timing on the beat, and any change re-renders for free.
- **WebGL renders fine in Playwright Chrome:** launch with `--ignore-gpu-blocklist --enable-gpu --use-angle=d3d11`. Create the renderer with `preserveDrawingBuffer: true` so screenshots catch the frame. The Iris Xe GPU drew 1080×1920 with soft shadows, bloom and a tilt-shift pass in about 0.2 s a frame.
- **Vendor Three.js** (`npm pack three`, then copy `build/three.module.js` + `three.core.js` and only the addons you need) and use an import map, so the render never depends on a CDN.
- **Look:** use ACES tone mapping. Set the bloom threshold **above** the lit walls (1.6 on a HalfFloat target), or white walls glow. Use emissive only for lamps and the guide line. Keep the fog start beyond the camera distance, or the whole scene goes grey. ACES dulls bright yellow, so use `#ffb300` with a little emissive for a brand-yellow object.
- **Maze generator:** a growing tree (70 % newest cell, 30 % random) gives long corridors with many branches. Score seeds for the story (dead ends low-left / mid-right / high-left, even leg speeds), then pin the winning `SEED` so the maze never changes.
- **Motion:** a rounded-corner polyline with arc-length lookup. A pawn that hits a wall eases in and arrives at speed, so the impact frame equals the sound-effect time. Then a damped bounce back and a wobble lean.

## Kinetic-type countdown with a pendulum (Prometrix "Countdown to 2027", 31 Dec 2026)
- **Copy the reference's mechanic exactly when the owner names a reel** ("same visual and same type"). The first sample used a new device of my own and was rejected; the close copy of "Sorted." with a different hanging object (a bulb) was approved.
- **One take, two moments:** to make a voice line say the number on one beat and the rest on the next, split the take at its quiet gap (loudness envelope, below peak −30 dB) and place the halves as two CAST audio items with `trim_in`/`trim_out`. Transcribe both halves before building on them.
- **Light changes on a beat:** a per-landing colour list, a radial glow drawn before the text (it lights the wall), and a short flash `exp(-(t - land) * 7)` read clearly in a 270 px contact sheet.
