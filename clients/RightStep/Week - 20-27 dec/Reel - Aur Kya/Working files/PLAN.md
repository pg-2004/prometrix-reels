# RightStep: "Doctor, engineer, CA… aur kya?" PLAN v1 (15 Dec 2026)

**For:** Instagram/Facebook reel, 9:16, about 20 s, Hinglish, sound-on with subtitles for muted viewers.
**Goal:** a student or parent sees that "doctor, engineer, CA" is a tiny list, and taps **Start Career Assessment**.
**Why now:** it follows the Psychometric presenter reel. She asked "aapke liye kaunsa career sahi hai?"; this reel shows how many answers there are. It fixes that reel's gaps: it reads with the sound off, the hook is fast, and the shots move.

## Idea
A hands-only top-down desk, the same family as "Ten Years, One Box": a student's ruled page titled **Career options**.
1. Doctor
2. Engineer
3. CA
4. ___

The pen stops at "4." and taps. Then the page fills up: dozens of real career names appear line after line in handwriting, too many for the page, while three numbers land in big serif. The rule of three: the three careers everyone knows, then the site's three numbers.

## Timed beats (about 20 s)
| Time | Picture | On screen (exact, composited) | Voice (narrator) |
|---|---|---|---|
| 0–3 s **HOOK** | Top-down: a hand has just written "3. CA". It writes "4." and stops, then taps the pen twice. | The list on the page, in handwriting (composited onto the paper, not drawn by the model) | "Doctor… engineer… CA…" *(beat)* "aur kya?" |
| 3–6 s **TURN** | The pen hovers. The hand lifts away and the page is left with "4." empty. | Bottom serif: *Zyaadatar list yahin ruk jaati hai.* | "Zyaadatar students ki list, yahin ruk jaati hai." |
| 6–14 s **PROOF** | Slow push-in. Career names write themselves down the page, faster and faster, and run off the bottom (composited handwriting). | Bottom serif, one at a time, a count-up on each: **20** Career Clusters → **160+** Career Paths → **3000+** Occupations | "Jabki asal mein hain, bees career clusters… ek sau saath se zyada career paths… aur teen hazaar se zyada occupations." |
| 14–17 s **PROMISE** | The full, overflowing page; the hand comes back and circles one name, a different one each time we make it (it does not favour a career). | Bottom serif: *Inmein se aapka kaunsa hai?* | "Inmein se aapke liye kaunsa sahi hai?" |
| 17–21 s **CTA** | Animated end card (logo pop, as in [animated-end-card-clip](../../../../../playbook/animated-end-card-clip.md)), opening on the last frame. | Big RightStep logo, centred · button **Start Career Assessment** · rightstep.edumilestones.com · small "Some scenes made with AI" | "Right Step ke saath, apna career assessment aaj hi start kijiye." |

The RightStep logo sits in the top right (about 0.2 wide) until the end card. The subtitles carry every voice line in white `times`, in the bottom band at y 0.85–0.93. They are kept a little high because of Instagram's caption overlay.

## Words and claims
- **The numbers:** "20 Career Clusters, 160 + Career Paths and 3000+ Occupations" is on the rightstep.edumilestones.com homepage, word for word. Nothing else is claimed.
- **No** "best", no guarantee, no promise that the test finds "the right one". The promise line is a question.
- **The working title "aur 2,997?" is not used on screen.** It implies exactly 3,000; the site says 3000+.
- **The career names on the page** must come from RightStep's own Global Career Library. The page loads by script, so I'll read it in Chrome before building. This stays an **open item until checked.**

## How it's made (AI vs real)
- **AI (Omni, Frames mode, locked top-down camera):** 2 clips of the hand only.
  - **cA (5 s):** writes "4.", stops, taps the pen.
  - **cB (5 s):** comes back and circles a line.
  - The prompts say "no writing of any kind anywhere" and give colours in words. The list and all names are composited onto the paper and lit from the page's own shading (the Ten Years method).
- **Stills (gpt-image):** the empty desk and page as the first frame, plus 1–2 controlled end frames.
- **Local, ₹0:** the push-in and the handwriting fill (PIL + ffmpeg), the count-ups, the animated end card and the music bed (numpy, as in `bed.py`). A soft pen-scratch or tick on each number.
- **Voice:** RightStep's narrator, Sarvam **priya**, pace 1.1, by the direct API ([voices](../../../../../playbook/voices.md)). Two takes per line, transcribed with `tools/stt_sarvam.py`. To choose by ear, I'll also make one take with a male ElevenLabs v3 voice (Jeevan `kgtHcFiFHhJ3FFuaGsN7`).
- **New Reel Lab project** for this reel; ids go in `state.json`.

## Cost estimate (needs your budget cap)
| Item | ₹ |
|---|---|
| Omni: 2 clips × 5 s at about ₹7/s | about 70 |
| Images: 3 × ₹1.5 | about 4.5 |
| Voice: Sarvam (unbilled last time) + one ElevenLabs comparison | about 5 |
| **Total** | **about ₹80** |
| One Omni retake, if needed | +35 |

**Suggested cap: ₹120.**

**Cheaper option B (about ₹10):** no Omni. A still desk with a push-in, and the list and names animated over it. The cost is that no hand moves, so it feels more like a slide.

## Order of work after "go"
1. Read the career names from the library in Chrome.
2. Make the first frame and cA, then send the **opening sample (0–6 s)** with the voice.
3. Make the full reel, then QC: a contact sheet, every line transcribed, a frame count, −14 LUFS.
4. Deliver: MP4, `cover.jpg`, `cover 3x4-safe.jpg`, a notes file, and a second file with the Prometrix colour P.

## Open items for the client
- Approve the wording (Hinglish lines above).
- The career names shown come from their library; they check them.
- The AI hands are covered by "Some scenes made with AI".
