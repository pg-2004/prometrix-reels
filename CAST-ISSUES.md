# CAST issues found while making reels

Add one entry per problem. The owner fixes CAST in the CAST repo and marks the entry done.

Format:

```
## <date>: <short title>  [open | fixed <commit>]
- Where: page / route / script
- What happened: …
- Workaround used: …
```

## Known, still open

## 2026-11-20: export loses frames  [open]
- Where: Reel Lab export (`reel_render`).
- What happened: trims at whole seconds come out a frame short, and later video drifts from its audio.
- Workaround used: see `playbook/reel-export-trim-bug.md`.

## 2026-12-11: no pop-in animation for text and image overlays  [open]
- Where: Reel Lab Editor (`editor.js`) and export (`reel_render.py`).
- What happened: an overlay or text item can only appear at its start time and vanish at its end. There is no pop, fade or slide, so a sample reel's animated pills and chips can't be matched (Edu Consultancy Reel 1).
- Workaround used: a synthesized pop sound on each pill or chip as it appears. Suggested fix (from the Edu PLAN): a "pop in" option, a quick fade plus a scale from 85% to 100%, using ASS `\fad` and `\t` in `reel_render.py` and the same effect in the `editor.js` preview. About half a day of work.
