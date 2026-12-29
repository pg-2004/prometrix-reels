# RightStep: "Family Group" PLAN (29 Dec 2026)

**For:** Instagram/Facebook reel, 9:16, 10 s, Hinglish. Week 3–10 Jan.
**Why this format:** the last three RightStep reels used the same AI presenter, so the teammate asked for something different and picked the family-group-chat idea from 5 options (29 Dec). No AI footage, no voice, no presenter, so the open "AI presenter" approval doesn't apply to this reel.
**Note:** the owner chose the presenter format for RightStep on 15 Dec, so this change of format needs the owner's OK.

## Beats (10 s)
| Time | Phone screen (HTML stage) | Bottom line (white serif, CAST text) |
|---|---|---|
| 0–4.6 s | A family group "Family ❤️" fills up, one message at a time ("<name> is typing…" in the header first): Papa "95% aaye hain! 🎉 Science hi lena ab." · Mausi "Commerce lo, CA mein bahut scope hai 👍" · Chacha "Engineering karo. Sharma ji ka beta bhi kar raha hai." · Dadi "Beta doctor banna 🙏" | "10th ka result aate hi…" |
| 4.75–7 s | The student types "Mujhe toh design pasand hai…" and doesn't send it; the caret blinks | "Sabne bata diya… / tumse kisi ne poocha?" |
| 7–10 s | The phone drops away; end card: logo, "Stream chunne se pehle,", **Start Career Assessment** button, rightstep.edumilestones.com | — |

## How it's made
- `stage/reel.html` (render(t), local fonts) → `render.py video 10 stage_v1` → CAST project `ba3c700d-1538-4e40-8836-3e6f21bf95b7` (`new.py`, `tl.py`).
- Sound: `bed.py` music made in code plus `sfx.py` (soft message pops, light key ticks). Nothing licensed.
- A generic chat look (navy header, no app name or logo). A fictional family.

## Cost
₹0 (no generations).
