"""Blur every phone number and email address on a page just before a screenshot, then remove the blur again.
Non-destructive: it never edits the app's DOM text (React keeps working). It measures each match with a Range and lays a
frosted-glass box (backdrop-filter blur + light tint) over it, appended to <body> outside the app root, so pixels under it are
unreadable at any zoom. Input / textarea values are covered as a whole box.
Why: YouTube removed the KreoDental explainer (17 Dec 2026, "Harassment and cyberbullying: non-public personal information")
because app screens showed full patient phone numbers next to names, even though the data is fictional.

Use in a Playwright (sync) capture script:
    from privacy_mask import snap
    snap(page, "cap/name.png")        # instead of page.screenshot(path=...)
Returns the number of boxes laid (log it; 0 on a screen that should have numbers means the mask missed)."""

# 9 or more digits in a row (spaces / hyphens allowed between them, optional leading +) or an email address
PATTERN = r"\+?\d(?:[\s-]?\d){8,}|[\w.+-]+@[\w-]+(?:\.[\w-]+)+"

MASK_JS = r"""(() => {
  const RX = new RegExp(%PATTERN%, 'g');
  document.querySelectorAll('.kh-mask').forEach(e => e.remove());
  let n = 0;
  // The app shows itself at 90% (html { zoom: .9 }): getBoundingClientRect() is in screen px, but a style value is in
  // page px, which the zoom scales. Divide by it, or every box lands 10% off (found 18 Dec 2026).
  const Z = parseFloat(getComputedStyle(document.documentElement).zoom) || 1;
  const box = (r, pad) => {
    if (r.width < 2 || r.height < 2) return;
    const d = document.createElement('div'); d.className = 'kh-mask';
    d.style.cssText = `position:fixed;left:${(r.left - pad) / Z}px;top:${(r.top - pad) / Z}px;width:${(r.width + 2 * pad) / Z}px;height:${(r.height + 2 * pad) / Z}px;` +
      'backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);background:rgba(205,210,222,.6);border-radius:5px;z-index:2147483647;pointer-events:none';
    document.body.appendChild(d); n++;
  };
  // Skip only text that is really not on screen: hidden, or clipped away by a scrolling / overflow:hidden ancestor.
  // Text sitting under a modal's dim backdrop IS still on screen (the backdrop blur is light, digits stay guessable), so mask it.
  const visible = (el, r) => {
    if (r.right < 0 || r.bottom < 0 || r.left > innerWidth || r.top > innerHeight) return false;
    for (let a = el; a && a !== document.documentElement; a = a.parentElement) {
      const cs = getComputedStyle(a);
      if (cs.display === 'none' || cs.visibility === 'hidden' || cs.opacity === '0') return false;
      if (a !== el && /(hidden|auto|scroll|clip)/.test(cs.overflowX + cs.overflowY)) {
        const c = a.getBoundingClientRect();
        if (r.bottom <= c.top + 1 || r.top >= c.bottom - 1 || r.right <= c.left + 1 || r.left >= c.right - 1) return false;
      }
    }
    // Hidden under an OPAQUE panel (a modal's white card): nothing to protect there, and a box would land on the panel's own
    // text. Under a translucent backdrop (the dim behind a modal): still visible, so mask it.
    const px = Math.min(Math.max(r.left + r.width / 2, 0), innerWidth - 1), py = Math.min(Math.max(r.top + r.height / 2, 0), innerHeight - 1);
    const top = document.elementFromPoint(px, py);
    if (top && !el.contains(top) && !top.contains(el)) {
      for (let a = top; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
        const m = getComputedStyle(a).backgroundColor.match(/rgba?\(([^)]+)\)/);
        if (m) { const p = m[1].split(',').map(Number); if ((p.length < 4 ? 1 : p[3]) >= 0.98) return false; }
      }
    }
    return true;
  };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let node;
  while ((node = tw.nextNode())) {
    const p = node.parentElement; if (!p || /^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.tagName)) continue;
    RX.lastIndex = 0; let m;
    while ((m = RX.exec(node.nodeValue))) {
      const rg = document.createRange(); rg.setStart(node, m.index); rg.setEnd(node, m.index + m[0].length);
      for (const r of rg.getClientRects()) if (visible(p, r)) box(r, 3);
    }
  }
  for (const el of document.querySelectorAll('input,textarea')) {
    RX.lastIndex = 0; if (RX.test(el.value || '')) { const r = el.getBoundingClientRect(); if (visible(el, r)) box(r, -1); }
  }
  return n;
})()""".replace("%PATTERN%", repr(PATTERN))

UNMASK_JS = "document.querySelectorAll('.kh-mask').forEach(e => e.remove())"


def snap(page, path):
    n = page.evaluate(MASK_JS)
    page.wait_for_timeout(80)
    page.screenshot(path=str(path))
    page.evaluate(UNMASK_JS)
    print(f"MASKED {n} box(es) -> {path}", flush=True)
    return n
