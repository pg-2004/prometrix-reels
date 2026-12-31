# Prometrix: "Countdown to 2027: 10 AI agents" (New Year reel), plan v1 (31 Dec 2026)

**Status:** plan, waiting for the owner's "go", the budget cap and the open choices below.

**Brief (owner, 31 Dec):** a New Year countdown reel for Prometrix's agents. The countdown idea comes from the teammate's Konkan "Countdown to 2027" reel. The look comes from the teammate's Achievers Studio "Sorted." reel (kinetic type, one moving object that wipes each line and lands as its full stop, a punchy young voice), but it must not be the same as that reel.

**What the two references do (watched 31 Dec):**
- **Konkan, 26 s:** a title, then 10 → 1 (one product per number, a big gold numeral, a picture, one fact), then 0 → fireworks → "2027 Happy New Year!", then an end card with the CTA. Calm voice only at the end.
- **Achievers "Sorted.", 26.7 s:** plain deep blue, Anton type. A yellow mic swings like a pendulum, wipes each spoken question into "Sorted." and comes to rest as its full stop. Short lines first, then longer ones. The brand stays small at the bottom.

## The idea
A 10 → 1 countdown in which **each number turns into one Prometrix agent**, ending on **"2027."** and "Demo book kijiye".

**Our own moving object (not a pendulum):** the **rising bar from the Prometrix logo**. On every beat:
1. the big number lands (Anton, white);
2. the tallest cyan logo bar **shoots up from the bottom like a signal meter** and wipes the number into the agent's NAME;
3. the bar shrinks and **comes to rest after the name as its full stop**. The one-line job of the agent fades in below in pale blue.

