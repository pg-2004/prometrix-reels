# AI Test v3 - Skin & aesthetic - Rajouri Garden

Touch 1 "AI Test" WhatsApp clip for the C1 Skin & aesthetic cohort in **Rajouri Garden**. One clip serves every C1 target here ("Your clinic isn't one of them." is generic, so one Meta template is enough).

## Files
| File | What |
|---|---|
| `AI Test v3 - Skin - Rajouri Garden (9x16 WhatsApp).mp4` | the deliverable: 1080x1920, 25.6 s, 768 frames, H.264 Main (no B-frames), AAC; music at 25 % (about -26 LUFS) |
| `AI Test clip - Skin - Rajouri Garden - contact sheet.jpg` | 12-frame QC sheet |
| `Who must NOT get this template.md` | C1 targets in Rajouri Garden that ChatGPT names (send # and clinic only) |
| `Working files/` | `rec/` real ChatGPT recording, `state.json` (CAST ids), `out/` |

## CAST
Reel Lab project: http://localhost:3001/cast/reel-lab/1dcfde11-c82d-4216-9583-92d76a5f7f6c (own project for this clip). **Every word is a CAST text item** (Poppins, 29 items): hook, bar lines, result panel, end card. The picture track holds the real ChatGPT recording plus the orange boxes and card shapes; music is its own audio item (volume 0.25); the Prometrix logo chip (top-left) and the colour P watermark (**bottom-right**) are overlays. Cost: ₹0 (no generation; the music is the licensed Pixabay track, see `_pipeline/music/SOURCES.txt`).

## What is real
The whole middle is a real, logged-out ChatGPT recording (2026-12-17 15:41 IST, the prompt "Who is the best dermatologist in Rajouri Garden, Delhi?"). Nothing ChatGPT wrote was retyped or changed. ChatGPT named 5: Dr. Nivedita Dadu, Dr. Hemant Sharma, Dr. Nikita Gupta, Dr. Niti Gaur, Dr. Rohit Batra. The bar says "5 dermatologists recommended recommended" and "Recorded 17 Dec 2026".
Real doctors' names, photos and any phone numbers ChatGPT showed are visible on screen (see open items in the campaign note).

## Who must not get it
4 of 46 C1 targets in Rajouri Garden are matched by name or clinic: see `Who must NOT get this template.md`. The answer changes between runs; re-record if the clip is sent weeks later.

## Remade with
`clients/prometrix-campaign/_pipeline/` (`record_chatgpt.py` -> `align.py` -> `timeline.py` -> `render.py` -> `cast_run.py`, then `qc.py`, `exclusions.py`).
