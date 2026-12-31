# Prometrix: "Countdown to 2027: 10 AI agents" (New Year reel, 31 Dec 2026)

**Status:** FULL v1 waiting for the owner's review (31 Dec 2026). Not yet copied to `Videos\` (only when final).
**Files:** `Prometrix - Countdown to 2027.mp4` and `Prometrix - Countdown to 2027 + Prometrix watermark.mp4` (colour P bottom-right). 9:16, 1080×1920, 30 fps, 56.23 s / 1,687 frames, −14.3 LUFS, true peak −1.1 dBFS. Covers: `cover.jpg`, `cover 3x4-safe.jpg` (frame at 55 s: "2027." with the bulb, Happy New Year!, Demo book kijiye).
**Samples:** `opening sample v1.mp4` (logo-bar wipes, rejected by the owner), `opening sample v2 (bulb).mp4` (approved with "go ahead").
**CAST:** Reel Lab project `20456be9-060e-4d0d-aa97-0689f0407fd4`. The saved timeline is the clean version; `python tl.py save full wm` adds the watermark.
**How:** HTML canvas stage (`Working files/stage/reel.html`, `render(t)` from `timing.js`), rendered in Chrome with `C:\Users\Admin\Desktop\CLIENT\_tools\pwenv` (`render.py`), assembled in CAST (`tl.py`), exported with `cast_export.py`. No AI footage, no AI people.

## What it is
The teammate's Achievers "Sorted." reel, re-made for a countdown, as the owner asked. A light bulb hangs on a string from above the frame and swings like a pendulum.
- **Left of the string:** the countdown number in white Anton; the bulb's glass is its full stop.
- **Right of the string:** first "Countdown to 2027 / 10 AI agents for your business", then each agent's name (tinted with the bulb's colour) and job line.
- **Each landing on a number** changes the bulb's colour (gold, blue, pink, green, orange, violet, red, aqua, champagne, blue, warm white), with a flash and a glass "tink" that climbs in pitch.
- **The last swing** lands "2027." with sparks, then Happy New Year!, the **Demo book kijiye** button and prometrix.ai.
- **Bottom, the whole time:** the Prometrix logo (light version, `stage/logo_light.png`) and "AI AGENTS FOR YOUR BUSINESS".

## Beats (full)
| Time (s) | Right of the string (voice) | Then lands |
|---|---|---|
| 0.35 | Countdown to 2027 · 10 AI agents for your business ("Twenty twenty-seven का countdown… दस AI agents के साथ!") | **10.** ("दस") |
| 5.4 | **LexAI** · Legal drafting · Delhi High Court | **9.** |
| 8.9 | **VIDYA** · Coaching institute, aapki awaaz pe | **8.** |
| 13.0 | **CAST** · Podcast: script se publish tak | **7.** |
| 17.3 | **PRISM** · Text · image · video · PDF · code | **6.** |
| 21.3 | **CRM** · Leads & follow-ups. Koi number invent nahi. | **5.** |
| 25.3 | **VOXA** · Calls uthaye, leads qualify kare | **4.** |
| 29.7 | **NEXUS** · 13 platforms. Ek conversation. | **3.** |
| 34.5 | **FLARE** · Reels · captions · hashtags | **2.** |
| 38.9 | **REACH** · SEO & organic growth | **1.** |
| 43.1 | **BEACON** · Google + AI search pe aapki local presence | **2027.** at 47.0, "Happy New Year! Twenty twenty-seven में… आपकी team में AI भी।" |
| 51.4 | Demo book kijiye · prometrix.ai ("Demo book कीजिए… prometrix dot AI पे!") | end 56.2 |

## Voice
- Aarush `PGnJCOJM679NpBwi71JI` (ElevenLabs v3, language_code hi, stability 0.5, no tag), played at **1.1×** (CAST audio speed, pitch kept).
- Each agent take is **split at the quiet gap after the number** (`out/split.json`, found from the loudness envelope): the number half plays as the bulb lands on it, the agent half as that agent swings in.
  - ElevenLabs' alignment times for the number words were unreliable (0.40 s in most takes).
  - a8's automatic cut fell after "Cast" and was set by hand to 0.72 s.
  - All 20 halves were transcribed clean.
- Full mix transcribed in five parts (Sarvam): word for word. Two quirks, both checked:
  - "VOXA" came out as "बॉक्सा" when the window began just before it, but "Voxa" from 25.0 s.
  - "आठ" next to "Cast" reads as "आर्ट" in a take on its own, but "आठ"/"8" in the mix.

