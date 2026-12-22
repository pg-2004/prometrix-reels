# RightStep Advisors: "Marks ne stream chuni… ya tumne?" presenter reel, full v1 (22 Dec 2026)

**File:** `RightStep - Marks Ya Tum v1 (43.9s).mp4`. 9:16, 1080×1920, 30 fps, 43.9 s, 1318 frames, −14.1 LUFS, peak −1.4 dBFS.
**With watermark:** `RightStep - Marks Ya Tum v1 + Prometrix watermark (43.9s).mp4`, the same reel with the Prometrix colour "P" bottom right (editor overlay `o_prometrix_wm`, 80% opacity). The CAST project now holds this version. To remove the P, delete that overlay in the editor and re-export.
**Covers:**
- `cover.jpg`: her hook frame with the title "Marks ne stream chuni… ya tumne?" and the logo top right.
- `cover 3x4-safe.jpg`: the same, with the logo moved down so it sits inside Instagram's 3:4 grid crop.

**Idea:** the line every family says ("95% aaye… toh Science le lo?") against what marks actually show. Then the 8th–10th career assessment, the site's numbers (20 career clusters, 3000+ occupations), and "the stream should match you, not your marks". Week 27 Dec – 3 Jan, timed for the run-up to Class 10 boards. It uses the same presenter, backdrop and logo as the Psychometric and Aur Kya reels.

## Caption (suggested)
> 95% aaye… toh Science le lo? 🤔
>
> Marks batate hain tumne kitna padha, ye nahi ki tumhe kya suit karta hai. Kisi ko Maths achha lagta hai, kisi ko logon se baat karna, kisi ko design.
>
> Right Step ka career assessment 8th, 9th aur 10th ke students ke liye hai. Ye samajhne mein madad karta hai ki kaunsa career path aur kaunse subjects tumhe suit karte hain. 20 career clusters, 3000+ occupations.
>
> Stream chunne se pehle, career assessment start kijiye.
> 👉 Start Career Assessment: rightstep.edumilestones.com
>
> Some scenes in this video were made with AI.

Hashtags: #streamselection #class10 #careerguidance #careercounselling #careerassessment #afterclass10 #boardexams #careerplanning #rightstepadvisors

KEYWORDS: stream selection after class 10, science or commerce, career assessment for class 8 9 10, career guidance, marks vs interest

CHECK BEFORE POSTING:
- The client approves the AI presenter (open since the Psychometric reel). Instagram may label the reel as AI.
- The client approves the Hinglish wording.
- Phone 9899091521 is on the site; not used in the reel. Add it to the caption only if the client wants.

## What's on screen
| Time | Framing | She says | On screen (white serif, bottom) |
|---|---|---|---|
| 0–3.0 s | tight (1.25×); hand up, playful "parent" frown | "95% aaye… toh Science le lo?" | "95% aaye… / toh Science le lo?" |
| 3.0–9.9 s | medium (1.12×) | "Ye line har ghar mein sunte hain. Par marks batate hain tumne kitna padha… ye nahi ki tumhe kya suit karta hai." | the same, one line at a time |
| 9.9–17.3 s | normal; one hand, then the other | "Kisi ko Maths achha lagta hai, kisi ko logon se baat karna, kisi ko design. Ye sab marksheet pe nahi dikhta." | the same, one phrase at a time |
| 17.3–27.0 s | medium (1.12×) | "Isiliye Right Step ka career assessment hai, eighth, ninth aur tenth ke students ke liye. Ye samajhne mein madad karta hai, kaunsa career path aur kaunse subjects tumhe suit karte hain." | the same; "8th, 9th aur 10th" in numerals |
| 27.0–34.0 s | normal; her hands open wider | "Bees career clusters… teen hazaar se zyada occupations… inmein se tumhare liye kya sahi hai?" | **20** Career Clusters → **3000+** Occupations (big bold serif) → the question |
| 34.0–37.2 s | tight (1.25×) | "Stream marks se nahi… tumse match honi chahiye." | the same |
| 37.2–40.9 s | medium (1.12×); she gestures to the viewer | "Stream chunne se pehle, career assessment start kijiye." | the same |
| 40.9–43.9 s | animated end card from her last frame: blur to navy, logo pop, button pop | — | RightStep logo · **Start Career Assessment** · rightstep.edumilestones.com · "Some scenes made with AI" |

The RightStep logo is top right until the end card. Every cut sits in one of her pauses and changes the framing, so the joins between chained clips read as edits.

## Checks
- **Words:** each clip and the finished reel were transcribed with Sarvam STT. Every word is correct, including "95%", "eighth, ninth aur tenth", "bees" and "teen hazaar".
- **Picture:** a contact sheet of every clip plus a 20-frame sheet of the export. The face is the same throughout (chained from `presenter_fA`). Hands are clean. There's no AI text or watermark. Subtitles never sit on her face or hands; they go lower (y 0.925) in the tight shots.
- **Export:** 1318 frames = 43.93 s × 30, so no frames lost.
- **Sound:** her own Omni voice plus a soft music bed made in code (nothing licensed); a resolve and chime on the end card. −14.1 LUFS, peak −1.4 dBFS.
- **Claims** (rightstep.edumilestones.com): the 8th–10th assessment "will help you to find out most suitable career path and subjects" (said as "samajhne mein madad karta hai", not a promise). "20 Career Clusters … 3000+ Occupations" is on the home page. "Start Career Assessment" is the site's CTA. No "best", no guarantee, no ranking.

## Cost: ₹308 (no cap; the teammate said "no cap")
| Item | ₹ |
|---|---|
| Omni mA 10 s, mB 8 s, mC 10 s, mD 8 s, mE 8 s = 44 s at ₹7/s | 308.00 |
| Images, voice, music | 0 (existing presenter still, her own Omni voice, bed made in code) |

## Working files
`Working files\`:
- `PLAN.md` and `prompts\mA–mE.txt`.
- `state.json`: CAST project `4d04f911-8b16-43a3-825f-ab6f768bccf5` with every asset and clip id.
- **Scripts:**
  - `new.py`: makes the project.
  - `studio.py`: stills and clips.
  - `chain.sh`: makes mB–mE, each from the previous clip's last frame, and transcribes each one.
  - `pic2.py full`: the picture (shots, punch-ins, end card), uploaded as one clip with her voice.
  - `tl.py save full`: the CAST timeline (subtitles, numbers and logo are editable CAST items).
  - `bed.py`: the music.
  - `cover.py 45`: the covers.
  - `cast_export.py`: local export using CAST's own code.
