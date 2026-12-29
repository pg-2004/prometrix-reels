// Inside the Patient's Mind: principles 2-12, close and end card (29 Dec 2026).
// Loaded after film.html's main script; uses its helpers (cl, ss, eo, io, win, lerp, set, $, cue, drawHead, fg).
// Every scene is cued from phrases of its own voice section (SECTIONS/WORDS from make_timing.py).
const SCENES = [];
const AMB = "255,200,130", CY = "150,225,255";
const ICON = {
  phone: '<rect x="28" y="6" width="36" height="80" rx="8" fill="none" stroke="#9fe9ff" stroke-width="5"/><circle cx="46" cy="74" r="3.5" fill="#9fe9ff"/>',
  handset: '<path d="M22 14c6-4 12-2 14 4l4 12c1 5-2 8-6 10 4 10 10 16 20 20 2-4 5-7 10-6l12 4c6 2 8 8 4 14-6 8-16 10-26 6C34 72 20 58 14 40c-4-10-2-20 8-26z" fill="none" stroke="#9fe9ff" stroke-width="5" stroke-linejoin="round"/>',
  chat: '<path d="M12 18h66a8 8 0 0 1 8 8v34a8 8 0 0 1-8 8H40l-16 14v-14H12a8 8 0 0 1-8-8V26a8 8 0 0 1 8-8z" fill="none" stroke="#9fe9ff" stroke-width="5" stroke-linejoin="round"/>',
  web: '<rect x="8" y="14" width="76" height="62" rx="8" fill="none" stroke="#9fe9ff" stroke-width="5"/><path d="M8 30h76" stroke="#9fe9ff" stroke-width="5"/><circle cx="18" cy="22" r="2.5" fill="#9fe9ff"/><circle cx="27" cy="22" r="2.5" fill="#9fe9ff"/>',
  plane: '<path d="M10 52l26-6 18-30c2-4 8-4 8 1l-6 27 22-4 6-8h6l-2 14 2 14h-6l-6-8-22-4 6 27c0 5-6 5-8 1L36 60 10 54z" fill="none" stroke="#9fe9ff" stroke-width="4.5" stroke-linejoin="round"/>',
  ear: '<path d="M22 52c-4-28 10-44 30-44 18 0 30 13 30 30 0 14-9 20-15 26-5 5-4 16-15 16-7 0-11-5-11-10" fill="none" stroke="#9fe9ff" stroke-width="5" stroke-linecap="round"/><path d="M40 40c0-8 6-13 13-13 6 0 11 5 11 11" fill="none" stroke="#9fe9ff" stroke-width="5" stroke-linecap="round"/>',
  play: '<circle cx="46" cy="46" r="36" fill="none" stroke="#9fe9ff" stroke-width="5"/><path d="M38 30l24 16-24 16z" fill="#9fe9ff"/>',
  bill: '<path d="M20 8h52v76l-9-6-8 6-9-6-9 6-8-6-9 6z" fill="none" stroke="#ffc27a" stroke-width="5" stroke-linejoin="round"/><path d="M32 28h28M32 42h28M32 56h16" stroke="#ffc27a" stroke-width="5" stroke-linecap="round"/>',
  clock: '<circle cx="46" cy="48" r="34" fill="none" stroke="#ffc27a" stroke-width="5"/><path d="M46 28v22l14 8" fill="none" stroke="#ffc27a" stroke-width="5" stroke-linecap="round"/>',
  bell: '<path d="M46 10c-14 0-24 10-24 26v18l-8 12h64l-8-12V36c0-16-10-26-24-26z" fill="none" stroke="#9fe9ff" stroke-width="5" stroke-linejoin="round"/><path d="M38 74c0 6 4 10 8 10s8-4 8-10" fill="none" stroke="#9fe9ff" stroke-width="5"/>',
  doc: '<rect x="16" y="8" width="60" height="76" rx="8" fill="none" stroke="#9fe9ff" stroke-width="5"/><path d="M28 30h36M28 44h36M28 58h22" stroke="#9fe9ff" stroke-width="5" stroke-linecap="round"/>',
  door: '<rect x="22" y="8" width="48" height="76" rx="4" fill="none" stroke="#9fe9ff" stroke-width="5"/><circle cx="60" cy="48" r="3.5" fill="#9fe9ff"/>',
  cal: '<rect x="10" y="16" width="72" height="66" rx="8" fill="none" stroke="#9fe9ff" stroke-width="5"/><path d="M10 34h72M30 8v14M62 8v14" stroke="#9fe9ff" stroke-width="5" stroke-linecap="round"/>',
};
const ic = (k, s = 72, col) => `<svg width="${s}" height="${s}" viewBox="0 0 92 92">${col ? ICON[k].replace(/#9fe9ff/g, col) : ICON[k]}</svg>`;
const GLASS = "background:linear-gradient(160deg,rgba(255,255,255,.11),rgba(255,255,255,.025));border:1.5px solid rgba(160,220,250,.35);border-radius:26px;box-shadow:0 30px 80px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.16);box-sizing:border-box;";
const PILL = "background:rgba(255,255,255,.07);border:1.5px solid rgba(160,220,250,.4);border-radius:999px;padding:14px 30px;font:600 28px 'Plus Jakarta Sans';color:#e8f7ff;white-space:nowrap;";