At 0, **all four logo bars rise together** (the logo mark), burst into fireworks made of tiny bars in the four logo blues, and settle as the full stop of **"2027."**. "Happy New Year!" appears in serif italic (the owner's style for the emotional line). Rising bars = growth, which fits a New Year wish.

**Look:** midnight navy with a soft blue glow and a few slow sparkles (New Year, not the Studio's flat blue). Names in white Anton; job lines in pale blue; the bar in Prometrix cyan.
- **Top left:** a small "COUNTDOWN TO 2027" label, with 10 tiny bars that fill one per agent.
- **Bottom, the whole time:** the Prometrix wordmark, small.
- No footage, no AI people (the Prometrix brand rule).

## Beats (about 34 s, 9:16). Each beat lasts as long as its voice take (as in "Sorted.")
| # | Screen: NAME + job line | Voice (Hindi, English words in Latin) |
|---|---|---|
| intro 0–2.5 s | **Countdown to 2027** / 10 AI agents for your business | "2027 का countdown… दस AI agents के साथ!" |
| 10 | **LexAI.** Legal drafting · Delhi High Court | "दस… LexAI. Legal drafting!" |
| 9 | **VIDYA.** Coaching institute, aapki awaaz pe | "नौ… VIDYA. आपकी आवाज़ पे चले academy!" |
| 8 | **CAST.** Podcast: script se publish tak | "आठ… CAST. पूरा podcast!" |
| 7 | **PRISM.** Text · image · video · PDF · code | "सात… PRISM. हर format में content!" |
| 6 | **CRM.** Leads & follow-ups. Koi number invent nahi. | "छह… CRM. Leads और follow-ups!" |
| 5 | **VOXA.** Calls uthaye, leads qualify kare | "पाँच… VOXA. Calls उठाए, leads qualify करे!" |
| 4 | **NEXUS.** 13 platforms. Ek conversation. | "चार… NEXUS. तेरह platforms, एक conversation!" |
| 3 | **FLARE.** Reels · captions · hashtags *(10th agent: owner to choose)* | "तीन… FLARE. Reels, captions, hashtags!" |
| 2 | **REACH.** SEO & organic growth | "दो… REACH. SEO!" |
| 1 | **BEACON.** Google + AI search pe aapki local presence | "एक… BEACON. Google और AI search, दोनों पे आपका business!" |
| 0 | bars burst → **2027.** / *Happy New Year!* | "Happy New Year! 2027 में… आपकी team में AI भी।" |
| end, about 4 s | Prometrix logo · "Naye saal mein, team mein AI bhi." · button **Demo book kijiye** · prometrix.ai · small "13 agents on prometrix.ai" | "Demo book कीजिए… prometrix dot AI पे!" |

**Order:** from the most specialised to the ones every small business needs, so the countdown builds to BEACON at number 1.

## Claims (prometrix.ai/agents, checked 31 Dec 2026)
| Agent | Site wording the line rests on |
|---|---|
| LexAI | "AI-powered legal document drafting for the High Court of Delhi" |
| VIDYA | "Coaching Institute Management Software That Runs Your Academy on Your Voice" |
| CAST | "produce high-quality podcasts from script generation to voice synthesis, editing, and publishing" |
| PRISM | "autonomously generates text, images, videos, audio, presentations, PDFs, and code" |
| CRM | "Pipeline, leads and follow-ups with AI that never invents a number." |
| VOXA | "handles inbound and outbound calls automatically qualifying leads" |
| NEXUS | "Every channel. Every metric. One conversation." / "Connect up to 13 major platforms" |
| FLARE | "generates Reels scripts, captions, and hashtag strategies" |
| REACH | "AI SEO & Organic Growth Agent" (the site's "rank higher" is left out: no ranking promises) |
| BEACON | "Local Presence Intelligence Agent… maximize visibility across both traditional search engines and AI-driven discovery platforms" |
| Demo | prometrix.ai/book-demo, "See Prometrix in action" |

- **Not claimed:** "Ads" or "digital marketing" for BEACON, because the site doesn't say that for BEACON. No results, no "best", no numbers beyond the site's.
- **Not used:** the site's WhatsApp, +91 99999 99999, which looks like a placeholder.

## Sound
- **Voice:** a punchy young Hindi male, like the Studio reel. Default: Aarush `PGnJCOJM679NpBwi71JI` (v3, language_code hi, stability 0.5, no tag), the voice the owner liked in "Sorted.". Option: a short audition of 3 voices (about ₹1). 2 takes per line, transcribed with Sarvam.
- **Code-made sounds (₹0):**
  - a clock tick on each number;
  - a rising "whoop" when the bar shoots up;
  - a soft thud when it lands as the full stop.
- **At 0:** a firework crackle (code-made, or an ElevenLabs effect for about ₹1).
- **Music:** a light, upbeat bed at a low level under the voice (₹0).

## How it is made
- `stage/reel.html` with a `render(t)` timing table built from the picked takes (the "Sorted." method: `timing.py` → `reel.html` → `render.py` in Chrome at 30 fps).
- A **new** CAST Reel Lab project holds the picture, the voice, the sounds, the music and, in a second file, the colour P watermark.
- Export with `cast_export.py`. If CAST's export fails again (PoolTimeout, see CAST-ISSUES), mix locally from the same timeline, as the teammate did.

## Cost (estimate)
| Item | ₹ |
|---|---|
| Voice: 13 lines × 2 takes (Aarush was about ₹0.18 a take) | about 5 |
| Optional voice audition, 3 voices | about 1 |
| Firework effect (optional) | about 1 |
| Picture, sounds, music, CAST export | 0 |
| **Total** | **about ₹5–8** |

Proposed cap: **₹50**.

## Timing
It's 31 Dec. After "go": an opening sample (intro + 10, 9, 8) in about 45 minutes, and the full reel about 1.5 hours after the sample is approved. It can post tonight before midnight, or on the morning of 1 Jan.

## Open items (owner)
1. "Go", and the budget cap (₹50 proposed).
2. **The 10th agent.** The list had 9 different names (VOXA twice). The site has 13 agents. Choose one of: **FLARE** (Instagram reels, captions, hashtags; default), **AIVA** (tracks your brand in AI search engines), **FORGE** (LinkedIn), **PULSE** (Facebook).
3. **Voice:** Aarush, as in "Sorted." (default), or a 3-voice audition.
4. **BEACON's line:** the site describes local presence on Google and AI search, not ads. The line stays to the site's words unless the owner sends a source for "ads".

## Progress
- 31 Dec: owner "go, use FLARE and Aarush, ₹50 cap". CAST project `20456be9-060e-4d0d-aa97-0689f0407fd4` (state.json).
- Voice: 13 lines × 2 takes + 2 retakes of 8 = 28 takes, **₹9.74** (wallet log). Picks: intro_2, a10_2 (a10_1 said "leg se aaye"), a9_2, a8b_1, a7_1 (a7_2 "saath prizn"), a6_2, a5_1, a4_1, a3_1, a2_1, a1_1, zero_2, cta_1.
  - "आठ" next to "Cast" transcribes as "आर्ट" in every take; cut alone it transcribes "8", and in the full mix "आठ". Kept a8b_1.
  - The lines run longer than planned (47.5 s of speech), so the voice plays at **1.1×** (CAST audio speed, pitch kept): full reel about 52 s, not 34 s.
- Opening sample v1 (intro + 10, 9, 8): 15.1 s, 453 frames, −14.2 LUFS, peak −1.3 dBFS, CAST export OK. Mix transcribed word-perfect; each name lands inside its wipe.
- Music: Pixabay music_576194 (team's licensed set, see source/SOURCES.txt) at 0.15. Sounds code-made (sfx.py).
- 31 Dec, owner on sample v1: "No not good ... just like Achievers Studio's Sorted reel make same visual and same type, in place of Sorted show the countdown number, and on each turn one agent name ... the string hanging, on each full oscillation the light changes, at the end of the string a bulb which changes the light."
  - **v2 = the "Sorted." mechanic**: a light bulb on a string swings like a pendulum; left of the string the countdown NUMBER (white Anton, the bulb's glass as its full stop), right of it the title, then each agent's name (tinted with the bulb's colour) and job line. The bulb's light changes colour each time it lands (one full oscillation), with a flash and a rising glass "tink". Last landing: "2027." + sparks, Happy New Year!, Demo book kijiye, prometrix.ai.
  - The same voice takes, each split at the quiet gap after the number (out/split.json; a8's auto-cut fell after "Cast", set by hand to 0.72 s; all 20 halves transcribed clean): the number half plays as the bulb lands on it, the agent half as that agent swings in. No new voice cost.
  - v1 files kept as `stage/reel_v1_bars.html`, `timing_v1_bars.py`, `sfx_v1_bars.py`.
  - Opening sample v2 (bulb): 16.2 s, 486 frames, −14.3 LUFS, peak −1.1 dBFS, CAST export OK; mix transcribed word-perfect, "दस / नौ / आठ" each inside its landing. Full reel will be about 56 s.
