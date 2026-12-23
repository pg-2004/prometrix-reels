# Kreo Health: "Six clinics, one Kreo" reel, v2 (22 Dec 2026)

**Files:** `Kreo - Six Clinics One Kreo.mp4` and `Kreo - Six Clinics One Kreo + Prometrix watermark.mp4` (colour P). 9:16, 1080×1920, **57.5 s, 1,725 frames, −14.6 LUFS, peak −1.4 dBTP** (v2).
CAST Reel Lab project `19249e91-b026-41f7-840c-f29beead3a18`; its timeline carries the watermark overlay (`o_prometrix_wm`).

**v2 (22 Dec), why:** the teammate found the clinic cuts empty in v1: the voice said one word ("Teeth.", "Skin."…) and then about 4 s of silence. Now each cut's line says what that clinic's screen does, and each cut is as long as its line (0.55 s in, line, 0.75 s out). The second shots and camera moves land on their words. v1 (50.4 s) is kept in `Working files/out/v1 - …` (not in git).

**Covers:** `cover.jpg` (full 9:16, at 6.2 s: KreoHealth logo, the six agent cards, "Six clinics. One Kreo."); `cover 3x4-safe.jpg` (logo and all six cards inside Instagram's 3:4 grid crop).

**Idea:** a dentist and an eye doctor don't write the same notes. Kreo has one app per kind of clinic. One quick cut per agent on its real screen, then what all six share, then one button.

**Made with:** real screens only, no AI footage (owner's rule for Kreo). Each app is Kreo's public build run locally with demo data: fictional clinics ("Aarogya …") and a fictional patient. Phone numbers blurred, no name or number spoken, **no patient images**: the skin, ear and eye screens are the apps' own drawn diagrams.

## Caption (suggested)
> A dentist and an eye doctor don't write the same notes. So Kreo built one for each.
>
> KreoDental, KreoDerma, KreoPhysio, KreoENT, KreoSight and KreoPMS: a tooth chart, a skin and lesion map, a body pain map with a care pathway, an audiogram, an eye exam, vitals and lab reports. Each one built around the way that clinic works.
>
> And every one of them listens while you work, sends the notes on WhatsApp, and answers the phone.
>
> Whatever you treat, Kreo runs the desk. Ask for a 2-minute demo.
>
> Screens show demo data; all patients are fictional.

Hashtags: #KreoHealth #ClinicSoftware #PracticeManagement #DentalClinic #DermatologyClinic #Physiotherapy #ENTClinic #EyeClinic #ClinicManagement #HealthcareAI #DoctorsOfIndia

KEYWORDS: clinic management software India, dental clinic software, dermatology clinic software, physiotherapy software, ENT clinic software, eye clinic software, AI clinic assistant, WhatsApp for clinics, voice agent for clinics

## What's on screen (v2)
| Time | Picture (real screen) | Voice (Nivaan) | Bottom serif |
|---|---|---|---|
| 0–4 s | "Dental clinic" tooth chart above the "Eye clinic" drawn eye map (KreoSight) | "A dentist and an eye doctor... don't write the same notes." | Same clinic software? |
| 4–7.4 s | KreoHealth logo builds; six agent cards (dashboard order); logo to the top-left | "So Kreo built one for each." | Six clinics. One Kreo. |
| 7.4–14.1 s | 01 Dental: the card opens into the screen; empty chart → "Recording the consultation" (on "talk") → notes written (on "notes"); camera on the notes | "Teeth. Tap the tooth, talk to your patient... and the notes write themselves." | Teeth. |
| 14.1–20.1 s | 02 Derma: skin & lesion map, front and back; camera onto the marked face lesions on "mole and lesion" | "Skin. Every mole and lesion, marked on a map of the body." | Skin. |
| 20.1–24.9 s | 03 Physio: body & pain map (lower back circled) → "Sitting 1 of 8 · Low-back pain" care pathway on "plan every sitting" | "Movement. Mark where it hurts, then plan every sitting." | Movement. |
| 24.9–31.1 s | 04 ENT: drawn right / left ear → pure-tone audiometry on "chart the hearing test" (PTA 35 dB, worked out by the app) | "Ear, nose and throat. Draw the ear, and chart the hearing test." | Ears. |
| 31.1–37.4 s | 05 Sight: visual acuity 6/18 → 6/6 with glasses; camera down to intraocular pressure on "eye pressure"; diagnosis "Myopia with astigmatism, both eyes" on "diagnosis" | "Eyes. Vision, glasses and eye pressure... right up to the diagnosis." | Eyes. |
| 37.4–43.4 s | 06 PMS: visit record; camera on the vitals, the medicines, then the CBC report summary, each on its word | "And the family clinic. Vitals, medicines and lab reports, all in one visit." | Everything else. |
| 43.4–51.6 s | Six tiles; three features land on every tile as they are said: Voice notes · Sent on WhatsApp · Answers calls | "And every one of them listens while you work. It sends the notes on WhatsApp. And when the phone rings... it answers." | (none: the chips say it) |
| 51.6–57.5 s | End card: KreoHealth logo, then the button **Ask for a 2-minute demo** | "Whatever you treat... Kreo runs the desk." | Whatever you treat, / Kreo runs the desk. |

Music: code-made soft pad (`bed.py full_v2 51.6`, closing chord at 51.6 s) at 0.35. No sound effects (owner's Kreo rule).

## Voice
ElevenLabs v3, Nivaan A (`UksqaCE9jifDW7sC50OM`), English, stability 0.5, no tags (calm, said not announced). 2 takes per line, every take transcribed (Sarvam saarika, en-IN). Rejected: h2 take 2 ("Creole"); "Ears." alone (both takes heard as "Years"), so the line became "Ear, nose and throat." The final mix transcribes word-perfect (Sarvam writes Kreo as "Creo").
v2 clinic lines (`vo.py` keys c3 d3 p3 e3 s3 m3), 2 takes each, all 12 word-perfect; picked the take _1 of each, which has a natural pause after the opening word so it reads as a label. v2 mix transcribed in two parts: word-perfect.

## Claims checked
Every feature shown or said is in the apps themselves (v2 lines describe only what is on each screen: tooth chart + recording + notes, mole/lesion body map, pain map + sittings, ear diagram + audiometry, acuity + glasses + IOP + diagnosis, vitals + medicines + lab report): voice recording / dictation, WhatsApp and Voice Agent appear in all six builds (KreoENT and KreoSight bundles: "Start voice dictation", "Send on WhatsApp", "Voice Agent"). "Ask for a 2-minute demo" is from Kreo's own film. No prices, no "best", no results claims.

## Cost
Voice ₹11.40: v1 ₹5.08 (24 takes) + v2 ₹6.32 (12 takes). No video or image generation. Budget: no cap (teammate, 22 Dec).

## Open items (CHECK BEFORE POSTING)
- **Owner's sign-off** on the full reel (the teammate approved and asked for it).
- **Kreo's OK to show KreoENT and KreoSight publicly**; this is the first time either appears in a video.
- Confirm with Kreo that voice notes, WhatsApp and the Voice Agent are live in all six products, and that the "2-minute demo" offer is current.
- End card has no phone number or link (Kreo's film uses 90135 43543); add one?
- The colour P watermark is dim on the navy background (the white P is not allowed).
