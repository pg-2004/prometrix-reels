# Axiona Consulting: "Workforce Partner" reel

**Status (19 Dec 2026, evening):** **full v2 delivered** (41.6 s: "Axiona Consulting", the round badge, subtitles with gold keywords). v1 was 41.8 s, with the stand-in voice: see `../Axiona Consulting - Workforce Partner - notes.md`. Waiting on her voice note (to clone), her name/role, the contact, and the likeness OK.
**Earlier status:** "go" given. Name: **Axiona Consulting**. No budget cap. Female voice.
**Direction changed (user, 19 Dec):** the woman in the client's photo is **the presenter of the whole reel**: she stands in her office and explains everything to camera. "She is the command of the video." The clockwork opening was rejected, and the photo is not just one beat.
- **Presenter sample (10.4 s) done:** `Axiona Consulting - Workforce Partner - presenter sample (10.4s, STAND-IN voice).mp4` in the reel folder. Reel Lab project `62a788ea-d6be-41ea-bdb6-57e8832e9940` (ids in `state.json`).
  - Omni Frames clip **p1** (10 s) from `fP.png`, her cleaned photo cropped 9:16. Omni wrote the speech (word-perfect, no stray sounds), and it was converted to **Riya Rao** with speech-to-speech (`sts.py`, take 2).
  - `pic.py`: tight 1.22× for the hook, a cut to wide 1.0 at 4.78 s so her finger-count shows, royal grade with a navy vignette, navy shades top and bottom.
  - Checks: 312 frames, −14.5 LUFS, peak −1.4 dBFS. Gemini: lip-sync 9/10, every word right, voice clear over the bed 9/10.
  - **Lessons:**
    - A drum hit on a word's first syllable masked "Staff". Hits now land 0.16 s before the word, softer.
    - Omni's finger count runs one ahead of the words (two fingers on "Shortages").
    - Her face is slightly smoother mid-clip: the client should check her likeness.
  - **The voice is a STAND-IN. Don't post it.** Her lips move, so the voice must be **her own clone**: about 1–2 min of clean speech (a WhatsApp voice note works), with her approval of every word. The same Omni clips then go through speech-to-speech into her clone; no new video is needed.
