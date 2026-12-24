---
name: pradhan-prostate-or-cancer-reel
description: Dr Pradhan 'Baar-baar peshaab: badha prostate ya cancer?' 59 s reel, 24 Dec 2026, teammate; his own Instagram explainer series reviewed first; AI couple + four lip-synced shots of him; project 7c0f8152; ₹387.92
metadata:
  type: project
---

# Dr Pradhan: "Baar-baar peshaab: badha prostate ya cancer?" (24 Dec 2026, teammate)

Reel folder: `clients/Dr. Pradhan/Week - 20-27 dec/Reel - Prostate Or Cancer/` (notes file there has the caption, the on-screen table, claims and open items). CAST project `7c0f8152-e9f8-45bb-9660-02cdbec614c5`. 59.0 s, 1,770 frames, −14.1 LUFS; the watermarked file is the final. ₹387.92 logged.

## His own Instagram reels (what the teammate showed us)
- Account `dradityapradhanurologist`. A Hindi explainer series, 1:44–2:27 each, square 720p: him in a white coat talking to camera outside the hospital, Devanagari subtitles on a blue band, a few medical illustrations, end card "To know more, consult our experts today!". 1–9 likes each.
- Topics done: small kidney tumour (partial nephrectomy), non-muscle-invasive bladder cancer, muscle-invasive bladder cancer, diagnosing bladder cancer. **Don't repeat these.**
- They carry **Venkateshwar Hospital, Sector 18A, Dwarka**; he is now at Shalby, Gurugram (his site). Use Shalby.
- They open with "आज मैं … के बारे में बात करने जा रहा हूँ" (no hook) and run long. Ours: a question hook in 2 s, about 1 minute, 9:16.
- Reading them: the reel's `/embed/captioned/` page has the `<video>` src; Playwright can read it, curl downloads it. Captions are tags only.
- Unused topic ideas from that review (all with site claims): high PSA → next steps (exam, MRI, TRUS biopsy, bone scan); robotic prostatectomy (less blood loss, smaller cuts, shorter stay; "Recovery varies"); big kidney tumour / one kidney is enough (radical nephrectomy, "near normal life"); who can donate a kidney; what to bring to the first consult.

## What worked
- **The format the teammate keeps choosing:** an AI couple/family with faces visible for the hook and the "after", Dr Pradhan explaining on camera in between. English subtitles only.
- **Only one white-coat photo of him exists** (site D7DFF28F, 683×1024). For a second angle, a close crop of it (400×711 from the top centre) cut against the wide one works as a two-camera interview; never put two shots of the same framing next to each other.
- Four 8 s Omni clips of him from that photo, each word-perfect first try; speech-to-speech into his clone, pauses muted.
- End card reused from The First Visit (console photo + the 18 Dec editor layout), so the two reels match.

## What went wrong
- **Bedroom first frame blocked by Google's safety filter** (man in a vest, wife lying in bed). Both fully dressed, her sitting up against the headboard with a shawl: passed. Not billed.
- **Dark subtitles over his close shot ran into the blue scrubs V and the coat badge.** A thin white outline (`stroke 0.005, stroke_color #FFFFFF`) on the ink text fixed it everywhere.
- `cast_export.py` chdirs into CAST/backend, so a relative output path lands in the CAST folder. Give an absolute path.

## Open items
NMC 7.2(b) (AI clip of him in his clone, no AI label); he approves all 6 cloned lines; client OK for the AI couple; NMC registration number; the CTA under NMC 2026. His coat badge may show the Venkateshwar logo.
