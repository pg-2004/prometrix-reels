<!-- Prometrix "Jugaadu Lal Ki Dukaan" 2D cartoon reel (26-27 Dec 2026): own character (not Mr. Bean), wordless comedy + optional Bunty narrator, light-bots = logo bars, full v1 90.8 s, CAST 42155d52, ~₹700 -->

# Jugaadu Lal Ki Dukaan (cartoon reel)

Folder: `Week - 27 dec-3 jan/Reel - Jugaadu Lal Ki Dukaan/`. CAST project `42155d52-28c6-405f-abed-3e591a5c021a`. Full v1 (90.8 s) made 27 Dec 2026, waiting for the owner's review.

**What the owner asked for:** a Mr. Bean-style animated cartoon for Prometrix, as long as the story needs, to be posted as collabs on many clients' profiles. "No time limit, no money cap."

**Decisions:**
- **Not Mr. Bean** (a copyrighted character tied to a real actor): our own character, Jugaadu Lal (round glasses, one curl, mustard vest) and his parrot. Character sheet: `Working files/char_sheet.png`.
- The owner liked the 15 s sample ("good, continue"), then asked for **a few sentence-style narrator lines**, because the cartoon is fast and viewers may not read the text. Keep it removable. Voice: Bunty (`nwj0s2LU9bDWRKND5yzA`, `[playful]`), one short line per gag, matching the on-screen text, never over the crickets beat. The owner then asked to continue "with the audio and voice too", so the narrator stays.
- **The Prometrix agents are four light-bots shaped and coloured like the logo's four rising bars** (`bot_sheet.png`): BEACON = tallest cyan, FLARE = smallest ice-blue, PULSE = light sky-blue, REACH = bright sky-blue. The real logo is always composited (`brand/prometrix_logo_chip.png`).
- CTA: **"Demo book kijiye · prometrix.ai"** (owner, 27 Dec).

**Open:** owner review of full v1; client "street editions" for collab posts (needs each client's OK; at most 5 collaborators per post).

How it was made: see [cartoon-reel-method](../../../playbook/cartoon-reel-method.md).

## Owner feedback on v1 (28 Dec 2026) and what changed in v2
- **Opening music too loud.** Action-cartoon music under a narrator must sit low: m1/m2 at 0.15 (before the ×0.75 duck), not 0.3. Check the first 15 s by ear, because CAST's −14 LUFS normalizer lifts a quiet mix back up.
- **The narrator script was "not impactful".** v1 described the scenes ("Ek aadmi… poora business"). v2 gives every scene a **punchline** in short Delhi Hinglish, with the joke word last and timed to the visual gag: "तीन views… और तीनों मम्मी के!", "Pamphlet… और हवा!", "Google पे दिखते नहीं… तो customer पड़ोसी का!". The pain is named once ("मेहनत पूरी… फिर भी business वहीं का वहीं"), the turn is announced ("तभी… entry हुई Prometrix की!"), and the slogan is a flip of the hero's name ("जुगाड़ बंद… Prometrix शुरू!"). On-screen text repeats the same words.
- Hold a freeze-frame longer (2.0 s) rather than squeeze a punchline into it.
- **v3 mix (same day): "animation loud, voiceover low".** Mix by measurement, not by ear-guess: measure each clip's used part and each VO take (ffmpeg ebur128 integrated), then set the clip gain = (−23 − clip LUFS) dB and the VO gain = (−14 − take LUFS) dB. The narrator then sits about 9 dB over the scene sound and every line comes out the same loudness. Check by comparing old vs new loudness in the VO windows and in the gaps between them. Before saving a timeline, GET it from CAST and diff it against the script, because the owner may have edited it in the editor (here: hook clip 0.05, scratch 0.05, CTA text). Patch the live timeline instead of rebuilding it.
