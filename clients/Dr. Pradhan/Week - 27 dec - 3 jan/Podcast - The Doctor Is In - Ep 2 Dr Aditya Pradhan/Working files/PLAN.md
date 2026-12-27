# The Doctor Is In, Episode 2: Dr Aditya Pradhan on your urology (PLAN v1, 27 Dec 2026)

**Status (27 Dec, later):** owner said go. Sample 1 (0 to 25 s) done and shown. **Script v2 is in `SCRIPT.md` and replaces section 4 below** (owner: decide the lines myself, but facts must be real, useful and conversational). Hospital: **Shalby International Hospital, Gurugram** (he left Venkateshwar, Dwarka). No registration number, no logo, no CTA. Budget: the proposed cap of Rs 2,400 stands. Sample 2 (25 to 50 s) in progress.

- **Show:** "The Doctor Is In", by Prometrix (same show, same room as Ep 1)
- **Host:** Piyush (same clone `DmyjitqsScyrzYza7Rx5`, same CAST host photos `host_front`, `host_turned`)
- **Guest:** Dr Aditya Pradhan, urologist (clone "Pradhan" `DWhzI4BxthACocpV8wdY`, already in the workspace)
- **Length:** 4:04, like Ep 1 (4:04.5). 16:9, Hinglish.
- **Also:** vertical reels cut from the episode afterwards (each Q&A stands alone, one second of silence before each question).

---

## 1. What went wrong in Ep 1 (why some viewers said "fake" or "AI")

I looked at the contact sheet of the finished Ep 1 and at the set image. Honest list, most likely first:

