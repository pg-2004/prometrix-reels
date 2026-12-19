# Prometrix DM ad: "Customer aapko kahan dhundta hai?", plan v2, about 60 s (19 Dec 2026)

**Status:** full reel v1 made on 19 Dec 2026 (60.5 s, Kanika, demo business). Total cost ₹16.56, all for voice. Waiting for the owner's review. See `../Customer Aapko Kahan Dhundta Hai - notes.md`.
**v2:** the teammate asked for about a 1-minute reel instead of 30 s. Each place now gets its own beat, saying what Prometrix does there. Separate beats were added for websites, ads and the monthly report.

**Idea:** a customer looks for a business in many places. Each place appears on a phone screen, with the Prometrix agent or team that looks after it and one line on what we do there. Everything comes together at the end: "Har jagah. Ek team." This ad sells the digital marketing service as one package:
- the agents: BEACON, REACH, FLARE, PULSE and CAST;
- the team's work: social media, ads, websites, and Google Business Profile audits and posts.

**Format:**
- 9:16 Instagram and Facebook reel or ad, about 60 s.
- Hinglish voice.
- For business owners: clinics, shops and local services in Delhi NCR.

**Look:** per [prometrix-brand-video-style](../../../_notes/prometrix-brand-video-style.md) and [html-stage-videos](../../../../../playbook/html-stage-videos.md).
- An HTML stage with motion graphics and real screens. No Omni and no AI people.
- A deep navy background, with the Prometrix colours from the site's logo: white "Pro", cyan "met", and the rising bars.
- One phone in the centre whose screen changes at every beat. Within a beat, the screen shows the work happening: a post appears, a profile item is ticked, a reel plays. That keeps 6–7 s beats alive.
- The agent's name as a small sans label in the top-right corner, for example "BEACON · Google Business Profile".
- The big Prometrix wordmark sits top-left from the first frame. The hook comes first, not a logo intro, because this is an ad; the logo is also big on the end card.
- A **short serif keyword** in the bottom band (y 0.85–0.93) for each beat, for example "Google Business Profile". It's a heading, not a subtitle of the voice.

## Beats (about 60 s)

The voice lines are drafts, to be read for meaning by a Hindi speaker before recording.

| Time | On the phone | Label (top right, sans) | Voice (calm, `[warmly]`) | Bottom (serif) |
|---|---|---|---|---|
| 0–4 s | A search bar types "dentist near me", and the results appear | — | "Aaj customer aapko kahan dhundta hai?" | **Customer aapko kahan dhundta hai?** |
| 4–12 s | A business profile on Maps: an audit ticks through it (photos, hours, category), then a new post goes up | BEACON · Google Business Profile | "Sabse pehle, Google pe. Hum aapki Google Business Profile ka audit karte hain, regular posts daalte hain, aur ranking pe kaam karte hain." | **Google Business Profile** |
| 12–18 s | A Google search with a list of results; one result is highlighted | REACH · SEO | "Phir search. Sahi keywords, achha content, aur website ka technical audit." | **Search mein dikhiye** |
| 18–24 s | The result opens a clean, mobile-friendly website; it scrolls to a "Book appointment" button | Websites · our team | "Aur jab woh click kare, toh ek saaf website mile. Woh bhi hum banate hain." | **Website** |
| 24–31 s | Instagram: a reel plays, then the caption and hashtags appear | FLARE · Instagram | "Instagram pe reels, captions, hashtags. Planning se posting tak." | **Instagram** |
| 31–37 s | Facebook: a post with comments, then a small schedule calendar | PULSE · Facebook | "Facebook pe regular posts, sahi time pe scheduled." | **Facebook** |
| 37–43 s | A podcast episode playing, with a waveform | CAST · Podcast | "Aur podcast bhi. Script se lekar awaaz aur editing tak." | **Podcast** |
| 43–49 s | A "Sponsored" ad in the feed, then a simple campaign card | Ads · our team | "Aur jab aur logon tak pahunchna ho, toh ads. Hamari team chalati hai." | **Ads** |
| 49–53 s | A monthly report page: views, calls, posts | Report | "Har mahine ek report. Kya hua, saaf-saaf." | **Monthly report** |
| 53–57 s | All the screens slide into a grid | — | "Har jagah aapko dikhna hai. Yeh kaam hum sambhalte hain." | **Har jagah. Ek team.** |
| 57–62 s | End card: big Prometrix logo; "Social media · Ads · Websites · Google Business Profile"; a **Book Demo** button; prometrix.ai | — | "Prometrix. Demo book kijiye." | (as listed) |

