# Konkan GreenCo: Andaaz E-Metro for restaurants, plan v1 (8 Dec 2026)

This replaces the passenger "Poora din chalega?" reel (3 Dec). Konkan sells the E-Metro to businesses (restaurants, hotels and the like), so the new reel shows one restaurant's whole day of supply runs done in one E-Metro.

## Brief
- **Product:** Andaaz E-Metro, sold by Konkan GreenCo, the authorised Andaaz dealer in Goa (Panelim).
- **Audience:** owners of restaurants, cafés, hotels and caterers in Goa.
- **Goal:** they call +91 77092 63457 for a quote.
- **Format:** 9:16, about 46 s, IG + FB.
- **Language:** Hindi voice (Bunty, as before) with English subtitles in yellow serif.
- **Sources:**
  - konkangreenco.in/andaaz (read again 8 Dec);
  - the Andaaz spec sheet;
  - the E-Metro cut-out;
  - the Konkan logo;
  - the first reel's assets.

## The idea: "Ek gaadi. Saare kaam." (One vehicle. Every run.)
A restaurant's day starts with a list: milk, bread, vegetables, and today a catering order too. One E-Metro does every run from 6:30 AM to closing time, on one charge.

| Time | Picture | Voice / sound | On screen |
|---|---|---|---|
| 0–3.7 s | **Hook.** 6 AM, the back door of a small Goan restaurant (laterite wall, red-tile roof, steel vessels inside). The owner, a woman in her 40s in a cook's apron, reads out the day. The driver (the same man as in the first reel) grins and taps the E-Metro's canopy. | Owner (Omni speech): "Doodh, pav, sabzi… aur aaj toh catering ka order bhi hai!" | *Milk, bread, vegetables… and a catering order today!* |
| 3.7–8.7 s | **Turn.** Navy card; the real E-Metro cut-out slides in, and 180+ counts up (the first reel's card). | VO (first reel's take, reused): "Andaaz E-Metro! Ek charge mein, ek sau assi se zyada kilometre!" | ANDAAZ E-METRO / **180+ km** / on one charge. Fine print, at the size you set: "Range as per the Andaaz brochure, at full load. Real-world range varies." |
| 8.7–12.3 s | **Run 1.** Dairy: two plain milk crates are loaded onto the rear bench and floor. | "Subah-subah doodh ke crate…" | Top-left chip: 6:30 AM · Run 1 |
| 12.3–15.9 s | **Run 2.** Bakery: the baker hands over a big basket of round Goan pav (poi) under a cloth. | "bakery se garam pav…" | 7:15 AM · Run 2 |
| 15.9–19.5 s | **Run 3.** Market: crates of tomatoes and greens and a sack of onions are stacked in the back. | "mandi se taazi sabzi…" | 8:30 AM · Run 3 |
| 19.5–23.1 s | **Run 4.** Catering: at an office gate he hands over three big steel food containers. | "dopahar mein catering ki delivery…" | 1:00 PM · Run 4 |
| 23.1–26.7 s | **Run 5.** Wholesale shop: plain cardboard boxes and a rice sack go in the back. | "aur shaam ko raashan bhi." | 5:00 PM · Run 5 |
| 26.7–31 s | **Button.** Closing time, the restaurant's back door. The owner, tea in hand: "Charge khatam?" He stretches, tired but smiling: "Gaadi ka nahi… mera!" | Omni speech, both people. If it gets either line wrong, I dub that line with ElevenLabs. | *Out of charge?* / *Not the vehicle… me!* |
| 31–35 s | Night at home: he plugs the E-Metro in and pats the canopy. **The first reel's cN clip, reused.** | VO (reused): "Raat ko plug lagao, paanch-chhe ghante mein full." | *Plug in at night. Full in 5–6 hours.* |
| 35–41.5 s | **Proof.** Navy card with the cut-out and three facts (the first reel's card). | VO (reused): "Pachaas ki top speed. Teen saal ya ek lakh kilometre ki warranty. Aur aasaan finance!" | **50 km/h** · **3 years** or 1 lakh km warranty · **Easy finance**. Fine print: subject to terms. |
| 41.5–46.5 s | End card: Konkan GreenCo logo big, the E-Metro cut-out. | New VO: "Restaurant, hotel ya catering… Konkan GreenCo, Panelim. Aaj hi call karein!" | Andaaz E-Metro / **For restaurants, hotels & caterers** / Authorised Andaaz dealer · Goa / button **Call +91 77092 63457** |

## Craft
- Your rules from earlier reels apply:
  - subtitles in big serif at the bottom (yellow for the English translation);
  - the time/run chip small in the top-left corner, in sans;
  - no coloured boxes on footage;
  - the logo big in the top-right corner.
- The list in the hook sets up the montage: each item gets its own run, and the catering order arrives as the fourth.
- The button joke ("Gaadi ka nahi… mera!") says the battery outlasts the man without stating any number.
- **Exact things are composited:** the vehicle in the cards is the real cut-out; the numbers, logo and phone number are drawn on top.
- **Shot prompts:** say "plain crates, plain pouches, no printing, no shop signs, no text anywhere", because Omni invents brand labels and fake lettering.
- **Same driver:** the driver uses the first reel's `fH` frame as his reference, so he stays the same man and the reused night clip matches.

## What's reused (free)
- Title card, spec card and end card (`pic.py`), with only the text changed.
- Voice takes: the title line, the night line and the spec line.
- The night plug-in clip cN.
- The music bed, re-cut.
- The driver reference fH.

## What's new (paid)
| Item | Est. |
|---|---|
| 7 first frames (hook, 5 runs, button), gpt-image | ~₹10.50 |
| Omni 1.2 Frames: hook 4 s, 5 runs × 4 s, button 5 s = 29 s | ~₹203 |
| ElevenLabs v3: 6 new lines × 2 takes | ~₹4 |
| **Total** | **~₹218** (up to ~₹260 if a couple of shots need a retake) |

**Opening sample first:** hook + turn card + runs 1–2 (about 16 s). That's ~₹90 (12 s of Omni, 3 frames, 2 voice lines). If the sample is approved, the rest is ~₹130.

## Questions before "go"
1. **Which vehicle.** Konkan's own site lists the E-Metro under "Passenger Range" (driver + 3). Its "Commercial Range" has goods loaders: CXE (closed body) and CXH (open cargo), D+310 kg.
   - In this plan the crates ride on the E-Metro's rear bench and floor.
   - Please confirm with the client that the E-Metro is the vehicle they want shown carrying supplies, and that this matches how their buyers register it. Otherwise the same plan works with the CXE loader.
2. **Reusing the night clip.** cN is the same shot as in the first reel. Reusing it saves ~₹35. If you'd rather not repeat a shot on the same feed, I'll make a new plug-in at the restaurant's back yard instead.

## Open items (client)
1. AI people (the owner, the driver and the baker) need the client's OK.
2. Payload: there's no E-Metro load figure, so the reel makes no kg claim.
3. Finance: the site's "6% / ₹999 EMI" applies to the whole range, so it's not used.
4. Real restaurant or hotel customers: their footage or a quote would beat AI.
5. High-res brochure images for the cards.
