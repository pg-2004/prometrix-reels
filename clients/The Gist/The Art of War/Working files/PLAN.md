# The Gist #1: The Art of War, plan (waiting for "go")

**Series:** The Gist means one famous book, fully understood, in one video. This is the first one built as an animated HTML film. The earlier seven Gists were a still image plus a voice.
**Format:** YouTube, 16:9, 1920×1080, 30 fps, about 10 minutes, English.
**Title:** *The Art of War Explained in 10 Minutes | How to Win Without Fighting*. It follows the pattern of the earlier titles.
**Budget:** ₹500 at most. Expected cost is about ₹150–250, all of it voice (see Cost).

## Idea

The film opens on the most dramatic story ever told about Sun Tzu: the palace drill where the women laugh twice and the king's favourites are executed. The end of that story comes back as the close: *"The King is only fond of words, and cannot translate them into deeds."* In between are seven ideas, each with one real quote from the book, one animated scene, and one modern "where you'd use this" moment. The whole film is a story, not a list.

## Look: "Ink and Bronze"

- **Palette:** warm rice-paper background, sumi-ink black, one vermilion seal-red accent, and dull bronze-gold for titles. There's grain texture, and the paper can drift slowly.
- **Characters:** original SVG figures in a flat ink-brush style, each with rigged joints (head, arms, robe sway, walk cycle), so they really move:
  - **Sun Tzu:** an old general with a long robe, topknot and staff. No real portrait of him exists, so this is an invented figure.
  - **King Helü:** a crown and a raised pavilion.
  - **Soldiers:** ranks of small figures that march, turn and break formation.
  - **The palace women:** silhouettes with spears.
  - **Modern people:** thin-line ink style, such as a negotiator at a table or a team at a whiteboard.
