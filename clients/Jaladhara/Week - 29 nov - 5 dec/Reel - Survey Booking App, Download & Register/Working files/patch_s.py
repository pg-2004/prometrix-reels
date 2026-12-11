from pathlib import Path
p = Path(__file__).parent / "stage" / "survey.html"; s = p.read_text(encoding="utf-8")
def rep(a, b):
    global s
    assert a in s, "MISSING: " + a[:90]
    s = s.replace(a, b, 1)
# hook text from data
rep("""    Join <b style="color:#7ee3dd;font-weight:800">Jaladhaara: Expert</b><br>— here's how, step by step</div>""", """</div>""")
rep("if (!$('hQ').dataset.s) { $('hQ').innerHTML = 'Groundwater expert?'.split(' ')",
    "if (!$('hJ').dataset.s) { $('hJ').innerHTML = D.TEXT.hookJ; $('hJ').dataset.s = 1; }\n  if (!$('hQ').dataset.s) { $('hQ').innerHTML = D.TEXT.hookQ.split(' ')")
# progress: N steps, spread over the same 400 px
rep("show($('prog'), progOn * bandOff * seg(t, 16.5, 16.9));", "const NS = D.STEPS || 5, GAP = 380 / (NS - 1);\n  show($('prog'), progOn * bandOff * seg(t, D.STEP_ON || 16.5, (D.STEP_ON || 16.5) + .4));")
rep("[0, 1, 2, 3, 4].map(i => `<div class=\"d\" id=\"d${i}\" style=\"left:${i * 95}px\"></div>`)", "Array.from({ length: NS }, (_, i) => `<div class=\"d\" id=\"d${i}\" style=\"left:${i * GAP}px\"></div>`)")
rep("const fillTo = cur ? Math.min(steps, 5) : prevStep", "const fillTo = cur ? Math.min(steps, NS) : prevStep")
rep("const fillFrom = Math.min(Math.max(0, fillTo - 1), 5);", "const fillFrom = Math.min(Math.max(0, fillTo - 1), NS);")
rep("$('pfl').style.width = (pos * 95) + 'px';", "$('pfl').style.width = (pos * GAP) + 'px';")
rep("for (let i = 0; i < 5; i++) { const d = $('d' + i); const done = i < fillTo - (steps === 6 ? 0 : 1) || steps === 6, now = i === fillTo - 1 && steps <= 5;",
    "for (let i = 0; i < NS; i++) { const d = $('d' + i); const done = i < fillTo - (steps === NS + 1 ? 0 : 1) || steps === NS + 1, now = i === fillTo - 1 && steps <= NS;")
rep("let prevStep = 0; for (const T of D.TITLES) if (T[3] <= t) prevStep = Math.max(prevStep, T[4]);", "let prevStep = 0; for (const T of D.TITLES) if (T[3] <= t) prevStep = Math.max(prevStep, Math.min(T[4], NS));")
# close + CTA lines and end-card texts from data
rep("const closeTxt = t < D.CTA.at ? 'Bas! Ab survey <span style=\"color:#7ee3dd;font-style:italic\">bookings</span>…<br>seedhe aapke phone par.' : 'Aaj hi download kijiye —<br><span style=\"color:#7ee3dd;font-style:italic\">Jaladhaara Expert.</span>';",
    "const closeTxt = t < D.CTA.at ? D.TEXT.close : D.TEXT.cta;")
rep("""<div id="eLab" class="abs" style="left:0;right:0;top:760px;text-align:center;font-weight:700;font-size:28px;letter-spacing:.28em;color:#f0b37e">SEARCH ON GOOGLE PLAY</div>""",
    """<div id="eLab" class="abs" style="left:0;right:0;top:740px;text-align:center;font-weight:700;font-size:28px;letter-spacing:.28em;color:#f0b37e"></div>""")
rep("""<div id="eRow" class="abs card" style="left:120px;top:820px;width:840px;padding:22px 26px;border-radius:30px;">""",
    """<div id="eRow" class="abs card" style="left:150px;top:800px;width:780px;padding:18px 22px;border-radius:30px;">""")
rep("""<div id="btn" class="abs">Download Jaladhaara: Expert</div>""",
    """<div id="btn" class="abs"></div>
  <div id="chip" class="abs" style="left:0;right:0;top:1460px;display:flex;justify-content:center"><div style="display:flex;align-items:center;gap:14px;padding:16px 28px;border-radius:999px;background:#fff6dc;color:#7a4d00;font-weight:700;font-size:32px;box-shadow:0 14px 34px rgba(0,0,0,.3)"><span style="font-size:30px">⚠</span><span id="chipT"></span></div></div>
  <div id="tick" class="abs" style="width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:9px;background:#2563eb;display:flex;align-items:center;justify-content:center"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>""")
rep("show($('btn'), seg(t, D.CTA.at + .7, D.CTA.at + .9)); $('btn').style.transform = `scale(${Math.max(0, e3) * pulse})`;",
    "show($('btn'), seg(t, D.CTA.at + .7, D.CTA.at + .9)); $('btn').style.transform = `scale(${Math.max(0, e3) * pulse})`;\n"
    "  if (!$('btn').dataset.s) { $('btn').textContent = D.TEXT.btn; $('eLab').textContent = D.TEXT.eLab; $('chipT').textContent = D.TEXT.chip; $('btn').dataset.s = 1; }\n"
    "  const e4 = eo(seg(t, D.CTA.at + 1.1, D.CTA.at + 1.6)); show($('chip'), e4); $('chip').style.transform = `translateY(${(1 - e4) * 20}px)`;")
# the checkbox tick: drawn on its screen from the tap onwards, following the phone
rep("  if (!ringOn) show($('ring'), 0);",
    "  if (!ringOn) show($('ring'), 0);\n"
    "  let tickOn = false;\n"
    "  for (const [n, x, y, tt] of (D.TICKS || [])) { if (t >= tt && st[n] && st[n].op > .01) { const [X, Y] = map(x, y), k = back(seg(t, tt, tt + .25), 1.8);\n"
    "      show($('tick'), st[n].op * (st[n].x === 0 ? 1 : 0)); $('tick').style.left = X + 'px'; $('tick').style.top = Y + 'px'; $('tick').style.transform = `scale(${Math.max(0, k) * sc})`; tickOn = true; } }\n"
    "  if (!tickOn) show($('tick'), 0);")
p.write_text(s, encoding="utf-8"); print("patched")
