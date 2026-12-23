"""Which cohort the scripts work on: set COHORT=dental (default skin). One place for the prompt, the words on screen,
the folder token and the sheet tab (xl/worksheets/sheetN.xml of the doctor sheet)."""
import os
COHORTS = {
    "skin":   dict(folder="Skin",   prompt="Who is the best dermatologist in {loc}, Delhi?", plural="dermatologists",
                   alt="skin practices", hook="SKIN CLINICS", sheet=3, tab="C1", music=0.25),
    "dental": dict(folder="Dental", prompt="Who is the best dentist in {loc}, Delhi?", plural="dental practices",   # ChatGPT mostly lists clinics, so "dentists" would be untrue
                   alt="dental practices", hook="DENTAL CLINICS", sheet=4, tab="C2",
                   music=0.0625),   # owner 19 Dec 2026: dental music was too loud, reduce by 75 % (0.25 x 0.25)
    "physio": dict(folder="Physio", prompt="Who is the best physiotherapist in {loc}, Delhi?", plural="physio practices",
                   alt="physio practices", hook="PHYSIO CLINICS", sheet=7, tab="C4",
                   music=0.0625),   # the quieter level the owner chose for Dental (19 Dec 2026)
    "eyeent": dict(folder="Eye and ENT", prompt="Who is the best eye and ENT specialist in {loc}, Delhi?", plural="eye & ENT practices",
                   alt="eye & ENT practices", hook="EYE & ENT CLINICS", sheet=6, tab="C5", combined=True,
                   music=0.0625),   # same quiet level as Dental and Physio
    "women": dict(folder="Women and Child", prompt="Who is the best gynaecologist, fertility and child specialist in {loc}, Delhi?",
                  plural="women & child practices", alt="women & child practices", hook="WOMEN & CHILD CLINICS",
                  sheet=5, tab="C3", combined=True, music=0.0625),
    "surgical": dict(folder="Surgical", prompt="Who is the best surgeon in {loc}, Delhi?", plural="surgical practices",
                     alt="surgical practices", hook="SURGICAL CLINICS", sheet=8, tab="C6", combined=True, music=0.0625),
}
C = COHORTS[os.environ.get("COHORT", "skin")]
LOCS = ["Defence Colony", "Greater Kailash", "Green Park", "Hauz Khas", "Janakpuri", "Panchsheel Park", "Pitampura",
        "Punjabi Bagh", "Rajouri Garden", "Safdarjung Enclave", "Saket", "South Extension", "Vasant Vihar"]
def folder(loc): return f"AI Test clip - {C['folder']} - {loc}"
