# RightStep "Doctor, engineer, CA… aur kya?" opening sample v1 (15 Dec 2026)

**Files (not in git; on the owner's machine):**
- `sample v1 - opening 0-8s - voice A priya.mp4` (recommended)
- `sample v1 - opening 0-8s - voice B Jeevan.mp4`

Both are 1080×1920, 30 fps, 8.4 s, 252 frames. Loudness: A −14.8 LUFS, peak −2.6 dBTP; B −13.9 LUFS, peak −1.5 dBTP.

## What's in it
| Time (A) | Picture | On screen (bottom, white serif) | Voice |
|---|---|---|---|
| 0–3 s | Top-down desk. The page reads "Career options / 1. Doctor / 2. Engineer / 3. CA / 4." The hand rests the pen at "4." and taps twice. | builds word by word: "Doctor…" → "Doctor… Engineer…" → "Doctor… Engineer… CA…" | "Doctor… Engineer… CA…" |
| 3–4 s | The hand pauses. | "…aur kya?" | "…aur kya?" |
| 4–8 s | The hand lifts the pen away and leaves. The page stays with "4." blank. | "Zyaadatar students ki list, / yahin ruk jaati hai." | the same line |

The RightStep logo is top right throughout. The pen taps are the clip's own sound, plus a soft music bed made in code.

## The two voices
- **A, priya (Sarvam, RightStep's narrator):** she rushes a written list ("Doctor, Engineer, CA" came out in 1.6 s even with commas), so each word was recorded separately and placed with real pauses. "…aur kya?" lands while the hand pauses, so it fits the picture better.
- **B, Jeevan (ElevenLabs v3, male):** he pauses by himself, but slower. "…aur kya?" lands as the hand is already leaving.

## Checks
- **Words:** transcribed from the finished exports with Sarvam STT. All correct in both.
- **Picture:** the list is composited onto the paper and hidden under the hand and pen frame by frame. The clip lines up with the stills (0 px shift), and the pen left no marks on the page.
- **Frames:** 252/252.

## Cost so far: ₹46.54 (cap ₹120)
- 2 images (empty desk, hand): ₹3.00
- Omni clip cA, 6 s: ₹42.00
- ElevenLabs Jeevan, 4 takes: ₹1.54
- Sarvam priya, 18 takes: ₹0. The cost report to Prometrix returned 409; logged in CAST-ISSUES.

## Proposed for the full reel (needs the owner's OK with the sample)
- **PROMISE beat:** instead of the hand circling one name, the hand comes back to the blank "4." with the full page around it. Nothing is picked for the viewer; line 4 is "yours". This reuses clip cA played backwards (the hand returning), so there's **no second Omni clip**. If the reversal looks wrong, a 5 s clip costs ₹35.
- **Career names on the page:** RightStep's "Global Career Library" is an AI search box (it generates a report for any career typed in), not a fixed list. So the names are plain, real job titles used as examples. They're listed in `Working files/ink.py` (`NAMES`) for the client to check. The only number claimed is the site's own: "20 Career Clusters, 160+ Career Paths, 3000+ Occupations".

## CAST
- Project `02188b66-83a0-4dfd-8076-94d38122485d`; ids in `Working files/state.json`.
- The saved timeline is sample A.
