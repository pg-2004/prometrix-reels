"""Which C1 targets of a locality must NOT get that locality's clip: the ones ChatGPT's recorded answer names.
Reads the doctor sheet from the owner's machine (never copied into git; phone numbers are not printed) and the
recorded answer. Writes 'Who must NOT get this template.md' (send #, clinic only) into the reel folder.
  python exclusions.py "<Locality>" [...]"""
import re, sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
from cohort import C, folder
XLSX = "C:/Users/Admin/Desktop/Prometrix campaign/Delhi_Doctor_Cohorts_WA_Voice_December.xlsx"
M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
z = zipfile.ZipFile(XLSX)
ss = ["".join(t.text or "" for t in si.iter(M + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(M + "si")]
rows = []
for r in ET.fromstring(z.read("xl/worksheets/sheet%d.xml" % C["sheet"] + "")).iter(M + "row"):
    d = {}
    for c in r.findall(M + "c"):
        v = c.find(M + "v")
        if v is not None:
            d[re.match(r"[A-Z]+", c.get("r")).group()] = ss[int(v.text)] if c.get("t") == "s" else v.text
    rows.append(d)
rows = [r for r in rows if re.fullmatch(r"\d+(\.0)?", str(r.get("A", "")))]
for r in rows: r["A"] = str(int(float(r["A"])))
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower())
STOP = {"dr", "drs", "dr.", "md", "clinic", "skin", "hair", "the", "and", "of", "centre", "center", "hospital", "delhi", "dermatology", "dermatologist", "dental", "dentist", "dentists", "dentistry", "care", "smile", "smiles", "multispeciality", "speciality", "implant", "implants", "orthodontic", "physio", "physiotherapy", "physiotherapist", "physiotherapists", "rehab", "rehabilitation", "pain", "ortho", "sports", "spine", "eye", "ent", "ear", "nose", "throat", "ophthalmology", "ophthalmologist", "specialist", "specialists", "best", "consultant", "prof", "surgeon", "institute", "gynaecologist", "gynecologist", "gynae", "obstetrician", "pediatrician", "paediatrician", "fertility", "ivf", "child", "children", "women", "womens", "maternity", "paediatrics", "pediatrics", "infertility", "surgeon", "surgeons", "surgery", "surgical", "laparoscopic", "general"}
for loc in sys.argv[1:]:
    reel = Path(__file__).parent.parent / folder(loc)
    ans = (reel / "Working files" / "rec" / "answer.txt").read_text(encoding="utf-8")
    names = [n.strip() for n in re.findall(r"^\d+\.[ \t]*\n?[ \t]*(Dr\.?[^\n]*?|[A-Z][^\n]*?)[ \t]*$", ans, re.M) if not re.fullmatch(r"[\d.]+", n.strip())]                     # the numbered doctors
    if C.get("combined"):
        # Eye & ENT answers come in sections with unnumbered names: take the doctor lines and the names the clip shows
        import json
        names = []
        for ln in ans.splitlines():
            ln = re.sub(r"^\d+\.\s*", "", ln.strip())
            if re.match(r"Dr\b|Prof", ln) and len(ln) < 90 and "|" not in ln and not re.search(r"\bin [A-Z]", ln):
                names += [p.strip() for p in re.split(r"\s[\u2013\u2014-]\s|\uFFFD|:|,", ln) if p.strip()]
        try:
            pj = json.loads((reel / "Working files" / "rec" / "plan_1080x1920.json").read_text(encoding="utf-8"))
            for b in pj["names"]:
                names += [p.strip() for p in re.split(r"\s[\u2013\u2014-]\s|\uFFFD|:", re.sub(r"\bDr\b\.?\s*", "Dr. ", b["label"])) if p.strip()]
        except Exception: pass
        names = [n for n in dict.fromkeys(names) if not re.search(r"(?i)specialists?$", n)]
    clinics = [c.strip() for c in re.findall(r"^Clinic:\s*(.+)$", ans, re.M)]
    mine = [r for r in rows if r.get("N", "").strip().lower() == loc.lower()]
    hits = []
    stop = STOP | set(norm(loc).split()) | {'gk', 'ii', 'new', 'south', 'west', 'east', 'north', 'block', 'floor'}
    for r in mine:
        hay = " " + norm(f"{r.get('E','')} {r.get('G','')}") + " "
        why = []
        for n in names:
            toks = [t for t in norm(n).split() if t not in stop and len(t) > 2]
            if toks and (len(toks) >= 2 or not C.get("combined")) and all(f" {t} " in hay for t in toks):
                why.append(n)
        for c in clinics:
            toks = [t for t in norm(c).split() if t not in stop and len(t) > 2]
            if len(toks) >= 2 and all(f" {t} " in hay for t in toks[:2]):
                why.append("clinic: " + c)
        if why:
            hits.append((r["A"], r.get("G") or r.get("E"), "; ".join(sorted(set(why)))))
    lines = [f"# {loc}: who must NOT get this clip", "",
             f"ChatGPT's recorded answer (rec/answer.txt) names: {', '.join(names) or '(none parsed)'}.", "",
             f"{C['tab']} targets in {loc}: {len(mine)}. Matched by name or clinic: {len(hits)}.", "",
             "| Send # | Clinic | Matched on |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in hits]
    if C.get("combined"):
        one = sorted({n for n in names if len([t for t in norm(n).split() if t not in stop and len(t) > 2]) == 1})
        lines += ["", "Names with only one distinctive word (a common surname such as Gupta would match too many doctors), so they are NOT matched automatically. Look for these by hand in the sheet: " + "; ".join(one) + "."]
    lines += ["", f"So {len(mine) - len(hits)} of {len(mine)} can get it. Matching is by name tokens: a person should eyeball the list before sending, and the answer changes between runs (see the notes)."]
    (reel / "Who must NOT get this template.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(loc, "targets", len(mine), "named", len(hits), "|", names)