function mkScene(k) {
  const sec = SECTIONS.find(s => s.k === k), root = document.createElement("div");
  root.className = "abs"; root.style.cssText = "left:0;top:0;width:1920px;height:1080px;visibility:hidden"; $("scenes").appendChild(root);
  const S = { k, sec, root, el: {}, st: [] };
  const memo = {};
  S.c = (ph, end = false) => { const key = ph + end; if (key in memo) return memo[key]; const v = cue(ph, sec.start - .4, end);
    if (!v || v > sec.end + .2) (window.CUE_MISS = window.CUE_MISS || []).push(k + ": " + ph); return memo[key] = v; };
  S.a = t => ss(sec.start - .1, sec.start + .7, t) * (1 - ss(sec.end + .3, sec.end + 1.0, t));
  return S;
}
function el(S, id, html, css) { const d = document.createElement("div"); d.className = "abs"; d.style.cssText = (css || "") + ";visibility:hidden"; d.innerHTML = html; S.root.appendChild(d); S.el[id] = d; return d; }
// bottom statements: [text with *highlight*, from phrase] ; long ones wrap onto two lines
function stmts(S, list) {
  list.forEach(([txt, ph], i) => {
    const d = document.createElement("div"); d.className = "st"; const long = txt.replace(/\*/g, "").length > 46;
    d.style.cssText = `top:auto;bottom:${long ? 50 : 105}px;font-size:${long ? 60 : 72}px;line-height:1.12;left:180px;right:180px`;
    let hl = false; d.innerHTML = txt.split(/(\*)/).map(seg => { if (seg === "*") { hl = !hl; return ""; } return seg.split(/(\s+)/).map(w => w.trim() ? `<span class="${hl ? "hl" : ""}">${w}</span>` : " ").join(""); }).join("");
    d.id = `st_${S.k}_${i}`; d.style.visibility = "hidden"; $("stmts").appendChild(d); S.st.push([d.id, ph]);
  });
}
function runStmts(S, t) {
  const times = S.st.map(([, ph]) => S.c(ph));
  S.st.forEach(([id], i) => stmt(id, times[i] + .1, i + 1 < times.length ? times[i + 1] - .15 : S.sec.end + 1.0, t));
}
function term(S, id, label, word, y = 140, css) {
  return el(S, id, `<div class="lab">${label}</div><div class="serif tw" style="font-size:100px;font-style:italic;margin-top:4px;background:linear-gradient(100deg,#fff 40%,#9fe9ff 50%,#fff 60%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent">${word}</div>`, css || `left:0;right:0;top:${y}px;text-align:center`);
}
function runTerm(S, id, a, b, t) { const e = S.el[id]; set(e, win(t, a - .1, b, .6, .6), `translateY(${(1 - eo((t - a) / .9)) * 18}px)`); e.querySelector(".tw").style.backgroundPosition = `${lerp(100, 0, ss(a + .3, a + 1.8, t))}% 0`; }
const rise = (t, a, d = .8, px = 30) => `translateY(${(1 - eo((t - a) / d)) * px}px)`;
function glowDot(c, x, y, r, a, col = CY) { const g = c.createRadialGradient(x, y, 0, x, y, r * 5); g.addColorStop(0, `rgba(${col},${.7 * a})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(x - r * 5, y - r * 5, r * 10, r * 10); c.fillStyle = `rgba(240,252,255,${a})`; c.beginPath(); c.arc(x, y, r, 0, 6.283); c.fill(); }
function thread(c, x1, y1, x2, y2, p, a, t, col = CY, bend = -60) {
  if (p <= 0 || a <= 0) return; const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 + bend, pt = u => [lerp(lerp(x1, mx, u), lerp(mx, x2, u), u), lerp(lerp(y1, my, u), lerp(my, y2, u), u)];
  c.strokeStyle = `rgba(${col},${.55 * a})`; c.lineWidth = 2.5; c.beginPath(); for (let i = 0; i <= 40 * p; i++) { const [x, y] = pt(i / 40); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
  if (p >= 1) for (let k = 0; k < 2; k++) { const [x, y] = pt(((t * .45) + k * .5) % 1); glowDot(c, x, y, 3, a, col); }
}
let seedS = 5; const rs = () => (seedS = (seedS * 16807) % 2147483647) / 2147483647;

// ================= 2 · Mental availability =================
(() => {
  const S = mkScene("s2");
  const CITY = Array.from({ length: 230 }, () => { const gx = (rs() * 2 - 1) * 1.7, gz = .35 + rs() * 1.5; return { x: 960 + gx * 620 / gz, y: 300 + 300 / gz, z: gz, ph: rs() * 6 }; }).filter(p => p.x > 40 && p.x < 1880);
  const PICK = [CITY.reduce((b, p) => Math.abs(p.x - 820) + Math.abs(p.y - 560) < Math.abs(b.x - 820) + Math.abs(b.y - 560) ? p : b), CITY.reduce((b, p) => Math.abs(p.x - 1120) + Math.abs(p.y - 520) < Math.abs(b.x - 1120) + Math.abs(b.y - 520) ? p : b)];
  term(S, "term", "Marketers call this", "mental availability", 120);
  el(S, "quals", ["MBBS", "MS (ENT)", "Fellowship", "Gold medal"].map(q => `<div style="${PILL};display:inline-block;margin:0 10px">${q}</div>`).join(""), "left:0;right:0;top:420px;text-align:center");
  el(S, "prob", `<div style="${GLASS};width:520px;height:250px;padding:34px 40px">${ic("plane", 64)}${ic("ear", 64)}<div class="serif" style="font-size:46px;margin-top:14px;line-height:1.1">Ear pain on every flight</div></div>`, "left:180px;top:330px");
  el(S, "doc", `<div style="${GLASS};width:520px;height:250px;padding:34px 40px">${ic("play", 64)}<div class="serif" style="font-size:46px;margin-top:14px;line-height:1.1">The ENT surgeon who explained why</div></div>`, "left:1220px;top:330px");
  el(S, "me", `<div style="width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,rgba(47,179,217,.35),rgba(47,179,217,.05) 65%,transparent 70%);display:flex;align-items:center;justify-content:center;text-align:center"><div class="serif" style="font-size:44px">Dr. Your Name</div></div>`, "left:810px;top:290px");
  const QQ = ["Why do ears hurt on flights?", "Is snoring harmful?", "When is a sore throat serious?", "Why do my ears ring?"], QP = [[330, 230], [1590, 230], [330, 690], [1590, 690]];
  QQ.forEach((q, i) => el(S, "qq" + i, `<div style="${GLASS};padding:22px 30px;font:600 26px 'Plus Jakarta Sans';white-space:nowrap">${q}</div>`, `left:${QP[i][0]}px;top:${QP[i][1]}px;transform-origin:50% 50%`));
  S.canvas = (t, c) => { const a = S.a(t), T0 = S.c("when a symptom"), cityA = a * (1 - ss(S.c("patients don't remember") - .2, S.c("patients don't remember") + .6, t)); if (cityA <= 0 && t > T0 + 5) {} else if (cityA > 0) {
      const sym = S.c("symptom"), two = S.c("one or two"), dim = ss(two, two + .8, t);
      c.globalCompositeOperation = "lighter";
      CITY.forEach(p => { const pick = PICK.includes(p), lift = pick ? eo((t - two) / 1.0) * 150 : 0, al = cityA * (pick ? 1 : 1 - .75 * dim) * (.55 + .45 * Math.sin(t * 1.5 + p.ph));
        const x = p.x + (t - S.sec.start) * 6 / p.z, y = p.y - lift; glowDot(c, x, y, (pick ? 3 + 3 * dim : 2.2 / Math.sqrt(p.z)), al * (pick ? 1 : .8), pick && dim > 0 ? AMB : CY);
        if (pick && lift > 2) { c.strokeStyle = `rgba(${AMB},${.35 * cityA})`; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y); c.lineTo(x, p.y); c.stroke(); } });
      const rr = (t - sym) / 2.2; if (rr > 0 && rr < 1) { c.strokeStyle = `rgba(${AMB},${(1 - rr) * .6 * cityA})`; c.lineWidth = 3; c.beginPath(); c.ellipse(960, 900, 1400 * rr, 420 * rr, 0, 0, 6.283); c.stroke(); }
      c.globalCompositeOperation = "source-over"; }
    const fa = S.c("a father"), lk = win(t, fa, S.c("each time") + .3, .6, .6) * a; c.globalCompositeOperation = "lighter";
    thread(c, 700, 455, 1220, 455, ss(S.c("remembers the ent"), S.c("remembers the ent") + 1.2, t), lk, t, AMB, -80);
    const et = S.c("each time"), me = { x: 960, y: 440 };
    QP.forEach(([x, y], i) => thread(c, x, y + 30, me.x, me.y, ss(et + .6 + i * .5, et + 1.4 + i * .5, t), a * ss(et, et + .5, t), t, CY, i < 2 ? 80 : -80));
    c.globalCompositeOperation = "source-over"; };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    runTerm(S, "term", S.c("marketers"), S.c("patients don't remember"), t);
    const pq = S.c("patients don't remember"); set(S.el.quals, a * win(t, pq, S.c("they remember the doctor") + 1.2, .6, .7), rise(t, pq), { filter: `grayscale(${ss(S.c("they remember the doctor"), S.c("they remember the doctor") + .8, t)}) opacity(${1 - .5 * ss(S.c("they remember the doctor"), S.c("they remember the doctor") + .8, t)})` });
    const fa = S.c("a father"), et = S.c("each time");
    set(S.el.prob, a * win(t, fa - .3, et + .3, .6, .6), rise(t, fa)); set(S.el.doc, a * win(t, S.c("remembers the ent") + .6, et + .3, .6, .6), rise(t, S.c("remembers the ent") + .6));
    set(S.el.me, a * ss(et, et + .7, t), `scale(${.8 + .2 * eo((t - et) / 1)})`);
    QQ.forEach((q, i) => set(S.el["qq" + i], a * ss(et + .4 + i * .5, et + 1 + i * .5, t), `translate(-50%,-50%) ${rise(t, et + .4 + i * .5, .8, 20)}`)); runStmts(S, t); };
  stmts(S, [["Patients choose from the doctors *they remember*, not from every doctor in the city.", "when a symptom"], ["Be remembered for *the problems you solve.*", "patients don't remember"]]);
  SCENES.push(S);
})();

// ================= 3 · Mere exposure =================
(() => {
  const S = mkScene("s3");
  const GL = ['<circle cx="46" cy="46" r="26"/>', '<rect x="20" y="20" width="52" height="52" rx="6"/>', '<path d="M46 16 L76 72 H16Z"/>', '<path d="M46 14 L78 46 L46 78 L14 46Z"/>', '<path d="M20 46h52M46 20v52"/>', '<path d="M16 60 Q46 10 76 60"/>'];
  const G = Array.from({ length: 15 }, (_, i) => el(S, "g" + i, `<svg width="120" height="120" viewBox="0 0 92 92"><g fill="none" stroke="#9fe9ff" stroke-width="4">${GL[i === 7 ? 3 : (i * 5 + 1) % 6 === 3 ? 0 : (i * 5 + 1) % 6]}</g></svg>`, `left:${560 + (i % 5) * 170}px;top:${170 + Math.floor(i / 5) * 170}px;${GLASS};border-radius:22px;width:140px;height:140px;padding:10px`));
  term(S, "term", "This is called the", "mere exposure effect", 640);
  const VT = ["What your BP numbers mean", "Is this chest pain serious?", "Heart health after 40"];
  VT.forEach((v, i) => el(S, "v" + i, `<div class="phone" style="width:240px;height:480px;border-radius:38px"><div class="scr" style="background:#0b1220;color:#fff;border-radius:28px">
    <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#3a5578,#0b1220 70%)"></div>
    <svg width="216" height="456" style="position:absolute;inset:0;filter:blur(${6 - i * 2.6}px)"><circle cx="108" cy="170" r="46" fill="#7fa0c6"/><path d="M28 350 C28 270 188 270 188 350 L188 456 L28 456Z" fill="#6283a8"/></svg>
    <div style="position:absolute;left:14px;right:14px;top:300px;text-align:center;font:700 20px/1.25 'Plus Jakarta Sans';text-shadow:0 2px 8px #000">${v}</div>
    <div style="position:absolute;left:14px;right:14px;bottom:24px;height:5px;border-radius:3px;background:#2fb3d9"></div></div></div>`, `left:${420 + i * 380}px;top:150px`));
  el(S, "know", `<div class="serif" style="font-size:56px;font-style:italic;color:#ffe4c2;text-shadow:0 0 30px rgba(255,190,110,.6)">“I feel I already know her.”</div>`, "left:0;right:0;top:680px;text-align:center");
  el(S, "camp", `<div class="lab" style="color:#ffcf96">One big campaign</div>`, "left:330px;top:250px;width:300px;text-align:center");
  el(S, "reg", `<div class="lab">Showing up regularly · useful information · many months</div>`, "left:0;right:0;top:170px;text-align:center");
  const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  el(S, "mons", MON.map((m, i) => `<div style="position:absolute;left:${i * 100}px;width:100px;text-align:center;font:600 20px 'Plus Jakarta Sans';color:#a9c6d8">${m}</div>`).join(""), "left:760px;top:760px;width:1200px");
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const ca = S.c("one big campaign"), sr = S.c("it comes from showing"), ch = a * ss(ca - .3, ca + .4, t);
    if (ch > 0) { c.globalCompositeOperation = "lighter";
      const sp = eo((t - ca) / .6), decay = ss(ca + .8, sr + .2, t), h = 420 * sp * (1 - .8 * decay); c.fillStyle = `rgba(${AMB},${.55 * ch})`; c.fillRect(440, 730 - h, 70, h);
      const n = Math.floor(cl((t - sr) / 4.5) * 12.999); for (let i = 0; i < 12; i++) { const on = ss(sr + i * .37, sr + i * .37 + .4, t); if (!on) continue; const bh = (40 + i * 22) * eo(on);
        const g = c.createLinearGradient(0, 730 - bh, 0, 730); g.addColorStop(0, `rgba(190,240,255,${.9 * ch})`); g.addColorStop(1, `rgba(47,179,217,${.6 * ch})`); c.fillStyle = g; c.fillRect(780 + i * 100, 730 - bh, 60, bh); }
      c.strokeStyle = `rgba(${CY},${.35 * ch})`; c.lineWidth = 2; c.beginPath(); c.moveTo(380, 732); c.lineTo(1960, 732); c.stroke();
      if (n > 0) { c.strokeStyle = `rgba(255,230,190,${.8 * ch})`; c.lineWidth = 4; c.beginPath(); for (let i = 0; i <= n; i++) { const x = 810 + i * 100, y = 700 - Math.pow(i / 12, 1.3) * 420; i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
      c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.c("people prefer"), me = S.c("this is called"), pa = S.c("a patient who"), th3 = S.c("three"), gOut = 1 - ss(th3 - .5, th3 + .2, t);
    G.forEach((g, i) => { const flash = i === 7 ? 1 : (Math.floor((t - st) * 7 + i * 3) % 9 === 0 && t < me ? .9 : 0);
      const fav = i === 7 ? ss(me - .2, me + .6, t) : 0; set(g, a * gOut * ss(st + i * .04, st + .5 + i * .04, t) * (i === 7 ? 1 : 1 - .6 * ss(me, me + .6, t)),
        `scale(${1 + .18 * fav})`, { boxShadow: `0 0 ${60 * fav}px rgba(255,190,110,${.7 * fav})`, borderColor: fav ? `rgba(255,200,130,${.5 + .5 * fav})` : "rgba(160,220,250,.35)", filter: flash && i !== 7 ? "brightness(1.6)" : "none" }); });
    runTerm(S, "term", me, th3 - .1, t);
    const ca = S.c("one big campaign"), kn = S.c("walks into"), sf = S.c("that familiarity");
    VT.forEach((v, i) => { const a0 = S.c(["three", "short videos", "cardiologist"][i]); set(S.el["v" + i], a * win(t, a0 - .2, ca - .2, .6, .6), `${rise(t, a0, .9, 40)} scale(${1 + .04 * win(t, kn, ca, .6, .6)})`); });
    set(S.el.know, a * win(t, kn + .4, ca - .2, .6, .6), rise(t, kn + .4));
    set(S.el.camp, a * win(t, ca, S.sec.end + .8, .5, .6)); set(S.el.reg, a * ss(S.c("it comes from showing"), S.c("it comes from showing") + .6, t)); set(S.el.mons, a * ss(S.c("it comes from showing"), S.c("it comes from showing") + .6, t));
    runStmts(S, t); };
  stmts(S, [["Patients trust the doctor who *feels familiar.*", "people prefer"], ["Familiarity comes from *showing up regularly.*", "it doesn't come"]]);
  SCENES.push(S);
})();

// ================= 4 · Warmth and competence =================
(() => {
  const S = mkScene("s4"); const GX = [560, 1360], GY = 470, R = 210;
  el(S, "lw", `<div class="serif" style="font-size:64px;color:#ffe0bb">Warmth</div><div class="serif" style="font-size:34px;font-style:italic;color:#ffe9d2;margin-top:6px">Does this person care about me?</div>`, `left:${GX[0] - 300}px;width:600px;top:${GY + 60}px;text-align:center`);
  el(S, "lc", `<div class="serif" style="font-size:64px;color:#d9f5ff">Competence</div><div class="serif" style="font-size:34px;font-style:italic;color:#e2f6ff;margin-top:6px">Can they do the job?</div>`, `left:${GX[1] - 300}px;width:600px;top:${GY + 60}px;text-align:center`);
  el(S, "first", `<div style="${PILL};border-color:rgba(255,200,130,.6);color:#ffe0bb">Judged first</div>`, `left:${GX[0] - 110}px;top:${GY - 300}px`);
  ["Degrees", "Fellowships", "Equipment"].forEach((q, i) => el(S, "ch" + i, `<div style="${PILL}">${q}</div>`, `left:${GX[1] - 120}px;top:800px`));
  el(S, "vid", `<div style="${GLASS};width:300px;padding:22px 26px;display:flex;align-items:center;gap:16px">${ic("play", 54, "#ffc27a")}<div style="font:600 22px 'Plus Jakarta Sans'">A calm explainer video</div></div>`, `left:${GX[0] - 520}px;top:760px`);
  el(S, "rep", `<div style="${GLASS};width:420px;padding:22px 26px;font:500 22px/1.35 'Plus Jakarta Sans'"><div style="color:#ffcf96;font-weight:700;margin-bottom:6px">Reply to a worried patient</div>“That sounds worrying. Let's look at it properly today.”</div>`, `left:${GX[0] + 80}px;top:740px`);
  el(S, "half", `<div class="lab" style="color:#ffcf96">Only half the question answered</div>`, "left:0;right:0;top:120px;text-align:center");
  const lev = t => { const w0 = S.c("warmth"), c0 = S.c("full of competence"), vd = S.c("a short video"), bo = S.c("shows both");
    return [.12 + .1 * ss(w0, w0 + 1, t) + .6 * ss(vd, S.c("shows warmth") + .2, t) + .12 * ss(bo, bo + .8, t), .3 + .55 * ss(c0, c0 + 2.6, t) + .1 * ss(bo, bo + .8, t)]; };
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const L = lev(t), tw = S.c("two things"), A = ss(S.sec.start + .2, S.sec.start + 1.2, t) * a, bo = S.c("shows both"), both = ss(bo, bo + 1, t);
    [0, 1].forEach(i => { const x = GX[i], col = i ? CY : AMB, on = ss(S.c(i ? "and competence" : "warmth") - .2, S.c(i ? "and competence" : "warmth") + .5, t);
      c.lineCap = "round"; c.lineWidth = 22; c.strokeStyle = `rgba(255,255,255,${.08 * A})`; c.beginPath(); c.arc(x, GY, R, Math.PI * .8, Math.PI * 2.2); c.stroke();
      c.globalCompositeOperation = "lighter"; c.strokeStyle = `rgba(${col},${(.4 + .5 * on) * A})`; c.shadowColor = `rgba(${col},.9)`; c.shadowBlur = 30 * (on + both);
      c.beginPath(); c.arc(x, GY, R, Math.PI * .8, Math.PI * (.8 + 1.4 * L[i] * (.3 + .7 * A))); c.stroke(); c.shadowBlur = 0;
      const ang = Math.PI * (.8 + 1.4 * L[i]); glowDot(c, x + R * Math.cos(ang), GY + R * Math.sin(ang), 8, A * (.5 + .5 * on), col);
      c.font = "700 54px 'Plus Jakarta Sans'"; c.textAlign = "center"; c.fillStyle = `rgba(255,255,255,${.85 * A})`; c.fillText(Math.round(L[i] * 100) + "%", x, GY + 18); c.globalCompositeOperation = "source-over"; });
    if (both > 0) { c.globalCompositeOperation = "lighter"; const g = c.createRadialGradient(960, GY, 0, 960, GY, 700); g.addColorStop(0, `rgba(255,230,190,${.18 * both * a})`); g.addColorStop(1, "rgba(255,230,190,0)"); c.fillStyle = g; c.fillRect(0, 0, W, H); c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const w0 = S.c("warmth"), c0 = S.c("and competence"), wf = S.c("we judge warmth"), fc = S.c("full of competence"), mt = S.c("that matters"), vd = S.c("a short video"), rp = S.c("or a reply");
    set(S.el.lw, a * ss(w0 - .2, w0 + .5, t), rise(t, w0)); set(S.el.lc, a * ss(c0 - .2, c0 + .5, t), rise(t, c0)); set(S.el.first, a * win(t, wf, fc, .4, .6), `scale(${.8 + .2 * eo((t - wf) / .5)})`);
    [S.c("degrees"), S.c("fellowships"), S.c("equipment")].forEach((d, i) => { const p = io((t - d) / 1.1); set(S.el["ch" + i], a * (1 - ss(d + .9, d + 1.3, t)) * ss(d - .1, d + .2, t), `translate(${(i - 1) * 260 * (1 - p)}px,${-260 * p}px) scale(${1 - .5 * p})`); });
    set(S.el.half, a * win(t, mt, vd, .5, .5));
    const fly = (e, s) => { const p = io((t - s - 1.4) / 1); set(e, a * ss(s - .2, s + .4, t) * (1 - ss(s + 2.2, s + 2.5, t)), `${rise(t, s)} translate(${(GX[0] - 300 - e.offsetLeft) * p * .6}px,${-280 * p}px) scale(${1 - .5 * p})`); };
    fly(S.el.vid, vd); fly(S.el.rep, rp); runStmts(S, t); };
  stmts(S, [["Patients ask two questions: does this doctor *care*, and is this doctor *capable?*", "research on first"], ["Your degrees answer *only the second question.*", "most doctors'"]]);
  SCENES.push(S);
})();

