# BEACON "AI Test" clip: Skin & aesthetic (C1) · Defence Colony, v1

**Made:** 17 Dec 2026, for the Prometrix campaign (BEACON Group B, Touch 1 / W1).

**File:** `AI Test - Skin - Defence Colony (4x5).mp4`. It isn't in git; share it through Drive or WhatsApp.
- 1080×1350 (4:5), 30 fps, 24.3 s, 729 frames, 7.2 MB.
- H.264 Main profile with no B-frames, which plays on Android WhatsApp. No audio track, which WhatsApp allows.

**Cover:** `cover.jpg`, the key-line frame. In WhatsApp the chat shows the first frame, "We asked ChatGPT…".

**Cost:** ₹0. No CAST generation, no voice, no music.

## What it is

One shared WhatsApp template video for every Skin & aesthetic target in Defence Colony. It says "Your clinic" instead of a clinic name, so one video serves the whole group (owner's decision, 17 Dec).

The picture is a **real recording of ChatGPT**. A fresh, logged-out Chrome at phone size (390×844, 3× sharp) asked the doc's Prompt A on 17 Dec 2026 at 12:28 IST:

> Who is the best dermatologist in Defence Colony, Delhi?

We sped it up and laid the bar and boxes on top. Nothing ChatGPT wrote was retyped, blurred or changed.

**ChatGPT recommended 5:**
1. Dr. Deepali Bhardwaj
2. Dr. Latika Arya
3. Dr. Geetali Kharghoria
4. Dr. Samridhi Minhas
5. Dr's Point

The full answer is in `Working files/rec/take4/answer.txt`, and the page itself in `answer.html`.

## On screen, when

| Time | Picture | Top bar (Arial bold, white on navy #1F3A5F at 80%) |
|---|---|---|
| 0.0–2.0 | Empty ChatGPT ("What are you working on?") | "We asked ChatGPT…" · small: "Recorded 17 Dec 2026 · Delhi" |
| 2.0–5.6 | The question typed (sped up), then held in full | same |
| 5.6–7.1 | Sent; "Searching the web" | "…for Defence Colony" |
| 7.1–9.5 | The answer appears (real frames, softly dissolved) | no bar |
| 9.5–16.0 | One real scroll through the list. Orange outline boxes numbered 1–5 appear as each name passes (9.5 / 11.2 / 12.8 / 14.5 / 15.7) | "5 dermatologists recommended" |
| 16.0–17.6 | The camera pulls back to the whole list with all 5 boxes | same |
| 17.6–21.3 | Hold, gentle push-in | **"Your clinic isn't one of them."** |
| 21.3–24.3 | End card fades in from the chat, BEACON navy | "More patients now ask AI before they ask a friend." (white) · "Where do you stand? Reply YES" (orange #E07A1F) · **BEACON**, by Prometrix |

## Who must NOT get this template

ChatGPT names these clinics, so for them "isn't one of them" would be false. They get the good-news variant or nothing.

| Send # (C1 tab) | Clinic | Named in |
|---|---|---|
| 451 | Dr. Deepali Bhardwaj | every run |
| 471 | Dr. Latika | every run |
| 420 | Monaris Skin & Hair Clinic (Dr. Geetali Kharghoria) | every run |
| 495 | Dr's Point | takes 2, 3, 4 |
| 431 | Dr. Samridhi Minhas | takes 1, 4 |
| 179 | Juverne (Dr. Sonam Yadav) | take 1 |

**So 75 of the 81 C1 Defence Colony targets can get it.**

**ChatGPT's answer changes from run to run.** Four runs within 25 minutes gave 5, 4, 4 and 5 names, and the list shifts at the edges (`Working files/rec/take1–4`). Exclude anyone named in **any** run. A doctor who asks ChatGPT themselves may get a slightly different list. The "Recorded 17 Dec 2026" label keeps the clip honest about which answer it shows.

## Proposed WhatsApp template text (from the doc's Touch 1, made generic)

> Dr {{1}}, here's the 20-second clip.
> We asked ChatGPT: "Who is the best dermatologist in Defence Colony, Delhi?"
> It recommended 5 dermatologists. Your clinic didn't come up.
> I'm Sudhir from BEACON. We help dermatologists in Defence Colony get found on Google and AI. Shall I send your free one-page visibility report?
> [Yes, send my report]  [Not now]

## Changes from the doc's spec, and why

- **4:5, not 9:16:** the owner asked for the WhatsApp template ratio. Meta sets no single ratio for template videos; 4:5 shows almost uncropped in the chat bubble and matches BEACON's other WhatsApp cards (1080×1350). A 9:16 render is one command away (it needs a camera tweak).
- **"Your clinic"** instead of {Clinic}, the owner's decision: one video per group and locality.
- **"5", not "3":** the number on screen must be what ChatGPT actually said.
- **Boxes appear during the scroll, then a pull-back to the whole list.** ChatGPT's list (with photos and details) is taller than one phone screen, so all five names can't be boxed on one real frame. The pull-back uses a strip stitched from the recording's own frames, aligned to the pixel.
- **The "Recorded" label** stays on the bar while it's shown (the doc had it 0–2 s only), because it's the proof of when we asked.
- **"by Prometrix"** under BEACON, as in the doc's email signature.

## Open items for the owner

1. **The BEACON logo file**, if one exists. The wordmark is now orange Arial bold, as on the doc's cards.
2. **Real doctors on screen.** The video shows five named doctors, their photos and their clinic phone numbers exactly as ChatGPT showed them, and it goes to their peers. That is the doc's design. Please confirm you're comfortable, and that Meta approves the template.
3. **"More patients now ask AI before they ask a friend."** This is the doc's line, but it has no source behind it. Keep it, or soften it to "More patients now ask AI, too."
4. **The answer goes stale.** Re-record for each new group and locality, and again if the template is reused weeks later.
5. **Watermark:** a second file with the colour Prometrix "P" (house rule) can be made if wanted.

## How the next group or locality is made (about 10 minutes, ₹0)

From `Working files/`:

```
<pwenv>/python.exe record_chatgpt.py "<Prompt A>" rec/<take>
<CAST venv>/python.exe align.py rec/<take>
python timeline.py rec/<take>          # first set LOCALITY, SPECIALTY_PLURAL, RECORDED at the top
<pwenv>/python.exe render.py stills rec/<take> plan_1080x1350.json 1 5.3 8 12 17 20 23
<pwenv>/python.exe render.py video  rec/<take> plan_1080x1350.json "out/<name>.mp4" 18
```

`<pwenv>` is `C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts`. `<CAST venv>` is `D:/My Agent/CAST/backend/venv/Scripts`.

Then check the answer's names against that group and locality in the xlsx and list the exclusions.