## Claims (prometrix.ai/agents, checked 31 Dec 2026)
| Agent | Site wording |
|---|---|
| LexAI | "AI-powered legal document drafting for the High Court of Delhi" |
| VIDYA | "Coaching Institute Management Software That Runs Your Academy on Your Voice" |
| CAST | "produce high-quality podcasts from script generation to voice synthesis, editing, and publishing" |
| PRISM | "autonomously generates text, images, videos, audio, presentations, PDFs, and code" |
| CRM | "Pipeline, leads and follow-ups with AI that never invents a number." |
| VOXA | "handles inbound and outbound calls automatically qualifying leads" |
| NEXUS | "Every channel. Every metric. One conversation." / "Connect up to 13 major platforms" (the reel says "13 platforms") |
| FLARE | "generates Reels scripts, captions, and hashtag strategies" |
| REACH | "AI SEO & Organic Growth Agent" (no "rank higher") |
| BEACON | "maximize visibility across both traditional search engines and AI-driven discovery platforms" |
| CTA | prometrix.ai/book-demo |

- Not claimed: ads for BEACON (not on the site), results, "best".
- The site's WhatsApp (+91 99999 99999) looks like a placeholder: not used.

## Sound
- Voice at 1.0, with the code-made sounds at 0.55 (`sfx.py`): a swish on each swing, a thud and a glass tink on each landing, a crackle at "2027.", a pop for the button.
- Music: Pixabay music_576194 at 0.15 (licence in `Working files/source/SOURCES.txt`).

## Caption (to paste)
INSTAGRAM CAPTION
2027 aa gaya… aur aapki team mein ab AI bhi! 🎆

Countdown to 2027: Prometrix ke 10 AI agents, ek-ek karke 👇
🔟 LexAI: Delhi High Court ke liye legal drafting
9️⃣ VIDYA: coaching institute, aapki awaaz pe
8️⃣ CAST: podcast, script se publish tak
7️⃣ PRISM: text, image, video, PDF, code, har format mein content
6️⃣ CRM: leads aur follow-ups, AI jo koi number invent nahi karta
5️⃣ VOXA: calls uthaye, leads qualify kare
4️⃣ NEXUS: 13 tak platforms, ek conversation
3️⃣ FLARE: Instagram reels, captions aur hashtags
2️⃣ REACH: SEO aur organic growth
1️⃣ BEACON: Google aur AI search pe aapki local presence

2027 mein aapke business ko sabse pehle kaunsa agent chahiye? Comment mein number likhiye 👇
Save kar lijiye, apni 2027 planning ke liye. Share kijiye us business owner ke saath jo sab kuch khud karta hai.

Happy New Year! 🎉
👉 Demo book kijiye: prometrix.ai/book-demo

#HappyNewYear2027 #NewYear2027 #AIAgents #AIforBusiness #SmallBusiness #DigitalMarketing #ArtificialIntelligence #BusinessGrowth #Countdown2027 #Prometrix #AITools #MarketingAutomation #SEO #InstagramMarketing #ContentCreation #PodcastIndia #LegalTech #EdTech #CRM #VoiceAI #LocalSEO #GoogleBusinessProfile #StartupIndia #MadeInIndia #NewDelhi

KEYWORDS: AI agents for business, AI agents India, Happy New Year 2027, AI legal drafting, coaching institute software, AI podcast maker, AI content generator, AI CRM, voice AI for calls, marketing analytics AI, Instagram reels AI, AI SEO, Google Business Profile, Prometrix

YOUTUBE (same video, for YouTube)
Title: Countdown to 2027: 10 AI Agents for Your Business | Prometrix #Shorts
Description: 2027 aa gaya, aur aapki team mein ab AI bhi! Prometrix ke 10 AI agents: LexAI (legal drafting), VIDYA (coaching institute), CAST (podcasts), PRISM (content in every format), CRM (leads & follow-ups), VOXA (voice calls), NEXUS (marketing intelligence), FLARE (Instagram), REACH (SEO) and BEACON (local presence on Google and AI search). Happy New Year! Demo book kijiye: https://prometrix.ai/book-demo
Tags: Prometrix, AI agents, AI agents for business, Happy New Year 2027, countdown 2027, AI tools India, AI marketing, AI SEO, AI CRM, voice AI, AI podcast, legal AI, coaching institute software, Instagram AI

## CHECK BEFORE POSTING
- Owner OK on the final cut (clean or watermarked file).
- Post on 31 Dec or 1 Jan: a countdown reads oddly after the first week of January.
- NEXUS: the site says "up to 13 platforms"; the reel's voice and screen say "13 platforms" (the caption says "13 tak").
- The reel shows 10 of the 13 agents on prometrix.ai (FORGE, AIVA and PULSE are not in it).
- Put prometrix.ai/book-demo in the bio or the first comment.
- No AI footage and no AI people, so no "made with AI" line (the narrator is an AI voice, as in the team's other reels).
- YouTube: 9:16 and under 60 s, so it posts as a Short. "Altered or synthetic content" is not needed (nothing realistic is depicted). Not made for kids.

## Cost
| Item | ₹ |
|---|---|
| Voice, Aarush: 13 lines × 2 takes + 2 retakes of the "आठ" line, 28 takes (wallet log) | 9.74 |
| Opening sample v1, sample v2, full reel: stage renders, code-made sounds, Pixabay music, 4 CAST exports, covers | 0 |
| **Total (final)** | **9.74** (cap ₹50) |
