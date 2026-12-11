# Achievers Studio: "Cooker Ki Seeti" reel. Plan v1 (5 Dec 2026)

9:16, about 46 s, Hinglish voice with English subtitles. For @achievers.studio, collab with @achievers_educationalservices.

## What their Instagram shows (checked 5 Dec)
- **@achievers_educationalservices:** 589 followers, 339 posts. The bio covers tutoring, exam prep, 20 years' experience, a co-working space and a library.
  - Posts mix library flyers, festival greetings, motivation and, since October, collab posts with @achievers.studio.
- **@achievers.studio:** 13 followers, 17 posts. The bio: "Podcast | Interviews | Content Creation, Ramprastha, Starting at ₹999/Hour, DM for Book".
- **Content pattern:** almost every reel is the same woman host standing or sitting in the set, gesturing at it. Every caption is "Podcast studio on rent, DM for more information". The posters are blue and yellow, with feature icons and a "Book your slot" pill.
  - Every post shows 0 likes and 0 comments.
  - The feed has no hook, no story, no reason to stop scrolling.
- **The studio images and the host are AI-made.** Each one carries Gemini's sparkle watermark in the bottom-right corner (crops are in `source\instagram\crop_*.jpg`).
- **The set as posted:** a royal-blue back wall with small framed pictures, each lit by its own spot lamp; orange wooden slat walls on both sides; two cream armchairs with boom mics; a round woven table with a plant and two mugs; a patterned rug; two Godox octaboxes; a camera on a tripod in the centre.
- **Brand:** the logo is a blue badge in a yellow ring with a mic and sound waves, reading "ACHIEVERS STUDIO". The website uses blue #0C3FA6 and #062B73, yellow #FFC928, Anton + Caveat type, and "Your Story. Our Studio." / "Create · Record · Inspire".

## The idea
Everyone who wants to start a podcast has tried it at home first. A phone propped on books, the fan whirring, and just as they say "Hello doston…", **the pressure cooker whistles.** Every Indian viewer knows that sound. That is the hook.

Then the cut to black, a switch clicks, and **the studio powers on piece by piece**: the "cool animation" the reel is built around. The problems from the hook are solved in a rule of three (light, mic, camera). The button pays off the hook: "Aur haan… yahan koi cooker nahi."

Then the packages, and the promise "Setup humara. Kahaani aapki." (their own "Your Story. Our Studio.").

## Timed beats
| Time | Picture | Voice | On screen |
|---|---|---|---|
| 0–4.5 s | **HOOK.** Night bedroom. A phone leans on a stack of textbooks, a dim yellow bulb, a ceiling fan's shadow. Hands only: a thumb taps record. The phone screen shows a recording UI (composited). | A young creator, echoey: "Hello doston, aaj ke episode mein—" **PRESSURE COOKER WHISTLE.** The hands freeze. | Nothing. The sound is the joke. |
| 4.5–7 s | Black. A switch clicks. | Narrator: "Ghar ka podcast… aisa hi sunta hai." | *Home podcasts sound like this.* |
| 7–10 s | **POWER-ON.** The studio in the dark. The wall-frame spot lamps pop on one by one, left to right, each with a tick. A slow push-in. | "Toh chaliye… Achievers Studio." | The logo is revealed top-right. |
| 10–12 s | Both **octaboxes** flash on: light floods the chairs, and the soft spill rises on the blue wall. | "Light." | — |
| 12–14 s | Close on the **boom mic**: it swings into place. The voice waveform plays in yellow along the arm. | "Mic." | — |
| 14–16 s | Through the **camera's viewfinder**: a REC dot and timecode (exact UI) frame the two chairs. | "Camera." | — |
| 16–19 s | **BUTTON.** The fully lit, empty, silent set. A beat. | "Aur haan… yahan koi cooker nahi." | *And no pressure cooker here.* |
| 19–32 s | **PACKAGES.** Three cards rise in the website's style (tabs + blue price band). Each price counts up and its items tick in. Gold carries the yellow glow. | "Silver, nau sau ninyanve rupaye ghanta. Gold mein Hollyland collar mic. Platinum mein camera bhi." | ₹999 / ₹1999 / ₹2999 per hour, items as on the site. |
| 32–39 s | **PROMISE.** The lit set, a slow push-in. Two creators, seen from behind, sit down and lift the mics; the conversation starts. | "Setup humara. Kahaani aapki." | **Your Story. Our Studio.** |
| 39–46 s | **END CARD.** The yellow sound-wave bars from the logo sweep in and form the badge, big and centred. | "Achievers Studio, Ramprastha. Aaj hi slot book kijiye." | Achievers Studio · Ramprastha, Ghaziabad · button **Book your slot · WhatsApp 98990 91521** · Create · Record · Inspire |

**Through-line animation:** between scenes, a wipe of the logo's yellow sound-wave bars, driven by the real voice level.

## How each part is made
- **Power-on, light, mic and button shots: built locally, frame by frame, from a photo of the set (free).**
  - Grade the photo to darkness.
  - Each element relights through its own mask on its beat: the frame lamps, the octabox bloom with a light spill, a highlight sweep on the mic, the REC dot. Add a slow push-in and light flicker.
  - This is exact and repeatable, like the Pradhan dots shot.
- **AI (Omni) only where real motion is needed:**
  - the bedroom hook, 5 s, from a generated first frame;
  - the mic swing, 4 s;
  - the two creators sitting down, 7 s, from the lit set as the first frame.
- **Package cards and end card:** an HTML stage in the website's own fonts and colours, rendered frame by frame. Prices and items are typed, not drawn by a model.
- **Voice:** ElevenLabs v3.
  - The narrator in two options, a female and a male Hindi voice; you pick by ear.
  - The creator's line is a separate younger voice with a room echo.
  - The cooker whistle and the switch click are SFX.
- **Music:** a light beat that drops in on the power-on, made locally (free). ElevenLabs Music needs your OK.
- **Style:** big serif subtitles at the bottom, yellow English translations, no boxes on footage, the logo big in the top corner, a big centred logo and CTA button on the end card.

## Cost (estimate)
| Item | Cost |
|---|---|
| Omni, about 16 s | ≈ ₹112 |
| 3–4 images | ≈ ₹6 |
| Voice | ≈ ₹10 |
| **Total** | **≈ ₹130** |

I propose a **cap of ₹160**.

**The sample (0–16 s: hook, power-on, light, mic, camera)** costs about ₹70.

## Needed before "go"
1. **Real photos of the empty studio** (4–6 from different angles, or one slow 20–30 s phone walk-round). Their posted images are AI, so a reel built on them may show a room customers won't find. If the real room matches the AI look, we use the real photos; if no photos come, I fall back to their posted look and mark it.
2. **The Achievers Studio logo file** (the yellow-ring mic badge). Otherwise I redraw it from a post, at lower quality.
3. **What ₹999 includes.** The website gives the camera only with Platinum; their Instagram "Studio on Rent ₹999" poster lists "HD video recording". The reel follows the website unless told otherwise.
4. **Booking number and address.** WhatsApp 98990 91521 (from their poster); "Ramprastha, Ghaziabad" (the library flyer says C-183 Ramprastha Colony; is the studio at the same address?).
5. **Faces.** The two creators in the promise shot are AI people seen from behind. Their feed already uses an AI host; if they'd rather use her as a recurring face, she can sit down instead.
