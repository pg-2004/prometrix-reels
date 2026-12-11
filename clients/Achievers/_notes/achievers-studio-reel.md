<!-- Achievers Studio podcast-studio reel, project fc4cf0e1: 2026-12-05 opening sample v1 delivered (Nivaan + Kanika, 17.5 s, ₹76.46); waiting for voice pick + go; IG images are AI -->

On 2026-12-05 the user asked for a 40–50 s reel for Achievers Educational Services' podcast studio. Achievers Studio is the same client family as RightStep ([rightstep-ghar-wali-lines-reel](../../../clients/RightStep/_notes/rightstep-ghar-wali-lines-reel.md)). The website draft the user is building for them: Silver ₹999, Gold ₹1999 (adds Hollyland collar mics), Platinum ₹2999 (adds Deity mic + camera) per hour. Brand: blue #0C3FA6 / #062B73, yellow #FFC928, Anton + Caveat, "Your Story. Our Studio.", "Create · Record · Inspire".

**Instagram facts:**
- @achievers_educationalservices: tutoring and library.
- @achievers.studio: 13 followers. Every reel is an AI woman host in the set, captioned "Podcast studio on rent, DM for more information", with 0 likes.
- **Their studio images carry Gemini's sparkle watermark, so they are AI-made.** The real room is unverified; I asked for real photos.
- Thumbnails are in `CLIENT\Achievers\Week - 6-13 dec\Reel - Studio\Working files\source\instagram\`.

**Plan v1** (`…\Reel - Studio\Working files\PLAN.md`), waiting for "go":
- Hook: a home podcast attempt interrupted by a pressure cooker whistle.
- The studio powers on: a local relight animation of the photo.
- Rule of three: "Light. Mic. Camera."
- Button: "yahan koi cooker nahi".
- Then the package cards (HTML stage) and the promise "Setup humara. Kahaani aapki."
- End card: the logo and WhatsApp 98990 91521.
- Estimate ≈ ₹130; proposed cap ₹160; sample (0–16 s) ≈ ₹70.

**Open:**
- Real room photos.
- The logo file.
- Whether ₹999 includes a camera: the IG poster says HD video; the site says Platinum only.
- The studio's address.
- AI people seen from behind need the client's OK.

See [video-director-method](../../../playbook/video-director-method.md), [reel-craft-user-style](../../../playbook/reel-craft-user-style.md).

**Opening sample v1, delivered 2026-12-05.**
- Project `fc4cf0e1-b8f8-4001-9b9e-c022707c51cb`.
- Two files in the reel folder (Nivaan / Kanika), plus `NOTES - opening sample v1.md`. Billed ₹76.46.
- The user asked for a 15 s opening and gave lines word for word: see [hinglish-voice-lines](../../../playbook/hinglish-voice-lines.md).

**Method** (scripts in `Working files`):
- `make_local.py`: hook UI, power-on relight, viewfinder.
- `mix.py`: one mixed track, with the music drop on the softbox flash.
- `assemble.py`: one 30 fps picture clip with frame-exact cuts.
- `tl.py`: upload the clip and mix to CAST, add the subtitles as text items, export.
- Cooker, switch and music are Pixabay; the other SFX are synthesised.

**Next:**
- The user picks a narrator and says "go". Then: lines 5–8 (button, packages verbatim, promise, CTA), the HTML package cards and end card, and the promise shot.
- The project timeline currently holds the Kanika version.

**v2, 2026-12-05.**
- The user said the man says "Hello" twice, and the whistle "is not pressure cooker whistle".
- Fixes:
  - New take bunty_creator3_1 with one Hello. A silent 0.36 s was cut before "Aaj" (`mix.CREATOR_GAP`), and the whistle moved to 4.55 s.
  - The whistle is now the ElevenLabs SFX `el_seeti_b` (pitched ~2.3 kHz glide + steam), with the real Pixabay steam leading 0.2 s and kept under it, plus room reverb (`mix.whistle()`).
- v2 files and `Cooker whistle options (1 = in the reel, 2, 3).mp3` are in the reel folder. Total cost ₹78.86.
- The user said "current narrator is good", but which one is unclear; waiting for confirmation and "go".
- Lesson: Pixabay "cooker whistle" files are mostly flat steam hiss. The Indian seeti needs a strong pitched tone, so check for a tonal peak (~40 dB over the hiss). Gemini can't judge SFX; neutral prompts label the same sound "scream" or "record scratch".

**Full reel v1, delivered 2026-12-05.**
- Two files (Nivaan / Kanika, 40 s) + `Cover - 9x16 …jpg` + `NOTES.md` in the reel folder. Billed ₹121.62 in all.
- The user said "Go, and complete the video" without saying which narrator, so I made both.
- Second half:
  - button: the lit empty studio, music low-passed (muffled) for the joke;
  - package cards: `stage/full.html`, the website's own cards, rendered by `stage.py` with `_tools/pwenv`;
  - creators: an Omni 4 s clip from the gpt-image still `creators.png` (asset `197202e1`);
  - a yellow/blue bar wipe into the end card.
- The pipeline is `mix.py <narr> full` → `stage.py <narr>` → `assemble.py <narr> full` → `tl.py upload/save <narr>_full` → `render`.
- I dropped the website's "MOST BOOKED" badge (an unverifiable claim).
- Open items: the phone and Ramprastha are unconfirmed (`stage.py` PLACE/PHONE); the AI creators need the client's OK; the badge logo file; whether ₹999 includes a camera.
- The website draft HTML is saved at `Working files/source/website_draft.html`.
- **v2, same day:** the packages line was re-recorded as "Silver package, only ₹999…" (takes nivaan_packages3_1, kanika_packages4_3), and the subtitle was fixed to match. The v2 files are in the reel folder. Total billed ₹127.92.
