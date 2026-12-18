# AI Test v3 - Skin & aesthetic - Greater Kailash

Touch 1 "AI Test" WhatsApp clip for the C1 Skin & aesthetic cohort in **Greater Kailash**. One clip serves every C1 target here ("Your clinic isn't one of them." is generic, so one Meta template is enough).

## Files
| File | What |
|---|---|
| `AI Test v3 - Skin - Greater Kailash (9x16 WhatsApp).mp4` | the deliverable: 1080x1920, 25.6 s, 768 frames, H.264 Main (no B-frames), AAC; music at 25 % (about -26 LUFS) |
| `AI Test clip - Skin - Greater Kailash - contact sheet.jpg` | 12-frame QC sheet |
| `Who must NOT get this template.md` | C1 targets in Greater Kailash that ChatGPT names (send # and clinic only) |
| `Working files/` | `rec/` real ChatGPT recording, `state.json` (CAST ids), `out/` |

## CAST
Reel Lab project: http://localhost:3001/cast/reel-lab/20736afd-7731-4c52-beba-0f793509bc6b (own project for this clip). **Every word is a CAST text item** (Poppins, 29 items): hook, bar lines, result panel, end card. The picture track holds the real ChatGPT recording plus the orange boxes and card shapes; music is its own audio item (volume 0.25); the Prometrix logo chip (top-left) and the colour P watermark (**bottom-right**) are overlays. Cost: ₹0 (no generation; the music is the licensed Pixabay track, see `_pipeline/music/SOURCES.txt`).

## What is real
The whole middle is a real, logged-out ChatGPT recording (2026-12-17 15:25 IST, the prompt "Who is the best dermatologist in Greater Kailash, Delhi?"). Nothing ChatGPT wrote was retyped or changed. ChatGPT named 5: Dr. Manisha Chopra, Dr. H.K. Kar, Dr. Sirisha Singh, Dr. Rajat Kandhari, Dr. Sarita Sanke. The bar says "5 dermatologists recommended recommended" and "Recorded 17 Dec 2026".
Real doctors' names, photos and any phone numbers ChatGPT showed are visible on screen (see open items in the campaign note).

## Who must not get it
3 of 75 C1 targets in Greater Kailash are matched by name or clinic: see `Who must NOT get this template.md`. The answer changes between runs; re-record if the clip is sent weeks later.

## Remade with
`clients/prometrix-campaign/_pipeline/` (`record_chatgpt.py` -> `align.py` -> `timeline.py` -> `render.py` -> `cast_run.py`, then `qc.py`, `exclusions.py`).