// ================= 5 · Halo effect =================
(() => {
  const S = mkScene("s5"); const CX = 1180, CYY = 475, HR = 92, HEX = [[0, 0]];
  for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; HEX.push([Math.cos(a) * HR * 1.75, Math.sin(a) * HR * 1.75]); }
  for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6 + (k % 2 ? 0 : 0), r = k % 2 ? HR * 3.03 : HR * 3.5; HEX.push([Math.cos(a + Math.PI / 6) * r, Math.sin(a + Math.PI / 6) * r]); }
  const LB = ["Medical skill", "Reception", "Messages", "Website", "Waiting room", "Reviews", "Follow-up"];
  LB.forEach((l, i) => el(S, "h" + i, `<div style="font:${i ? "600 21px" : "700 24px"} 'Plus Jakarta Sans';color:#e8f7ff;text-align:center;width:150px">${l}</div>`, `left:${CX + HEX[i][0] - 75}px;top:${CYY + HEX[i][1] - 14}px`));
  term(S, "term", "This is the", "halo effect", 0, "left:110px;top:400px;text-align:left");
  const BAD = [["handset", "A rude phone call", 1, [-520, -40]], ["chat", "Unanswered message  ✓✓", 2, [520, -120]], ["web", "Website · © 2021", 3, [520, 150]]];
  BAD.forEach(([k, s, h, o], i) => el(S, "b" + i, `<div style="${GLASS};padding:18px 26px;display:flex;align-items:center;gap:16px;border-color:rgba(255,190,120,.55)">${ic(k, 46, "#ffc27a")}<div style="font:600 24px 'Plus Jakarta Sans';color:#ffe4c2;white-space:nowrap">${s}</div></div>`, `left:${CX + o[0] - 190}px;top:${CYY + o[1] - 40}px`));
  el(S, "q", `<div class="serif" style="font-size:120px;color:#ffc27a;text-shadow:0 0 40px rgba(255,170,80,.7)">?</div>`, `left:${CX - 30}px;top:${CYY - 230}px`);
  el(S, "merge", `<div style="display:flex;gap:40px;justify-content:center"><div class="serif cA" style="font-size:58px">The clinic</div><div class="serif cB" style="font-size:58px">The doctor</div></div>`, "left:0;right:0;top:815px;text-align:center");
  const hexP = (c, x, y, r) => { c.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 6 + k * Math.PI / 3; k ? c.lineTo(x + r * Math.cos(a), y + r * Math.sin(a)) : c.moveTo(x + r * Math.cos(a), y + r * Math.sin(a)); } c.closePath(); };
  const CR = Array.from({ length: 7 }, () => Array.from({ length: 5 }, () => [rs() * 6.28, .3 + rs() * .7]));
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const like = S.c("when we like"), rev = S.c("the reverse"), ev = S.c("every detail");
    const halo = ss(like + .6, like + 2, t) * (1 - ss(rev, rev + .8, t)) + ss(ev, ev + 1, t), crackT = [S.c("a rude"), S.c("an unanswered"), S.c("a website")], dq = S.c("makes patients quietly");
    HEX.forEach(([dx, dy], i) => { const x = CX + dx, y = CYY + dy, on = a * ss(like - .5 + i * .03, like + .1 + i * .03, t), r = HR * (i < 7 ? .98 : .6);
      const cr = i >= 1 && i <= 3 ? ss(crackT[i - 1], crackT[i - 1] + .5, t) : i === 0 ? ss(dq, dq + 1.2, t) : 0, fix = ss(ev, ev + 1, t), bad = cr * (1 - fix);
      hexP(c, x, y, r); c.fillStyle = `rgba(${bad ? "255,170,100" : "150,220,255"},${(.06 + .08 * halo) * on})`; c.fill(); c.lineWidth = 2.5; c.strokeStyle = `rgba(${bad > .3 ? AMB : CY},${(.35 + .4 * halo) * on})`; c.stroke();
      if (bad > 0) { c.strokeStyle = `rgba(255,190,120,${.9 * bad * on})`; c.lineWidth = 2.5; CR[i % 7].forEach(([ang, len]) => { c.beginPath(); c.moveTo(x, y); let px = x, py = y; for (let s = 1; s <= 4; s++) { px += Math.cos(ang + Math.sin(s * 3 + i) * .5) * r * len * .25 * bad; py += Math.sin(ang + Math.sin(s * 3 + i) * .5) * r * len * .25 * bad; c.lineTo(px, py); } c.stroke(); }); } });
    if (halo > 0) { c.globalCompositeOperation = "lighter"; c.strokeStyle = `rgba(255,236,200,${.5 * halo * a})`; c.lineWidth = 6; c.shadowColor = "rgba(255,220,160,.9)"; c.shadowBlur = 40; c.beginPath(); c.ellipse(CX, CYY - 412, 250, 30, 0, 0, 6.283); c.stroke(); c.shadowBlur = 0; c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const like = S.c("when we like"), th = S.c("this is the halo"), dq = S.c("makes patients quietly"), ps = S.c("patients don't separate"), ev = S.c("every detail");
    LB.forEach((l, i) => set(S.el["h" + i], a * ss(like - .3 + i * .05, like + .3 + i * .05, t) * (1 - .5 * ss(ps, ps + .6, t) * (1 - ss(ev, ev + .8, t)))));
    runTerm(S, "term", th, S.c("a rude") + .2, t);
    [S.c("a rude"), S.c("an unanswered"), S.c("a website")].forEach((b, i) => set(S.el["b" + i], a * win(t, b - .1, ps, .5, .6), `${rise(t, b, .7, 20)}`));
    set(S.el.q, a * win(t, dq + .4, ps, .5, .6), `translateY(${Math.sin(t * 1.4) * 6}px)`);
    const m = io((t - ps - .6) / 1.2); set(S.el.merge, a * win(t, ps - .2, ev + .2, .5, .6)); S.el.merge.querySelector(".cA").style.transform = `translateX(${170 * m}px)`; S.el.merge.querySelector(".cB").style.transform = `translateX(${-170 * m}px)`;
    S.el.merge.querySelector(".cA").style.opacity = 1 - .5 * m; runStmts(S, t); };
  stmts(S, [["One poor detail *can* make patients *doubt your medical skill.*", "when we like"], ["Every detail is *part of your brand.*", "patients don't separate"]]);
  SCENES.push(S);
})();

