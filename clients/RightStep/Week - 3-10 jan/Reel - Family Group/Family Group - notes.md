# RightStep Advisors: "Family Group" reel, v2 (30 s, 29 Dec 2026)

**File:** `RightStep - Family Group v2 (30s).mp4`. 9:16, 1080×1920, 30 fps, 30.0 s, 900 frames, −14.0 LUFS, peak −1.4 dBFS.
**With watermark:** `RightStep - Family Group v2 + Prometrix watermark (30s).mp4`, the colour Prometrix "P" bottom right (editor overlay `o_prometrix_wm`). The CAST project now holds this version. To remove the P, delete that overlay and re-export.
**Covers:** `cover.jpg` (the full chat with his half-typed "Mujhe toh design pasand hai…", the line "Sabne bata diya… tumse kisi ne poocha?", the logo) and `cover 3x4-safe.jpg` (the chat shrunk so the logo and title sit inside Instagram's 3:4 grid crop).
**History:** v1 was only the 10 s opening (the teammate meant it as the first 10 s, not the whole reel). The 30 s v2 keeps that opening and adds the rest. The v1 files were replaced.

**Idea:** a phone-screen POV. After the Class 10 result, the family group tells the student what to take. He types "Mujhe toh design pasand hai…", doesn't send it, clears it, and leaves the chat. He searches "10th ke baad stream kaise chunein", opens RightStep's real website, finds the 8th–10th career analysis and taps Start Now. Back in the group he writes "Pehle main career assessment karunga, phir decide karte hain 🙂", and Papa says "Theek hai beta 👍". There's no AI footage, no voice and no presenter: a new format for RightStep after three presenter reels.

## Caption (suggested)
> Result aate hi family group mein sab career counsellor ban jaate hain 😅
>
> Science lo… CA karo… engineering… doctor… Par tumhe kya pasand hai, ye kisi ne poocha?
>
> Stream chunne se pehle, ek baar khud ko samjho. Right Step ka career assessment 8th, 9th aur 10th ke students ko ye samajhne mein madad karta hai ki kaunsa career path aur kaunse subjects unhe suit karte hain.
> 👉 Start Career Assessment: rightstep.edumilestones.com
>
> Tag karo us family member ko jo sabse pehle advice deta hai 👇

Hashtags: #streamselection #class10result #afterclass10 #careerguidance #careercounselling #careerassessment #sciencevscommerce #parentsandkids #careerplanning #rightstepadvisors

KEYWORDS: stream selection after class 10, science or commerce, family pressure career, career assessment for class 8 9 10, career guidance

CHECK BEFORE POSTING:
- The owner OKs the change from the presenter format.
- The client approves the wording and the use of their website on screen (their public email and phone show for about a second at the top of the page).
- "Sharma ji ka beta" is a common joke, not a real person. The other search results are blank placeholders (no real sites).

## What's on screen
| Time | Phone screen | Bottom line (white serif) |
|---|---|---|
| 0–4.6 s | the family group fills up, newest message at the bottom: Papa "95% aaye hain! 🎉 Science hi lena ab." · Mausi "Commerce lo, CA mein bahut scope hai 👍" · Chacha "Engineering karo. Sharma ji ka beta bhi kar raha hai." · Dadi "Beta doctor banna 🙏" ("… is typing" in the header first) | "10th ka result aate hi…" |
| 4.75–9.6 s | he types "Mujhe toh design pasand hai…" and stops; Mummy "Pehle admission toh lo 😅", Papa "Toh Science final ✅"; he clears his text letter by letter | "Sabne bata diya… / tumse kisi ne poocha?" |
| 9.6–13.7 s | he taps back, the chat slides away; he searches "10th ke baad stream kaise chunein"; results come in; he taps the RightStep result | "Toh khud se poocho." |
| 13.7–21.9 s | RightStep's real home page: logo, then the hero ("Comprehensive Career Counselling by Expert… 20 Career Clusters, 160 + Career Paths and 3000+ Occupations"), then a scroll to "Career Analysis for 8th, 9th & 10th Class – It will help you to find out most suitable career path and subjects", highlighted; he taps Start Now | (18.7 s) "Kaunsa career path… / kaunse subjects… tumhare liye." |
| 21.9–27 s | back in the group: he types and sends "Pehle main career assessment karunga, phir decide karte hain 🙂"; Papa: "Theek hai beta 👍" | "Stream marks se nahi… / tumse match honi chahiye." |
| 27–30 s | the phone drops away; logo pop, "Stream chunne se pehle,", **Start Career Assessment** button, rightstep.edumilestones.com | — |

The RightStep logo is top right until the end card.

## Checks
- **Frames:** 900 frames = 30.0 s × 30, so no frames lost. 16 stills and a 20-frame export sheet checked. Every bubble and line fits; the bottom lines never sit on the phone. The reply box grows to 3 lines and pushes the chat up, as a real app does.
- **Sound:** a soft music bed plus quiet message pops, key ticks (typing and clearing) and a soft click on each tap, all made in code. −14.0 LUFS, peak −1.4 dBFS.
- **Claims:** the website screens are RightStep's real public home page (captured 29 Dec 2026, `capture.py`). The search result's title and snippet are the site's own text. The bottom lines claim nothing about results. No "best", no guarantee. The family and their messages are fictional; the chat and search looks are generic (no app names or logos).

## Cost: ₹0
No generations: the HTML stage, the website capture, the music and the sounds were all made locally.

## Working files
`Working files`:
- `PLAN.md`.
- `stage/reel.html`: render(t), with the timing table at the top of the script. `stage/reel_v1_10s.html` is the first 10 s version.
- `capture.py` → `stage/img/site.png` + `site_boxes.json/.js`.
- `render.py video 30 stage_v2`, `sfx.py`, `bed.py 30 27`, `tl.py save`, `cover.py 195`, `new.py`, `cast_export.py`.
- `state.json`: CAST project `ba3c700d-1538-4e40-8836-3e6f21bf95b7`.