| # | What reads as fake | Fix in Ep 2 |
|---|---|---|
| 1 | **Waxy, over-clean faces and hands**, identical skin tone in every shot, no pores or stubble variation | Prompts ask for natural skin texture, pores, uneven tone; **one film grain and one colour grade over the whole episode** (picture and graphics), so nothing looks "plastic" |
| 2 | **Locked-off cameras.** Real podcasts have a tiny handheld/tripod breath, focus pulls, slight reframing | Add a very slow, tiny push or drift on long answers (max 3 % scale over 10 s, eased), never a zoom; a focus-breath on cuts |
| 3 | **The room is too perfect and symmetric.** Two identical mics, two identical mugs, two identical shelves; the sign is a **flat sticker** on the wall, with no light falling on it and no shadow | Build a new, slightly asymmetric room plate (section 3); the sign becomes a **lit wall panel** that throws a soft glow on the wall and the table |
| 4 | **Chained shots drift in colour and face** (chair turned green, gown dulled, doctor's face changed in one take) | Every clip starts from the **plate's own frame**, never from the end of the previous clip; at most 2 takes chained; colour matched to the plate with a measured grade before cutting |
| 5 | **Sound is too clean.** Both clones sound as if recorded in a booth with the same microphone, no room | Same room tone under everything, a light matched room reverb on both voices, soft breaths and lip noise kept, slightly different mic distance for each person |
| 6 | **Gestures loop.** Same arms-crossed pose, same nods | A written gesture list per answer; no arms-crossed at all; hands rest naturally; listener shots come from the person's *own* real clip, not the same nod |
| 7 | **Graphic cards are crisper and brighter than the video** and appear in the same flat blue box | Cards are softened, given the same grain, a faint shadow, and come in as a **screen on the set** or a clean full-screen only when the topic needs it |
| 8 | **Odd logos on the host's shirt** (random patches in the set image) | Host wears a plain dark polo, no patches |

The "AI-generated video" label stays (NMC 7.2, see section 8), but it is smaller and sits where it does not fight the picture.

## 2. How the realism you asked for is done (HDRI, PBR, soft shadows)

Be clear about the tools: **CAST makes pictures with gpt-image and video with Omni. Neither is a 3D renderer, so there is no HDRI file, PBR shader or shadow-map setting to switch on.** What we do instead is describe the same physics to the image model and then **check the result against a list**:

- **HDRI-style lighting:** a large soft key from camera-left (a big window or softbox, warm 5000 K), a cool fill from the right, warm practical lamps and the shelf strips as accents, a faint rim light on each person. Light falloff across the wall, no flat even lighting. Same direction in every shot.
- **PBR-style materials:** the table is real walnut with grain and a satin roughness; mugs are matte ceramic with a soft specular edge; the chairs are boucle fabric with a visible weave; plant leaves are waxy with a little light passing through; brass lamp and glass have a sharp, small highlight. No plastic sheen on skin or clothes.
- **Soft shadows:** contact shadows under chair legs, mugs, plant pot, mic arms and the laptop; a soft shadow of each person on the chair back and the wall; no floating objects.
- **Camera look:** 35 mm-style lens, shallow depth of field (background softly out of focus, room still readable), slight vignette, grain.
- **Each room plate is checked** against that list before the owner sees it. If a plate fails, it is redone before any video is paid for.

**Option (needs the owner's OK, it downloads software):** a real 3D plate in Blender (free) with a true HDRI, PBR materials and soft-shadow lights, rendered once as the empty room, with both people composited in. That gives the most real room but costs time and the people are still AI. Not installed on this machine now. **My recommendation: start with the gpt-image plate (cheap, ₹ few) and only go 3D if the owner is not happy with it.**

## 3. The set and the two people

- **Room:** the same podcast room as Ep 1 (navy back wall with the show sign, two shelves with warm strips, lamp, plant, round table with two mugs, mics on arms), rebuilt as a new plate with the section 2 look and small asymmetry (one extra book, a laptop and notebook on the table, one mic slightly lower). The show sign and Prometrix logo are the real files, composited and lit.
- **Dr Pradhan:** from the photo you gave (`source/pradhan_duscon_photo.png`): grey short hair, rectangular dark glasses, grey moustache, **dark navy/black blazer over a dark green turtleneck**, grey trousers. He sits in the left chair, in the same clothes. **I will leave out the conference lanyard and badge** (it is another society's event badge with his name on it and would look out of place in our room). Tell me if you want it kept.
  - His clothes are the real thing (not a white coat, not scrubs: that also matches his brand rule "no white-coat drama").
  - **Only one front-facing photo.** The Ep 1 method used a front, a 45° and a side photo so faces held when people turned. For Ep 2 he stays **facing the camera or turned at most slightly**, and I am asking you for one 45° photo (section 10). His site and the old Controls reel photos give a seated front view too.
- **Piyush:** same face, same CAST host photos, plain dark polo.
- **Cameras (same as Ep 1):** A wide (both, room, sign), B doctor (lap up), C Piyush (lap up). Never tighter; the room shows in every shot.

## 4. Script (about 4:04, about 700 spoken words; claims only from the doctor's own site)

How to read: Piyush's lines are word for word. **Dr Pradhan's lines are a draft for him to correct and approve**, based on his website (dradityapradhanurologist.com and its service pages). Lines marked **[M]** are not on his site: general medical education I wrote from standard sources, to be confirmed by him; I will list sources before the go. Never claimed: "best", success rates, case numbers, guarantees, cure language, port sizes.

**Cold open and welcome (A, 0:00–0:35)**
- PIYUSH: Hello aur welcome to The Doctor Is In, a podcast by Prometrix. Main hoon Piyush. Is show mein hum doctors se woh sawaal poochte hain, jo aap aksar Google pe search karte hain. Aaj hamare saath hain Dr Aditya Pradhan, urologist, jo kidney, prostate aur bladder ke cancer ki robotic surgery karte hain aur kidney transplant bhi. Doctor, Prometrix mein aapka welcome hai!
- DR PRADHAN: Thank you, Piyush. Achha laga yahaan aake.

**Light moment (A / B / C, 0:35–0:55)** (the one thing from Ep 1 that worked)
- PIYUSH: Doctor, suna hai aap pehle Army mein the?
- DR PRADHAN: Ji, teis saal Army Medical Corps mein. *(site: 23 years)* Wahaan se anushasan seekha, aur woh aaj bhi kaam aata hai.

**Topic 1, urologist kab dikhana chahiye? (1:00–1:45)** (site FAQ)
- PIYUSH: Sabse pehle: log kab sochte hain ki urologist ke paas jaana chahiye?
- DR PRADHAN: Jab baar-baar peshaab aaye, ya jalan ke saath aaye. Jab lage ki kidney mein pathri ho sakti hai. Pet ke neeche, pelvic mein dard ho. Ya mardana kamzori, ya bachche mein dikkat. Yeh sab urologist ke dayre mein aate hain. *(card: "Urologist ko dikhaiye agar…" ticks in as he speaks)*

**Topic 2, PSA test (1:45–2:30)** (site: PSA, MRI, TRUS biopsy)
- PIYUSH: Aaj kal PSA test ka naam bahut sunte hain. Yeh kya hota hai?
- DR PRADHAN: PSA ek blood test hai, jo prostate ke liye hota hai. **[M]** Yeh test ek screening ka tareeka hai. Agar PSA zyada aata hai, toh hum aage jaanch karte hain: examination, phir MRI, aur zaroorat ho toh biopsy. Sirf ek number dekhkar kuch tay nahi hota.

**Topic 3, prostate ka badhna (BPH) (2:30–3:10)** (site: BPH page)
- PIYUSH: Aur agar prostate badh jaaye? Kya yeh hamesha cancer hota hai?
- DR PRADHAN: Nahi. Prostate ka badhna aksar benign hota hai, yaani cancer nahi. Isme baar-baar peshaab, patli dhaar, raat ko uthna ho sakta hai. Zyadatar mareezon mein dawai se kaam chal jaata hai. Operation kuch hi cases mein, jab dawai kaam na kare ya koi complication ho.

**Topic 4, kidney stones (3:10–3:35)** (site: stone page)
- PIYUSH: Kidney stone mein dard ho tabhi dikhana hai?
- DR PRADHAN: Nahi. Pathri ka ilaaj hona chahiye, dard ho ya na ho. Chhoti pathri mein paani aur dawai. Badi pathri ke liye ESWL, ureteroscopy ya PCNL jaise tareeke hote hain, jo size aur jagah dekhkar tay hote hain.

**Topic 5, robotic surgery (3:35–4:00)** (site: robotic prostatectomy FAQ, verbatim facts; robot not named in words)
- PIYUSH: Aur robotic surgery? Kya yeh normal surgery se alag hai?
- DR PRADHAN: Open surgery ke muqable robotic mein khoon kam beh sakta hai, cheere chhote hote hain, hospital mein kam rukna padta hai, aur aam kaam par jaldi laut sakte hain. Recovery har mareez aur stage ke hisaab se alag hoti hai. Aur 3D magnified view nerves bachane mein madad karta hai, hum poori koshish karte hain.

**Close (A + end card, 4:00–4:04+)**
- PIYUSH: Toh yaad rakhiye. Peshaab ki dikkat ko taliye mat. PSA ka number akela kahaani nahi hai. Aur pathri ka ilaaj dard ke bina bhi zaroori hai. Dr Pradhan, thank you so much for coming.
- DR PRADHAN: Thank you, Piyush.
- (end card, host's clone) Yeh tha The Doctor Is In, by Prometrix. Milte hain agle episode mein.

*The timings above add up to about 4:04 with natural pauses. The real word count is checked after the voice takes; I will not squeeze pauses to hit the length (known rule) and will tell you if it runs over.*

**Not covered, on purpose:** kidney transplant (site says its numbers and "higher success rates" claim sit near a guarantee: keep it for a later reel), blood in urine, symptoms of prostate cancer (not described on his site, would need his own wording).

## 5. Visuals (HTML/PIL, no AI, matched in grain and grade to the video)

1. **"Urologist ko dikhaiye agar"** checklist that ticks in (topic 1).
2. **PSA** simple blood-test → exam → MRI → biopsy flow, four steps (topic 2).
3. **Prostate**, a clean anatomical diagram, not alarming, with "benign" vs growth marked (topic 3). No fear imagery.
4. **Kidney stone** size → options ladder (topic 4).
5. **Robotic surgery** four benefits as a list; **no surgery footage** and no patient scans, per his brand rules.
All cards carry "Recovery varies by patient and stage" where recovery is named.

## 6. Production rules (carried over from Ep 1, plus the new ones)

1. **Faces:** both people match the set image in every frame; faces compared up close every half second against the photos. One wrong face and that clip is not used.
2. **No sideways turns** beyond the photos allowed (for Dr Pradhan: none, until a 45° photo exists).
3. Script word for word; every take transcribed before and after voice conversion.
4. Only cameras A, B, C; room and sign in every shot.
5. **New:** every clip starts from the plate's own frame (never chain from a previous clip's end); at most two chained.
6. **New:** whole-episode grade and grain; room tone and light reverb on both voices.
7. **New:** gesture list per answer; no arms-crossed; each listener shot is a separate clip.
8. Cloned voices only; lips match within one frame; breaths and pauses stay.
9. Export frames counted; loudness −14 to −15 LUFS; peak under −1 dBFS.
10. "AI-generated video" label on every frame of the episode and the reels.
11. Nothing generated beyond the approved budget; exact cost reported after every step.
12. Colour **P** watermark (`brand/prometrix_P_color.png`), bottom-right, as in Ep 1.

## 7. Production steps (and where the owner sees something)

1. **Room plate**, 3 attempts max (about ₹5). Owner sees it, **approves or asks changes.**
2. **Plate with both people** (doctor from the photo with his clothes, Piyush from his photos). Faces checked up close. Owner sees it. **Gate: approve before any Omni money.**
3. **Opening sample, about 15 s** (welcome + light moment) in full quality. Owner sees it. **Gate: approve before the rest.**
4. Full episode in parts of about 60 s, as in Ep 1, each checked and shown.
5. Voices (speech-to-speech into the two clones), music, graphics, end card, watermark, label, all as separate items in one **new CAST Reel Lab project** (16:9). Old projects stay read-only.
6. QC: contact sheet every 15 s, every line transcribed, frame count, LUFS, claims re-checked against his site.
7. Notes, caption, cover, reels list. Copy the final to `C:\Users\Admin\Desktop\CLIENT\Videos\Dr. Pradhan\Week 27 Dec - 3 Jan\` with the caption file.

## 8. NMC and consent (still true, you decided on this in Ep 1)

- NMC rule 7.2(b) forbids AI that creates a synthetic representation of an actual doctor, with no written exception for consent. An AI Dr Pradhan with his cloned voice falls under it. It stays a risk even with his OK; the doctor, not us, answers for it. Safest alternative: a **real recording** of him. We can still build the room, graphics and the host, and use his own photo and voice.
- **If you still want the AI version:** only with **Dr Pradhan's consent**, he approves every word and the final cut before publishing, the "AI-generated video" label stays, and the caption names his qualifications and registration number.
- The open items from his READ ME still stand: **registration number**, his approval of every line in his cloned voice, and whether "Book an OPD consult" is fine under NMC 2026. This is awareness content; I have **not** put a "Book" button on the end card, only his name, qualifications and Prometrix. Say if you want a CTA.

## 9. Cost and budget (needs a cap from you)

- Ep 1 cost ₹2,074 in total (about ₹1,900 of Omni at about ₹7 per second, plus pictures).
- Ep 2 estimate: **about 250 s of Omni ≈ ₹1,750**, plus about 15 pictures ≈ ₹25, plus about 20 % for retakes ≈ ₹350. **Proposed cap: ₹2,400.** ElevenLabs credits for the voices are separate and not in the wallet.
- Every paid step bills the shared company wallet. I will stop and ask before passing the cap, and tell you the exact cost after each step.

## 10. What I need from you before I start

1. **"Go"** on this plan, and **the budget cap** (₹2,400 proposed).
2. **Dr Pradhan's consent** for an AI version (or tell me to switch to a real recording).
3. **A 45° or side photo** of Dr Pradhan (any seated photo from the same day), if you want him to turn to the host. Without it he stays front-on.
4. **The hospital:** his home page says Shalby International Hospital, Gurugram. Two of his pages still say Venkateshwar Hospital, Dwarka. I will use **Shalby, Gurugram** (as in his READ ME). Tell me if that is wrong.
5. **His NMC registration number**, for the caption.
6. **Practo page:** it blocked my reader (error 403), so nothing from it is in this plan. If it has a fact you want in the show, paste the text.
7. **Lanyard/badge:** left out unless you say otherwise.
8. **Real 3D room (Blender)?** Only if the gpt-image plate disappoints; it needs a download.
9. **The real show logo file** (Ep 1 redrew it in SVG because no sharp file existed): do you have one now?

## 11. Research notes (sources: his own site, read 27 Dec 2026)

- Dr Aditya Pradhan: MBBS (1988), MS General Surgery (1995, Armed Forces Medical College Pune), DNB Urology (2004). 23 years in the Army Medical Corps before private practice in 2012. "Over 25 years of experience in urology."
- Robotic uro-oncology (da Vinci Xi, named on his site; **we keep the name out of spoken words** until he confirms), kidney transplant, stones, BPH, andrology, reconstructive and paediatric urology.
- Wording on his site we **avoid** (superlative or guarantee-like): "One of the Best Uro oncologist in Dwarka", "best potential to cure the patient", "higher success rates", "one of the most efficient forms of stone treatment", "same-week OPD" (conflicts with his own FAQ), testimonial language.
- The site is inconsistent on location and on the "25 years" (he left the Army in 2012). Verify before the caption.