// ================= 6 · Curse of knowledge =================
(() => {
  const S = mkScene("s6");
  const CLOUD = ["Etiology", "Prognosis", "Differential", "Comorbidity", "Idiopathic", "Bilateral", "Benign", "Contraindicated", "Otosclerosis", "Septoplasty", "Tympanogram", "Sinusitis", "Polyp", "Audiometry", "Eustachian", "Rhinitis", "Adenoids", "Vertigo", "Tinnitus", "Cholesteatoma", "Endoscopy", "Biopsy", "Stenosis", "Acute", "Chronic"];
  const CP = CLOUD.map((w, i) => [1180 + (rs() - .5) * 760, 290 + rs() * 430, .6 + rs() * .5]);
  CLOUD.forEach((w, i) => el(S, "w" + i, `<div class="serif" style="font-size:${Math.round(30 * CP[i][2])}px;color:#bfeeff;white-space:nowrap">${w}</div>`, `left:${CP[i][0]}px;top:${CP[i][1]}px`));
  const J = [["Idiopathic", "No known cause"], ["Bilateral", "On both sides"], ["Benign", "Not cancer"], ["Contraindicated", "Not safe for you"]];
  J.forEach(([j, p], i) => el(S, "j" + i, `<div class="serif jw" style="font-size:52px;color:#fff;white-space:nowrap;position:absolute">${j}</div><div class="serif pw" style="font-size:52px;font-style:italic;color:#ffe9cf;white-space:nowrap;position:absolute">${p}</div>`, `left:${900}px;top:${230 + i * 120}px`));
  term(S, "term", "Psychologists call this", "the curse of knowledge", 90);
  el(S, "post", `<div class="phone" style="width:280px;height:560px"><div class="scr"><div style="padding:22px 20px"><div style="font:700 15px 'Plus Jakarta Sans';color:#2fb3d9">YOUR CLINIC · POST</div>
    <div class="serif" style="font-size:36px;line-height:1.08;margin-top:12px">Snoring, in plain words</div><div style="font:500 16px/1.5 'Plus Jakarta Sans';color:#3d4e64;margin-top:14px">What it means, when it's harmless, and when to see a doctor.</div>
    <div style="margin-top:18px;height:150px;border-radius:14px;background:linear-gradient(135deg,#cfe9f5,#86c6e2)"></div></div></div></div>`, "left:1390px;top:170px");
  const HM = { x: 120, y: 260, s: .62 };
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const tm = S.c("terms that feel"), sm = S.c("simple explanations"), lost = ss(tm + 1, tm + 2.2, t) * (1 - ss(sm + .5, sm + 1.5, t));
    drawHead(c, t, 1, { x: 0, y: 0 }, (t - S.sec.start + .2) / .9, a * (.9 - .55 * lost), HM.x, HM.y, HM.s, 2);
    if (lost > 0) { c.globalCompositeOperation = "lighter"; for (let k = 0; k < 14; k++) { const x = HM.x + 200 + 120 * Math.sin(k * 2.1 + t * .3), y = HM.y + 190 + 90 * Math.cos(k * 1.7 + t * .25), g = c.createRadialGradient(x, y, 0, x, y, 90); g.addColorStop(0, `rgba(150,160,190,${.12 * lost * a})`); g.addColorStop(1, "rgba(150,160,190,0)"); c.fillStyle = g; c.fillRect(x - 90, y - 90, 180, 180); } c.globalCompositeOperation = "source-over"; }
    const re = ss(S.c("how patients recognise"), S.c("how patients recognise") + 1, t); if (re > 0) { c.globalCompositeOperation = "lighter"; const g = c.createRadialGradient(HM.x + 210, HM.y + 200, 0, HM.x + 210, HM.y + 200, 320); g.addColorStop(0, `rgba(255,200,130,${.3 * re * a})`); g.addColorStop(1, "rgba(255,200,130,0)"); c.fillStyle = g; c.fillRect(0, 0, W, H); c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, tm = S.c("terms that feel"), sm = S.c("simple explanations"), ev = S.c("every plain-language"), cu = S.c("psychologists call");
    CLOUD.forEach((w, i) => set(S.el["w" + i], a * ss(st + i * .05, st + .6 + i * .05, t) * (1 - .7 * ss(tm, tm + .8, t)) * (1 - ss(ev - .3, ev + .4, t)), `translateY(${Math.sin(t * .5 + i) * 6}px)`, { textShadow: "0 0 18px rgba(90,200,255,.6)" }));
    runTerm(S, "term", cu, tm - .1, t);
    J.forEach((p, i) => { const e = S.el["j" + i], f = io((t - tm - i * .35) / 1.4), m = ss(sm + .3 + i * .3, sm + 1.1 + i * .3, t);
      set(e, a * ss(tm + i * .3, tm + .4 + i * .3, t) * (1 - ss(ev - .3, ev + .4, t)), `translateX(${-300 * f}px)`);
      e.querySelector(".jw").style.opacity = 1 - m; e.querySelector(".jw").style.filter = `blur(${(f > .9 ? 2 : 0) + 6 * m}px)`; e.querySelector(".pw").style.opacity = m; e.querySelector(".pw").style.filter = `blur(${6 * (1 - m)}px)`; });
    set(S.el.post, a * ss(ev, ev + .7, t), `${rise(t, ev, .9, 40)} rotateY(-14deg)`); runStmts(S, t); };
  stmts(S, [["The more you know, the harder it is *to explain simply.*", "once you know"], ["Patients judge expertise by *how clearly you explain.*", "simple explanations"]]);
  SCENES.push(S);
})();

