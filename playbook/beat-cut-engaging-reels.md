<!-- Owner feedback 2026-12-26 (Creative Hands): a client found a calm text-on-card teaser "not creative or engaging". What fixed it: a beat-cut edit. -->

# Making a short reel engaging: cut it to the music

Learned on the Creative Hands Gold Foil teaser (26 Dec 2026). v1, a note card with words typing in over slow footage, was rejected by the client as not engaging. v2 was cut to the owner's 9.4 s track and accepted for delivery.

1. **Measure the music first.** Find the hits (spectral flux and kick onsets), quiet dips and the drop with a small numpy script (see `clients/Creative Hands/.../Reel - Gold Foil Teaser/Working files/v2/render.py`, music map at the top). Every cut, every word and every reveal lands on a hit.
2. **Act out the hook line.** If the text says "put that phone down", show a hand putting the phone down, landing on the beat. One cheap 4 s Omni clip (about ₹30) is worth more than any text effect.
3. **Speed-ramp:** slow motion into the hit, then 3x through the process shots, so a whole craft fits in 4 s and never feels slow.
4. **Motion on every hit:** a 7 % punch-in that eases back over about 0.12 s; a small shake and a 2-frame flash on the key word.
5. **Big words, few of them,** popping in (scale 1.3 to 1 in 0.14 s); the key words in an animated gold or brand fill.
6. **One quiet beat of darkness before the drop,** then the CTA or poster lands on the drop with a white flash, a settle-zoom, a light sweep, glitter. Details (address, phone button) pop in on the next hits.
7. **Engagement lives in the caption too:** open with a tag prompt ("Tag someone who needs …") and a comment keyword ("Comment GOLD"). Only use the keyword if someone will answer.
8. **Music from another reel:** use the owner's file if asked, but flag that it can get the post muted. The safe route is a silent export plus the same sound picked inside Instagram.

How it was built: the picture was rendered locally frame by frame (PIL + numpy, piped to ffmpeg), then uploaded to CAST with `/clips/upload` (free), with the music as an audio item and the P watermark as an overlay. The texts are baked in, so to change one, edit `TEXT` in `render.py` and re-run it.
