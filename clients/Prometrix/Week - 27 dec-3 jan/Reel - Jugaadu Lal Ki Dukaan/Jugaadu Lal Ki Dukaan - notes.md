# Jugaadu Lal Ki Dukaan: notes

**Client:** Prometrix (our own reel), to be posted as Instagram collabs with clients.
**File:** `Jugaadu Lal Ki Dukaan - full v4.mp4` (9:16, 1080×1920, 30 fps, 89.5 s / 2686 frames, with narrator, −14.0 LUFS, true peak −1.4 dBFS). Covers: `cover.jpg`, `cover 3x4-safe.jpg`. (`full v1` = first script, `full v2` = new script with the old mix, `full v3` = new mix at normal speed.)
**CAST:** Reel Lab project `42155d52-28c6-405f-abed-3e591a5c021a`. The timeline holds the narrator version (`VO=1 python tl.py`; plain `python tl.py` removes the narrator and goes back to the v1 texts).
**Status:** full v4 (v3 with the opening sped up) waiting for the owner's review (29 Dec 2026). `Videos\` still holds v3, which was approved as final on 29 Dec, until the owner approves v4.

## v2 (owner feedback 28 Dec 2026)
1. "Music in the first 15 s is too loud": the opening music tracks were halved (0.32/0.28 → 0.15, then ducked ×0.75 under the voice).
2. "The script is not impactful and doesn't grab attention": the narrator was rewritten as short punchlines, with a joke on every scene and on-screen text matching every line:

| Scene | Narrator (Bunty, eleven_v3) |
|---|---|
| Hook | "Owner भी यही… salesman भी यही… और marketing team भी… यही!" (freeze held 2.0 s so "यही!" lands as the iris closes) |
| Laddoo | "अब Instagram star भी बनना है!" |
| 3 views | "तीन views… और तीनों मम्मी के!" + sad trombone |
| Google | "Google पे दिखते नहीं… तो customer पड़ोसी का!" |
| Facebook | "Facebook post… एक उँगली से!" |
| Pamphlets | "और advertising? Pamphlet… और हवा!" |
| Chaos | "फ़ोन, customer, cooker… अकेला आदमी, क्या-क्या करे?" |
| Night | "मेहनत पूरी… फिर भी business वहीं का वहीं। किसकी help लें?" |
| Logo | "तभी… entry हुई Prometrix की!" |
| Agents | "BEACON… Google पे आपकी दुकान, एकदम चमकती हुई!" · "FLARE… reels का script, caption, hashtags, सब ready!" · "PULSE… Facebook posts लिखे भी, schedule भी!" · "REACH… आपका SEO, पूरा set!" |
| Promise | "आप दुकान संभालिए… marketing हम संभालेंगे।" |
| Loop | "जुगाड़ बंद… Prometrix शुरू!" |
| End | "आज ही demo book कीजिए… prometrix dot AI पे!" |

34 takes, 2 per line, all transcribed word-perfect; picked takes are in `tl.py` `VO_PICK`. The whole mix was transcribed again after export: every word comes through.

## v3 mix (owner feedback 28 Dec 2026: "animation loud, voiceover low, music −10% only")
- Clip sound set clip by clip from its measured loudness, about 9 dB under the narrator (e.g. G typing 2.0 → 0.5, B shutter 0.8 → 0.4; quiet clips O/P/R/S changed little). The owner's own editor changes were kept: A 0.05, freeze 0.35, iris 0.4, record scratch 0.05, CTA text without padding.
- Every narrator line levelled to the same loudness (gain 0.94–1.55 per take): the spoken parts now measure −12.1 to −13.6 LUFS everywhere (v2: −11.4 to −16.1).
- Music 10% under v2 relative to the voice. The sad trombone went 0.75 → 0.4 (it was louder than the voice).
- Result vs v2: the gaps between lines (clip sound + music) are 3.4 dB quieter on average, and up to 15 dB at the hook.

## v4 (owner 29 Dec 2026: "speed up the first 15 seconds to 1.15x")
- Everything up to the phone insert (reel 0–15.4 s in v3: clips A, freeze, iris, B, D) plays at CAST `speed` 1.15. The voice lines, music and sound effects in that part get the same speed (pitch kept), and the texts and bursts are squeezed to match, so every joke still lands on its picture. The part now ends at 13.39 s, and everything after it is 2.0 s earlier than in the timings below (subtract 2.0 from every time from 15.4 on).
- `Working files/speedhead.py` does the retiming. `tl.py` applies it in narrator mode (`HEAD=1` turns it off). The voice at 1.15× still transcribes word-perfect.

