# PLAN: "AI aapki 500 page ki PDF kaise padhti hai?" (RAG explainer, 9:16)

Side project, not for a client. Brief from the owner (30 Dec 2026): remake the reel at
https://www.instagram.com/reel/DfWyU-MSq0m/ (devmonk.preetam, "How ChatGPT works internally", 118 s, 1080×1920)
as an HTML stage, with an ElevenLabs voice.

## What we keep and what we change

**Kept (the format):** the same 118 s structure and the same order of ideas, as in the table below:
- a dark navy blueprint grid, a mono "SYSTEM DESIGN: RAG" label at top left, a step line "STEP n/6 · …" with progress dots, and a bold condensed headline under it in yellow, cyan or green;
- the scenes: a phone chat → a grid of ~600 chunks with 5 lit up → RAG title → 6-step list → PDF→server→text and OCR → scissors cutting chunks → embedding model → 3D vector arrows → a vector-database cube full of points → query vector and nearest 5 → prompt box → LLM → the answer on the phone → a wrong chunk → CTA.

**Changed (so it's ours, not a copy of the creator's work):**
- **Our own script and on-screen words.** I couldn't hear the original voice, and copying a creator's script word for word would be copying their work anyway.
- **Our own example.** A fictional `Car_Insurance_Policy.pdf` and the question "Claim kitne din mein file karna hai?" replace the original's HR notice-period example.
- **A generic "AI chat" phone UI** with no ChatGPT logo or name. The title says "AI", because ChatGPT's internals aren't public and the reel shows the general RAG method.
- **Our own end card and handle**, not "Follow 🐒" or @devmonk.preetam. *Open item: which handle or brand goes on the end card?*
- Numbers are marked "(illustrative numbers)", as in the original.

## Beats (timed to the original, about 118 s)

| t (s) | Screen | Headline on screen | Voice (Hinglish, Nivaan A) |
|---|---|---|---|
| 0–3 | Paper stack "PAGES 56/500" ticking up, phone with empty AI chat | 500 PAGE PDF → 3 SEC MEIN ANSWER? | "500 page ki PDF daali… aur teen second mein answer?" |
| 3–8 | Phone: PDF chip, question, answer with a "page 214" source pill | 3 SEC · PAGE NUMBER KE SAATH | "Woh bhi page number ke saath. Ye hota kaise hai?" |
| 8–14 | Grid of ~600 blue tiles, "500 PAGES = ~600 PIECES"; 5 tiles light up yellow with p.212–215 tags | SIRF 5 PIECES PADHE | "Sach ye hai, AI poori PDF padhti hi nahi. Woh use chhote tukdon mein todti hai, aur sirf paanch padhti hai." |
| 14–17 | Question pill at the top, lines to the 5 tiles | 600 MEIN SE WAHI 5 KAISE? | "Par chhe sau mein se sahi paanch kaunse… ye pata kaise chalta hai?" |
| 17–20 | Big glowing "RAG", Retrieval-Augmented Generation, 1 · SEARCH ››› 2 · ANSWER | THIS IS CALLED RAG | "Isko kehte hain RAG. Pehle dhoondo, phir jawab likho." |
| 20–23 | List of 6 steps, step 1 highlighted | ISKA SYSTEM DESIGN | "Aur iske peeche hain chhe steps." |
| 23–32 | PDF → SERVER → text lines; second row: scanned page → OCR → text; "THIS IS CALLED OCR" card | UPLOAD → SERVER TEXT NIKAALTA HAI / SCANNED PAGE? OCR = PHOTO → TEXT | "Step one. Upload hote hi server PDF se text nikaalta hai. Aur agar page scanned photo hai, toh OCR us photo ko padh ke text bana deta hai." |
| 32–44 | Page with scissor cuts → 5 chunk cards "CHUNK 213 · p.211"… → "1 CHUNK ≈ 400 WORDS"; overlap view (same line yellow in two cards); "500 PAGES → ~600 CHUNKS" | TEXT → CHHOTE PIECES = CHUNKS / OVERLAP: LINE BEECH MEIN NA KATE | "Step two. Ye text chhote pieces mein kata jaata hai, inhe chunks kehte hain. Ek chunk, lagbhag chaar sau words. Aur har cut thoda overlap ke saath, taaki koi line beech mein na toote. Paanch sau pages, around chhe sau chunks." |
| 44–62 | Chunk card → EMBEDDING MODEL → vector typing out, "1,536 NUMBERS"; then 3D arrows on a floor grid: two lines with different words land close, an unrelated one far away | CHUNK → 1,536 NUMBERS / NUMBERS = MEANING, WORDS NAHI / WORDS ALAG · NUMBERS CLOSE | "Step three. Har chunk jaata hai ek embedding model mein, aur bahar aate hain pandrah sau chhattees numbers. Ye numbers words nahi, matlab pakadte hain. Isliye 'claim kab tak karna hai' aur 'kitne din mein report karna hai'… words alag, par numbers paas-paas." |
| 62–72 | Wireframe cube labelled VECTOR DATABASE fills with points, counter "600 CHUNKS · NUMBERS + PAGE NO."; phone slides in: "UPLOAD: PROCESSING…" | VECTOR DATABASE = NUMBERS SE SEARCH / YE SAB UPLOAD PE HI HO JAATA HAI | "Step four. Saare chunks ke numbers, page number ke saath, ek vector database mein save hote hain. Aur ye sab upload ke time pe hi ho jaata hai." |
| 72–92 | Phone: question typed, typing dots; camera flies into the cube; yellow query arrow, 3 nearest points with scores 0.92 / 0.87 / 0.89; red "compare all 600" lines struck; green index path hopping to the top 5 | TUMHARA QUESTION → NUMBERS / SABSE CLOSE CHUNKS KAUNSE? / 600 SE EK-EK COMPARE? NAHI / SHORTCUT INDEX → TOP 5 | "Step five. Ab aap sawaal poochte ho. Aapka sawaal bhi numbers mein badalta hai, aur database dhoondta hai, kaunse chunks iske sabse close hain. Chhe sau se ek-ek karke compare? Nahi. Ek index, kuch hops mein, top paanch dhoondh leta hai. Milliseconds mein." |
| 92–102 | 5 page pills drop into a PROMPT box ("Answer ONLY from the context.", CONTEXT lines, QUESTION) → LLM card | 5 CHUNKS + QUESTION = PROMPT / LLM = ANSWER LIKHNE WALA MODEL | "Step six. Ye paanch chunks aur aapka sawaal milke bante hain ek prompt: 'sirf is context se jawab do'. Aur LLM, jo answer likhne wala model hai, bas yahi prompt padhta hai." |
| 102–105 | Back to the phone, the answer with "page 214" | ANSWER → WAPAS SCREEN PE | "Isliye answer aata hai… page number ke saath." |
| 105–110 | Red card on the phone: "GALAT CHUNK MILA · p.87, Theft claim: 48 ghante" → the answer turns red with a stamp | GALAT CHUNK = GALAT ANSWER | "Par agar search galat chunk le aaye? Sawaal accident ka tha, chunk theft ka mila. Toh answer bhi galat." |
| 110–118 | Dimmed phone, "COMMENT: ISKO FIX KAISE KAROGE?", "YE REEL US DOST KO BHEJO", Follow button pops | ISKO FIX KAISE KAROGE? COMMENT KARO / FOLLOW | "Isko fix kaise karoge? Comment mein batao. Aur ye reel us dost ko bhejo, jo har PDF AI ko de ke sochta hai, ho gaya padhaai." |