// ================= 7 · Uncertainty =================
(() => {
  const S = mkScene("s7");
  el(S, "chart", `<div style="${GLASS};width:1100px;height:520px;padding:30px 40px"><div class="lab">Stress</div>
    <div style="position:absolute;left:70px;top:150px;font:600 24px 'Plus Jakarta Sans';color:#ffcf96">Not knowing</div><div style="position:absolute;left:70px;top:370px;font:600 24px 'Plus Jakarta Sans';color:#bfeeff">Bad news you know is coming</div>
    <div style="position:absolute;right:30px;bottom:18px;font:500 17px 'Plus Jakarta Sans';color:#8aa3b8">Based on de Berker et al., Nature Communications, 2016</div></div>`, "left:410px;top:150px");
  const QS = ["What do the tests involve?", "How long is recovery?", "What will it cost?"], QX = [[380, 300], [880, 200], [1340, 330]];
  QS.forEach((q, i) => el(S, "q" + i, `<div style="${GLASS};padding:20px 28px;border-color:rgba(255,190,120,.55);font:600 26px 'Plus Jakarta Sans';color:#ffe4c2;white-space:nowrap"><span style="color:#ffc27a;font:700 34px 'Cast Serif';margin-right:10px">?</span>${q}</div>`, `left:${QX[i][0]}px;top:${QX[i][1]}px`));
  const STEP = ["Tests", "Procedure", "Recovery", "Cost"], SP = [[330, 700], [700, 610], [1080, 520], [1440, 430]];
  STEP.forEach((s, i) => el(S, "s" + i, `<div style="${PILL};font-size:26px">${i + 1} · ${s}</div>`, `left:${SP[i][0] - 70}px;top:${SP[i][1] + 30}px`));
  el(S, "door", `<div style="opacity:.9">${ic("door", 150)}</div>`, "left:1680px;top:230px");
  el(S, "faq", `<div class="phone" style="width:280px;height:560px"><div class="scr"><div style="padding:22px 20px"><div style="font:700 15px 'Plus Jakarta Sans';color:#2fb3d9">YOUR CLINIC</div>
    <div class="serif" style="font-size:36px;margin-top:10px">What to expect</div>${["The tests, step by step", "How long recovery takes", "What it will cost", "What to bring"].map(x => `<div style="margin-top:14px;padding:14px;border-radius:12px;background:#eef3f8;font:600 16px 'Plus Jakarta Sans'">${x} <span style="float:right;color:#2fb3d9">›</span></div>`).join("")}</div></div></div>`, "left:820px;top:160px");
  const FOG = Array.from({ length: 26 }, () => [200 + rs() * 1500, 150 + rs() * 650, 120 + rs() * 160, rs() * 6]);
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const st = S.sec.start, dl = S.c("patients often delay"), ex = S.c("a doctor who explains"), on = S.c("online, you can");
    const ch = a * win(t, st, dl + .3, .6, .6); if (ch > 0) { const p = cl((t - st - .3) / 3); c.globalCompositeOperation = "lighter"; c.lineWidth = 5;
      [[1, AMB, 230], [0, CY, 440]].forEach(([jag, col, base]) => { c.strokeStyle = `rgba(${col},${.9 * ch})`; c.beginPath(); for (let i = 0; i <= 120 * p; i++) { const x = 490 + i * 7.6, y = base + 150 + (jag ? Math.sin(i * .9) * 22 + Math.sin(i * .37) * 30 : Math.sin(i * .08) * 6); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); });
      c.globalCompositeOperation = "source-over"; }
    const pa = a * ss(dl, dl + .8, t) * (1 - ss(on - .2, on + .5, t)); if (pa > 0) { const clr = ss(ex, ex + 3.5, t);
      c.globalCompositeOperation = "lighter"; c.strokeStyle = `rgba(${CY},${.25 * pa})`; c.lineWidth = 40; c.lineCap = "round"; c.beginPath(); c.moveTo(150, 820); SP.forEach(([x, y]) => c.lineTo(x, y)); c.lineTo(1740, 380); c.stroke();
      SP.forEach(([x, y], i) => glowDot(c, x, y, 10, pa * ss(ex + .4 + i * .6, ex + .9 + i * .6, t), CY));
      FOG.forEach(([x, y, r, ph]) => { const fx = x + 30 * Math.sin(t * .2 + ph), g = c.createRadialGradient(fx, y, 0, fx, y, r); g.addColorStop(0, `rgba(160,175,200,${.16 * pa * (1 - clr)})`); g.addColorStop(1, "rgba(160,175,200,0)"); c.fillStyle = g; c.fillRect(fx - r, y - r, r * 2, r * 2); });
      c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, dl = S.c("patients often delay"), ex = S.c("a doctor who explains"), on = S.c("online, you can");
    set(S.el.chart, a * win(t, st, dl + .3, .6, .6), rise(t, st));
    [S.c("what do the tests"), S.c("how long is"), S.c("what will it")].forEach((q, i) => set(S.el["q" + i], a * win(t, q - .1, ex + .8 + i * .6, .5, .6), `${rise(t, q, .7, 20)} translateY(${Math.sin(t + i) * 6}px)`, { filter: `blur(${1.5 * (1 - ss(q, q + .6, t))}px)` }));
    STEP.forEach((s, i) => set(S.el["s" + i], a * ss(ex + .4 + i * .6, ex + .9 + i * .6, t) * (1 - ss(on - .2, on + .5, t)), rise(t, ex + .4 + i * .6, .6, 16)));
    set(S.el.door, a * ss(dl, dl + .8, t) * (1 - ss(on - .2, on + .5, t)), "", { filter: `drop-shadow(0 0 ${10 + 30 * ss(ex + 2, ex + 3.5, t)}px rgba(255,200,130,.8))` });
    set(S.el.faq, a * ss(on, on + .7, t), rise(t, on, .9, 40)); runStmts(S, t); };
  stmts(S, [["*Not knowing* can feel worse than bad news.", "studies show"], ["Explain the process *before they have to ask.*", "a doctor who explains"]]);
  SCENES.push(S);
})();

