/* The Gist: The Art of War: body of the film (S05-S21), act cards and end card.
   Data-driven shots: painted plate + camera move + effects + overlays, ink transitions, kinetic text timed to the narrator. */
(function () {
  const nOpen = TX.length;
  const more = ['road', 'council', 'granary', 'siege', 'surrender', 'mirror', 'fortress', 'guqin', 'river', 'wind', 'forest', 'fire', 'mountain', 'scroll', 'spears', 'envoy', 'pass', 'campfire', 'gorge', 'palace', 'messengers', 'oracle', 'excavation', 'dawn', 'general'];
  const READY2 = Promise.all(more.map(n => new Promise(r => { const i = new Image(); i.onload = r; i.onerror = r; i.src = `../plates/${n}.png`; IMG[n] = i; })));
  window.READY = Promise.all([window.READY, READY2]);
  const S = window.SCN;
  const w = (sc, re, n = 0) => { const m = S[sc].words.filter(x => new RegExp(re, 'i').test(x.w.replace(/[^\w']/g, ''))); return m[n] ? m[n].s : S[sc].start; };
  const we = (sc, re, n = 0) => { const m = S[sc].words.filter(x => new RegExp(re, 'i').test(x.w.replace(/[^\w']/g, ''))); return m[n] ? m[n].e : S[sc].end; };

  /* ---------- quote card (lower third, serif, with reference) ---------- */
  function Q(html, a, b, ref, o = {}) { T(`&ldquo;${html}&rdquo;`, a, b, { y: o.y ?? 830, fs: o.fs ?? 50, it: 1, wr: o.wr ?? 1.6 }); if (ref) T(ref, a + .5, b, { y: (o.y ?? 830) + (o.fs ?? 50) * (o.lines ?? 1) * 1.2 + 26, fs: 20, fw: 600, ls: '.28em', ff: 'Inter,sans-serif', col: '#c9a35c', wr: .8 }); }
  const BIG = (html, a, b, o = {}) => T(html, a, b, Object.assign({ y: 420, fs: 120, fw: 700, kind: 'stamp', wr: .45, ls: '.04em' }, o));
  const LAB = (html, a, b, o = {}) => T(html, a, b, Object.assign({ fs: 24, fw: 600, ls: '.3em', ff: 'Inter,sans-serif', col: '#e8d7b0', wr: .5 }, o));

  /* ---------- shots ---------- */
  const SH = [];   // {k, a, cam:[cx,cy,z,cx2,cy2,z2], fx:{}, tr, draw}
  const shot = (k, a, cam, fx = {}, draw = null, tr = 'ink') => SH.push({ k, a, cam, fx, draw, tr });
  const ACTS = [];   // {a, num, name, ch}
  const act = (sc, num, name, ch) => ACTS.push({ a: S[sc].start - 2.5, b: S[sc].start - .1, num, name, ch });

  /* ACT I */
  act('S05', 'ACT I', 'Before the Battle', 'CHAPTERS I &ndash; III');
  shot('road', S.S05.start - .1, [.5, .6, 1.25, .5, .45, 1.05], { mist: 1, dust: .5 });
  BIG('A book about war&hellip;', w('S05', '^book') - .2, w('S05', '^Sun') - .2, { y: 360, fs: 96 });
  T('that keeps telling you <span style="color:#e0472f">not to fight.</span>', w('S05', '^keeps') - .1, w('S05', '^Sun') - .2, { y: 500, fs: 72, it: 1, wr: 1.0 });
  Q('It is a matter of life and death,<br>a road either to safety or to ruin.', w('S05', '^matter') - .3, w('S05', '^So$') - .1, 'CHAPTER I &middot; LAYING PLANS', { lines: 2 });
  LAB('SAFETY', w('S05', '^safety'), S.S05.end, { x: 420, w: 300, y: 300, al: 'center' }); LAB('RUIN', w('S05', '^ruin'), S.S05.end, { x: 1240, w: 300, y: 300, al: 'center', col: '#e0472f' });
  T('&hellip;he wants you to <b>count.</b>', w('S05', '^he$', 0) + 0, S.S05.end + .4, { y: 880, fs: 64, it: 1 });

  shot('council', S.S06.start - .2, [.5, .45, 1.05, .5, .42, 1.25], { lamp: [.3, .35], mist: .4, dark: .15 }, factors);
  const F5 = [['The Moral Law', '^Moral'], ['Heaven', '^Heaven'], ['Earth', '^Earth'], ['The Commander', '^Commander'], ['Method', '^Method']];
  F5.forEach(([n, re], i) => T(`<span style="color:#c9a35c;font-size:.55em;letter-spacing:.2em">0${i + 1}</span><br>${n}`, w('S06', re) - .1, w('S06', '^Score') + .2, { x: 90 + i * 352, w: 330, al: 'center', y: 120, fs: 46, fw: 700, kind: 'rise', wr: .4 }));
  const sub5 = ['do your people believe?', 'weather, timing, seasons', 'the ground itself', 'wise, brave, strict', 'supplies, structure, discipline'];
  sub5.forEach((s, i) => T(s, w('S06', F5[i][1]) + .5, w('S06', '^Score') + .2, { x: 90 + i * 352, w: 330, al: 'center', y: 245, fs: 26, it: 1, col: '#e8d7b0', wr: .6 }));
  BIG('Count before you fight.', w('S06', '^Score'), w('S06', '^general') - .3, { y: 860, fs: 70, kind: 'wipe' });
  Q('The general who wins a battle makes many calculations<br>in his temple ere the battle is fought.', w('S06', '^general') - .3, S.S06.end + .5, 'CHAPTER I &middot; LAYING PLANS', { lines: 2 });
  function factors(ctx, t) { /* the scale tips toward one side as the factors land */
    const tip = eio(P(t, w('S06', '^Score'), w('S06', '^moves') + .5)); const cx = W / 2, cy = 640;
    for (let i = 0; i < 5; i++) { const a = w('S06', F5[i][1]), p = eo(P(t, a, a + .6)); if (p <= 0) continue; const side = i % 2 ? 1 : -1, x = cx + side * (260 + 10 * i) - (tip * 30 * side), y = lerp(200, cy - 40 + (side < 0 ? tip * 70 : -tip * 70), p);
      glow(ctx, x, y, 90, i === 2 || i === 4 ? '120,170,255' : '255,120,60', .45 * p); ctx.save(); ctx.globalAlpha = p; ctx.fillStyle = '#e8d7b0'; ctx.beginPath(); ctx.arc(x, y, 10, 0, 6.28); ctx.fill(); ctx.restore(); } }

  shot('granary', S.S07.start - .2, [.5, .55, 1.08, .5, .62, 1.2], { dust: 1.2, lamp: [.62, .08], dark: .1 }, dayCounter);
  function dayCounter(ctx, t) { const d = Math.floor(1 + Math.pow(P(t, S.S07.start, S.S07.end), 1.6) * 1094); ctx.save(); ctx.font = "700 54px 'Cormorant Garamond'"; ctx.fillStyle = '#e8d7b0'; ctx.textAlign = 'right'; ctx.fillText(`Day ${d}`, W - 90, 120);
    ctx.font = "600 18px Inter"; ctx.fillStyle = '#c9a35c'; ctx.fillText('THE WAR GOES ON', W - 92, 152); ctx.restore(); }
  Q('There is no instance of a country having benefited<br>from prolonged warfare.', w('S07', '^There') - .2, S.S07.end + .5, 'CHAPTER II &middot; WAGING WAR', { lines: 2 });

  shot('siege', S.S08.start - .2, [.5, .5, 1.15, .5, .52, 1.05], { mist: .8, embers: .6 });
  BIG('WITHOUT FIGHTING', w('S08', '^without') - .1, w('S08', '^He$') - .1, { y: 330, fs: 132, col: '#f3e6c8' });
  Q('Supreme excellence consists in breaking<br>the enemy&rsquo;s resistance without fighting.', w('S08', '^To$') - .2, w('S08', '^He$') - .1, 'CHAPTER III &middot; ATTACK BY STRATAGEM', { lines: 2 });
  const RUNGS = [['Ruin their plan', '^ruin', '#f3e6c8'], ['Break their alliances', '^break', '#e8d7b0'], ['Beat their army', '^beat', '#d9a07a'], ['Attack a walled city', '^attack', '#e0472f']];
  RUNGS.forEach(([n, re, c], i) => T(`<span style="font-family:Inter;font-size:.4em;letter-spacing:.25em;color:#c9a35c">${['BEST', 'NEXT', 'THEN', 'WORST'][i]}</span>&nbsp;&nbsp;${n}`, w('S08', re) - .1, w('S08', '^real') - .2, { x: 160, w: 1200, y: 300 + i * 120, fs: 64, fw: 700, col: c, kind: 'rise', wr: .4 }));
  shot('surrender', w('S08', '^real') - .4, [.5, .5, 1.2, .5, .5, 1.04], { mist: 1, dust: .6 });
  T('Their rivals gave up<br>before it ever came to a fight.', w('S08', '^real') + .3, S.S08.end + .6, { y: 800, fs: 60, it: 1, wr: 1.2 });

  /* ACT II */
  act('S09', 'ACT II', 'Shaping the Battle', 'CHAPTERS III &ndash; VI');
  shot('mirror', S.S09.start - .1, [.55, .45, 1.05, .6, .42, 1.3], { lamp: [.15, .4], dark: .1 });
  Q('If you know the enemy and know yourself, you need not fear<br>the result of a hundred battles.', w('S09', '^If$') - .2, w('S09', '^But') - .1, 'CHAPTER III &middot; ATTACK BY STRATAGEM', { lines: 2 });
  const OUT3 = [['Know both', 'win every time', '^If$', '#f3e6c8'], ['Know only yourself', 'win one, lose one', '^only', '#d9a07a'], ['Know neither', 'lose every battle', '^neither', '#e0472f']];
  OUT3.forEach(([a1, b1, re, c], i) => T(`${a1}<br><span style="font-size:.55em;font-style:italic;font-weight:500">${b1}</span>`, i ? w('S09', re) - .1 : w('S09', '^But'), w('S09', '^Most') - .1, { x: 160 + i * 560, w: 520, al: 'center', y: 760, fs: 54, fw: 700, col: c, kind: 'rise', wr: .4 }));
  BIG('Almost nobody<br>studies themselves.', w('S09', '^Almost') - .1, S.S09.end + .6, { y: 330, fs: 92, kind: 'wipe' });

  shot('fortress', S.S10.start - .1, [.5, .4, 1.08, .55, .5, 1.25], { mist: 1, dust: .4 }, crack);
  Q('The victorious strategist only seeks battle after the victory has been won,<br>whereas he who is destined to defeat first fights and afterwards looks for victory.', w('S10', '^victorious') - .5, w('S10', '^loser') - .2, 'CHAPTER IV &middot; TACTICAL DISPOSITIONS', { lines: 2, fs: 42 });
  BIG('Win first.<br><span style="color:#e0472f">Then fight.</span>', w('S10', '^loser') - .1, S.S10.end + .6, { y: 300, fs: 110 });
  function crack(ctx, t) { const p = eo(P(t, w('S10', '^sooner'), w('S10', '^mistake') + .6)); if (p > 0) glow(ctx, 760, 760, 300 * p, '255,70,30', .7 * p); }

  shot('map', S.S11.start - .1, [.5, .5, 1.1, .5, .5, 1.18], { dark: .35, mist: .4 }, flank);
  LAB('DIRECT', w('S11', '^direct'), w('S11', '^surprises') , { x: 640, w: 300, y: 610, al: 'center', col: '#8fb4ff' }); LAB('INDIRECT', w('S11', '^indirect'), w('S11', '^surprises'), { x: 1180, w: 300, y: 300, al: 'center', col: '#e0472f' });
  function flank(ctx, t) { const e = [1000, 470]; ctx.save(); ctx.fillStyle = 'rgba(15,10,6,.85)'; ctx.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * 6.283, r = 70 * (1 + .15 * Math.sin(a * 5 + 1)); ctx.lineTo(e[0] + Math.cos(a) * r * 1.6, e[1] + Math.sin(a) * r * .8); } ctx.fill(); ctx.strokeStyle = '#c9a35c'; ctx.lineWidth = 3; ctx.setLineDash([8, 6]); ctx.stroke(); ctx.restore();
    arrow(ctx, [[560, 760], [760, 640], [900, 520]], eio(P(t, w('S11', '^direct'), w('S11', '^direct') + 1.2)), '#6f9cff');
    arrow(ctx, [[560, 760], [700, 900], [1300, 820], [1400, 560], [1110, 440]], eio(P(t, w('S11', '^indirect'), w('S11', '^indirect') + 1.6)), '#e0472f'); }
  shot('guqin', w('S11', '^surprises') - .3, [.5, .55, 1.05, .45, .6, 1.2], { lamp: [.2, .4], mist: .5 }, notes);
  Q('There are not more than five musical notes, yet the combinations<br>of these five give rise to more melodies than can ever be heard.', w('S11', '^not$') - .5, S.S11.end + .6, 'CHAPTER V &middot; ENERGY', { lines: 2, fs: 44 });
  function notes(ctx, t) { const a0 = w('S11', '^five'), p = P(t, a0, S.S11.end + .5); for (let i = 0; i < 5; i++) { const pi = eo(P(t, a0 + i * .25, a0 + i * .25 + .5)); glow(ctx, 520 + i * 220, 330, 70, '255,200,120', .6 * pi); }
    ctx.save(); ctx.strokeStyle = 'rgba(255,210,140,.5)'; ctx.lineWidth = 2; const n = Math.floor(p * 40); for (let j = 0; j < n; j++) { ctx.beginPath(); for (let x = 0; x <= 60; x++) { const u = x / 60, X = 520 + (j % 5) * 220 + Math.cos(u * 6.28 * (1 + j % 3) + j) * 220 * u, Y = 330 + Math.sin(u * 6.28 * (1 + j % 4) + j) * 160 * u; x ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); } ctx.globalAlpha = .25; ctx.stroke(); } ctx.restore(); }

  shot('river', S.S12.start - .1, [.45, .55, 1.15, .55, .5, 1.03], { mist: 1.4 });
  Q('In war, the way is to avoid what is strong<br>and to strike at what is weak.', w('S12', '^In$') - .3, w('S12', '^And') - .2, 'CHAPTER VI &middot; WEAK POINTS AND STRONG', { lines: 2 });
  Q('Just as water retains no constant shape,<br>so in warfare there are no constant conditions.', w('S12', '^just') - .2, S.S12.end + .6, 'CHAPTER VI &middot; WEAK POINTS AND STRONG', { lines: 2 });
  BIG('Be like water.', S.S12.start + .3, w('S12', '^In$') - .4, { y: 380, fs: 120, kind: 'wipe' });

  /* ACT III */
  act('S13', 'ACT III', 'On the Move', 'CHAPTERS VII &ndash; IX');
  shot('wind', S.S13.start - .1, [.5, .5, 1.1, .6, .5, 1.25], { dust: 1.4, mist: .8 }, null);
  shot('forest', w('S13', '^compactness') - .2, [.5, .5, 1.05, .5, .5, 1.12], { mist: 1.2 }, null, 'cut');
  shot('fire', w('S13', '^raiding') - .2, [.5, .5, 1.12, .5, .45, 1.2], { embers: 2.2 }, null, 'cut');
  shot('mountain', w('S13', '^immovability') - .2, [.5, .5, 1.0, .5, .5, 1.06], { mist: 1 }, null, 'cut');
  shot('army', w('S13', '^Two') - .3, [.5, .5, 1.2, .5, .55, 1.08], { dust: 1, dark: .25 }, banner);
  [['WIND', '^rapidity'], ['FOREST', '^compactness'], ['FIRE', '^raiding'], ['MOUNTAIN', '^immovability']].forEach(([n, re], i, arr) => BIG(n, w('S13', re) - .1, i < 3 ? w('S13', arr[i + 1][1]) - .25 : w('S13', '^Two') - .35, { y: 380, fs: 170, ls: '.2em' }));
  LAB('CHAPTER VII &middot; MAN&OElig;UVERING', w('S13', '^rapidity'), w('S13', '^Two') - .35, { y: 980 });
  T('Takeda Shingen &middot; 16th-century Japan', w('S13', '^Takeda') - .1, S.S13.end + .5, { y: 880, fs: 48, it: 1 });
  function banner(ctx, t) { const p = ebk(clamp(P(t, w('S13', '^four', 1) - .4, w('S13', '^four', 1) + .4))); if (p <= 0) return; ctx.save(); ctx.translate(1560, 560); ctx.scale(p, p); ctx.rotate(Math.sin(t * 2) * .02);
    ctx.fillStyle = '#b3261e'; ctx.fillRect(-70, -280, 140, 520); ctx.strokeStyle = '#2a1a10'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-80, -300); ctx.lineTo(-80, 320); ctx.stroke();
    ctx.fillStyle = '#f3e6c8'; ctx.font = "700 96px 'Noto Serif SC'"; ctx.textAlign = 'center'; ['風', '林', '火', '山'].forEach((c, i) => ctx.fillText(c, 0, -180 + i * 120)); ctx.restore(); }

  shot('scroll', S.S14.start - .1, [.5, .5, 1.05, .45, .5, 1.2], { lamp: [.85, .3], dark: .25 }, strike);
  Q('There are roads which must not be followed&hellip;<br>commands of the sovereign which must not be obeyed.', w('S14', '^There') - .2, w('S14', '^Rigid') - .1, 'CHAPTER VIII &middot; VARIATION OF TACTICS', { lines: 2 });
  function strike(ctx, t) { const p = eio(P(t, w('S14', '^obeyed'), w('S14', '^obeyed') + .7)); if (p <= 0 || t > w('S14', '^Rigid') - .15) return; ctx.save(); ctx.strokeStyle = '#d8331f'; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.globalAlpha = .9;
    ctx.beginPath(); ctx.moveTo(560, 470); ctx.lineTo(560 + 800 * p, 455); ctx.stroke(); ctx.restore(); }
  T('Rigid plans lose.', w('S14', '^Rigid') - .1, w('S14', '^Recklessness') - .3, { y: 400, fs: 100, fw: 700, kind: 'stamp', wr: .4 });
  LAB('FIVE FAULTS THAT DESTROY A COMMANDER', w('S14', '^five') - .1, S.S14.end + .5, { y: 160 });
  [['Recklessness', '^Recklessness'], ['Cowardice', '^cowardice'], ['A hasty temper', '^hasty'], ['Delicate honour', '^delicate'], ['Caring too much', '^caring']].forEach(([n, re], i) =>
    T(n, w('S14', re) - .1, S.S14.end + .5, { x: 140 + (i % 3) * 560, w: 520, al: 'center', y: i < 3 ? 300 : 460, fs: 64, fw: 700, kind: 'rise', wr: .35, col: i === 2 ? '#e0472f' : '#f3e6c8' }));

  shot('spears', S.S15.start - .1, [.5, .5, 1.05, .5, .5, 1.2], { dust: .8 }, spyglass);
  Q('When the soldiers stand leaning on their spears,<br>they are faint from want of food.', w('S15', '^When') - .2, w('S15', '^this') - .3, 'CHAPTER IX &middot; THE ARMY ON THE MARCH', { lines: 2 });
  function spyglass(ctx, t) { const p = eo(P(t, S.S15.start, S.S15.start + 1)); ctx.save(); ctx.fillStyle = `rgba(0,0,0,${.5 * p})`; ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(W / 2, 470, lerp(1400, 430, p), 0, 6.28, true); ctx.fill(); ctx.restore(); }
  shot('envoy', w('S15', '^this') - .3, [.5, .5, 1.05, .55, .45, 1.2], { mist: .6 });
  Q('Humble words and increased preparations are signs<br>that the enemy is about to advance.', w('S15', '^Humble') - .2, w('S15', '^When', 1) - .2, 'CHAPTER IX &middot; THE ARMY ON THE MARCH', { lines: 2 });
  T('When a rival gets very polite&hellip;<br><b>pay attention.</b>', w('S15', '^When', 1) - .1, S.S15.end + .6, { y: 800, fs: 60, it: 1, wr: 1.0 });

  /* ACT IV */
  act('S16', 'ACT IV', 'The Ground and the People', 'CHAPTERS X &ndash; XI');
  shot('pass', S.S16.start - .1, [.5, .5, 1.25, .5, .5, 1.05], { mist: 1.2 });
  [['Narrow passes', '^narrow', 260], ['High ground', '^high', 330], ['Open plains', '^open', 400]].forEach(([n, re, y]) => LAB(n.toUpperCase(), w('S16', re), w('S16', '^but') - .1, { x: 120, w: 600, y }));
  shot('campfire', w('S16', '^Regard') - .5, [.5, .55, 1.05, .5, .5, 1.18], { embers: 1.3 });
  Q('Regard your soldiers as your children, and they will follow you<br>into the deepest valleys.', w('S16', '^Regard') - .2, S.S16.end + .5, 'CHAPTER X &middot; TERRAIN', { lines: 2 });

  shot('gorge', S.S17.start - .1, [.5, .5, 1.25, .5, .55, 1.05], { dust: 1.6, embers: 1.2 });
  BIG('Rapidity is the essence of war.', w('S17', '^Rapidity') - .1, w('S17', '^Sometimes') - .1, { y: 400, fs: 92, kind: 'wipe' });
  LAB('CHAPTER XI &middot; THE NINE SITUATIONS', w('S17', '^Rapidity'), S.S17.end, { y: 980 });
  Q('Throw your soldiers into positions whence there is no escape,<br>and they will prefer death to flight.', w('S17', '^Throw') - .2, w('S17', '^With') - .1, null, { lines: 2 });
  T('No way back.', w('S17', '^With') - .1, S.S17.end + .6, { y: 420, fs: 120, fw: 700, kind: 'stamp', wr: .4 });

  /* ACT V */
  act('S18', 'ACT V', 'The Last Weapons', 'CHAPTERS XII &ndash; XIII');
  shot('palace', S.S18.start - .1, [.5, .45, 1.2, .5, .5, 1.04], { embers: 2.0 });
  Q('No ruler should put troops into the field<br>merely to gratify his own spleen.', w('S18', '^No$') - .2, w('S18', '^Anger') - .2, 'CHAPTER XII &middot; THE ATTACK BY FIRE', { lines: 2 });
  Q('A kingdom that has once been destroyed<br>can never come again into being.', w('S18', '^Anger') - .2, w('S18', '^Your') - .2, 'CHAPTER XII &middot; THE ATTACK BY FIRE', { lines: 2 });
  BIG('Your mood passes.<br><span style="color:#e0472f">The damage doesn&rsquo;t.</span>', w('S18', '^Your') - .1, S.S18.end + .6, { y: 330, fs: 96 });

  shot('oracle', S.S19.start - .1, [.5, .5, 1.05, .5, .5, 1.18], { lamp: [.5, .2], dark: .2 });
  BIG('Spies.', w('S19', '^Spies') - .1, w('S19', '^Because') + .6, { y: 400, fs: 150 });
  Q('This foreknowledge cannot be elicited from spirits&hellip;', w('S19', '^This') - .2, w('S19', '^Knowledge') - .2, 'CHAPTER XIII &middot; THE USE OF SPIES');
  shot('messengers', w('S19', '^Knowledge') - .4, [.5, .5, 1.15, .5, .55, 1.04], { mist: .8 }, lanterns);
  Q('Knowledge of the enemy&rsquo;s dispositions<br>can only be obtained from other men.', w('S19', '^Knowledge') - .2, S.S19.end + .6, 'CHAPTER XIII &middot; THE USE OF SPIES', { lines: 2 });
  function lanterns(ctx, t) { const fl = .7 + .3 * Math.sin(t * 9); glow(ctx, 960, 560, 260, '255,170,80', .35 * fl); }

  /* CLOSE */
  shot('excavation', S.S20.start - .6, [.45, .55, 1.05, .5, .55, 1.22], { dust: 1.6, lamp: [.3, .3] });
  T('1972 &middot; Yinqueshan, China', S.S20.start + .2, S.S20.end, { y: 120, fs: 46, it: 1 });
  T('The ideas outlived every empire that used them.', w('S20', '^The$', 0) - .1, S.S20.end + .5, { y: 860, fs: 58, it: 1, wr: 1.2 });

  shot('dawn', S.S21.start - .2, [.5, .45, 1.2, .5, .5, 1.04], { mist: 1, embers: .4 }, seals7);
  const L7 = [['Count before you act', '^Count'], ['Control what others see', '^Control'], ['Win without fighting', '^Win$'], ['Know them, know yourself', '^Know$'], ['Be unbeatable, then wait', '^Make'], ['Move like water', '^Move'], ['Never fight in anger', '^never', 0]];
  L7.forEach(([n, re, k], i) => T(`<span style="color:#e0472f;font-family:Inter;font-weight:700;font-size:.5em">${['一', '二', '三', '四', '五', '六', '七'][i]}</span>&nbsp; ${n}`, w('S21', re, k ?? 0) - .1, w('S21', '^Sun') - .2, { x: 180, w: 1200, y: 150 + i * 92, fs: 56, fw: 700, kind: 'rise', wr: .35 }));
  Q('The King is only fond of words,<br>and cannot translate them into deeds.', w('S21', '^Sun') - .1, w('S21', '^You$') - .2, 'SIMA QIAN &middot; RECORDS OF THE GRAND HISTORIAN', { lines: 2 });
  BIG('You know the words now.', w('S21', '^You$') - .1, w('S21', '^What') - .1, { y: 430, fs: 100 });
  BIG('What will you <span style="color:#e0472f">do</span> with them?', w('S21', '^What') - .1, S.S21.end + 1.2, { y: 430, fs: 100 });
  function seals7(ctx, t) { }

  /* END CARD */
  const tEC = S.S21.end + 1.2;
  T('THE GIST', tEC + .2, TOTAL, { y: 380, fs: 150, fw: 700, ls: '.3em', kind: 'stamp', wr: .5 });
  T('One book. One video. The whole idea.', tEC + .8, TOTAL, { y: 580, fs: 46, it: 1 });
  LAB('SUBSCRIBE FOR THE NEXT BOOK', tEC + 1.4, TOTAL, { y: 720, col: '#e0472f' });

  /* act card texts */
  ACTS.forEach(A => { LAB(A.num, A.a + .2, A.b, { y: 380, fs: 28, col: '#e0472f' }); T(A.name, A.a + .35, A.b, { y: 430, fs: 110, fw: 700, kind: 'stamp', wr: .5 }); LAB(A.ch, A.a + .8, A.b, { y: 600, col: '#c9a35c' }); });

  /* ---------- drawing ---------- */
  function drawShot(ctx, s, t) { const nx = SH[SH.indexOf(s) + 1], end = nx ? nx.a + 1 : TOTAL, p = eio(P(t, s.a, end)), c = s.cam, img = IMG[s.k];
    if (img && img.width) plate(ctx, img, lerp(c[0], c[3], p), lerp(c[1], c[4], p), lerp(c[2], c[5], p)); else { ctx.fillStyle = '#111'; ctx.fillRect(0, 0, W, H); }
    const f = s.fx; if (f.lamp) { const fl = .75 + .25 * Math.sin(t * 13) * Math.sin(t * 7.3); glow(ctx, f.lamp[0] * W, f.lamp[1] * H, 480, '255,170,80', .2 * fl); }
    if (f.mist) mist(ctx, t, f.mist); if (f.dust) dust(ctx, t, f.dust); if (f.embers) embers(ctx, t, f.embers);
    if (f.dark) { ctx.fillStyle = `rgba(0,0,0,${f.dark})`; ctx.fillRect(0, 0, W, H); }
    if (s.draw) s.draw(ctx, t);
    const gr = ctx.createLinearGradient(0, H * .55, 0, H); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.62)'); ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H);
    const gt = ctx.createLinearGradient(0, 0, 0, H * .35); gt.addColorStop(0, 'rgba(0,0,0,.45)'); gt.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gt; ctx.fillRect(0, 0, W, H);
    vignette(ctx, .65); }
  function arrow(ctx, pts, p, col) { if (p <= 0) return; const seg = []; for (let i = 0; i < pts.length - 1; i++) for (let u = 0; u < 1; u += .05) seg.push([lerp(pts[i][0], pts[i + 1][0], u), lerp(pts[i][1], pts[i + 1][1], u)]); seg.push(pts[pts.length - 1]);
    const n = Math.max(2, Math.floor(seg.length * p)); ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 14; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.shadowColor = col; ctx.shadowBlur = 20; ctx.beginPath(); seg.slice(0, n).forEach((q, i) => i ? ctx.lineTo(...q) : ctx.moveTo(...q)); ctx.stroke();
    const a = seg[n - 1], b = seg[n - 2], ang = Math.atan2(a[1] - b[1], a[0] - b[0]); ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(a[0] + Math.cos(ang) * 30, a[1] + Math.sin(ang) * 30); ctx.lineTo(a[0] + Math.cos(ang + 2.4) * 26, a[1] + Math.sin(ang + 2.4) * 26); ctx.lineTo(a[0] + Math.cos(ang - 2.4) * 26, a[1] + Math.sin(ang - 2.4) * 26); ctx.fill(); ctx.restore(); }
  function actCard(ctx, t, A) { ctx.fillStyle = '#0b0907'; ctx.fillRect(0, 0, W, H); plate(ctx, IMG.map, .5, .5, 1.3 + .05 * P(t, A.a, A.b)); ctx.fillStyle = 'rgba(8,6,4,.82)'; ctx.fillRect(0, 0, W, H);
    const p = eo(P(t, A.a + .3, A.a + 1.1)); ctx.save(); ctx.strokeStyle = '#b3261e'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(W / 2 - 260 * p, 570); ctx.lineTo(W / 2 + 260 * p, 570); ctx.stroke(); ctx.restore(); embers(ctx, t, .5); vignette(ctx, .8); }
  function endCard(ctx, t) { ctx.fillStyle = '#0b0907'; ctx.fillRect(0, 0, W, H); plate(ctx, IMG.dawn && IMG.dawn.width ? IMG.dawn : IMG.valley, .5, .5, 1.25); ctx.fillStyle = 'rgba(8,6,4,.78)'; ctx.fillRect(0, 0, W, H); embers(ctx, t, .8); vignette(ctx, .8);
    const p = ebk(clamp(P(t, tEC + .2, tEC + .8))); if (p > 0) { ctx.save(); ctx.translate(W / 2, 250); ctx.scale(p * .7, p * .7); ctx.fillStyle = '#b3261e'; ctx.fillRect(-60, -60, 120, 120); ctx.fillStyle = '#f3e6c8'; ctx.font = "700 76px 'Noto Serif SC'"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('要', 0, 4); ctx.restore(); } }

  const T0 = S.S05.start - 2.5, ORIG = window.render;
  function bodyFrame(t) {
    g.clearRect(0, 0, W, H);
    const A = ACTS.find(a => t >= a.a && t < a.b + .05);
    if (t >= tEC) { endCard(g, t); }
    else if (A && t < A.b) { actCard(g, t, A); }
    else {
      let i = SH.length - 1; while (i > 0 && SH[i].a > t) i--; const s = SH[i], prev = SH[i - 1];
      const fromAct = ACTS.find(a => Math.abs(a.b - s.a) < .4);
      if (prev && !fromAct && t < s.a + .9 && s.tr === 'ink') inkTrans(t, s.a, .9, c => drawShot(c, prev, t), c => drawShot(c, s, t), W * (.3 + .4 * ((i * 37) % 10) / 10), H * .5);
      else if (fromAct && t < s.a + .7) inkTrans(t, s.a - .1, .8, c => actCard(c, t, fromAct), c => drawShot(c, s, t), W / 2, H / 2);
      else { drawShot(g, s, t); if (s.tr === 'cut') { const fl = 1 - P(t, s.a, s.a + .18); if (fl > 0) { g.fillStyle = `rgba(255,240,220,${.35 * fl})`; g.fillRect(0, 0, W, H); } } }
    }
    grainFx(g, t, .08);
    const fo = P(t, TOTAL - 1.6, TOTAL - .2); if (fo > 0) { g.fillStyle = `rgba(0,0,0,${fo})`; g.fillRect(0, 0, W, H); }
  }
  window.render = t => {
    if (t < T0) { ORIG(t); return; }
    bodyFrame(t); updText(t); for (let i = 0; i < nOpen; i++) TX[i].d.style.opacity = 0; document.getElementById('texts').style.opacity = 1 - P(t, TOTAL - 1.6, TOTAL - .2);
  };
  window.CUES.total = TOTAL; window.CUES.shots = SH.map(x => [x.k, x.a, x.tr]); window.CUES.acts = ACTS.map(a => [a.a, a.b]); window.CUES.T0 = T0; window.CUES.tEC = tEC;
  window.CUES.scn = Object.fromEntries(Object.entries(S).map(([k, v]) => [k, [v.start, v.end]]));
})();
