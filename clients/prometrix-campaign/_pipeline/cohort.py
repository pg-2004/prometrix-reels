"""Which cohort the scripts work on: set COHORT=dental (default skin). One place for the prompt, the words on screen,
the folder token and the sheet tab (xl/worksheets/sheetN.xml of the doctor sheet)."""
import os
COHORTS = {
    "skin":   dict(folder="Skin",   prompt="Who is the best dermatologist in {loc}, Delhi?", plural="dermatologists",
                   alt="skin practices", hook="SKIN CLINICS", sheet=3, tab="C1", music=0.25),
    "dental": dict(folder="Dental", prompt="Who is the best dentist in {loc}, Delhi?", plural="dentists",
                   alt="dental practices", hook="DENTAL CLINICS", sheet=4, tab="C2",
                   music=0.0625),   # owner 19 Dec 2026: dental music was too loud, reduce by 75 % (0.25 x 0.25)
}
C = COHORTS[os.environ.get("COHORT", "skin")]
LOCS = ["Defence Colony", "Greater Kailash", "Green Park", "Hauz Khas", "Janakpuri", "Panchsheel Park", "Pitampura",
        "Punjabi Bagh", "Rajouri Garden", "Safdarjung Enclave", "Saket", "South Extension", "Vasant Vihar"]
def folder(loc): return f"AI Test clip - {C['folder']} - {loc}"