- The clockwork version is kept as `pic_clock.py` plus `out/sample_v3.mp4` (₹70, clip c1). It can serve as a cut-away behind the services list.
- Cost so far: **₹145.94** recorded (Omni c1 ₹70 + p1 ₹70, gpt-image ₹1.50, 8 v3 takes ₹4.44), plus 2 speech-to-speech calls ElevenLabs didn't record centrally (CAST-ISSUES, 12 Dec entry).
**Brand:** Axiona **Consulting** (the logo: gold A, figure and star, "Empower • Manage • Grow" on navy). This is a different business line from Axiona Health (healthcare licensing): it is **B2B workforce management**.
**Audience:** business owners, plant and operations heads, HR and admin heads with ongoing manpower needs. One audience only.
**Goal:** feel *"my operations would run smoother"*, know *the six services and the one dedicated expert*, do *"Let's connect"*.
**Format:** 9:16, 1080×1920, **38 s** (target 35–40), English narration, IG + FB + LinkedIn.
**Look (royal, premium, minimal):** deep navy (logo navy sampled #001740) with gold foil (#EEB534), big serif type (Cast Serif), Roman numerals I–VI, thin gold rules with a diamond, slow moves, lots of empty space. No coloured boxes on footage; the only box is the gold CTA button. Logo top-left on footage, big and centred on the end card.
**Style frames (₹0):** `style frames.jpg` in this folder (hook band, services, expert, promise, end card).

## The idea: she runs the room
One calm, confident consultant talks straight to the business owner. She names the pain, says the fix and counts the services, then shows she's the one dedicated expert, and invites you in. Royal comes from the grade, the navy and gold, the serif type and the gold cards. Her real office corridor stays as the set.

## Timed beats (she is on screen, speaking, the whole time unless noted)

| Time | Picture | On screen (bottom band, serif) | She says |
|---|---|---|---|
| **0–4.8 HOOK** ✅ sample | Tight (1.22×), straight to camera | **One empty shift.** | "One empty shift… and your whole operation slows down." |
| **4.8–10.4 PAIN** ✅ sample | Wide (1.0), counting on her fingers | gold, one at a time: **Shortages · Delayed replacements · Attendance issues · Payroll chaos** | "Staff shortages. Delayed replacements. Attendance issues. Payroll chaos." |
| **10.4–15 TURN** | Medium (1.12), a small open-hand gesture; the logo pops in gold beside her | **Operations run better when your workforce is organised.** | "Operations run better when your workforce is organised. That's what we do at Axiona Consulting." |
| **15–24 PROOF** | Wide; on the left, a gold-framed panel of **I–VI**, each lighting as she says it. She stays on the right, gesturing toward it. | I–VI: the six services | "Staffing and deployment. Recruitment and replacements. Contract workforce. Attendance and payroll. Documentation and onboarding. And statutory compliance." |
| **24–30 EXPERT** | Tight; a hand to her chest on "me" | small gold caps **YOUR DEDICATED EXPERT** · **[Name], [Role]** | "And you get one dedicated expert who handles it all, end to end… that's me." *(only if she really is that person; otherwise "a dedicated expert like me")* |
| **30–34 PROMISE** | Medium | **Organised workforce. Continuous operations.** · gold italic **At a cost that works for you.** | "Smooth operations, at a cost that works for your business." |
| **34–38 CTA** | She smiles and gives a small nod. A dissolve to the navy end card: logo huge, gold double frame. | **Ongoing manpower needs?** · gold button **Let's connect** · [contact] · tiny: *Some scenes made with AI* | "Ongoing manpower needs? Let's connect." |

About 80 spoken words, about 38 s. Omni clips run up to about 10 s each and chain last frame → first frame (p2 from p1's last frame, and so on). The framing changes at every cut (1.22 / 1.0 / 1.12), as in [presenter-reel-edit](../../../../../playbook/presenter-reel-edit.md). That's 3 more clips of about 10 s each, about ₹210.

**Sound:** her voice on top. The bed made in code (₹0): a warm low drone, clock ticks that stop on "slows down", soft timpani just ahead of each pain word, a shimmer on each numeral and on the button. About −14 LUFS, peak < −1 dBFS.

**Voice:** her **own cloned voice** for the final (needs 1–2 min of her clean speech, and her approval of every word). Until then, the Omni speech converted to Riya Rao (`vYENaCJHl4vFKNDYPr8y`) as a marked stand-in, never posted.

## AI vs real
- **AI (Omni):** the presenter clips, animated from **her real photo** (the client sent it for this reel). Her likeness must be approved by her and the client.
- **Real:** her photo and office, the real logo file, every word of on-screen text (CAST text items, editable).
- **Made locally:** the services panel, the end card, the grade, the sound bed.
- *Some scenes made with AI* goes on the end card.

## Claims (source: the client's brief, pasted 19 Dec)
- Six services: word for word from the brief. ✅
- "Workforce continuity", "operational efficiency", "Operations run better when workforce management is organised": from the brief. ✅
- **A dedicated expert, end to end:** told to us by the client; it is not in the written brief. Get it confirmed in writing.
- **"Lowest cost": not used.** "Lowest" is a superlative we can't prove, so it's against our rules, and a competitor or customer can challenge it. The plan says **"at a cost that works for your business"** instead. If the client insists, they need to give us something we can stand behind, e.g. "no hidden charges" or "pay only for deployed manpower".
- No client names, counts, years, ratings or guarantees.
- The web has nothing on "Axiona Consulting" or "Axiona Workforce" (searched 19 Dec), so the brief is the only source.

## Open items (needed before or during the build)
1. ~~Name~~: **Axiona Consulting** (user, 19 Dec).
2. **Her voice:** 1–2 min of clean speech from the presenter (a WhatsApp voice note, quiet room, no music) to clone. She approves the final script. Until then the voice is a stand-in and the reel can't be posted.
3. **Her name and role** for the label, and whether she is the "dedicated expert" herself (that decides "that's me" or "an expert like me").
4. **Her and the client's OK on the AI-animated likeness** (the face is slightly smoother mid-clip).
5. **CTA contact:** the WhatsApp/phone, email or website, and the Instagram handle. Nothing goes on screen until confirmed.
6. **Cost wording:** "at a cost that works for your business" instead of "lowest cost".
7. A higher-resolution logo (SVG or PNG 2000 px+). The 1536 px JPG is usable.

## Cost (paid generations, shared wallet)
| Item | Est. |
|---|---|
| First frame for c1 (gpt-image, 2 tries) | ₹3 |
| Omni c1 clockwork stall, 8 s | ₹56 |
| Omni c2 gear placed, 6 s | ₹42 |
| Omni c3 expert from the photo, 6 s (₹0 with the still fallback) | ₹42 |
| Voice: 7 lines × 2 takes, 2 voices auditioned | ~₹8 |
| **Total** | **~₹151** (₹109 without c3) |

**Proposed budget cap: ₹200** (room for one Omni retake). Cost is reported after every step.

## Order of work after "go"
1. New Reel Lab project, then c1 first frame, then c1 and c2. **Opening sample (0–15 s)** with voice and bed, for review.
2. Then the services card, the expert beat, the promise and the end card, giving **full v1** (38 s).
3. QC: a 15–20 frame contact sheet, every voice line transcribed, frame count, loudness, claims re-checked.
4. Deliver: MP4, cover, 3:4-safe cover, notes with caption and hashtags; a second file with the colour Prometrix P watermark.
