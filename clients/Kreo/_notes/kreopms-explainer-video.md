<!-- KreoPMS 16:9 explainer (started 2026-12-10), same method as KreoDental v4; app = the public kreohealth.com/pms build run locally (no repo access); plan awaiting go -->

On 2026-12-10 the user asked for a KreoPMS video (kreohealth.com/pms/dashboard), the same kind as [kreodental-explainer-video](../../../clients/Kreo/_notes/kreodental-explainer-video.md) v4.

**Where things are:**
- Folder: `CLIENT\Kreo\Week - 6-13 dec\KreoPMS Explainer Video (16x9)\Working files`. Its scripts are copied from the KreoDental folder.
- **No repo access:** this machine's SSH key reaches only KreoDental-agent, KreoPhysio-agent, kreoscribe-agent, Kreo_connect and PES (not KreoPMS, KreoDerma or KreoSight).
- So the app is **the public built SPA** that kreohealth.com/pms/ serves (index.html + 6 assets, downloaded with curl), in `Desktop\Kreo\KreoPMS-build`.
  - `serve.py` serves it at 127.0.0.1:5182/pms/ with an SPA fallback.
  - The API is `/pms/api/v1`, the same shapes as KreoDental (shared code), so `fixtures.py` mostly works; `cap.py` is pointed at the new port and API path.
- KreoPMS has voice registration, consultation recording, vitals, lab reports, billing with day-end collection, WhatsApp, the Voice Agent and reports. It has no dental chart or plans.

**Status:** PLAN.md written (general-clinic demo "Aarogya Family Clinic", 7 parts, ~80 s, voice only ~₹12–18). Waiting for the user's "go", per [video-director-method](../../../playbook/video-director-method.md).

**Built 2026-12-10 after the user's "go":** `KreoPMS explainer v1 (86s).mp4` delivered, CAST project `1ca1be24-1537-454e-adf8-6e8078a10375`, ₹12.10 (20 takes).
- Demo clinic: "Aarogya Family Clinic" (General Physician + Paediatrician). `fixtures.py` adds:
  - week appointments (`day_list`, Sunday closed);
  - the patients list (total 1248);
  - `clinical-profile`, and visit records with `vitals` {bp_systolic, bp_diastolic, pulse, temperature_f, spo2, rbs, resp_rate} and a CBC lab report summary;
  - `history/visits` and `history/other-departments`.
- The KreoPMS logo is the same blue `.mark` with a white cross (`M9.5 3.5h5v6h6v5h-6v6h-5v-6h-6v-5h6z`) and "Kreo**PMS**".
- "Day-end collection" just opens Billing, so the Billing counter (Collected / Outstanding) is the "day adds up" shot.
- Five Nivaan takes were reused from KreoDental. XC = 28.0; pacing is the same as KreoDental v4.

## v2 (2026-12-18): masked before upload
Same privacy fix as KreoDental v5: numbers blurred in capture, name and number beeped in the voice line (kanika_r1_2). New project `2634c5e4-2a50-4554-94c3-76ba284b4f9e`, ₹0. v1 (project 1ca1be24) must not be published. See [playbook/pii-in-product-videos.md](../../../playbook/pii-in-product-videos.md).
