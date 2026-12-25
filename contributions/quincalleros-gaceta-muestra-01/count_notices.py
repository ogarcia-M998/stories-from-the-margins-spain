#!/usr/bin/env python3
"""Repeats the count of the sample: reads issues-read.csv, downloads each issue of the Gaceta from
boe.es and counts criminal court notices and those that name a quincallero.

    python3 count_notices.py issues-read.csv [how many issues, from the top]

Needs curl and pdftotext (poppler). It counts in the automatic text, whose columns are often mixed,
so its figures are estimates. It waits between downloads so as not to burden the site.
"""
import csv
import os
import re
import subprocess
import sys
import tempfile
import time

# How a notice opens: "cito, llamo y emplazo", "por la presente requisitoria", "por el primer edicto"...
OPENS = re.compile(
    r"(?:c[il1]t[oa]n?|citar|c[il1]ta(?:se)?|citando),?\s(?:y\s|é\s)?[l1i]{1,2}am[oaá]\w*"
    r"|llam[oa]n?,?\s(?:y|é|e)\semp[l1]a[zcs]\w*"
    r"|por (?:el|la|este|esta) (?:presente|mi)?\s?(?:requisitoria|c[ée]dula|(?:primer|segundo|tercer|único)?\s?edicto)"
    r"|la presente requisitoria", re.I)
# What makes it criminal and not a notice to creditors or heirs.
CRIMINAL = re.compile(
    r"causa|sumario|criminal|procesad|delito|\brobo|hurto|lesiones|homicidio|estafa|reo\b"
    r"|c[áa]rcel|captura|penado", re.I)
QUINCALLERO = re.compile(r"qu?[iíl1]\s?n\s?[cq]\s?u?\s?[aiíeé]\s?[l1i]\s?[l1i]\s?er\s?[oa]s?", re.I)


def clean(text):
    """Joins the words cut at the end of a line and makes every space a single one."""
    return re.sub(r"\s+", " ", re.sub(r"[\u00ad\-¬]\s*\n\s*", "", text))


def count(text):
    """All court notices, the criminal ones, and mentions of quincalleros (one per 1,500 letters)."""
    starts, last = [], -10**9
    for m in OPENS.finditer(text):
        if m.start() - last > 450:
            starts.append(m.start())
            last = m.start()
    criminal = 0
    for i, p in enumerate(starts):
        end = min(p + 1100, starts[i + 1] if i + 1 < len(starts) else len(text))
        criminal += bool(CRIMINAL.search(text[max(0, p - 250):end]))
    named, last = 0, -10**9
    for m in QUINCALLERO.finditer(text):
        named += m.start() - last > 1500
        last = m.start()
    return len(starts), criminal, named


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    if len(sys.argv) > 2:
        rows = rows[:int(sys.argv[2])]
    print("date,court_notices_all,court_notices_criminal,quincallero_mentions")
    for row in rows:
        with tempfile.TemporaryDirectory() as folder:
            pdf = os.path.join(folder, "issue.pdf")
            subprocess.run(["curl", "-sf", "-m", "180", "-o", pdf, row["link"]], check=True)
            text = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, check=True).stdout
        print(row["date"], *count(clean(text.decode("utf-8", "replace"))), sep=",", flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
