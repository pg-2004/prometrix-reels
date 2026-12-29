# PLAN: "Jugaadu Lal ki Dukaan" (Prometrix animated comedy reel)

**Status:** 29 Dec 2026: **FINAL = full v4** = v3 with 0–15.4 s at 1.15× (speedhead.py); copied to Videos, replacing v3. Before that, 29 Dec: FINAL = full v3 (owner approved; copied to Videos). 28 Dec: full v3 done (the v2 script with a new mix: clip sound down clip by clip, narrator levelled and louder, music −10%; see the notes), waiting for the owner. Earlier the same day, v2: Owner feedback on v1: (1) the opening music (0–15 s) was too loud, so m1/m2 went 0.32/0.28 → 0.15; (2) the narrator script was not impactful, so it was rewritten as punchlines (vo.py keys n1a–n17, picks in tl.py VO_PICK; on-screen texts follow it in VO mode). The freeze was held 2.0 s (fx.py freeze2), the rooster dropped under the voice, the trombone moved after "तीनों मम्मी के!". Voice cost ≈ ₹40.
Before that: 27 Dec 2026: full v1 done (90.8 s, with narrator). See `../Jugaadu Lal Ki Dukaan - notes.md`. Earlier: 26 Dec 2026. The owner said "start the reel" and asked for a 15 s sample with real cartoon feel (funny moments, cartoon transitions, cuts, music, SFX).
**Opening sample v1 done (17.5 s, about ₹135):** `../Jugaadu Lal Ki Dukaan - opening sample v1.mp4`. CAST project `42155d52-28c6-405f-abed-3e591a5c021a`.
- Beats: hook chaos (A) → record scratch + freeze-frame punch-in "Ek aadmi. Poora business." → iris out/in → "Subah 7 baje" shutter gag with DHAD!/DHAMM! bursts (B) → "Aur marketing? Woh bhi khud." laddoo slip, TAKK! (D) → phone insert "3 views", "Mummy ♥ Bahut badhiya beta!" + sad trombone (E).
- Files: `studio.py` (stills/clips), `fx.py` (free local effects: freeze, iris, phone, bursts), `sfxgen.py` (ElevenLabs SFX), `music.py` (Suno), `tl.py` (timeline), `cast_export.py` (run with `CAST_BACKEND` set).
- On-screen font is Biryani (chunky, white with a dark outline) instead of the usual Times serif, to look like a cartoon title. Easy to switch back.
- QC: 524 frames = 17.47 s at 30 fps; −14.0 LUFS, peak −2.6 dBFS; clip audio checked: grunts only ("hmm", "oye"), no words.

**Owner: "good, continue for next 15 seconds".** Part 2 done 26 Dec (about ₹125): `../Jugaadu Lal Ki Dukaan - sample v2 (0-34s).mp4`, the whole reel so far (33.9 s).
- 17.2 s slide-left whoosh → **Google gag** (F): a customer glued to her phone walks past him into the neighbour's shop; jaw-drop boing; "Google pe? Dikhte hi nahi."
- 22.0 s **Facebook gag** (G): one-finger typing, the parrot falls asleep, TAKK! on the last key, horror → **post insert** (G_post, local): "Naya stock aa gaya!!!" with a blurry photo of his own thumb, crickets in silence, then "Mummy ♥ Beta, ye kya hai?" (the running Mummy gag).
- 28.3 s slide-up whoosh → **pamphlet gag** (H): the cyclist ignores him, a gust takes the whole stack, CHAPAK! as one pamphlet slaps onto his face. "Aur advertising? Pamphlet!"
- QC: 1018 frames = 33.93 s; −14.0 LUFS, peak −1.4 dBFS; clip audio: grunts only.
- **Optional narrator (owner, 26 Dec):** the cartoon is fast and viewers may not read the text, so try a few sentence-style voice lines, easy to remove. `vo.py` (Bunty `nwj0s2LU9bDWRKND5yzA`, v3, Hindi, stability 0.0, `[playful]`), 7 lines × 2 takes, all transcribed; `bunty_l7_1` rejected ("pamphle"). `VO=1 python tl.py` adds them as `a_vo_*` items; plain `python tl.py` gives the no-narrator cut back. With VO the first line is split so "...पूरा business!" lands on the freeze after the scratch, the "3 views" phone holds 4.0 s (2.79 s without), the rooster is shortened, the trombone moves after "मम्मी का", music ×0.75, hook clip 0.6. No line over the crickets beat. Export: `../Jugaadu Lal Ki Dukaan - sample v3 (0-35s) WITH voiceover.mp4` (1054 frames = 35.13 s, −14.0 LUFS, peak −1.1 dBFS). **The CAST timeline currently holds the VO version.**
- **Lesson:** CAST's export brings the whole reel to −14 LUFS. Adding quieter scenes (part 2) made it raise everything, and part 1's slide-whistle and kick went to −0.1 dBFS. Fix: raise the quiet clips' own volume (`VOL` in `tl.py`) and lower the peaky effects, then re-measure the true peak.
**Format:** 9:16, about **90 s**. An animated cartoon with a silent-comedy feel, posted as an Instagram collab with clients.

