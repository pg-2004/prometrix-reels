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
