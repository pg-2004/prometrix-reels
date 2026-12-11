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
