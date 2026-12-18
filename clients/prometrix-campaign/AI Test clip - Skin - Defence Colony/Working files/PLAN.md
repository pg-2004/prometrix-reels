# Prometrix campaign: BEACON "AI Test" clip (Touch 1), plan v1 + owner's decisions (v2)

Started 2026-12-17. The brief is from the owner's two screenshots and the source files in `C:\Users\Admin\Desktop\Prometrix campaign\`:
- `BEACON Group B Scripts.docx`: section "Touch 1 video script: the AI Test clip";
- `Delhi_Doctor_Cohorts_WA_Voice_December.xlsx`: 3,801 doctors in groups C1–C6.

The xlsx is **not copied into git**, because it holds doctors' phone numbers.

## What it is

A **personalised** 20–25 s vertical clip for one doctor at a time. It goes out on WhatsApp (W1 / Touch 1) once the doctor has said yes to the Voice AI call.
- It is a **real screen recording** of ChatGPT answering the patient's question for that doctor's specialty and locality.
- Orange boxes mark the names ChatGPT recommends, then the line: "{Clinic} isn't one of them."
- No voice and no music, because doctors watch silently between patients. All the meaning is in the on-screen text.

So we are not making one reel. We are making **one template plus a quick per-doctor build**. The first job is one real doctor's clip as the opening sample.

## Format (from the doc)

- 1080×1920 MP4, 30 fps, 20–25 s, **under 16 MB** (H.264, CRF tuned to fit).
- No audio track. A silent AAC track is added only if WhatsApp needs one.
- **One continuous recording.** We may speed it up, but we never cut between the question and the answer. We never blur, crop away, retype or change any of ChatGPT's text.

## Timed beats

| Time | Picture | Text |
|---|---|---|
| 0:00–0:02 | Fresh ChatGPT chat, empty | Top bar: **"We asked ChatGPT…"** · small top-left: "Recorded {date} · Delhi" |
| 0:02–0:06 | Prompt A typed, at 2× | bar stays |
| 0:06–0:08 | Send; the answer starts (1× or 2×) | bar: **"…for {Locality}"** |
| 0:08–0:14 | Real scroll until the names show, no zoom | (no bar) |
| 0:14–0:17 | Hold. Orange outline boxes 1, 2, 3 on the names, 0.5 s apart | bar: **"3 {Specialty}s recommended"** |
| 0:17–0:20 | Same frame, slow zoom to about 120% on the list, held 3 s | bar: **"{Clinic} isn't one of them."** |
| 0:20–0:23 | Fade to the BEACON navy end card, no text animation | L1 big white: **"More patients now ask AI before they ask a friend."** · L2 orange: **"Where do you stand? Reply YES"** · BEACON at the bottom |

Variants use the same timeline:
- **Missing only in Gemini:** the opening bar reads "We asked Google's Gemini…".
- **Doctor named (good news):** their name is boxed in green and the names above it in orange. The bar reads "You're #{AIRank}. Here's who's ahead." End card L2: "Want to be #1? Reply YES".

## Look

- **The doc's style, not our usual reel style:** Arial bold, white, on a navy bar at 80%, in the top 15%. Top bar about 54 px; end card lines about 64 / 56 px; every line under 40 characters.
  - Our house rule is big serif at the bottom with no boxes. Here the doc is explicit, and the chat fills the bottom, so the bar stays on top.
- BEACON colours, measured from the doc's cards: navy about `#1F3A5F`, orange about `#E07B1A`, white.
- The BEACON "logo" in the doc is the orange word **BEACON** in bold sans. We have no logo file.
- Optional second file with the colour Prometrix "P" watermark (house rule 8).

## How it's built (no AI footage, no paid generation)

1. **Recording:** a real ChatGPT session, following the doc's checklist: Do Not Disturb, logged out or a memory-off account, a new chat, Prompt A exactly as written. The raw file is saved as `{DoctorID}_raw_ChatGPT_A.mp4`.
2. **Read the answer:** I transcribe the names from the hold frame. Then I check whether the doctor's clinic is among them, which picks the variant, and how many names there are (see open item 3).
3. **Stage** (`stage/ai_test.html`, `render(t)`): ffmpeg pulls the recording's frames on a time map (2× typing, real scroll, a freeze on the hold frame). The page lays the source frame and the zoom underneath, with the top bar, the outline boxes and the end card on top. The doctor's row in the xlsx fills every `{field}`.
4. **Render** with Playwright and Chrome, 30 fps, into ffmpeg (the `html-stage-videos` pipeline). Then check the size against 16 MB and the frame count.
5. **Per doctor after the sample:** `build.py <DoctorID> <raw.mp4>` produces the clip, so each new doctor takes minutes.

**Cost: ₹0 of CAST credits.** No Omni, no voice, no music. Nothing is billed to the wallet. The picture is a real recording, so no "made with AI" label is needed.

## QC

- 15-frame contact sheet.
- The question is readable once typed.
- The names on the boxes match the recording.
- The clinic is really missing from **the whole answer**, not just the visible part.
- Duration, frame count and file size.
- "Recorded {date}" is the true date of the recording.

## Open items: owner to decide

1. **Who records?** Either (a) the team records on a phone, as the doc's checklist expects, and drops the raw file in; or (b) I record ChatGPT in Chrome at phone size myself. (b) can be fully automated, but it means automating ChatGPT's site, which OpenAI's terms restrict, and it can hit Cloudflare checks. **Recommended: (a).**
2. **Which doctor for the sample?** It should be a Group B doctor (C1 skin, C2 dental, C4 physio, C5 eye/ENT) who has said yes on WhatsApp. Otherwise we take a priority-1 one from the sheet as a test only, not to be sent.
3. **"3 recommended":** ChatGPT often lists 4–6 names. The number on screen must be true. Proposal: box every name and say the real count ("5 dentists recommended"). The Day-0 email subject's "3" changes the same way.
4. **Short clinic name:** many sheet names are long or messy ("Dr Deepti  Cosmoderma Skin Clinic"). "{Clinic} isn't one of them." needs a short form under 40 characters. Add a column, or I shorten them and the team checks.
5. **BEACON logo file:** if one exists, send it; otherwise I set "BEACON" in orange bold, as in the doc's cards.
6. **"Missing" check:** if the clinic is named anywhere in the answer, even below the fold, it is the good-news variant, never "isn't one of them".

---

## v2: owner's decisions, 17 Dec 2026 (these override v1 above)

- **Today's clip:** Cohort **C1 Skin & aesthetic**, locality **Defence Colony**. Values must be real and the clip must look real.
- **Recording:** I record it myself (or build a replica). Done as a real recording: a fresh, logged-out Chrome at phone size, frame by frame.
- **Aspect:** "WhatsApp template aspect ratio". Meta sets no single ratio; **4:5 (1080×1350)** chosen (see the notes file).
- **"Your clinic isn't one of them."** instead of {Clinic}: **one video per group × locality**, because it is a WhatsApp template that needs approval once.

Result: `../AI Test - Skin - Defence Colony (4x5).mp4` and `../AI Test - Skin - Defence Colony - notes.md`. The notes hold the on-screen timing, the exclusion list, the template text and the open items.
