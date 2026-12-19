# TCT: "Patients ke sawaal, Dr. Tara ke jawaab" reel, v1 (18 Dec 2026)

**File:** `Patients Ke Sawaal - v1.mp4`. 9:16, 1080×1920, 73.23 s, 2,197 frames, −14.0 LUFS, peak −1.8 dBFS.
`Patients Ke Sawaal - v1 (Prometrix P).mp4` is the same video with the colour Prometrix "P" in the bottom-right corner.

**v2 (19 Dec 2026), the final:** `Patients Ke Sawaal - v2 (your edits) + Prometrix P.mp4`, 2,197 frames, −14.0 LUFS, peak −1.8 dBFS.
The teammate's edits in the CAST editor: English-only subtitles in black (Hinglish lines removed), logo small top-left, "Animated
character" label removed, doctor placeholders taken out of the disclosure. The colour P (`o_prometrix_wm`) sits bottom-right for the
whole reel; on the end card it moves up (`o_prometrix_wm_end`, y 0.905) so it doesn't cover "Animation made with AI."

**Covers:**
- `cover.jpg`: full 9:16, a clinic frame (Dr. Tara with the SAWAAL 1 card and its stamp), the logo and the title.
- `cover 3x4-safe.jpg`: logo, Tara, title and the three SAWAAL pills, all inside Instagram's 3:4 grid crop.

**Slot:** Sat 26 Dec (Dadi Ke Nuskhe series week 2). **Idea (picked by the teammate):** Blinky and Smiley bring three questions patients really ask; Dr. Tara (an animated character) answers each one simply on the clinic sofa; then the welcome at the clinic door.

## Caption (suggested)
> Daanton aur aankhon ke woh sawaal jo sab poochhte hain… 🦷👁️
>
> 1. Brush karte waqt masoodon se khoon aaye toh? Brush band mat kijiye: naram brush, halka haath, din mein do baar. Aur dentist ko zaroor dikhaiye.
> 2. Bachchon ki aankhein pehli baar kab check karwaayein? 3 se 5 saal ki umar mein, school se pehle.
> 3. Check-up kitni baar? Sabke liye ek niyam nahi: aapke dentist batayenge.
>
> Aapka bhi koi sawaal ho? Comment kijiye ya clinic aakar poochiye.
>
> The Caring Touch · Dental & Eye Care · New Rajinder Nagar, New Delhi
> [Dr. Neeraj — qualifications · registration no.] · [Dr. Payal — qualifications · registration no.]
> Dr. Tara is an animated character. Health awareness only, not a diagnosis. Animation made with AI.

Hashtags: #PatientsKeSawaal #DentalCare #EyeCare #KidsEyeCheck #BleedingGums #TheCaringTouch #NewRajinderNagar #Delhi