// ================= 8 · Candour =================
(() => {
  const S = mkScene("s8");
  el(S, "scale", `<svg width="760" height="380" viewBox="0 0 760 380" style="overflow:visible"><g id="s8beam"><path d="M80 120 H680" stroke="#bff0ff" stroke-width="6" stroke-linecap="round"/>
    <path d="M80 120 L30 230 H130Z M680 120 L630 230 H730Z" fill="rgba(150,220,255,.08)" stroke="#bff0ff" stroke-width="4" stroke-linejoin="round"/></g>
    <path d="M380 110 V330 M300 340 H460" stroke="#bff0ff" stroke-width="6" stroke-linecap="round"/><circle cx="380" cy="110" r="12" fill="#bff0ff"/></svg>
    <div style="position:absolute;left:-60px;top:285px;width:260px;text-align:center;font:600 24px 'Plus Jakarta Sans';color:#ffcf96" class="l8a">The adviser's interest</div>
    <div style="position:absolute;left:560px;top:285px;width:260px;text-align:center;font:600 24px 'Plus Jakarta Sans';color:#bfeeff" class="l8b">The patient's interest</div>`, "left:580px;top:170px");
  el(S, "quote", `<div class="serif" style="font-size:72px;line-height:1.15;color:#fff;text-shadow:0 0 40px rgba(90,200,255,.35)">“You don't need surgery yet.<br><i style="color:#ffe9cf">Let's try physiotherapy first.</i>”</div>`, "left:0;right:0;top:300px;text-align:center");
  const FAM = [[960, 760, "Patient"], [640, 590, "Wife"], [1280, 590, "Brother"], [420, 420, "Parents"], [800, 400, "Neighbour"], [1120, 400, "Colleague"], [1500, 420, "Cousin"], [300, 240, "Friend"], [960, 210, "Aunt"], [1620, 240, "Friend"]];
  const LINKS = [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6], [3, 7], [4, 8], [5, 8], [6, 9]];
  FAM.forEach(([x, y, n], i) => el(S, "f" + i, `<div style="font:600 21px 'Plus Jakarta Sans';color:#e8f7ff;width:200px;text-align:center">${n}</div>`, `left:${x - 100}px;top:${y + 26}px`));
  el(S, "vid", `<div class="phone" style="width:270px;height:540px"><div class="scr" style="background:#0b1220;color:#fff"><div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 38%,#2c4a6e,#0b1220 70%)"></div>
    <div style="position:absolute;left:16px;right:16px;top:300px;text-align:center;font:700 22px/1.25 'Plus Jakarta Sans'">When you don't need an MRI</div><div style="position:absolute;left:93px;top:160px">${ic("play", 84, "#ffffff")}</div></div></div>`, "left:1300px;top:170px");
  el(S, "ad", `<div style="${GLASS};width:440px;padding:26px 30px;border-color:rgba(255,255,255,.25)"><div style="font:700 15px 'Plus Jakarta Sans';letter-spacing:.2em;color:#8aa3b8">ADVERTISEMENT</div><div style="font:800 34px 'Plus Jakarta Sans';margin-top:10px;color:#dfe8f0">Book now! Limited offer!</div></div>`, "left:330px;top:330px");
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const rm = S.c("the patient remembers"), tf = S.c("tells their family"), sp = S.c("speaking honestly");
    const fa = a * ss(rm, rm + .6, t) * (1 - ss(sp - .3, sp + .5, t)); if (fa <= 0) return; c.globalCompositeOperation = "lighter";
    LINKS.forEach(([i, j], n) => { const p = ss(tf + n * .18, tf + .5 + n * .18, t); thread(c, FAM[i][0], FAM[i][1], FAM[j][0], FAM[j][1], p, fa, t + n * .3, AMB, 0); });
    FAM.forEach(([x, y], i) => glowDot(c, x, y, i ? 7 : 11, fa * (i ? ss(tf + (i - 1) * .2, tf + .5 + (i - 1) * .2, t) : 1), i ? AMB : CY)); c.globalCompositeOperation = "source-over"; };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, ws = S.c("when a surgeon"), rm = S.c("the patient remembers"), tf = S.c("tells their family"), sp = S.c("speaking honestly"), na = S.c("no advertisement");
    set(S.el.scale, a * win(t, st, ws, .6, .6)); const tilt = 8 * ss(st + .8, st + 2.2, t); document.getElementById("s8beam").setAttribute("transform", `rotate(${tilt} 380 120)`);
    set(S.el.quote, a * win(t, ws + .3, rm + .5, .6, .6), `scale(${1 - .25 * ss(rm, rm + .5, t)})`, { filter: `blur(${(1 - ss(ws + .3, ws + 1, t)) * 8}px)` });
    FAM.forEach((f, i) => set(S.el["f" + i], a * ss(tf + i * .2, tf + .5 + i * .2, t) * (1 - ss(sp - .3, sp + .5, t))));
    set(S.el.vid, a * ss(sp, sp + .7, t), `${rise(t, sp, .9, 40)} rotateY(-12deg)`);
    set(S.el.ad, a * ss(sp + .4, sp + 1, t) * (1 - .85 * ss(na, na + 1, t)), rise(t, sp + .4), { filter: `grayscale(${ss(na, na + 1, t)}) blur(${3 * ss(na, na + 1, t)}px)` }); runStmts(S, t); };
  stmts(S, [["Patients trust the doctor who says, *“You don't need this treatment.”*", "we trust advice"], ["Honest advice is your *strongest brand signal.*", "speaking honestly"]]);
  SCENES.push(S);
})();

// ================= 9 · Peak-end rule =================
(() => {
  const S = mkScene("s9"); const X0 = 260, X1 = 1330, Y0 = 640;
  el(S, "axis", `<div style="position:absolute;left:${X0}px;top:${Y0 + 20}px;width:${X1 - X0}px;display:flex;justify-content:space-between;font:600 19px 'Plus Jakarta Sans';color:#8aa3b8">${[0, 5, 10, 15, 20].map(m => `<span>${m} min</span>`).join("")}</div>
    <div class="lab" style="position:absolute;left:${X0}px;top:${Y0 + 60}px;white-space:nowrap">The visit, minute by minute</div>`, "left:0;top:0");
  el(S, "pk", `<div style="${PILL};border-color:rgba(255,200,130,.7);color:#ffe0bb">The peak</div>`, "left:0;top:0");
  el(S, "en", `<div style="${PILL};border-color:rgba(255,200,130,.7);color:#ffe0bb">The end</div>`, "left:0;top:0");
  term(S, "term", "This is the", "peak-end rule", 80);
  el(S, "src", `<div style="font:500 20px 'Plus Jakarta Sans';color:#a9c6d8">Redelmeier &amp; Kahneman, 1996 · colonoscopy patients</div>`, "left:0;right:0;top:300px;text-align:center");
  el(S, "badend", `<div style="display:flex;gap:18px">${[["bill", "A confusing bill"], ["clock", "A rushed goodbye"]].map(([k, s]) => `<div style="${GLASS};padding:16px 24px;display:flex;align-items:center;gap:14px;border-color:rgba(255,190,120,.55)">${ic(k, 44)}<span style="font:600 23px 'Plus Jakarta Sans';color:#ffe4c2;white-space:nowrap">${s}</span></div>`).join("")}</div>`, "left:900px;top:740px");
  el(S, "plan", `<div style="${GLASS};width:420px;padding:28px 32px"><div class="lab" style="margin-bottom:12px">Plan the ending</div>${["A clear next step", "A chance to ask questions", "A follow-up message"].map((x, i) => `<div class="pl" style="font:600 25px 'Plus Jakarta Sans';margin-top:14px;display:flex;gap:14px;align-items:center"><span style="color:#2fb3d9;font-size:30px">✓</span>${x}</div>`).join("")}</div>`, "left:1440px;top:170px");
  const curve = (u, mode) => { const base = mode === 0 ? .45 + .12 * Math.sin(u * 9) + .08 * Math.sin(u * 23) : .75 + .06 * Math.sin(u * 7);
    const peak = mode === 0 ? .42 * Math.exp(-(((u - .45) / .05) ** 2)) : 0; return base + peak; };
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const st = S.sec.start, ms = S.c("most intense"), hw = S.c("and how it ended"), vi = S.c("a visit can"), pl = S.c("so plan");
    const mode = ss(vi, vi + 1.2, t), draw = cl((t - st - .2) / 3.2), keep = ss(hw + .5, hw + 1.5, t) * (1 - mode);
    const endDip = ss(S.c("a confusing bill"), S.c("a confusing bill") + 1.2, t) * (1 - ss(pl + .6, pl + 2, t)), endUp = ss(pl + .6, pl + 2, t);
    const Y = u => { let v = lerp(curve(u, 0), curve(u, 1), mode); if (u > .82) { const k = (u - .82) / .18; v = lerp(v, lerp(.2, .95, endUp / (endUp + endDip + 1e-6) || 0), (endDip + endUp > 0 ? Math.min(1, endDip + endUp) : 0) * k * k); } return Y0 - v * 380; };
    c.globalCompositeOperation = "lighter"; c.lineWidth = 5; c.strokeStyle = `rgba(${CY},${a * (1 - .7 * keep)})`; c.beginPath();
    for (let i = 0; i <= 200 * draw; i++) { const u = i / 200, x = lerp(X0, X1, u); i ? c.lineTo(x, Y(u)) : c.moveTo(x, Y(u)); } c.stroke();
    c.strokeStyle = `rgba(${CY},${.2 * a})`; c.lineWidth = 2; c.beginPath(); c.moveTo(X0, Y0); c.lineTo(X1, Y0); c.stroke();
    const pkA = a * ss(ms, ms + .5, t) * (1 - mode), enA = a * ss(hw, hw + .5, t); if (pkA > 0) glowDot(c, lerp(X0, X1, .45), Y(.45), 12, pkA, AMB);
    if (enA > 0) glowDot(c, X1, Y(1), 12, enA, endUp > .5 ? CY : AMB); c.globalCompositeOperation = "source-over";
    S.pkXY = [lerp(X0, X1, .45), Y(.45)]; S.enXY = [X1, Y(1)]; };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, ms = S.c("most intense"), hw = S.c("and how it ended"), th = S.c("this is the"), co = S.c("colonoscopy"), vi = S.c("a visit can"), cb = S.c("a confusing bill"), pl = S.c("so plan");
    set(S.el.axis, a * ss(st, st + .6, t)); if (S.pkXY) { S.el.pk.style.left = (S.pkXY[0] - 90) + "px"; S.el.pk.style.top = (S.pkXY[1] - 90) + "px"; S.el.en.style.left = (S.enXY[0] - 70) + "px"; S.el.en.style.top = (S.enXY[1] - 90) + "px"; }
    set(S.el.pk, a * win(t, ms, vi, .5, .5)); set(S.el.en, a * win(t, hw, cb, .5, .5));
    runTerm(S, "term", th, vi - .2, t); set(S.el.src, a * win(t, co - .2, vi - .2, .5, .5));
    set(S.el.badend, a * win(t, cb, pl + 1, .5, .6), rise(t, cb, .7, 16));
    set(S.el.plan, a * ss(pl, pl + .6, t), rise(t, pl)); S.el.plan.querySelectorAll(".pl").forEach((p, i) => { const q = S.c(["a clear next", "a chance to ask", "and a follow-up"][i]); p.style.opacity = ss(q - .1, q + .4, t); p.style.transform = `translateX(${(1 - eo((t - q) / .6)) * -20}px)`; });
    runStmts(S, t); };
  stmts(S, [["Patients remember the hardest moment of a visit, *and how it ended.*", "patients don't remember"], ["Plan *how every visit ends.*", "so plan"]]);
  SCENES.push(S);
})();

