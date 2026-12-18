(prompt) => {
  const all = [...document.querySelectorAll('body *')].filter(e => !['SCRIPT','STYLE','TEXTAREA'].includes(e.tagName));
  const cands = all.filter(e => e.innerText && e.innerText.trim() === prompt);
  if (!cands.length) return null;
  let n = cands[0];
  while (n.parentElement && n.parentElement.innerText.trim() === prompt) n = n.parentElement;
  let cur = n;
  while (cur.parentElement) {
    const sibs = [...cur.parentElement.children];
    const nxt = sibs.slice(sibs.indexOf(cur) + 1).find(s => s.innerText && s.innerText.trim().length > 20);
    if (nxt) { window.__msg = nxt; return true; }
    cur = cur.parentElement;
  }
  return null;
}
