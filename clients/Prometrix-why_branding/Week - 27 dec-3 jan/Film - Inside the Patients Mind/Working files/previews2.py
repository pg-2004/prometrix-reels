"""Download free library preview clips for the round-2 shortlist (no generation, ₹0). python previews2.py"""
import json
from pathlib import Path
import httpx
D = json.loads(Path("out/voice_search2.json").read_text(encoding="utf-8"))
OUT = Path("../Voice options round 2 (commanding, 29 Dec)"); OUT.mkdir(exist_ok=True)
PICK = [("Titan (American, deep, bold, powerful)", "dtSEyYGNJqjrtBArPCVZ"),
        ("Marcus (American, powerful motivational)", "F3hPNAbHQ6mTZdjfgZdb"),
        ("Motivational Coach - Leader (American)", "84Fal4DSXWfp7nJ8emqQ"),
        ("Andy (American, relentless, assertive)", "CbRiJXXYVxEnJjySwh4y"),
        ("Abbott (American, expressive authority)", "AtEtJxZcH8TRn1nNhXol"),
        ("James (American, husky, bold)", "EkK5I93UQWFDigLMpZcX"),
        ("Dexter (British, dynamic, bold)", "oTQK6KgOJHp8UGGZjwUu"),
        ("Viraj (Indian, energetic, confident)", "bajNon13EdhNMndG3z05"),
        ("Vikrant (Indian, motivational speaker)", "y6Ao4Y93UrnTbmzdVlFc"),
        ("Aaditya (Indian, deep, commanding TV)", "LQbs67CHbe7cOBfXGskQ"),
        ("Shrey (Indian, deep hook-style)", "Dey7SsJGQxe5rLi7TlDb"),
        ("Ramesh P (Indian, naturally authoritative)", "7LIHJn2g4SPvZIQniujs"),
        ("Dev (motivational, energetic)", "68EKZe6kcAlKYsDOq7Oa"),
        ("Alexander (American, high-energy authority)", "dYcHQ0F5ki90WgfHiRL8")]
with httpx.Client(timeout=60, follow_redirects=True) as h:
    for i, (name, vid) in enumerate(PICK, 1):
        u = D[vid]["preview_url"]; p = OUT / f"{i:02d} {name} - library preview.mp3"
        p.write_bytes(h.get(u).content); print(p.name, p.stat().st_size // 1024, "KB")
(OUT / "ids.json").write_text(json.dumps({n: v for n, v in PICK}, indent=1), encoding="utf-8")