- **Moving parts:** the ink map of ancient China, chess-like pieces on a grid, water flowing round a rock, and the five-factor scale. A wind / forest / fire / mountain sequence uses particle leaves, flames and a mountain that "settles".
- **Transitions:** ink-bleed wipes, a brush-stroke reveal, a page turn into each chapter, and a seal stamp (孫子兵法) on each new idea. The camera pans and zooms over one big painted scroll, so the film feels continuous.
- **Text on screen** (the owner's style, adapted for long-form):
  - Each **book quote** gets its own card: big serif type, written on with ink, with the chapter reference small underneath ("Chapter III · Attack by Stratagem").
  - **Idea titles** are huge serif with a numbered red seal: "ONE · Win on paper first".
  - There are **no full burned-in subtitles** on a 10-minute film. I'll make a YouTube **.srt captions file** from the voice word-times instead.
  - Labels are small and sit in a top corner.
- **Violence:** the execution is never shown. The two captains' silhouettes stop, a red seal stamps down, the screen cuts to silence, and then the perfect drill plays.

## Timed beats

The voice lines are in [SCRIPT.md](SCRIPT.md). Every quote is checked word for word against the Giles 1910 translation.

| Time | Beat | What moves on screen |
|---|---|---|
| 0:00–0:50 | **HOOK**: the palace drill | The king's pavilion, 180 women into two companies, drums. They laugh twice (the figures shake), the seal stamps, silence, then the perfect drill in sync. "Sun Tzu" is written on with the brush. |
| 0:50–1:30 | **The book** | 13 bamboo slips roll out. The map of ancient China with Wu state lit. The "life and death / safety or ruin" fork in the road. |
| 1:30–2:40 | **1 · Win on paper first** | Five tiles flip in (Moral Law, Heaven, Earth, Commander, Method). Two armies are scored on a balance scale that tips before any battle. A coin pile burns down for "prolonged warfare". |
| 2:40–3:40 | **2 · All warfare is based on deception** | A camp seen from far shows few fires, then the camera reveals a huge army behind the hill. Then a modern card table where one player hides their hand. |
| 3:40–4:50 | **3 · Win without fighting** | A four-step ladder (plans > alliances > army > cities) with cost counters rising as it goes down. An enemy army's banners fall without a clash. |
| 4:50–5:50 | **4 · Know the enemy, know yourself** | A mirror split: the enemy on one side, yourself on the other. The three outcomes play as three quick battles. A scout figure brings a scroll ("from other men"). |
| 5:50–6:50 | **5 · Win first, then fight** | A fortress builds itself brick by brick; one gap in the enemy's wall opens. Then a side-by-side of the loser charging and the winner waiting. |
| 6:50–8:10 | **6 · Be like water** | Water flows round a rock and finds the gap. Ordinary and extraordinary forces as two coloured arrows. Five notes become endless melodies. Then wind, forest, fire and mountain as four full-screen moments. |
| 8:10–9:20 | **7 · The leader's temper** | The general kneels with his soldiers. A red anger flame grows and a kingdom crumbles to ink dust, which can't be rebuilt. |
| 9:20–10:10 | **CLOSE + CTA** | Back at the pavilion: the king turns away and the quote is written on. Seven seals recap in a row. End card: huge serif "The Gist", "Subscribe", and a "next book" teaser. |

## How it's made (the HTML-stage pipeline, `playbook/html-stage-videos.md`)

1. **Voice first.** `vo.py` calls ElevenLabs `eleven_v3` with timestamps: 72 lines, 2 takes each, each take transcribed with `tools/stt.py`. I pick the best take, and the word times go to `vo_words.json`. Pauses are kept natural.
2. **Stage.** `stage/index.html` holds an SVG/Canvas scene graph, character rigs and a `render(t)` function driven by a timing table built from the word times. Chapters are separate scene modules, so each can be checked on its own.
3. **Render.** `render.py stills` gives 15–20 stills per section for checking first. Then the video render: frame by frame in Chrome, ffmpeg H.264, CRF 14. About 18,000 frames, roughly 45–90 minutes.
4. **Sound.** The voice on top, plus a soft music bed made with numpy (a low drone, guqin-like plucks and a war drum on the hook and idea cards). Whooshes go only on transitions, never at the start of a line. No paid music unless you OK it.
5. **Assemble in CAST.** A **new Reel Lab project** gets the stage video muted, the voice items, the music bed, and the watermark P (offered as a second file). Then export, count the frames (the export frame rule), and check loudness at −14 LUFS with peaks under −1 dBFS.
6. **QC.** A 20-frame contact sheet, every line transcribed against the script, the frame count, the loudness, and every quote re-checked.
7. **Deliver.** The MP4, a YouTube thumbnail (1280×720), the `.srt` captions file, and a notes file with the YouTube description, chapters and timestamps, and tags.

## Voice

The best existing voice for an "impactful documentary" in English is **George**, an ElevenLabs stock voice (`JBFqnCBsd6RMkjVDRZzb`): a warm, deep British storyteller. **Brian** (`nPczCjzI2devNBz1zQrb`, a deep American narrator) is the backup. I'll record the first two hook lines with both, about ₹3, pick one by transcript and feel, and tell you which. One tone through the whole film.

## Gate and sample

After **"go"** comes the **opening sample, 0:00–1:30** (hook and book intro), fully animated with voice and music. You approve the look, the characters and the voice on that before I build the other 8½ minutes.

## Cost

| Item | Estimate |
|---|---|
| Voice audition (George vs Brian, 2 lines) | ~₹3 |
| Voice, full script: about 8,100 characters, 2 takes per line | ~₹150–220 |
| Re-takes for mispronounced words | ~₹20 |
| Music bed (numpy), stage, render, CAST export | ₹0 |
| **Total** | **~₹175–245** (cap ₹500) |

I'll report the exact cost after each step.

## Honesty notes

- Every quote is Giles 1910, word for word, with its chapter and verse.
- The palace story is labelled on screen as Sima Qian's account, written centuries later.
- Authorship and dating are given softly ("around the fifth century BC; scholars still argue about who wrote it").
- The modern examples are illustrations, not claims about real companies or people.
- There's no AI footage, so no "made with AI" line is needed. The voice is synthetic and that's normal for the channel, but tell me if you want "AI voice" mentioned in the description.
- Sun Tzu's figure is an invented drawing, not a likeness.

## Questions (optional, defaults in brackets)

1. Is the channel name on the end card "The Gist"? [yes] Is there a logo file? [none, so I'll make a serif wordmark and seal]
2. Should the Prometrix P watermark go on these videos? [I'll offer it as a second file, as usual]
3. What's the next book for the teaser? [I'll leave the teaser generic: "next book"]
