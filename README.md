# Prometrix reels

This repo is the team's shared folder for client videos. It holds:
- the method;
- each client's facts and past reels;
- the working scripts and prompts;
- what we learned.

Open it in Claude Code and `CLAUDE.md` tells Claude everything. This page is for the people.

## One-time setup (each person)

1. Clone this repo, anywhere you like.
2. Run CAST locally from the `piyush` branch with the shared `backend/.env`, at http://localhost:3001/cast.
   - **Easiest:** put CAST at `D:\My Agent\CAST`. The old reel scripts point there, so they then run unchanged.
3. Open Claude Code **inside this repo folder** (`claude` from here, or open the folder in VS Code). Claude reads `CLAUDE.md` at the start.
4. Optional, for checking voice takes: see `tools/README.md`.

## Every day

```
git pull                      # get the other person's reels and lessons
# ... make the reel with Claude, inside clients/<Client>/Week - <dates>/Reel - <Name>/
git add -A
git commit -m "Dr Pradhan: <reel name> v1 + notes"
git push
```

- **Before you start:** tell the other person which reel you're on. One reel, one person, because CAST timelines and `state.json` files are shared.
- **When the reel is done:** ask Claude to "write what we learned into the notes". The other person's Claude only knows what is committed here.
- **The finished MP4:** share it through Google Drive or WhatsApp. Git ignores video and audio files.

## What's where

| Path | What |
|---|---|
| `CLAUDE.md` | rules and setup Claude follows (read once yourself too) |
| `playbook/` | the method, on-screen style, voice rules, Omni prompting lessons, export frame rule, watermark, tools |
| `clients/<Client>/` | the client's source files (brand PDFs, logos, photos, scripts) and every past reel's working files |
| `clients/<Client>/_notes/` | what happened on each past reel: project ids, voices, costs, client feedback, open items |
| `brand/` | the Prometrix colour P watermark |
| `tools/` | watermark and transcription scripts |
| `templates/` | the weekly plan template |
| `CAST-ISSUES.md` | problems with CAST, for the owner to fix |

## Money

Every Omni clip, image and voice line bills the shared Prometrix wallet. Agree a budget with the owner before each reel. Claude reports the cost after each step.