---

## 1. The idea in one line
A sweet, clumsy shopkeeper runs his **whole business alone**: shop, Instagram, Google, Facebook, pamphlets and phone calls. It nearly breaks him. Prometrix's AI agents take the marketing off his hands, so he can go back to the one thing he's good at: his customers.

## 2. Why this works for Instagram reel viewers
- **Sends (shares) are the signal that reaches new people.** Instagram's head, Adam Mosseri, names watch time, likes per reach and **sends per reach** as the key Reels signals. Every small-business owner knows someone like "Jugaadu Lal" (or is him). The aim is a "this is literally you 😂" share. The caption asks for it: *"Tag that one friend who does everything himself."*
- **Wordless comedy works with the sound off and in every language.** The film is mostly mime, grunts, music and sound effects. It plays the same for a Hindi, Tamil or English audience, which matters because it will sit on many different clients' profiles.
- **Hook in the first second:** the first frame is already chaos, with no slow intro and no logo first. (On our own product videos the logo opens. For a comedy reel, a logo first would kill the hook. The logo comes at the turn.)
- **Watch time:** each gag lasts 4–6 s and gets bigger than the one before, so viewers stay to see what goes wrong next. There's a sad pause before the turn, and the ending loops back to the start, which encourages rewatches.
- **About 90 s, not longer.** Long reels are allowed, but every extra second has to earn its place. The scene list below adds up to about 90 s. If the opening sample shows it drags, we cut gags rather than stretch.

## 3. Not Mr. Bean: our own character
Mr. Bean is a copyrighted, trademarked character tied to a real actor, Rowan Atkinson. Copying his look, name or voice in a commercial ad is a legal risk, and Omni blocks real names and likenesses anyway. We keep the **style** (silent physical comedy, an innocent face, a gentle and clumsy man) and make an **original character**:

- **Name:** **Jugaadu Lal**. Everyone in India knows the type: a man who fixes everything with jugaad.
- **Look (2D cartoon):**
  - a short, round man with a big round head, a tiny neat moustache and huge expressive eyes behind oversized round glasses;
  - one stubborn curl of hair sticking up;
  - a mustard-yellow half-sleeve sweater vest over a white shirt, a pen behind his ear, brown sandals.
- **Deliberately different from Mr. Bean:** no tweed jacket, no red tie, no teddy bear and no green Mini.
- **Sidekick: Tota,** the shop's green parrot. Tota reacts, squawks "Trrring!" back at the phone, and laughs at him.
- **His shop: "Lal General Store",** a small, colourful Indian kirana and gift shop on a busy lane.
- **Art style:** clean 2D cartoon with bold outlines, flat warm colours and soft shading. It should feel like a premium kids' TV cartoon, not photoreal.

## 4. Story beats (timed)