- The voice stays calm and spoken, never announced, with no `[excited]` tag. It uses one tone throughout (`[warmly]`).
- The voice's word times set when each screen changes. If the lines run over 60 s, the reel runs longer; pauses are never squeezed to fit.
- Two voices for the owner to choose between by ear: **Nivaan A** (Prometrix's voice in the VIDYA reels) and **Kanika**.

## What goes on the phone screens: needs the owner's choice

- **A (recommended): real Prometrix client work, with the client's OK.** For example:
  - TCT's Google profile and a TCT reel;
  - an episode of The Doctor Is In;
  - a website and an ad campaign we made;
  - a page of a real monthly report, with numbers blurred or shown with the client's OK.

  This is real proof.
- **B: a fictional demo business** (for example "Sharma Dental Care", made-up details) on screens redrawn in a neutral style, with no Google, Instagram or Facebook logos. This is marked as an illustration. It's safer, but it isn't proof.
- Either way, the agent labels are text, not fake agent dashboards. If the owner can give logins or recordings of the BEACON, REACH, FLARE and PULSE consoles, we can add a short look at the real agent behind each screen (about 1 s each).

## Claims (checked against prometrix.ai/agents, 19 Dec 2026)
- **BEACON:** manages Google Business Profiles and local presence. "Audit, posts and work on ranking" is the teammate's description of the service. It isn't a ranking promise.
- **REACH:** "Keyword research, content optimisation, technical audits."
- **FLARE:** Instagram reels scripts, captions and hashtag strategies.
- **PULSE:** Facebook ideation, writing, scheduling and analytics.
- **CAST:** "Script generation to voice synthesis, editing and publishing."
- **Websites, ads and the monthly report:** these aren't on the site for a DM package. The teammate says the team provides websites and ads, and the Clinic bundles mention a monthly report. **The owner should confirm all three**, and whether the ads are Meta, Google, or both.
- **Left out on purpose:** "500+ businesses", star ratings, any ranking promise or result number, and prices. The DM package has no price on the site.

## How it's made
- **Stage:** `stage/reel.html` with `render(t)`, rendered with `render.py`. The method is the same as the Kreo and VIDYA explainers.
- **Voice:** `vo.py`, ElevenLabs `eleven_v3` with timestamps. Hindi is written in Devanagari and the agent names in Latin. Two takes per line, each transcribed with `tools/stt_sarvam.py`.
- **Music:** a soft numpy pad (free). A short whoosh on each screen change, kept away from the start of a voice line.
- **Build:** a **new** Reel Lab project, with the timeline assembled in CAST (`tl.py`). Export with `cast_export.py`, because of the ffmpeg 9 export issue on this machine.
- **Watermark:** not needed; this is Prometrix's own ad and the logo is already on screen.

## Cost and cap
- Voice: 11 lines × 2 takes × 2 voices to choose from, about **₹80–100**.
- No Omni and no images. Music is free.
- **Total: about ₹100. Suggested cap: ₹150.**
- **Opening sample:** 0–18 s (hook, BEACON and REACH), about ₹30 of voice. Stop there for the owner's feedback.

## Open items for the owner
1. Screens: option **A** (real client work: which clients, and do we have their OK?) or **B** (fictional demo business)?
2. Is **Book Demo** the right CTA, or WhatsApp, a free GBP audit, or a price?
3. Can we show websites, ads and the monthly report as Prometrix services? Which real sites or campaigns? Are the ads Meta, Google, or both?
4. Voice: Nivaan A or Kanika (the sample will have both)?
5. Can we get logins or recordings of the agent consoles (optional)?
