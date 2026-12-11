<!-- User decision 2026-12-01: keep every business's reel working files permanently (more videos coming for all clients); never leave them only in the temp scratchpad -->

On 2026-12-01 the user learned that each reel's screenshots, voice takes, music, sound effects, clips, mixes and build scripts lived only in the session scratchpad. That is `C:\Users\Admin\AppData\Local\Temp\claude\7239cc312781c872\<session>\scratchpad`, a temp folder a reboot or cleanup can wipe. They said they will make more videos for every business, so all businesses' files must be kept. They are copying the existing ones over by hand.

**Why:** later videos for the same client reuse the same assets: logos, voices, screenshots, characters, CAST ids and scripts. Losing them means paying for the generations again.

**How to apply:**
- For each new reel, keep its working files in a durable folder from the start, not only in the scratchpad.
- The default is `C:\Users\Admin\Desktop\CLIENT\<Business>\<Reel>\Working files\`. That holds the scripts, `state.json` with the CAST ids, the captures, the voice and music takes, and the clip copies.
- Shared helpers go in one shared folder. They include `describe_media.py`, the timeline builders and `insert2.py`.
- If the scratchpad is used for speed, copy the working files to that folder before delivering. Say where they are in the delivery message.

**Backup:** on 2026-12-01 the user copied the whole `7239cc312781c872` folder to `C:\Users\Admin\Downloads\7239cc312781c872`. I checked it against the original: 3,947 files and 914 MB match. The only file missing is a task log written after the copy. Use this copy when the temp folder has lost an older reel's files.

The `trsh`, `apna`, `tct` and `inst` scratch folders were already empty before the copy, so those reels' working files are gone. Only the deliverables in `CLIENT\trsh` and `CLIENT\TCT` remain.

**Where the existing work sat, as of 2026-12-01:**
- In session `7a806c04…`:
  - `staffroom`, `vidya` and `lexvidya` → Prometrix;
  - `jala`, `jalaexp` and `jalasurvey` → Jaladhara;
  - `gharlines` and `rightstep` → Achievers;
  - `konkan` → Konkan;
  - `kreo` → Kreo;
  - `pradhan` and `pradhan_vo` → Dr. Pradhan.
- In session `7aa59708…`: `trsh` and `apna` → trsh.
- In session `820117bb…`: `tct` and `inst` → TCT.
- I found no scratch folders for Voxa or ZRPL.

See [video-director-method](../playbook/video-director-method.md), [vidya-staff-room-reel](../clients/Prometrix/_notes/vidya-staff-room-reel.md).
