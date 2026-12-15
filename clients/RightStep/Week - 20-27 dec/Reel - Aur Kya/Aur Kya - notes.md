# RightStep Advisors: "Doctor, engineer, CA… aur kya?" presenter reel, full v1 (15 Dec 2026)

**File:** `RightStep - Aur Kya presenter v1 (24.9s).mp4`. 9:16, 1080×1920, 30 fps, 24.9 s, 746 frames, −14.9 LUFS, peak −1.4 dBTP.
**With watermark:** `RightStep - Aur Kya presenter v1 + Prometrix watermark (24.9s).mp4`, the same reel with the Prometrix colour "P" bottom right (editor overlay `o_prometrix_wm`, 80% opacity). The CAST project now holds this version. To remove the P, delete that overlay in the editor and re-export.
**Covers:**
- `cover.jpg`: her three-finger moment with the title "Doctor, Engineer, CA… aur kya?" and the logo top right.
- `cover 3x4-safe.jpg`: the same, with the logo moved down so the logo and title sit inside Instagram's 3:4 grid crop.

**Idea:** the three careers every student hears about, then the site's own numbers: 20 career clusters, 160+ career paths, 3000+ occupations. "Which one is right for you?" leads to the career assessment. It follows the Psychometric presenter reel, with the same presenter, backdrop and logo.

## Caption (suggested)
> Doctor, Engineer, CA… aur kya? 🤔
>
> Zyaadatar students ki list yahin khatam ho jaati hai. Par asal mein 20 career clusters, 160+ career paths aur 3000+ occupations hain.
>
> Inmein se aapke liye kaunsa sahi hai? Right Step ke career assessment se shuru kijiye.
> 👉 Start Career Assessment: rightstep.edumilestones.com
>
> Some scenes in this video were made with AI.

Hashtags: #careerguidance #careercounselling #careerassessment #class10 #class12 #streamselection #careeroptions #rightstepadvisors

## What's on screen
| Time | Framing | She says | On screen (white serif, bottom) |
|---|---|---|---|
| 0–3.9 s | tight (1.25×); counts 1-2-3 on her fingers, then shrugs | "Doctor… engineer… CA… aur kya?" | builds word by word: "Doctor…" → "Doctor… Engineer…" → "Doctor… Engineer… CA…" → **"…aur kya?"** |
| 3.9–7.7 s | medium (1.12×) | "Zyaadatar students ki list, bas yahin khatam ho jaati hai." | the same line |
| 7.7–15.3 s | normal; her hands open wider with each number | "Jabki asal mein, bees career clusters hain… ek sau saath se zyada career paths… aur teen hazaar se zyada occupations." | "Jabki asal mein…", then **20** Career Clusters → **160+** Career Paths → **3000+** Occupations (big bold serif) |
| 15.3–21.9 s | medium (1.12×); she asks, then points at the viewer | "Inmein se aapke liye kaunsa sahi hai? Right Step ke saath, aaj hi career assessment start kijiye." | the same lines |
| 21.9–24.9 s | animated end card from her last frame: blur to navy, logo pop, button pop | — | RightStep logo · **Start Career Assessment** · rightstep.edumilestones.com · "Some scenes made with AI" |

The RightStep logo is top right until the end card. The framing changes on every cut, so the small jumps between the chained clips read as edits.

## Checks
- **Words:** transcribed from the finished reel (Sarvam STT). Every word is correct, including the numbers and "CA" said as two letters.
- **Voice:** her own Omni voice. Each clip was chained from the previous clip's last frame. Median pitch: pA 239 Hz, pB 244 Hz, pC 254 Hz (the Psychometric reel measured 250). It rises slightly as she gets more animated.
- **Picture:** hands and fingers checked (one, two, then three clean fingers; the open-arm gestures are clean). No text, watermark or extra people from the AI. Subtitles never sit on her face or hands; in the tight hook they sit lower (y 0.945).
- **Sound:** her voice plus a soft music bed made in code (nothing licensed); a resolve and chime on the end card.
- **Claims:** "20 Career Clusters, 160 + Career Paths and 3000+ Occupations" and "Start Career Assessment" are from rightstep.edumilestones.com, word for word. No "best", no guarantee, no ranking.

## Open items (client)
1. **The presenter is AI-made**, the same face as the Psychometric reel. She is never named or called the counsellor. The client must approve using an AI presenter (still open from that reel). Instagram may label the reel as AI.
2. **The wording:** approve the Hinglish lines.
3. **Subtitles at y 0.885–0.945** can sit under Instagram's caption overlay on some phones. Each line is short and is also spoken.

## Cost: ₹207.54 (cap ₹250)
| Item | ₹ |
|---|---|
| Omni pA 8 s / pB 8 s / pC 7 s | 56 + 56 + 49 = 161.00 |
| Paper version, sample v1 (dropped by the owner): 2 images + 6 s Omni + ElevenLabs takes | 46.54 |
| Sarvam takes (paper version) | 0 (cost report returns 409, in CAST-ISSUES) |

## Working files
`Working files\`:
- `PLAN.md` (v2) and `prompts\pA.txt`, `pB.txt`, `pC.txt`.
- `state.json`: CAST project `02188b66-83a0-4dfd-8076-94d38122485d` with all asset, clip and audio ids.
- **Scripts:**
  - `studio.py`: stills and clips.
  - `pic2.py`: the picture. Shots, punch-ins and end card; uploaded as one clip with her voice.
  - `tl.py save full`: the CAST timeline. Subtitles, numbers and logo are CAST text and overlay items, so they're editable in the editor.
  - `bed.py`: music.
  - `cover.py`: the covers.
  - `cast_export.py`: local export with CAST's own code.
- The paper version's files (`ink.py`, `plates.py`, `pic.py`, `vo.py`, `fA/fB` stills) are kept for reference.
