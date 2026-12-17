---
name: konkan-nduro2-boot-reel
description: Konkan Lectrix NDuro 2.0 reel "Poora bazaar, ek dikki mein" (42 L boot), full v1 33 s made 2026-12-17 by the teammate; project bb9128a9, ₹268.62, Kanika calm VO; AI-people / free test ride / charger look still to confirm
metadata:
  type: project
---

The reel folder is `clients/Konkan/Week - 13-20 dec/Reel - Poora Bazaar Ek Dikki/`. Its notes file has the beat table, the caption and the open items. `Working files/PLAN.md` has the history: plan, sample v1, sample v2 and the full reel.

## What it is
- **Idea:** one product, one easy-to-grasp feature: the NDuro 2.0's **42 L boot**.
- **Hook:** a market seller asks "Itna saara saamaan… scooter pe kaise le jaogi?"
- **Payoff:** everything goes under the seat.
- **Proof:** three labelled beats (16° climb, 0–40 km/h in 5.1 s, 99 km IDC).
- **Close:** "Poora bazaar, ek dikki mein." and the end card "Book a free test ride".
- **Teammate decisions:**
  - no budget cap;
  - "free test ride";
  - festive offer left out;
  - Kanika's voice (calm, stability 0.5, no tag).

## Learned on this reel
- **Voice:** the teammate rejected excited announcement lines as "forced" (see [reel-voice-clarity](../../../playbook/reel-voice-clarity.md)). Konkan now has two voices: Bunty (energetic, E-Metro) and Kanika (calm). Ask which mood the reel wants.
- **"Lectrix" in v3:** the voice says it as "Electric", so keep the brand on screen, not in the voice ([elevenlabs-v3-style-tags](../../../playbook/elevenlabs-v3-style-tags.md)).
- **Storage shots:** a capacity shot needs a checked end frame. Split it into open-and-empty → packed → seat shut ([omni-prompting-lessons](../../../playbook/omni-prompting-lessons.md)).
- **The official Lectrix cut-out** (cdn.lectrixev.com) is not cleanly transparent: about 2–10 % white background, plus its own grey ground shadow.
  - `pic.py` `_scooter()` drops alpha under 0.2, darkens half-clear edge pixels on dark cards, and removes soft pixels in the bottom 30 %.
  - On the light end card, leave the edges as they are (`dark_edges=False`).
- **Brand kit used:**
  - palm green #0E3B2E and sand #F5F0E4;
  - the button is palm green with sand text, because clay is too close to the scooter's red;
  - the logo pill sits top right; the full logo goes on the end card.
- **Labels on footage:** small Poppins top-left, with a soft dark corner gradient behind them (no box), readable over bright sky.

## Status
- Delivered to the teammate 17 Dec.
- Not yet confirmed with the client:
  - AI people;
  - "free" test ride;
  - wall-socket charging look.
