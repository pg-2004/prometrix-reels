<!-- Gemini Omni's generated videos stay in the Gemini Files API; a paid clip whose bytes were lost can be re-downloaded free -->

Gemini Omni Flash delivers videos with `delivery: "uri"`. The video stays in the Gemini Files API: `GET {base}/files` lists it with `source: GENERATED` and `state: ACTIVE`, and `GET {base}/files/{id}:download?alt=media` fetches it again at no cost (files normally expire after about 48 h). On 2026-11-04 this recovered a paid test clip whose bytes my script dropped (I read `result.data`; the field is `ClipResult.video_bytes`).

**How to apply:** check field names before a paid run, and save the result first. If output is lost anyway, recover it from the Files API before paying again. Use the newest `createTime` to find it, because the same key's list also holds the user's own clips. See reel lab phased delivery.