## What's on screen
| Time | Picture | Voice | On screen |
|---|---|---|---|
| 0–8 s | Blinky and Smiley on the TCT paper; a tooth and an eye pop up with "?"; Tara's badge on her name. | Blinky: "Daanton aur aankhon ke kuch sawaal… jo sab poochhte hain." Smiley: "Chalo, The Caring Touch Clinic mein… Dr. Tara se jawaab lete hain." | Logo top. Hinglish (ink) + English (teal) subtitles. |
| 8–24.4 s | Clinic lounge, Tara on the sofa, mascots small in front. Card **SAWAAL 1 · Masoodon se khoon?**; stamp **DENTIST KO DIKHAIYE**. | Smiley: "Brush karte waqt masoodon se khoon aaye… toh kya karein?" Tara: "Brush karna band mat kijiye. Naram brush se, halke haath se… din mein do baar. Khoon aksar masoodon ki sujan ka pehla nishaan hota hai… isliye dentist ko zaroor dikhaiye." | "Animated character" top left. |
| 24.3–40 s | Card **SAWAAL 2 · Bachchon ki aankhein?**; stamp **3–5 SAAL**. | Blinky: "Bachchon ki aankhein pehli baar kab check karwaayein?" Tara: "Teen se paanch saal ki umar mein, school shuru hone se pehle… ek baar zaroor. Aur agar bachcha TV ke bahut paas baithta hai, ya aankhein sikodta hai… toh pehle hi dikhaiye." | |
| 40–56.2 s | Card **SAWAAL 3 · Check-up kitni baar?**; stamp **DENTIST BATAYENGE**. | Smiley: "Daant ka check-up aur safaai… kitni baar karwaayein?" Tara: "Sabke liye ek hi niyam nahi hai. Kisi ko teen mahine mein, kisi ko saal-do saal mein. Aapke daant aur masoode dekh kar… dentist batayenge ki aapko kab aana hai." | |
| 56–61.2 s | Tara, closing; mascots wave. | "Aapka bhi koi sawaal ho… toh clinic aakar zaroor poochiye." | |
| 61.2–68.2 s | Welcome at the line-art clinic door (the Nuskhe reel's own clip, reused). | Blinky: "Welcome to The Caring Touch!" | Big logo, "Dental & Eye Care · New Rajinder Nagar · New Delhi". |
| 68.2–73.2 s | End card on paper. | Music. | Big logo, *Patients ke sawaal, Dr. Tara ke jawaab.*, button **Save this for your next check-up**, mascots, disclosure. |

## How it was made
- **CAST project:** "TCT — Patients ke sawaal, Dr. Tara ke jawaab", id `4ebe86eb-17a4-4b21-9568-b0191c84579d`. The timeline holds the uploaded picture plus the TCT logo overlay (3 sizes), all subtitles, the "animated character" label, the welcome line, the disclosure, one voice item per section and the music bed: all editable in the CAST editor. (The watermark copy was exported with the P added, then the clean timeline was saved back.)
- **Omni 1.2 Flash clips (frames mode):** hook 8 s from `base.png`; 7 clinic clips (6–10 s) each starting and ending on `clinic_first.png`, 3-frame crossfades at the joins. Welcome reused from the Nuskhe reel (₹0).
- **Voices (speech-to-speech, timing kept, lip-sync holds):** Tara = **Kanika** `C2S5J6WvmHnrQWjUu6Rg`; Blinky = **Teddy** `XjGYkUkzth8BPs29fmcV`; Smiley = **Bholu** `5krdMTA5HonvWAlY2vSx` (Kiran was the other option in the sample). 2 takes per line, take 1 used (all word-perfect).
- **Drawn locally (exact):** hook icons, question cards (pill, icon, question) and stamps on the clinic wall, welcome address, end card (`Working files/build.py`, `sample.py`, `pic_hook.py`).
- **Export:** CAST's own export pipeline run locally (`Working files/cast_export.py`), since CAST's Export button fails on this machine (ffmpeg 9, see CAST-ISSUES).

## QC
- Omni's original speech, every converted take and the final export transcribed (Sarvam): all word-for-word.
- 2,197 frames = 73.23 s at 30 fps (both files). −14.0 LUFS, peak −1.8 dBFS.
- Contact sheet: characters on-model, mascots stay small, no stray AI text; stamps have a paper backing so they read over the sofa.

## Cost (shared wallet)
| Item | Cost |
|---|---|
| Omni 65 s (sample: hook 8 + q1a 10; full: 47) | ₹455 |
| ElevenLabs speech-to-speech (22 calls) + forced alignment | ~₹8 (not logged in CAST, see CAST-ISSUES) |
| **Total** | **about ₹463** |

## Sources for the answers
- Bleeding gums (keep brushing, soft brush, twice a day; often the first sign of gum inflammation; see a dentist): NHS gum disease, ADA, MouthHealthy.
- Children's eyes (screening at ages 3–5, before school; earlier if signs): AAO/AAPOS joint statement 2022, Michigan Medicine.
- Check-up interval (3 months to 2 years, the dentist decides): NHS dental check-ups, NICE CG19.
Full links in `Working files/PLAN.md`.

## Open items before posting
1. **TCT's doctors approve all three answers**, especially Q2's age and signs (sitting close to the TV, squinting) and Q3's wording.
2. **Owner's OK on Dr. Tara** (still open from the Nuskhe reel).
3. **Disclosure placeholders:** Dr. Neeraj and Dr. Payal's qualifications and registration numbers (CAST text item `t_disclosure`).
4. The client OKs the AI characters in the ad.
