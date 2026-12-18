# AI Test v3 - Skin & aesthetic - Hauz Khas

Touch 1 "AI Test" WhatsApp clip for the C1 Skin & aesthetic cohort in **Hauz Khas**. One clip serves every C1 target here ("Your clinic isn't one of them." is generic, so one Meta template is enough).

## Files
| File | What |
|---|---|
| `AI Test v3 - Skin - Hauz Khas (9x16 WhatsApp).mp4` | the deliverable: 1080x1920, 25.6 s, 768 frames, H.264 Main (no B-frames), AAC; music at 25 % (about -26 LUFS) |
| `AI Test clip - Skin - Hauz Khas - contact sheet.jpg` | 12-frame QC sheet |
| `Who must NOT get this template.md` | C1 targets in Hauz Khas that ChatGPT names (send # and clinic only) |
| `Working files/` | `rec/` real ChatGPT recording, `state.json` (CAST ids), `out/` |

## CAST
Reel Lab project: http://localhost:3001/cast/reel-lab/701b23b0-ebfb-451b-8444-0bdced919f30 (own project for this clip). **Every word is a CAST text item** (Poppins, 29 items): hook, bar lines, result panel, end card. The picture track holds the real ChatGPT recording plus the orange boxes and card shapes; music is its own audio item (volume 0.25); the Prometrix logo chip (top-left) and the colour P watermark (**bottom-right**) are overlays. Cost: ₹0 (no generation; the music is the licensed Pixabay track, see `_pipeline/music/SOURCES.txt`).

## What is real
The whole middle is a real, logged-out ChatGPT recording (2026-12-17 15:29 IST, the prompt "Who is the best dermatologist in Hauz Khas, Delhi?"). Nothing ChatGPT wrote was retyped or changed. ChatGPT named 3: Dr. Meghna Gupta, Dr. Anukriti Yadav, Dr. Geetika Srivastava. The bar says "3 dermatologists recommended recommended" and "Recorded 17 Dec 2026".
Real doctors' names, photos and any phone numbers ChatGPT showed are visible on screen (see open items in the campaign note).

## Who must not get it
3 of 31 C1 targets in Hauz Khas are matched by name or clinic: see `Who must NOT get this template.md`. The answer changes between runs; re-record if the clip is sent weeks later.

## Remade with
`clients/prometrix-campaign/_pipeline/` (`record_chatgpt.py` -> `align.py` -> `timeline.py` -> `render.py` -> `cast_run.py`, then `qc.py`, `exclusions.py`).
