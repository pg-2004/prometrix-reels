<!-- How the Jugaadu Lal 2D cartoon reel was made (Dec 2026): character sheet, collage refs, Omni cartoon gags, free local effects (freeze/iris/bursts/phone inserts), SFX/music, removable narrator, loudness traps -->

# Making a 2D cartoon reel (from the Jugaadu Lal reel, 26-27 Dec 2026)

**Look and character**
- Start with a **character model sheet** (gpt-image: 4 views + 6 expressions + sidekick, "no writing of any kind"). Every first frame uses it, or an earlier frame, as the reference, and repeats the full outfit in words.
- **New characters or mascots joining a scene:** make one design sheet, then give gpt-image a **collage** (scene on the left, sheet on the right, white gutter) and say "the left panel is…, the right panel shows…; make one frame". The bots kept their exact shapes and colours this way.
- **Outfits drift in edits.** One end frame dropped his sweater vest. Naming the vest ("clearly visible over his chest and belly") fixed it.
- Ask for "keep everything important in the middle 80 percent of the width", then crop the 2:3 still to 9:16 (x 80–944).

**Omni gags**
- Frames clips of 5–6 s, locked camera, timed beats ("[1.5-2.5s] his heel lands on the laddoo…"), "snappy rubbery cartoon motion with squash and stretch", "nobody speaks any words: only cartoon sound effects and wordless grunts". Omni did slapstick (kick, slip, wind, jaw-drop, spin) well on the first try, every time.
- A Frames clip with a last frame can **smash-cut** into it halfway. It reads as a cartoon cut; time a gasp or pop on it.
- Time effects from the clip's audio onsets, then confirm with a 10 fps strip.

**Free local effects (`fx.py`: PIL frames piped to ffmpeg, uploaded with `/clips/upload`)**
- A freeze-frame punch-in with a white flash, plus a record scratch that cuts the music dead. Iris out/in (black outside a closing circle). Comic-word bursts (Impact on a jagged star) as 0.4 s overlays. Cartoon phone and post inserts (a views counter, a comment sliding up), a map pin card, an end card with the bots bouncing in.
- A running gag that pays off: Mummy's comment, twice.

**Sound**
- ElevenLabs sound effects (`sfxgen.py`, minimum 0.5 s): record scratch, rooster, sad trombone, crickets, boing, slap, whoosh per transition. Suno: a fast slapstick theme plus a warm "helper arrives" theme from the turn onwards. Silence at the low point.
- **A narrator as a removable layer:** `VO=1` adds `a_vo_*` items plus the small timing changes they need. Split a take at its pause so the punchline lands on the freeze-frame. Trim a take's first word when it repeats the line before (two "Prometrix" in a row).
- Sarvam may hear "Prometrix" as "Pro Matrix" in a short window. Check the brand word in a longer window and in the raw take before rejecting.

**Loudness traps**
- CAST brings the whole reel to −14 LUFS, so **adding a quiet scene raises everything** and an earlier peak can pass −1 dBFS. After each part, find the peak (192 kHz, 0.25 s windows) and lower that clip or effect; raise quiet clips with their own `volume`.
- A chime over a narrator's last syllable hides it. Move the chime after the word.
