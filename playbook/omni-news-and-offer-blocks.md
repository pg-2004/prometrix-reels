<!-- What Gemini Omni's "prohibited content" filter refused on a news-style ad (Konkan Solar Khabar, 2026-12-23): a polished news-anchor first frame, spoken subsidy/EMI figures, "call now + company + place"; what passed; blocks are unbilled -->

Found on the Konkan "Solar Khabar" reel (2026-12-23, [konkan-solar-khabar-reel](../clients/Konkan/_notes/konkan-solar-khabar-reel.md)), a news-style ad with an AI presenter. Omni answered `HTTP 400 prohibited_content` eleven times. **Blocked requests are not billed**, so narrowing a block down by trial costs nothing; only the request that passes is billed.

**1. A realistic news-anchor first frame.** A polished presenter in a blazer at a white desk in front of a blue news-studio set was refused four times, whatever the prompt said ("news bulletin" or "TV studio programme", brand name or no brand name). A plainer host in a kurta at a light-wood table in a soft green studio passed first time with the same lines. **Make the news look with your own graphics** (tag, headline bar, ticker, picture box), not with the set. A fake news set reads as misinformation to the filter, and to viewers.

**2. Spoken money and government figures.** Every request where she *said* "pachaas pratishat sarkari subsidy" and/or "EMI sirf nau sau ninyaanve rupaye mahine se" was refused (with or without "sarkari", with or without a note on how to say the numbers, as an Extend or as a fresh clip). What passed: "Gharon ke liye subsidy ka fayda bhi… aur kaagaz ka kaam, Konkan karega!" and "Aur aasaan EMI bhi milti hai!". **Have the presenter name the benefit; put the figure on screen** (card + headline + fine print). It also keeps the exact claim and its fine print editable.

**3. "Call now" + company + place.** "Abhi call kijiye… Konkan Green Co, Panelim!" was refused as an Extend and as a fresh clip, although the company name alone passed in other lines ("Konkan GreenCo lagata hai rooftop solar!"). "Toh der kis baat ki? Aaj hi apni chhat pe solar lagwaiye!" passed. Put the phone number and address on screen and the end card.

**How to narrow a block down:** change one thing per try, starting with what you can live without. A test that is useful if it passes beats a throwaway test (here the CTA-only clip became the reel's closing shot).

**Doubled word in an Extend:** the Extend said "aasaan EMI, EMI bhi milti hai". Cut the first one at the loudness dips on either side (0.5 s) and change the framing at the cut (1.0× ↔ 1.12×), as in [presenter-reel-edit](presenter-reel-edit.md).

See [omni-real-names-blocked](omni-real-names-blocked.md), [omni-prompting-lessons](omni-prompting-lessons.md).