The **Screen** column is the shot (Omni, from a controlled first frame). The **On-screen text** column is CAST text items in a big white serif. The **Sound** column is SFX, grunts and music.

| Time | Screen | On-screen text | Sound |
|---|---|---|---|
| **0–3 s HOOK** | Mid-chaos close-up. Jugaadu holds a phone to each ear and a third in his mouth, while filming a reel on a phone taped to a broom. Tota squawks. | **"Ek aadmi. Poora business."** | Three ringtones at once, a parrot squawk, a busy-comedy music sting |
| 3–9 s | Smash cut to 7 AM. He opens the shop shutter (it jams; he kicks it; it flies up), sweeps, then hangs the "OPEN" sign upside down. | small top-left label: *7:00 AM* | Bouncy pizzicato music, shutter rattle, a proud "Hmm!" |
| 9–15 s | A customer comes in. He serves them happily: he's genuinely good at this. The customer smiles. | — | A warm cash-drawer "ting" |
| **15–22 s Gag 1: Instagram** | He films a reel of a product. He trips, the broom-tripod falls and the phone lands on his face. Then he posts it. The view counter shows **3**, and the comment is "❤️ Mummy". | *Marketing* (small, top) | Thud, a sad trombone "wah-wah", Tota laughing |
| **22–29 s Gag 2: Google** | Outside, a customer looks at their phone, walks right past his shop and enters the neighbour's. Jugaadu waves desperately from the door. | *Google pe kaun dhundhega?* | Footsteps, a door chime next door, his deflated "Arre…" |
| **29–35 s Gag 3: Facebook** | He types a post with one finger, very slowly. He hits the wrong button and it posts a blurry photo of his own thumb. | *Facebook* | Slow keyboard clicks, a "whoosh-pop" sent sound, his gasp |
| **35–42 s Gag 4: Ads** | He hands out pamphlets on the street. A gust of wind takes the whole stack, and they rain down on him. One sticks to his glasses. | *Advertising* | Wind, paper flutter, a muffled grunt |
| **42–50 s Gag 5: Everything at once** | Back inside: three phones ring, a customer waits, the laptop beeps and the pressure cooker whistles. He spins in a circle with the curl of his hair bouncing. The camera pulls back on the chaos. | — | Everything layered; the music speeds up |
| **50–57 s LOW POINT** | Night. The shop is empty. He sleeps on the counter beside the laptop; a cold cup of chai sits there. Tota quietly puts a tiny blanket on him. The music stops. | **"Business badhana hai… par kiski help le?"** | Silence, a clock ticking, one soft sigh |
| **57–62 s TURN** | His phone lights up on the counter with a notification glow. He wakes and squints. The **real Prometrix logo** (composited, not drawn by Omni) rises from the screen: its four bars grow and float up as four little glowing light-bots. | logo reveal (our real SVG animation) | A soft magical chime, then a warm new theme begins |
| **62–80 s PROOF** (four 4–5 s beats) | Each light-bot takes one job off him:<br>**1. BEACON** fixes his shop's Google profile, and a pin glows on the map.<br>**2. FLARE** sets the phone on a proper tripod and edits a reel; script and caption cards fly in.<br>**3. PULSE** schedules Facebook posts on a calendar.<br>**4. REACH** dusts off his website and polishes its search listing.<br>All real UI and screens are **composited** (Omni never draws UI). | Each agent's name and one line from prometrix.ai, small, under the bot. For example: **BEACON · Google Business Profile** | One "bloop" per bot, the theme building |
| **80–86 s EMOTIONAL PROMISE** | Daytime. Jugaadu stands relaxed behind his counter, giving a customer his full attention and laughing with them. Tota is calm on his shoulder. The light-bots work quietly in the background. | **"Aap apna kaam kijiye. Marketing hum sambhalenge."** | The warm theme at its peak |
| **86–90 s CTA + LOOP** | The camera pans down the lane. **The collab clients' shops are drawn as cartoon storefronts with their real names** (see §5), each with a little light-bot at the door. The camera ends on the shop next door, where a new owner is juggling three phones. Jugaadu walks over and hands him a phone showing the Prometrix logo. This loops to the start. | End card: big **Prometrix** logo, one button: **"Demo book kijiye · prometrix.ai"** (to be confirmed: see open items). The colour P watermark sits bottom-right. | Music button, a final parrot "Trrring!" |

