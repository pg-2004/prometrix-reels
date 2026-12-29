<!-- RightStep "Family Group" reel (2026-12-29, Week 3-10 Jan): first non-presenter RightStep reel since 15 Dec; 30 s phone-screen family chat + RightStep's real website, HTML stage, ₹0; project ba3c700d-1538-4e40-8836-3e6f21bf95b7 -->

**Brief (2026-12-29):** the teammate said the RightStep ideas had all become the same kind (the presenter, three reels in a row) and asked for different ones. I offered five: a family chat POV, a career metro map, a this-or-that beat-cut quiz, a real website tour, and Career Lab for schools. They picked the **family WhatsApp-style group**. "About 10 sec" meant the opening sample: I wrongly made a whole 10 s reel with its end card, then they said "this was the first 10sec only" and asked for **30 s**, plus one change: the student clears his half-typed text before leaving the chat. The owner's 15 Dec choice of the presenter format means this change needs the owner's OK.

**Reel folder:** `clients/RightStep/Week - 3-10 jan/Reel - Family Group/`. The method is [html-stage-videos](../../../playbook/html-stage-videos.md), with local fonts only.

**What worked (reusable for any chat/phone POV reel):**
- **The chat stacks from the bottom** like a real app: each new bubble eases in and pushes the older ones up. Stacking from the top left half the screen empty.
- **Big chat text** (42 px message, 30 px sender on a 780 px phone) reads on a reel; the first try at 31 px was too small.
- **"<name> is typing…"** in the header 0.6 s before each message, and a half-typed reply that is never sent, carry the story without a voice.
- **Phone top at y 262**, so a 0.17-wide logo fits top right without touching the phone. Bottom lines at y 0.905 under the phone (phone bottom ≈ 0.85 after the push-in).
- **Sound:** soft numpy pops and key ticks as their own CAST audio item (`sfx.py`), easy to drop. Bed 0.48 + SFX 0.26 gave −14.1 LUFS and a −1.3 dBFS peak; SFX at 0.55 peaked at −0.2.
- **3:4-safe cover for a tall phone:** shrink the frame to 0.80 over a blurred copy of itself so the phone, title and logo all fit in y 240–1680.
- **A generic chat look** (navy header, no app name or logo) and a fictional family.

**When asked for "N sec only first"**, it means the opening sample of a longer reel. Don't put the end card in it; ask for or propose the full length.

**v2 (30 s) method:**
- **Real website on the phone:** \`capture.py\` opens rightstep.edumilestones.com at 390×844, 2×, mobile. It saves a 2400 css px tall full-page clip (\`full_page=True\` is needed with a clip taller than the viewport) and element boxes found by text (hero, the "Career Analysis for 8th, 9th & 10th Class" card and its Start Now). The stage scrolls the image (K = 748/390) and places the highlight and tap from the boxes.
- **App switch:** the chat layer slides out to the right over the browser layer and back in. The input box clears letter by letter before the back tap.
- **Growing input box:** set \`#chat\` bottom to the bar's height every frame, so a 3-line reply pushes the messages up instead of covering them.
- **Search page:** the client's result is one of three. The other two are blank grey placeholders, so there's no ranking claim and no real third-party site.
- **Sound:** \`sfx.py\` reads \`out/cues.json\` (msgs, keys, dels, taps). Bed 0.48 + SFX 0.26 → −14.0 LUFS, −1.4 dBFS at 30 s.

**Still unused from the list:** the metro map, the this-or-that quiz, the website tour, and Career Lab for schools.

See [rightstep-marks-ya-tum-reel](rightstep-marks-ya-tum-reel.md).
