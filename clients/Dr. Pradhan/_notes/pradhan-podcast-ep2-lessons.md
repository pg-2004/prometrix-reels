# Podcast Ep 2 (Dr Pradhan): lessons from the first 50 s

- Viewers said Ep 1 "looks AI". Fixes used: a fresh room plate (soft key light, bouclé chairs, walnut table, contact shadows, slight asymmetry); every shot starts from the plate's own frame (no chained shots); film grain and a soft vignette on the whole export; both voices get a tiny room echo plus room tone; a plain host shirt with no logos.
- New poses without drifting faces: make a collage of the 8-view sheet crops and the plate, generate the pose with gpt-image from one reference, crop to 16:9, then use it as the Omni first frame.
- Omni did not block "Dr. Aditya Pradhan" in the prompt. The speech comes from the clip, then ElevenLabs speech-to-speech turns it into the clone (timing kept).
- Offline Whisper is noisy for Hindi: use `--lang hi`, never `--lang en` (it translates).
- Corner labels: on camera B (doctor) the sign sits top-right, so put the "Topic" label top-left there and the AI label top-right; on camera C do the reverse.
- Hospital is now Shalby International Hospital, Gurugram (the doctor's site still says Venkateshwar, Dwarka).
- The owner decided the lines can be written by Claude if every fact is real. Sources are in `Working files/SCRIPT.md`.

## Lessons from seconds 50-112
- **Check the sign on every new first frame.** The set's wall sign reads "Prometrix.ai / PRESENTS / The Doctor Is In". The extra poses I made with the collage method dropped the Prometrix part, so the sign changed between cuts (it also affected part of the first 50 s). Fix: make new poses with gpt-image from ONE reference frame of the correct shot ("keep the photograph exactly, change only his pose, do not remove the Prometrix.ai logo and PRESENTS"). That kept the sign and the face in the first try. Then crop the 3:2 result to 16:9 from the top (y=0) so the logo icon stays in.
- **Check medical lines against sources before voicing them.** Two lines from the first script were not supported (a claim that the blood is painless, and PSA "after 50"). Now: AUA/SUO 2023 baseline PSA at 45 to 50; CDC says smoking is the biggest bladder-cancer risk factor. Sources are listed in `Working files/SCRIPT.md`.
- Omni sometimes drops a short first word ("Haan.") from a line. Subtitle only what is heard, and check each clip with offline Whisper (use `--lang en` as a second opinion when the Hindi read is noisy; it confirms the sentence is complete).
- A clip can fail without an error message (`failed None`). Retry once with the same prompt; it worked.
- A cutaway keeps the doctor's voice running over Piyush listening, and the step card sits there (a dark soft card on the left wall, text in CAST). It avoids covering the sign or microphone.
- The room-tone file is only 60 s: loop it with 0.3 s overlaps for longer episodes.

## Lessons from seconds 112-168
- **Serious host in health talk** (owner, 28 Dec): the first frame sets the starting expression, so make serious first frames ("lips closed and relaxed, no smile, brows level or drawn together") and write "no smile or grin at any moment" in the prompt. Check smiles on a contact sheet of every host shot. Only the greeting may smile.
- **Omni can repeat a phrase** inside one line (it said "patli ho jaati hai" twice). Transcribing each clip alone catches it; the final-mix transcript is the last check. Fix: remake the clip with a shorter line and "says the whole line exactly once, never repeats a word or phrase".
- **ElevenLabs quota:** one speech-to-speech take of a 6 s line costs about 150 credits (about 25 credits per second, two takes per line). Check the balance before a segment; on 28 Dec the quota ran out (5 credits left).
- Where two sources disagree (his website vs Harvard/NKF on painless kidney stones), say only what both agree on.
- A cutaway to Piyush with a card works well in a 3-column row (3 steps) or a 2x2 grid (4 items) over his dark shirt; it does not hide his face, the sign or the microphone.

## Lessons from the last segment (28 Dec)
- **HTML clips are now part of every podcast** (owner): list cards on the side of the doctor shot, recap on Piyush, end card. Ep 2 files: `stage/visual_ep2.html` + `visual_ep2.py`. Time each row from the clip's own speech (ffmpeg silencedetect plus Whisper), because the speech-to-speech voice keeps that timing.
- **CAST can hiccup:** the studio list call timed out, then clip requests got `409 no_brand` (not billed), then the server restarted and two clips stayed "generating" forever. Retry only on 409/connect errors, never after a timeout (the clip may exist); after a restart, re-queue clips that sit "generating" much longer than the others (about 2 min each).
- Do not put promises on an end card that nobody confirmed ("with a new doctor").
- **Overage:** after "credits added" the key still showed 5 credits left; a few minutes later the account showed usage above the limit (overage on) and calls worked. Check `/v1/user/subscription` (character_count vs character_limit) before and after a voice run.
- Labels on card shots: put "AI-generated video" and the topic label on the side opposite the HTML card, both at x 0.262 (card on the right) or both at the right (card on the left).
- CAST's Size slider shows em / 0.065 as a percentage and cannot go below 31% (0.02 em). For anything smaller (a tiny disclosure label), make a PNG and use it as an overlay (min width 0.03).
- Keep the topic label in one fixed corner for the whole video; choose a corner no card uses (top left), and move cards instead.
- If `tl.py render` dies with a connection error, check GET /render before posting a second render.
