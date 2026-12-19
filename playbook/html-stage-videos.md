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