**Voice:** none, apart from Jugaadu's grunts, "Arre…", "Hmm!" and sighs. All of his sounds come from **one ElevenLabs voice and sound-effects set** dubbed over the mouth movements, because Omni changes a character's voice between clips. Optional: one closing line by a human voice ("Prometrix. Aapke business ka AI partner.").

**Label:** "Animated with AI" sits small on screen, and the caption carries "Some scenes in this video were made with AI."

## 5. The collab plan: up to 5 clients per post
- **Instagram's limit:** one post can have **up to 5 collaborators** plus us, so 6 profiles in all. A larger limit (16) has been reported in testing but isn't confirmed. Each client must **accept the invite** before the reel shows on their profile.
- **So we make one master reel plus "street editions".** The first 86 s stays the same. Only the last 4 s lane pan changes: each edition shows the 5 shops that are collaborators on that post.
  - Edition 1: for example Dr. Pradhan, TCT, Achievers, Konkan, Kreo.
  - Edition 2: for example Creative Hands, Voxa, Axiona, Edu-consultancy, RightStep.
  - Edition 3: for example Jaladhara, ZRPL, The Gist, and others.
  - Each client is happy because their own shop appears in "their" version.
- **Post the editions 4–7 days apart, not on the same day**, so they don't compete with each other for the same viewers.
- Every client has to agree to (a) the collab and (b) their name or logo on a storefront. Two clients need extra care: **Dr. Pradhan and TCT are doctors**, so NMC advertising rules apply. Their storefront can show only the clinic name, with no claims.

## 6. How it's made
1. **Character sheet** (gpt-image via CAST `/assets/generate`): Jugaadu front, ¾ and side views, 6 expressions, plus Tota. The owner approves this before anything else is made, because every shot depends on it.
2. **Set sheet:** the shop interior, the shop front and the lane, all in the same art style.
3. **First frames per shot:** a collage of the set and the character as the one reference (the Achievers lesson). Repeat the full character description in every prompt. Start each shot from a **clean** early frame, not a chain of shots (the podcast lesson: chained shots get darker and muddier).
4. **Omni 1.2 Frames** clips of 4–8 s each, with a locked camera unless the shot needs a move. Prompts say "no writing of any kind anywhere", give colours in words, and state counts ("three phones, one parrot").
5. **Composited in CAST:** the Prometrix logo animation, all agent names, the UI screens on his phone and laptop, the "3 views / ❤️ Mummy" screen, the storefront client names, and all text.
6. **Sound:** ElevenLabs sound effects (ringtones, squawks, thuds, grunts), ElevenLabs Music for the two themes (a busy comedy theme and a warm Prometrix theme). Omni's own audio is muted wherever it adds stray voices.
7. **Build:** a **new Reel Lab project**, with the whole timeline in the CAST editor. Export with `cast_export.py`, and count the frames.
8. **QC:** a contact sheet; the character's face and outfit compared shot against shot (the curl, the glasses, the vest colour); no stray text from Omni; about −14 LUFS; claims re-checked.

## 7. Claims (only what prometrix.ai says)
These were checked against prometrix.ai/agents on 19 Dec 2026 for the DM ad, and must be re-checked before the final.
- **BEACON:** Google Business Profile and local presence.
- **FLARE:** Instagram reel scripts, captions and hashtags.
- **PULSE:** Facebook ideas, writing, scheduling and analytics.
- **REACH:** keyword research, content optimisation and technical audits.
- **CAST:** video, from script to publishing.

What we will **not** show:
- view counts going up, "more customers" numbers, rankings or any results;
- Prometrix answering **calls, doing sales or servicing**: the site doesn't claim these. In the story, calls stay his and become manageable, and the "servicing" (his craft) is what he gets back.