// ================= 10 · Intention-action gap =================
(() => {
  const S = mkScene("s10");
  el(S, "intent", `<div style="${GLASS};width:500px;padding:30px 34px"><div class="lab" style="margin-bottom:10px">Leaving the clinic, fully intending to</div>${["Take the medicine", "Get the test done", "Come back in six weeks"].map(x => `<div class="it" style="font:600 27px 'Plus Jakarta Sans';margin-top:16px;display:flex;gap:14px;align-items:center"><span class="tk" style="color:#2fb3d9;font-size:30px">✓</span>${x}</div>`).join("")}</div>`, "left:160px;top:170px");
  el(S, "weeks", `<div style="display:flex;gap:16px">${[1, 2, 3, 4, 5, 6].map(w => `<div class="wk" style="${GLASS};width:150px;height:170px;padding:16px;border-radius:20px"><div style="font:600 18px 'Plus Jakarta Sans';color:#8aa3b8">WEEK</div><div style="font:800 54px 'Plus Jakarta Sans'">${w}</div>${w === 6 ? '<div style="font:700 17px \'Plus Jakarta Sans\';color:#2fb3d9;margin-top:4px">Follow-up</div>' : ""}</div>`).join("")}</div>`, "left:760px;top:200px");
  el(S, "life", ["Work", "Kids", "Traffic", "Travel", "Bills", "A busy week"].map((x, i) => `<div class="lf" style="${PILL};position:absolute;left:${(i % 3) * 330}px;top:${Math.floor(i / 3) * 90}px;border-color:rgba(255,190,120,.5);color:#ffe4c2">${x}</div>`).join(""), "left:820px;top:420px;width:1000px;height:200px");
  term(S, "term", "Researchers call this", "the intention-action gap", 640);
  el(S, "plan", `<div style="${GLASS};width:430px;padding:24px 28px">${ic("doc", 46)}<div style="font:700 22px 'Plus Jakarta Sans';margin-top:8px">Your written plan</div><div style="font:500 19px/1.6 'Plus Jakarta Sans';color:#cfe2ee;margin-top:6px">Medicine twice a day<br>Blood test on 12 Jan<br>Review in six weeks</div></div>`, "left:160px;top:560px");
  el(S, "rem", `<div style="${GLASS};width:520px;padding:20px 24px;display:flex;gap:16px;align-items:center">${ic("bell", 48)}<div><div style="font:700 19px 'Plus Jakarta Sans';color:#9fe9ff">Reminder · Your Clinic</div><div style="font:500 21px 'Plus Jakarta Sans';margin-top:4px">Your review is on Monday at 10 am.</div></div></div>`, "left:1240px;top:470px");
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const pr = S.c("patients remember the doctor"), cc = a * ss(pr, pr + .8, t); if (cc <= 0) return;
    c.globalCompositeOperation = "lighter"; c.strokeStyle = `rgba(${CY},${.8 * cc})`; c.lineWidth = 5; c.shadowColor = "rgba(90,200,255,.9)"; c.shadowBlur = 24; c.beginPath(); const p = cl((t - pr) / 2.2), B = (u, a, b, c2, d) => (1 - u) ** 3 * a + 3 * (1 - u) ** 2 * u * b + 3 * (1 - u) * u * u * c2 + u ** 3 * d;
    for (let i = 0; i <= 60 * p; i++) { const u = i / 60, x = B(u, 660, 900, 1400, 1690), y = B(u, 250, 60, 60, 190); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); c.shadowBlur = 0; c.globalCompositeOperation = "source-over"; };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, md = S.c("many don't"), rc = S.c("researchers call"), dl = S.c("daily life"), cw = S.c("a clear written"), tr = S.c("a timely reminder"), pr = S.c("patients remember the doctor");
    const gr = ss(md, md + .6, t) * (1 - ss(cw + .6, tr + .8, t)), lifeA = ss(dl - .2, dl + .6, t) * (1 - ss(cw, cw + .7, t));
    set(S.el.intent, a * ss(st, st + .6, t)); S.el.intent.querySelectorAll(".it").forEach((e, i) => { const q = S.c(["take the medicine", "get the test", "come back in"][i]); e.style.opacity = ss(q - .1, q + .4, t) * (1 - .55 * gr); e.querySelector(".tk").style.color = gr > .5 ? "#6b7f90" : "#2fb3d9"; });
    set(S.el.weeks, a * ss(st + .5, st + 1.1, t)); S.el.weeks.querySelectorAll(".wk").forEach((e, i) => { e.style.opacity = i === 5 ? 1 - .75 * gr : 1 - .3 * lifeA; e.style.boxShadow = i === 5 && t > tr + .6 ? `0 0 ${40 * ss(tr + .6, tr + 1.4, t)}px rgba(80,200,255,.6)` : ""; });
    set(S.el.life, a * lifeA); S.el.life.querySelectorAll(".lf").forEach((e, i) => { const q = dl + i * .22; e.style.opacity = ss(q, q + .4, t); e.style.transform = `translateY(${(1 - eo((t - q) / .6)) * -60}px) rotate(${(i % 2 ? 3 : -3)}deg)`; });
    runTerm(S, "term", rc, dl + 2.2, t);
    set(S.el.plan, a * ss(cw, cw + .6, t), rise(t, cw)); set(S.el.rem, a * ss(tr, tr + .5, t), `translateX(${(1 - eo((t - tr) / .7)) * 80}px)`); runStmts(S, t); };
  stmts(S, [["Patients agree to follow up. *Many never do.*", "a patient leaves"], ["Care that continues after the visit *builds your brand.*", "a clear written"]]);
  SCENES.push(S);
})();

// ================= 11 · Distinctiveness =================
(() => {
  const S = mkScene("s11"); const N = ["Clinic A", "Clinic B", "Clinic C", "Clinic D", "Clinic E", "Your Clinic"], POS = N.map((_, i) => [470 + (i % 3) * 490, 150 + Math.floor(i / 3) * 330]);
  const page = (n, i) => `<div class="pg" style="width:430px;height:290px;border-radius:16px;overflow:hidden;background:#f5f8fb;color:#14223a;box-shadow:0 30px 70px rgba(0,0,0,.55);position:relative">
    <div class="hd" style="height:44px;background:#2f6fb5;display:flex;align-items:center;padding:0 18px;font:700 17px 'Plus Jakarta Sans';color:#fff"><span class="nm">${n}</span></div>
    <div class="bar" style="position:absolute;left:12px;top:8px;width:200px;height:28px;border-radius:6px;background:#0b1220;transform-origin:0 50%"></div>
    <div style="display:flex;padding:20px 18px;gap:16px"><div class="ph" style="width:170px;height:150px;border-radius:10px;background:linear-gradient(135deg,#b9d4ee,#7ea9d6)"></div>
    <div><div class="hl1" style="font:800 22px/1.2 'Plus Jakarta Sans'">Your health, our priority</div><div class="hl2" style="font:500 15px/1.4 'Plus Jakarta Sans';color:#5b6b80;margin-top:8px">Expert care you can trust.</div>
    <div style="display:inline-block;margin-top:12px;padding:8px 14px;border-radius:999px;background:#2f6fb5;color:#fff;font:600 13px 'Plus Jakarta Sans'">Book now</div></div></div></div>`;
  N.forEach((n, i) => el(S, "p" + i, page(n, i), `left:${POS[i][0] - 215}px;top:${POS[i][1]}px`));
  el(S, "same", ["Stock photos", "The same colours", "The same phrases"].map(x => `<div style="${PILL};display:inline-block;margin:0 10px;border-color:rgba(255,190,120,.5);color:#ffe4c2">${x}</div>`).join(""), "left:0;right:0;top:810px;text-align:center");
  el(S, "chips", ["A consistent look", "A recognisable tone", "A clear point of view"].map(x => `<div class="cp" style="${PILL};margin-bottom:16px">${x}</div>`).join(""), "left:1280px;top:250px");
  el(S, "yours", `<div class="lab" style="color:#ffcf96">Still yours with the name covered</div>`, "left:250px;top:770px;width:700px;text-align:center");
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, ms = S.c("most clinic"), sp = S.c("stock photos"), cv = S.c("cover the name"), ap = S.c("apart"), cl2 = S.c("a consistent look"), iy = S.c("instantly yours"), rc = S.c("that recognition");
    const shuffle = io((t - ap) / 1.2) * (1 - ss(cl2 - .4, cl2 + .2, t)), dist = ss(cl2, cl2 + 1.4, t);
    N.forEach((n, i) => { const e = S.el["p" + i], me = i === 5, perm = [2, 0, 4, 5, 1, 3][i], dx = (POS[perm][0] - POS[i][0]) * shuffle, dy = (POS[perm][1] - POS[i][1]) * shuffle;
      const mx = me ? lerp(0, 600 - POS[5][0], dist) : 0, my = me ? lerp(0, 330 - POS[5][1], dist) : 0;
      set(e, a * ss(ms - .3 + i * .12, ms + .3 + i * .12, t) * (me ? 1 : 1 - .75 * dist), `translate(${dx + mx}px,${dy + my}px) scale(${me ? 1 + .35 * dist : 1 - .1 * dist})`, { zIndex: me ? 5 : 1 });
      e.querySelector(".bar").style.transform = `scaleX(${eo((t - cv - i * .08) / .5)})`;
      if (me) { const hd = e.querySelector(".hd"), ph = e.querySelector(".ph"); hd.style.background = dist > .5 ? "#14223a" : "#2f6fb5"; ph.style.background = dist > .5 ? "radial-gradient(circle at 40% 40%,#ffd9a8,#e9a25c 55%,#14223a)" : "linear-gradient(135deg,#b9d4ee,#7ea9d6)";
        e.querySelector(".hl1").innerHTML = dist > .5 ? '<span style="font:400 26px/1.1 \'Cast Serif\'">Clear answers for ear, nose and throat care.</span>' : "Your health, our priority"; e.querySelector(".hl2").textContent = dist > .5 ? "In plain words, from the doctor who treats you." : "Expert care you can trust.";
        e.querySelector(".pg").style.boxShadow = `0 30px 70px rgba(0,0,0,.55),0 0 ${70 * dist}px rgba(255,190,110,${.5 * dist})`; } });
    set(S.el.same, a * win(t, sp, cv + .3, .5, .6)); set(S.el.chips, a * ss(cl2, cl2 + .6, t));
    S.el.chips.querySelectorAll(".cp").forEach((e, i) => { const q = S.c(["a consistent look", "a recognisable tone", "a clear point"][i]); e.style.opacity = ss(q - .1, q + .4, t); e.style.transform = `translateX(${(1 - eo((t - q) / .6)) * 40}px)`; });
    set(S.el.yours, a * ss(iy, iy + .6, t)); runStmts(S, t); };
  stmts(S, [["Cover your clinic's name. *Would patients still know it's yours?*", "before patients"], ["Be *recognisable*, not just visible.", "a consistent look"]]);
  SCENES.push(S);
})();

