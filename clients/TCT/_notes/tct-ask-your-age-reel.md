<!-- 3rd TCT reel (week 6–13 Dec 2026), Ask Your Age; CAST project b826b9e3; v4 63.0 s delivered 2026-12-07 with Vanishree voice (TCT said Alisha was slow and dull); disclosure placeholders open -->

Plan v1 written 2026-12-04; user said "go"; the opening sample (hook + intro + 40s, 22.6 s) was delivered the same day.

**Sample build:**
- CAST project `b826b9e3-7aaa-434b-8ea5-81cfcffb5d50`.
- `make_base.py` cuts Blinky/Smiley out of the client's sheets onto plain paper (base.png / empty.png). Every decade clip is Frames base → base, so the clips join seamlessly; the intro is empty → base. Both use @blinky/@smiley refs.
- `pic.py` draws the card (numeral roll, SAME LIST? stamp, flips, columns, ticks); `bed.py` makes the plucks + SFX; `tl.py` adds the VO, ink subtitles and the logo overlay top-centre (w 0.25).
- Voice: Alisha (ElevenLabs library ftDdhfYtmfGP0tFlBYA1, eleven_v3, en). Riya Rao vYENaCJHl4vFKNDYPr8y is the alternative; Monika and Tripti came out British.
- Cost so far ₹117.22: Omni 16 s ₹112, voice ₹5.22.
- **Full v1 (same day, after "continue go"):**
  - 57.7 s, −14.0 LUFS, 1731 frames.
  - Hook re-voiced without the [short pause] tag (alisha_hook_5).
  - Decade clips: 50s 7 s, 60s 8 s, 70+ 7 s, each base→base. A section longer than its clip holds the resting pose.
  - The share beat is drawn (cut-out sprites hop, four mini cards); the welcome is a 4 s Omni clip from base_door.png (line-art door drawn in make_base.py).
  - The end card is drawn: logo, line, ink "Save the series" pill, bracketed disclosure placeholders, AI line.
  - Total ₹306.04: Omni 42 s ₹294, voice ₹12.04.
  - Delivered in the client folder with cover.jpg and notes.md.
- **Omni lesson:** the 70+ and welcome clips drew the paper as a sheet on a tan desk (dark frame edge) even from a base first frame. pic.py blends a 34 px edge band (70 px feather) back to paper.
- Gemini again hallucinated on-screen text ("Welcome to the Caring Touch" in the welcome clip); a frame grab showed none.
- **Open:** doctors' names/qualifications/reg. nos. (then redraw the end card only), medical sign-off, AI-line and location wording; at 57.7 s it is over the brief, so the share beat (−4.4 s) is the trim.

**Paths**
- Plan: `C:\Users\Admin\Desktop\CLIENT\TCT\Week - 6-13 dec\Ask Your Age reel\Working files\PLAN.md`.
- Campaign PDF: `...\Week - 6-13 dec\Caring_Touch_Campaign_Plan_Ask_Your_Age.pdf`. It sets the paper/ink/coral/teal palette, says no photos or patients, and says intervals come from Dr. Neeraj and Dr. Payal.

**Plan**
- About 52 s: hook (the numeral rolls, the checklist stays stuck), then intro, then 40s/50s/60s/70+ cards (2 checks per column, no intervals), then "send this to your parents", then a welcome at the clinic door, then an end card (save the series) with a disclosure block and an AI line.
- The card is drawn exactly in PIL. Smiley and Blinky come from Omni clips (~34 s), using refs from TCT projects 563b18cb / f1af4bf7.
- Estimate ₹255–300; a 12 s sample costs ~₹60.

**NMC 6 Oct 2026 rules applied** (read from news reports; the PDF wouldn't open)
- No "book now" CTA, because that counts as soliciting.
- Disclosure of name, qualifications and registration number.
- An AI-made label.
- Dr. Tara is dropped, because AI may not impersonate a doctor.
- Whether the rules cover dentists who are registered only with the DCI is unclear.

**Open with client**
- Doctors' registration details.
- Medical sign-off.
- AI label wording.
- Contact details in the caption only.
- English VO, or Hinglish too.

Related: [tct-instructions-not-included-reel](../../../clients/TCT/_notes/tct-instructions-not-included-reel.md), [tct-teeth-whitening-reel](../../../clients/TCT/_notes/tct-teeth-whitening-reel.md), [video-director-method](../../../playbook/video-director-method.md), [reel-craft-user-style](../../../playbook/reel-craft-user-style.md)
- **v2 (user feedback, same day):** added a 20s card before the 40s (AAO: one complete eye exam in your 20s; wisdom teeth + cleaning; needs doctor sign-off) and dropped "new card every Tuesday" (the end VO and button are now "Save this for your next check-up").
- **Blinky's voice "changed" at the end:** Omni gave the welcome line a sweet girl voice while Blinky's mouth was open. A remake with Blinky speaking got a girl voice again. Fix: dub both of Blinky's lines with ElevenLabs "Teddy Twinkle" (XjGYkUkzth8BPs29fmcV), mute Omni's voice spans (`pic.DUB`), and verify by cross-correlation. Gemini's voice comparisons and pitch were useless here.
- v2 is 65.8 s; total cost ~₹400 (Omni ₹378).

- **v3 (2026-12-07):** the user edited v2 in the CAST editor (logo end, disclosure cover + editable disclosure text, welcome subtitle), then asked for longer last two sections. Welcome 4.03→6.5 s, end card 4.2→6.2 s, total 70.24 s, ₹42.
  - The welcome is `out/welcome4.mp4` (welcome2 + welcome3b minus its first frame); `pic.DUB` is keyed `welcome4`.
  - The timeline came from `tl3.py`: the user's saved timeline (`out/timeline_user_2026-12-07.json`) with end-tied items shifted. **Don't use `tl.py save full`; it would wipe the user's edits.**
  - **Lesson:** a Frames clip that has @mention references (roles_in_prompt, so no Omni `task`) did NOT start on its first frame; the pose reset, so it's useless as a continuation. Drop the refs/mentions, and the lone first frame gets image_to_video and joins exactly. Omni 1.2 native extend adds a fixed 10 s (₹70), too much for a short top-up.
- **v4 (2026-12-07):** TCT said the voice was "slow and dull". Alisha was 1.67 w/s; the colons and commas in the age-card lines became pauses, and an upbeat [cheerful] tag made her *slower*.
  - The user picked **Vanishree** (TmPeb2hSxdVrThJLywkg) from a 4-voice sample pack and kept the Eyes/Teeth labels.
  - The reel is 63.0 s; ₹15.87 for the voice.
  - `retime.py` maps every drawn event word by word (Alisha → Vanishree alignment) and speeds the clips piecewise; it writes out/retime_v4.json, which pic.py loads (moving it away renders v3 again).
  - `tl4.py` maps the live timeline through the same map.
  - Backups: out/pic_v3_backup.py and out/bed_v3_backup.py.
