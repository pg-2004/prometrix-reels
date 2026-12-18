# AI Test v3 - Skin & aesthetic - Saket

Touch 1 "AI Test" WhatsApp clip for the C1 Skin & aesthetic cohort in **Saket**. One clip serves every C1 target here ("Your clinic isn't one of them." is generic, so one Meta template is enough).

## Files
| File | What |
|---|---|
| `AI Test v3 - Skin - Saket (9x16 WhatsApp).mp4` | the deliverable: 1080x1920, 25.6 s, 768 frames, H.264 Main (no B-frames), AAC; music at 25 % (about -26 LUFS) |
| `AI Test clip - Skin - Saket - contact sheet.jpg` | 12-frame QC sheet |
| `Who must NOT get this template.md` | C1 targets in Saket that ChatGPT names (send # and clinic only) |
| `Working files/` | `rec/` real ChatGPT recording, `state.json` (CAST ids), `out/` |

## CAST
Reel Lab project: http://localhost:3001/cast/reel-lab/8fc20f1e-b7e4-4a7a-b3bf-ec5e925af3ac (own project for this clip). **Every word is a CAST text item** (Poppins, 29 items): hook, bar lines, result panel, end card. The picture track holds the real ChatGPT recording plus the orange boxes and card shapes; music is its own audio item (volume 0.25); the Prometrix logo chip (top-left) and the colour P watermark (**bottom-right**) are overlays. Cost: ₹0 (no generation; the music is the licensed Pixabay track, see `_pipeline/music/SOURCES.txt`).

## What is real
The whole middle is a real, logged-out ChatGPT recording (2026-12-17 15:45 IST, the prompt "Who is the best dermatologist in Saket, Delhi?"). Nothing ChatGPT wrote was retyped or changed. ChatGPT named 4: Dr. Lipy Gupta, Dr. Kashish Kalra, Dr. Rashmi Malik, Dr. Sonali Chaudhary. The bar says "4 dermatologists recommended recommended" and "Recorded 17 Dec 2026".
Real doctors' names, photos and any phone numbers ChatGPT showed are visible on screen (see open items in the campaign note).

## Who must not get it
1 of 19 C1 targets in Saket are matched by name or clinic: see `Who must NOT get this template.md`. The answer changes between runs; re-record if the clip is sent weeks later.

## Remade with
`clients/prometrix-campaign/_pipeline/` (`record_chatgpt.py` -> `align.py` -> `timeline.py` -> `render.py` -> `cast_run.py`, then `qc.py`, `exclusions.py`).
