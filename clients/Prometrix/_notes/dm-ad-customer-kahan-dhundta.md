<!-- Prometrix DM ad "Customer aapko kahan dhundta hai?" (19 Dec 2026): 60.5 s HTML-stage reel on a demo business, Kanika voice, CAST project 4534b938; ₹16.56; waiting for owner review -->

# Prometrix DM ad: "Customer aapko kahan dhundta hai?"

Made by the teammate on 19 Dec 2026. Folder: `Week - 20-27 dec/Reel - Customer Aapko Kahan Dhundta Hai/`. CAST Reel Lab project `4534b938-181a-4564-b457-6ab1e6535eea`.

**The brief:** an ad for Prometrix's digital marketing service:
- the agents FLARE, PULSE, CAST, BEACON and REACH;
- the team's social media, ads, websites, and Google Business Profile audits, ranking work and posts.

The teammate picked idea #1 of four ("where does your customer look for you?") and asked for about 1 minute.

**Decisions by the teammate:**
- **Voice:** Kanika (warmer than Nivaan A).
- **Screens:** a **fictional demo business** for now ("Sharma Dental Care", labelled "Demo business, for illustration"), until the owner OKs real client work.

**How it's built:**
- One HTML stage (`stage/reel.html`) with 9 phone screens drawn in a neutral style, with no Google, Instagram or Facebook logos.
- Each new screen pushes the last one left.
- The agent label sits top-right.
- A grid of all eight screens (stills from `render.py thumbs`), then an end card.
- In CAST: the logo, the bottom serif lines, the end-card text, the Book Demo button (a PNG), the voice, the pad and the whooshes, as separate items.

**What worked:**
- **Hold the phone still and scroll inside the screen.** Zooming the phone camera to read small UI pushed the phone's top under the top-left logo. Better: one zoom to 1.2× with the phone top fixed at y 200, then scroll the screen content like a real phone, with a white status-bar strip that fades in as soon as it scrolls so nothing slides under the notch.
- **Top and bottom navy fades** keep the logo, label and bottom serif lines on plain background.
- **The report screen shows work done, not results** (posts published, reels, Google updates, episodes). This keeps a demo honest without invented outcomes.
- **Pitch check for question-sounding lines.** Sarvam wrote "क्या हुआ साफ़-साफ़?" with a question mark; the f0 slope over the last 0.6 s showed both takes falling, so it reads as a statement.
- **Cost:** ₹16.56 in total (28 voice takes). No video generation.

**Open items:** the owner's review; the owner confirms websites, ads and the monthly report as advertised services and the CTA (Book Demo); real client screens later.
