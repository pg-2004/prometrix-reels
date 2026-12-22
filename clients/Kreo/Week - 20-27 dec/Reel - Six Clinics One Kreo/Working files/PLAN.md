# Kreo reel: "Six clinics, one Kreo" (9:16, about 49 s)

**Status (22 Dec 2026):** full reel **v2** built (57.5 s: each clinic cut now has a descriptive line, not one word); v1 was 50.4 s, after the teammate approved the sample and asked for it; see `../Six Clinics One Kreo - notes.md`. **The owner's sign-off is still needed before posting.**

CAST Reel Lab project: `19249e91-b026-41f7-840c-f29beead3a18` (state.json).

## Idea
A dentist and an eye doctor don't write the same notes. Kreo has one app per kind of clinic. One quick cut per agent, a one-word serif line, the real screen doing the explaining. Close on what all six share: voice notes, WhatsApp, Voice Agent.

## How it is made
HTML stage on **real screens** (owner: no AI footage for Kreo), rendered in Chrome, assembled in CAST. Every app is the public Kreo build run locally with demo data only (`fixtures.py`, fictional clinics and patients, every outside host blocked). Numbers blurred (`privacy_mask.py`), no name or number spoken. **No patient photos** (ear / eye / skin): charts and drawn diagrams only.
- Dental: KreoDental explainer captures (`Week - 6-13 dec`), already masked.
- Sight: `_apps/KreoSight-build` (new, port 5186); `fixtures.py` has a fictional eye exam (`EYE`).
- Derma, Physio, PMS: existing captures. ENT: build still to save (`/kreoent/`).

## Beats
| Time | Beat | Screen | Bottom serif (CAST) | Voice (calm) |
|---|---|---|---|---|
| 0–3.4 | Hook | Dental chart window over KreoSight eye-map window | Same clinic software? | "A dentist and an eye doctor don't write the same notes." |
| 3.4–7 | Turn | KreoHealth logo builds → six agent cards (dashboard order) → logo to top-left | Six clinics. One Kreo. | "So Kreo built one for each." |
| 7–12 | Dental | Card opens into the window: empty chart → recording → notes written | Teeth. | "Teeth." |
| 12–17 | Derma | Skin & lesion map (diagram) | Skin. | "Skin." |
| 17–22 | Physio | Body chart, ROM, care pathway | Movement. | "Movement." |
| 22–28 | ENT | Audiogram → hearing aid prescription | Ears. | "Ears." |
| 28–34 | Sight | Vision + glasses Rx, refraction & IOP | Eyes. | "Eyes." |
| 34–40 | PMS | Vitals + lab summary → day's billing | Everything else. | "And the family clinic." |
| 40–45 | Shared | 2×3 grid, the same ticks on every tile: voice notes · Sent on WhatsApp · Voice Agent | Each one listens, writes, and answers. | "Every one of them listens while you work, sends it on WhatsApp, and answers the phone." |
| 45–49 | CTA | End card, KreoHealth logo, button | Whatever you treat. / Ask for a 2-minute demo | "Whatever you treat, Kreo runs the desk." |

## Sound
Voice: ElevenLabs v3 (Nivaan for English, as the explainers), 2 takes per line, transcribed. Music bed (`bed.py`) at 0.35. No tap / ring / pop sfx.

## Cost
Voice only, about ₹6–10 for the whole reel. Sample v1 so far: ₹0.

## Open items
1. Budget cap for the voice (suggested ₹15) and language (English / Hinglish).
2. Owner's "go" for the full reel; does Kreo want all six apps shown publicly (ENT and Sight are new)?
3. End card phone number 90135 43543 (from Kreo's own film): show or not?
4. Logo: the KreoHealth wordmark is shown white on navy (reversed). The logo is drawn in the stage, not a CAST overlay.