// ================= 12 · Consistency =================
(() => {
  const S = mkScene("s12");
  el(S, "lbl", `<div class="lab">Last time · last time · last time · <span style="color:#ffcf96">next time?</span></div>`, "left:0;right:0;top:170px;text-align:center");
  const PL = [["phone", "What you say online"], ["handset", "How your team speaks on the phone"], ["door", "How you treat patients in the consulting room"]];
  PL.forEach(([k, s], i) => el(S, "pl" + i, `<div style="${GLASS};width:440px;height:250px;padding:30px 34px">${ic(k, 60)}<div class="serif" style="font-size:38px;line-height:1.12;margin-top:14px">${s}</div></div>`, `left:${200 + i * 520}px;top:280px`));
  el(S, "prom", `<div class="serif" style="font-size:50px;font-style:italic;color:#ffe9cf;text-shadow:0 0 30px rgba(255,190,110,.5)">The same promise, every time.</div>`, "left:0;right:0;top:620px;text-align:center");
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; const st = S.sec.start, wy = S.c("what you say"), ev = S.c("every consistent"), inc = S.c("and every inconsistent"), tp = S.c("that promise");
    const da = a * ss(st, st + .6, t) * (1 - ss(wy - .3, wy + .4, t)); if (da > 0) { c.globalCompositeOperation = "lighter";
      const n = 5 + Math.floor(cl((t - ev) / 2.4) * 5), y = 470; c.strokeStyle = `rgba(${CY},${.3 * da})`; c.lineWidth = 3; c.beginPath(); c.moveTo(220, y); c.lineTo(1700, y); c.stroke();
      for (let i = 0; i < n; i++) { const x = 240 + i * 120, bad = i === n - 1 && t > inc && t < inc + 2.6; glowDot(c, x, y, 9, da * ss(st + i * .15, st + .4 + i * .15, t), bad ? AMB : CY); }
      const str = ss(ev, ev + 2.4, t) * (1 - .6 * win(t, inc, inc + 2.6, .3, .6)), px = 1640; c.setLineDash([10, 10]); c.strokeStyle = `rgba(255,230,190,${(.4 + .6 * str) * da})`; c.lineWidth = 3 + 6 * str;
      c.beginPath(); c.arc(px, y, 34 + 8 * Math.sin(t * 2), 0, 6.283); c.stroke(); c.setLineDash([]); glowDot(c, px, y, 8 + 6 * str, da * (.4 + .6 * str), AMB); c.globalCompositeOperation = "source-over"; }
    const pa = a * ss(wy, wy + .6, t); if (pa > 0) { c.globalCompositeOperation = "lighter"; const p = cl((t - S.c("should all keep")) / 1.8); c.strokeStyle = `rgba(255,220,170,${.85 * pa})`; c.lineWidth = 4; c.shadowColor = "rgba(255,200,130,.9)"; c.shadowBlur = 20;
      if (p > 0) { c.beginPath(); c.moveTo(160, 560); c.lineTo(lerp(160, 1760, p), 560); c.stroke(); } c.shadowBlur = 0;
      const kp = ss(tp, tp + 1.5, t); for (let i = 0; i < 4; i++) { const h = (40 + i * 34) * eo((t - tp - i * .25) / .7) * kp; c.fillStyle = `rgba(${["207,232,240", "134,205,227", "73,189,223", "34,169,211"][i]},${.9 * pa})`; c.fillRect(900 + i * 34, 860 - h - 40, 22, h); }
      c.globalCompositeOperation = "source-over"; } };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return;
    const st = S.sec.start, wy = S.c("what you say"), sk = S.c("should all keep"), tp = S.c("that promise");
    set(S.el.lbl, a * win(t, S.c("the patient expects"), wy, .5, .5));
    PL.forEach((p, i) => { const q = S.c(["what you say", "how your team", "how you treat"][i]); set(S.el["pl" + i], a * ss(q - .1, q + .5, t), rise(t, q, .8, 30)); });
    set(S.el.prom, a * win(t, sk + .4, tp + .2, .6, .5)); runStmts(S, t); };
  stmts(S, [["Patients trust the doctor *they can predict.*", "trust is really"], ["A brand is *a promise kept every time.*", "what you say"]]);
  SCENES.push(S);
})();

// ================= Close =================
(() => {
  const S = mkScene("close");
  el(S, "two", `<div class="serif" style="font-size:58px;line-height:1.5"><div class="r1">Your skill <span style="color:#a9c6d8">is what you give patients.</span></div><div class="r2">Your brand <span style="color:#ffe9cf;font-style:italic">is what they remember.</span></div></div>`, "left:130px;top:330px;white-space:nowrap");
  const BR = HEAD.filter(p => p.brain); const L12 = Array.from({ length: 12 }, (_, i) => BR[Math.floor(i * BR.length / 12 + 7) % BR.length]);
  S.a = t => ss(S.sec.start - 1.2, S.sec.start, t) * (1 - ss(S.sec.end + .6, S.sec.end + 1.6, t));
  S.canvas = (t, c) => { const a = S.a(t); if (!a) return; drawHead(c, t, 1, { x: 0, y: 0 }, (t - S.sec.start + 1.4) / .9, a, 0, 0, 1, 1);
    c.globalCompositeOperation = "lighter"; L12.forEach((p, i) => glowDot(c, hx(p), hy(p), 6, a * ss(S.sec.start - .4 + i * .12, S.sec.start + i * .12, t), i % 3 ? CY : AMB)); c.globalCompositeOperation = "source-over"; };
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return; set(S.el.two, a);
    S.el.two.querySelector(".r1").style.opacity = ss(S.c("your skill"), S.c("your skill") + .6, t); S.el.two.querySelector(".r2").style.opacity = ss(S.c("your brand"), S.c("your brand") + .6, t); runStmts(S, t); };
  stmts(S, [["Your brand is built in *your patients' minds.*", "and today"], ["*Long before the first visit.*", "long before"]]);
  SCENES.push(S);
})();

// ================= CTA end card =================
(() => {
  const S = mkScene("cta");
  el(S, "logo", `<div style="display:flex;align-items:flex-end;font:800 140px/1 'Plus Jakarta Sans';letter-spacing:-3px;justify-content:center"><span style="color:#fff">Pro</span>&#8202;<span style="color:#2fb3d9">met</span><span class="bars" style="display:inline-flex;align-items:flex-end;gap:8px;margin:0 11px 15px 9px">
    ${[[28, "#cfe8f0"], [54, "#86cde3"], [80, "#49bddf"], [108, "#22a9d3"]].map(([h, c]) => `<i style="display:block;width:19px;height:${h}px;border-radius:5px;background:${c};transform-origin:50% 100%"></i>`).join("")}</span><span style="color:#2fb3d9">rix</span></div>`, "left:0;right:0;top:250px");
  el(S, "line", `<div class="serif" style="font-size:66px">See your brand <i style="color:#9fe9ff">the way patients see it.</i></div>`, "left:0;right:0;top:500px;text-align:center");
  el(S, "btn", `<div style="display:inline-block;padding:30px 64px;border-radius:999px;background:#fff;color:#0b1a33;font:800 40px 'Plus Jakarta Sans';box-shadow:0 0 60px rgba(120,220,255,.45)">Book a free brand check <span style="color:#2fb3d9">· prometrix.ai</span></div>`, "left:0;right:0;top:700px;text-align:center");
  S.a = t => ss(S.sec.start - .3, S.sec.start + .5, t);
  S.dom = t => { const a = S.a(t); S.root.style.display = a > 0 ? "" : "none"; if (!a) return; const st = S.sec.start;
    set(S.el.logo, a, `scale(${.94 + .06 * eo((t - st) / 1.4)})`, { filter: `drop-shadow(0 0 ${30 * ss(st + .6, st + 1.8, t)}px rgba(47,179,217,.55))` });
    S.el.logo.querySelectorAll(".bars i").forEach((b, i) => b.style.transform = `scaleY(${eo((t - st - .1 - i * .15) / .5)})`);
    set(S.el.line, ss(S.c("how patients see") - .2, S.c("how patients see") + .6, t), rise(t, S.c("how patients see"))); const bt = S.c("book a free");
    set(S.el.btn, ss(bt - .2, bt + .5, t), `scale(${.9 + .1 * eo((t - bt) / .7) + .015 * Math.sin(t * 3) * ss(bt + 1, bt + 2, t)})`); };
  SCENES.push(S);
})();
