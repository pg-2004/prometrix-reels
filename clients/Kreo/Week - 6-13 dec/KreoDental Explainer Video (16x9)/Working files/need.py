"""For each unanswered API path printed by cap.py (stdin), show the frontend line that calls it and its return type."""
import re, sys
from pathlib import Path
SRC = Path("C:/Users/Admin/Desktop/Kreo/KreoDental-agent/frontend/src/services/api")
lines = []
for f in SRC.glob("*.ts"):
    if f.name.endswith(".test.ts"): continue
    for i, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"api(Get|Post|Patch|Put|Upload|Request|Delete)\w*<|api(Get|Post|Patch|Upload|Request)\(", l): lines.append((f.name, i, l.strip()))
seen = set()
for row in sys.stdin:
    p = row.split()
    if len(p) < 3 or p[0] != "404": continue
    path = p[2].split("?")[0]
    key = re.sub(r"[0-9a-f-]{36}|P-\d+|\d{4}-\d\d-\d\d", "X", path)
    if key in seen: continue
    seen.add(key)
    segs = [s for s in key.split("/") if s and s != "X"]
    hits = [l for l in lines if all(s in l[2] for s in segs[-2:])]
    print(f"## {p[1]} {path}"); [print("   ", f"{h[0]}:{h[1]}", h[2][:150]) for h in hits[:3]]
