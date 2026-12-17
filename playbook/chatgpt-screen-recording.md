<!-- Recording a real ChatGPT (or any web app) session as sharp phone-size video with Playwright: screencast is capped at monitor scale, use page.screenshot at ~8 fps and do it slowly, speed up in the edit; find the answer block; align scroll frames; stitch -->

# Recording a real ChatGPT session as sharp phone video

This was learned on the BEACON "AI Test" clip (17 Dec 2026). The scripts are in `clients/Prometrix/Week - 13-20 dec/Prometrix campaign - AI Test clip (Touch 1)/Working files/`:
- `record_chatgpt.py`: records the session;
- `align.py`: aligns the scroll frames and stitches the strip;
- `timeline.py` + `stage/ai_test.html` + `render.py`: the edit and the render.

## What works

- **A fresh logged-out session:** Playwright runs the system Chrome (`channel="chrome"`) with a new temp profile each run, so there is no login and no memory. Two settings avoid the automation banner: `--disable-blink-features=AutomationControlled` and `ignore_default_args=["--enable-automation"]`.
  - ChatGPT loaded with no Cloudflare check.
  - Decline non-essential cookies if a banner shows.
- **Phone layout:** viewport 390×844 with `device_scale_factor=3`. ChatGPT serves its mobile web UI, and the prompt box is `textarea[name=prompt]` (not `#prompt-textarea`).
- **Finding the answer:** the mobile UI has no `data-message-author-role` attributes. `find_msg.js` takes the element whose text is exactly the prompt, then the next sibling block with text: that is the answer.
- **The answer is done** when its text hasn't changed for 4 s.

## Sharp frames: the traps

- **CDP `Page.startScreencast` is capped at the monitor's scale** (125% here gave 488×1055) and ignores the 3× setting. Headless gives 1×. Don't use it for 1080-wide output.
- **`Page.captureScreenshot` with `clip.scale`** returns the right size, but on a live ChatGPT page it **re-lays out the page**: only a thin left strip is drawn. It looked fine on a static test page, so always look at a contact sheet of real frames before editing.
- **`page.screenshot(type="jpeg")` works:** 1170×2532, about 8–9 fps. So **do the slow parts slowly and speed them up in the edit:** type with a 210 ms key delay, scroll 2 px per 40 ms. Typing at 4.5× and scrolling at about 6× still gives every output frame its own real frame.
- **Capture drops to about 1 fps while the answer renders** (a heavy page). ChatGPT fades the visible part in within about 1.6 s, so dissolve between those neighbouring real frames there, and only there.

## Boxes on the names

- **Record the layout after the answer finishes:** every text element's box in content coordinates (`rect.top + scrollTop`), into `layout.json`.
- **Find each frame's real scroll offset:** interpolate the page's own scroll log at the frame's time, then refine ±8 CSS px by matching the frame against the strip stitched so far.
  - Frame-to-frame matching alone drifts badly on white space: 432 against 964 px.
  - The anchored method ended within 0.2 px.
- **Box position on screen** = content y − that frame's offset, so boxes stay locked to the names during the scroll.
- **The stitched strip** (rows 100–700 CSS of each frame) is real pixels and allows a pull-back to the whole list.

## Honesty

- Use one continuous real run.
- Put the true count and true date on screen.
- Keep `answer.txt` and `answer.html` as proof. **The answer HTML carries a Mapbox token** (from ChatGPT's map), and GitHub push protection rejects the push. The recorder now blanks it; check any other saved page HTML before committing.
- Answers vary between runs, so check who is named before sending a "you're not on it" message.