## 8. Cost (estimate) and cap
| Item | Estimate |
|---|---|
| Omni: about 20 shots, about 110 s of usable footage, about 175 s generated with retakes, at ₹7/s | ~₹1,225 |
| Images: character and set sheets plus about 25 first frames with retries (~50 images) | ~₹75 |
| ElevenLabs sound effects and grunts (~40) | ~₹100 |
| ElevenLabs Music (2 themes) | ~₹50 |
| Each extra street edition (5 storefront stills plus one 5 s pan) | ~₹50 per edition |
| **Total for the master reel plus 3 editions** | **about ₹1,600** |

The owner said there's no money cap. The repo rule still asks for a number, so the **suggested cap is ₹2,500**, and the exact cost is reported after every step.

## 9. Order of work (the gate)
1. The owner says **go** on this plan.
2. **Character sheet plus shop set** (about ₹15). The owner approves Jugaadu's look.
3. **Opening sample: 0–22 s** (the hook, the morning and the Instagram gag; about ₹250). The owner judges whether it's funny and whether the character stays the same across shots.
4. The full master reel, then QC.
5. Street editions, once clients have said yes.
6. Deliver the master and the editions, with the colour-P watermark file, captions, covers and notes.

## 10. Open items for the owner
1. **Character:** OK with the name "Jugaadu Lal", the mustard vest and the parrot sidekick? Or another name or look?
2. **CTA:** "Demo book kijiye · prometrix.ai", WhatsApp, or a comment keyword ("HELP" in the comments → we DM them)? A comment keyword also raises engagement.
3. **Which clients**, and in which editions? Who asks them for consent?
4. **Closing line:** fully silent, or one human voice line at the end?
5. **Language of the few on-screen lines:** Hinglish (as written), or English for the editions on non-Hindi clients' profiles?

## Part 3 (27 Dec): 35 → 60.5 s, with music, effects and narrator (about ₹205)
The owner: "continue next 25 seconds of this reel, with the audio and voice too". Export: `../Jugaadu Lal Ki Dukaan - sample v4 (0-60s) with voiceover.mp4` (1816 frames = 60.53 s, −14.1 LUFS, peak −1.1 dBFS). The CAST timeline holds this VO version.
- **J, everything at once:** three phones, an impatient old uncle with a stick, the pressure cooker whistles, he juggles the phones and spins with spiral eyes. "Sab kuch… ek saath!" / VO "फ़ोन, customer, cooker... सब एक साथ!". Fast music.
- **K, night** (fade to black in): asleep on the counter, the parrot lays its handkerchief over him like a blanket. Music stops; clock and crickets only. Yellow text + soft VO "Business बढ़ाना है... पर किसकी help लें?".
- **L, the turn** (Frames: K's last frame → `L_end` made from a collage of the night frame + `bot_sheet.png`): the phone glows, four light-bots (the logo's four rising bars: ice-blue → cyan, no legs) pop out and line up; smash-cut as he jolts awake (gasp). The real **Prometrix logo chip** (`brand/prometrix_logo_chip.png`, composited) pops in on the word "Prometrix" of VO "तभी... आया Prometrix!". Warm theme (`warm_music_1.mp3`, Suno) starts with the phone's glow.
- **M, BEACON** (from a collage of the lane frame + bot sheet): the cyan bot polishes his shop board, a red map pin drops onto the roof, thumbs-up, he claps. Text "BEACON / Google Business Profile"; VO "BEACON संभालता है आपकी Google Business Profile." (claim from prometrix.ai/agents).
- **N_map** (local, `fx.py map`): the pin drops on his shop on a cartoon map; listing card "Lal General Store · Kirana store · Open now · Directions / Call". No ratings, no results.
- Rejected: `L_end_raw` (he lost his vest; fixed by naming the vest in the prompt), `bunty_l10_1` ("Pro Matrix").
- Bot assignment so far: BEACON = the tallest cyan bot. Next: FLARE, PULSE, REACH with the other three.
