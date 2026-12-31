# Prometrix "Countdown to 2027": the "Sorted." pendulum as a countdown (31 Dec 2026)

Reel folder: `clients/Prometrix/Week - 27 dec-3 jan/Reel - Countdown 2027/` (notes, caption, cost ₹9.74). CAST project `20456be9`.

- **Owner rejected my own visual idea** (sample v1: the logo's cyan bar shooting up and wiping each number into the agent's name). They said: "just like Achievers Studio's Sorted reel make same visual and same type": the number in place of "Sorted.", one agent name per turn, a bulb at the end of the string whose light changes on every full oscillation.
  - **Lesson:** when the owner says "like <reel> visual", copy its mechanic and layout closely and change only the content and the hanging object. Don't invent a new device.
- **What worked:**
  - Sorted's stage code (pendulum geometry, `state(t)`, clip left/right of the string) with a bulb instead of the mic.
  - One colour per landing, with a flash and a rising glass "tink".
  - The bulb's glow lights the wall.
  - Agent names tinted with the current bulb colour.
  - The last landing "2027." with sparks, then Happy New Year! and the Demo book button.
- **Voice reuse:** the takes recorded for v1 ("दस... Lex AI. Legal drafting!") were split at the quiet gap after the number, so the number plays on the landing and the agent part when the name swings in. No new voice cost. Find the gap from the loudness envelope and transcribe both halves, because ElevenLabs' character times for the first word were unreliable.
- **Length:** Aarush at stability 0.5 reads slower than I estimated (47.5 s of speech for 13 short lines). The reel is 56 s at 1.1× voice. Estimate about 3.5 s per spoken line when planning.
- **Logo on dark:** `brand/prometrix_logo_chip.png` has a white background. `stage/logo_light.png` (white cut out, navy letters turned white, cyan kept) is the version for dark stages.