The lines are a first draft. Final lengths come from the takes: the stage is timed from the voice's word times, and no pause gets squeezed to fit 118 s.

## How it's made

- **Stage:** one HTML page, `stage/index.html`, 1080×1920, with `render(t)` and a timing table cued from the voice's word times (the method in `playbook/html-stage-videos.md`). Canvas 2D for the 3D arrows, the cube and the points (a simple perspective projection, no WebGL). Fonts: Bebas Neue / Anton for headlines, JetBrains Mono for labels, Inter for UI.
- **Render:** Playwright + system Chrome, 30 fps, JPEG frames in 10 s chunks → ffmpeg H.264. Stills check first.
- **Voice:** ElevenLabs `eleven_v3`, **Nivaan A** `UksqaCE9jifDW7sC50OM` (Hinglish male narrator, energetic explainer), stability 0.0, `[excited]` or no tag. 2 takes per line, each transcribed (`tools/stt_sarvam.py`), wrong words rejected. Alternatives: Ishan `N09NFwYJJG9VSSgdLQbT` (energetic) or Bunty.
- **Sound:** a soft music bed made with numpy, plus a few light whooshes and ticks on scene changes (the original uses sound effects; ours are synthesised, so no licence issue). Mixed to about −14 LUFS, peak < −1 dBFS.
- **Assembly:** local ffmpeg mix (₹0). Nothing touches CAST, because this isn't a client reel. It can go into a Reel Lab project if the owner wants to edit it there.
- **AI vs real:** no AI footage, so no "made with AI" line is needed. The voice is synthetic, not a real person's.
- **Watermark:** a second file with the colour Prometrix P, if wanted.

## Cost

| Item | Estimate |
|---|---|
| ElevenLabs v3: about 1,900 characters × 2 takes, plus a few retakes | ≈ ₹40–70 (approx.) |
| HTML stage, render, music bed, mix | ₹0 |
| **Proposed cap** | **₹100** |

## Order of work after "go"

1. Voice takes, then transcription → pick takes → cost report.
2. Stage for 0–23 s (hook + RAG + step list) as an **opening sample** with voice.
3. After the owner's OK on the sample: steps 1–6 + ending → full render → QC (contact sheet, transcripts, frame count, loudness) → deliver.

## Open items

- End-card handle or brand (Prometrix? your own handle?).
- Voice: Nivaan A, or a voice you'd prefer.