## What it is
An original 2D cartoon with a silent-comedy feel (not Mr. Bean: our own character). Jugaadu Lal runs his shop and all its marketing alone, and every attempt goes wrong. At night the parrot covers him with a handkerchief: "Business badhana hai… par kiski help le?" His phone glows, four light-bots (the four rising bars of the Prometrix logo) appear, and the real Prometrix logo pops in. BEACON, FLARE, PULSE and REACH each take one job. He gets back to his customers: "Aap apna kaam kijiye. Marketing hum sambhalenge." He passes Prometrix to the panicking bakery owner next door ("Jugaad nahi… Prometrix!"). End card: logo, bots, **Demo book kijiye**, prometrix.ai, "Animated with AI".

## Timings
| Time | Beat |
|---|---|
| 0–3.6 | Hook: four phones, broom selfie stick. "Owner bhi yahi… salesman bhi yahi…" |
| 3.6–5.6 | Record scratch, freeze-frame punch-in "…marketing team bhi yahi!", iris out |
| 5.6–10.7 | "Subah 7 baje": shutter jams, DHAD!, flies up with him, DHAMM! |
| 10.7–15.4 | "Ab Instagram star bhi banna hai!": laddoo slip, TAKK! |
| 15.4–19.4 | His reel: 3 views, "Mummy ♥ Bahut badhiya beta!", sad trombone |
| 19.1–23.9 | Google: the customer walks past into the neighbour's shop |
| 23.9–30.3 | Facebook: one-finger typing, TAKK!, thumb-photo post, crickets, "Mummy ♥ Beta, ye kya hai?" |
| 30.2–35.8 | Pamphlets: the wind takes them, CHAPAK! |
| 35.8–41.4 | Everything at once: phones, uncle, cooker, spiral eyes |
| 40.8–46.8 | Night: the parrot's blanket. "Mehnat poori… business wahin ka wahin." |
| 46.8–52.9 | Phone glows, the bots rise, he jolts awake, Prometrix logo |
| 52.7–61.3 | BEACON: board polished, map pin; listing card |
| 61–76.3 | FLARE, PULSE, REACH |
| 76.1–82.1 | "Aap dukaan sambhaliye. Marketing hum sambhalenge." |
| 81.7–87.1 | Loop: the bakery owner, "Jugaad band… Prometrix shuru!" |
| 86.7–91.5 | End card: Demo book kijiye · prometrix.ai · Animated with AI |


## Claims (prometrix.ai/agents, checked 27 Dec 2026)
- BEACON: "Local Presence Intelligence Agent… manages and optimizes a business's digital presence" (Google Business Profiles).
- FLARE: "generates Reels scripts, captions, and hashtag strategies".
- PULSE: "automates your Facebook content ideation, writing, scheduling, and analytics".
- REACH: "AI SEO & Organic Growth Agent". Said only as "SEO"; the site's "rank higher" is left out on purpose (no ranking promises).
- CTA: the site has a "Book a Demo" page (`/book-demo`).
- Not shown: call answering, sales, results, ratings, view counts going up.

## Caption (Hinglish, to paste)
Owner bhi yahi, salesman bhi yahi… aur marketing team bhi yahi! 😅
Reel pe 3 views (teeno Mummy ke ❤️), Google pe dikhte nahi, aur pamphlet? Hawa mein. 🌬️

Mehnat poori… phir bhi business wahin ka wahin? Ab jugaad band.
Prometrix ke AI agents aapki marketing sambhalte hain:
📍 BEACON: aapki Google Business Profile
🎬 FLARE: Instagram reels ke scripts, captions aur hashtags
📅 PULSE: Facebook posts likhna aur schedule karna
🔎 REACH: aapka SEO

Aap dukaan sambhaliye… marketing hum sambhalenge.
👉 Aaj hi demo book kijiye: prometrix.ai

Tag karo us dost ko jo sab kuch khud karta hai! 👇

This video is animated with AI.

#Prometrix #SmallBusiness #DigitalMarketing #AIMarketing #LocalBusiness #InstagramMarketing #GoogleBusinessProfile #BusinessOwner #MarketingAgency #ShopOwner #Entrepreneur #DelhiBusiness

KEYWORDS: small business marketing, AI marketing agents, Google Business Profile, Instagram reels, Facebook posts, SEO, digital marketing for shops, Prometrix

## CHECK BEFORE POSTING
- Final cut: full v3 (approved by the owner on 29 Dec 2026).
- For collab posts: up to 5 collaborators per post; each client must accept the invite. Client storefront "street editions" are not made yet (they need each client's OK first).
- The demo link (prometrix.ai/book-demo) should be in the bio or the first comment.

## Cost
About ₹740 in all (estimate): Omni ~90 s generated (about ₹630), about 25 images (about ₹40), ElevenLabs narrator 34 takes for v1 + 34 takes for the v2 script, plus sound effects (about ₹80), 2 Suno tracks. Effects, inserts, phone screens and the end card were rendered locally for free.
