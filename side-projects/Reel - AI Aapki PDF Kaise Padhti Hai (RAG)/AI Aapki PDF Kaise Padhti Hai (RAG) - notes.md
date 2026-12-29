# AI aapki PDF kaise padhti hai? (RAG explainer): notes

The owner's side project (30 Dec 2026), not for a client. It's a format remake of an Instagram explainer reel (devmonk.preetam, "How ChatGPT works internally", 118 s). We kept the same structure and look, but the script, example, on-screen words and phone UI are our own. As the owner asked: **no brand, no watermark, no handle** on the end card, just a Follow button.

- **Files** (all 1080×1920, 128.6 s, H.264 + AAC, −14 LUFS, the same voice and mix):
  - `RAG reel.mp4`: dark blueprint style, 30 fps.
  - `RAG reel (60fps).mp4`: the same, rendered at 60 fps (`FPS=60`).
  - `RAG reel - whiteboard (60fps).mp4`: a new **whiteboard sketch** style (`stage/whiteboard.html`) on the same voice timeline: cream paper, hand-wobbled strokes that draw themselves, handwriting (Kalam, Permanent Marker), highlighter swipes, sticky notes, a marker pen at the active stroke, and a 2D 'meaning map' instead of 3D. Cover: `cover - whiteboard.jpg`.
- **Made as:** an HTML stage (`Working files/stage/index.html`, `render(t)`), recorded frame by frame in Chrome. No AI footage.
- **Voice:** ElevenLabs v3, Nivaan A `UksqaCE9jifDW7sC50OM`, Hindi in Devanagari with English words in Latin, `language_code` hi, stability 0.0, `[excited]` on every line. There are 18 lines × 2 takes. All 36 were transcribed with Sarvam and were word-perfect. The picks are in `timing.py`.
- **Sound:** a music bed (Am–F–C–G pad, soft arp, soft pulse at 100 BPM) and soft whooshes before scene changes, both made in numpy (`mix.py`), ducked under the voice.

## What's on screen

| t (s) | Beat |
|---|---|
| 0–7 | Hook: a 500-page stack and an AI chat phone; the question "Claim kitne din mein file karna hai?" gets an answer with "page 214" |
| 7–19 | A big PDF page is crossed out and breaks into 600 tiles; 5 light up; lines run from the question to them |
| 19–25 | RAG title (SEARCH → ANSWER), then the list of 6 steps |
| 25–35 | Step 1: PDF → server → text; scanned page → OCR |
| 35–51 | Step 2: scissors cut chunks, 400 words a chunk, overlap, 500 pages → ~600 chunks |
| 51–69 | Step 3: embedding model → 1,536 numbers; 3D arrows show similar questions landing close and an unrelated one far away |
| 69–78 | Step 4: the vector-database cube fills with 600 points; the phone shows upload processing → ready |
| 78–96 | Step 5: the question becomes a vector, then the 5 nearest chunks; comparing all 600 one by one is rejected; index hops find the top 5 |
| 96–109 | Step 6: 5 chunks + question = prompt ("Answer ONLY from the context") → LLM |
| 109–118 | The answer with its page number; then a wrong chunk (theft rule, p.87) gives a wrong answer |
| 118–128.6 | "Isko fix kaise karoge? Comment karo", "Ye reel us dost ko bhejo", FOLLOW |

## Honesty

- The policy PDF, its clauses and the page numbers are made up, and "(illustrative numbers)" is on screen from step 2 on.
- 1,536 is a real embedding size (one common model), shown as illustrative.
- The title says "AI", not ChatGPT: ChatGPT's internals aren't public, so the reel shows the general RAG method.
- The phone shows a generic "AI Chat" screen, with no OpenAI logo.

## Cost

| Item | ₹ |
|---|---|
| ElevenLabs v3, 36 takes (18 lines × 2), 3,626 characters | 29.00 (billed, credit log) |
| Retakes | 0 |
| HTML render, music bed, sound effects, mix | 0 |
| 60 fps re-render + whiteboard version (same voice takes reused) | 0 |
| **Total** | **₹29.00** (cap ₹100) |

## Lessons

See `playbook/html-stage-videos.md` ("RAG explainer" section).
