<!-- BEACON "AI Test" WhatsApp clip (Prometrix campaign, Touch 1), 17 Dec 2026: one generic 4:5 video per cohort × locality from a real ChatGPT recording; first one C1 Skin · Defence Colony; exclusions; how to make the next -->

# BEACON "AI Test" clip (Prometrix campaign, Touch 1)

**Source:** started 17 Dec 2026. The brief is in `C:\Users\Admin\Desktop\Prometrix campaign\` on the owner's machine:
- `BEACON Group B Scripts.docx`, section "Touch 1 video script";
- `Delhi_Doctor_Cohorts_WA_Voice_December.xlsx`: 3,801 Delhi doctors in cohorts C1–C6, with phone numbers. **Never commit it.**

The first clip and its notes are in `clients/prometrix-campaign/AI Test clip - Skin - Defence Colony/`.

## Owner's decisions (17 Dec)

- **One video per cohort × locality, not per doctor.** The bar says "Your clinic isn't one of them." because it is a WhatsApp template that Meta approves once.
- **"WhatsApp template aspect ratio".** Meta sets none. We chose 4:5 (1080×1350): the bubble shows it almost uncropped, and BEACON's other WhatsApp cards are 1080×1350.
- **Values must be real and look real.** We record real ChatGPT ourselves; the owner also allowed a replica, but a real recording was possible.
- **The doc's look:** Arial bold, white on a navy bar at 80% in the top 15%. Not our usual serif-at-the-bottom reel style, because the doc asks for this and the chat fills the bottom.

## BEACON brand (measured from the doc's cards)

- Navy `#1F3A5F`, orange `#E07A1F`.
- The wordmark is "BEACON" in orange bold sans. There is no logo file yet; ask the owner.
- Signed "BEACON by Prometrix".

## Things to remember

- **ChatGPT's answer varies between runs.** Four runs in 25 minutes named 5, 4, 4 and 5 practices, with different names at the edges. Put the true count on screen ("5 dermatologists recommended", not the doc's "3"). Exclude from the send list every clinic named in **any** run.
- **The exclusion check is part of every clip.** Match the answer's names and addresses against that cohort × locality in the xlsx. C1 Defence Colony: 6 of 81 excluded (send # 451, 471, 420, 495, 431, 179).
- **A long answer doesn't fit one screen.** ChatGPT shows photo cards per doctor, so boxes appear one by one during the real scroll, then the camera pulls back over a strip stitched from the recording's own frames to show all the boxes together.
- **It is a real recording.** That is the selling point, and the doc says never cut between question and answer, never retype.
- **Open with the owner:** real doctors' names, photos and phone numbers are shown to their peers (the doc's design, needs his OK and Meta's); the end card's "More patients now ask AI before they ask a friend" has no source; the BEACON logo file.

How the recording works: [chatgpt-screen-recording](../../../playbook/chatgpt-screen-recording.md).

## v2, 17 Dec: the owner's second round

**What the owner asked:**
1. The video must be **in the owner's CAST Reel Lab**.
2. Improve it, from a **sales perspective** for a WhatsApp campaign.
3. Add **good music**.
4. Move it to `clients/prometrix-campaign/`.

**What was done:**
- **Reel Lab project** `bbca4bbf-75e3-4e47-bbac-449d5e07f264`, holding the picture as a clip and the music as a separate item, exported by CAST.
  - It is 9:16 only: **Reel Lab can't create 4:5** (CAST-ISSUES 2026-12-17).
  - The 4:5 WhatsApp file = the same stage picture + CAST's exported music track (`cast.py mux`).
- **Sales additions:**
  - A hook card as the first frame, which is WhatsApp's thumbnail: "Is your clinic on ChatGPT's list?";
  - key cuts on music beats;
  - a result panel beside the whole list: "ChatGPT recommended 5 · Your clinic ✕ Not on the list";
  - an end card with the free report's four parts (from the brief), a pulsing "Reply YES" button and "Free · No obligation".
- **Music:** the owner-approved Pixabay ad track `music_628139` (92 BPM, quiet intro under the hook card); CAST normalises the export to −14 LUFS.
- **CAST exports H.264 High** (B-frames possible). For WhatsApp, re-encode to Main with no B-frames (`cast.py mux` does).
- **The camera cuts** on the frame where ChatGPT's layout jumps after Enter (`events.sent_layout`, found by `align.py`). A camera move there slid the question under the bar.

**Default for later clips:** every campaign video goes into its own Reel Lab project as well as the WhatsApp files.

## v3 (17 Dec 2026): the 12 other Skin & aesthetic localities
- Pipeline lives in `_pipeline/` (shared): `record_all.py` (real ChatGPT recordings, one after another), `process_all.py` (align, timeline, stage render, CAST), `cast_run.py` (one new Reel Lab project per locality), `exclusions.py`, `qc.py`.
- **All words are CAST text items** (`texts.py` builds them; Poppins, one line per item because libass spaces wrapped lines by the font's full line box). The stage render holds only the recording, boxes and shapes.
- Logo chip top-left, colour P watermark **bottom-right**, music at **25 %** (CAST's export re-normalises a music-only mix to -14 LUFS, so the 25 % is applied in the final re-encode; CAST-ISSUES.md).
- Traps found: a phone number in ChatGPT's answer ("98117 28073.") looks like a list number to the box finder (names must be 1, 2, 3 in order); short lists need a capped overview zoom so the result panel fits; alignment takes minutes while the recorder is running; when ChatGPT also names clinics the label must say "skin practices".
- A new cohort or locality: `record_all.py` (edit its list and prompt), then `process_all.py`, `exclusions.py`, `qc.py`.
