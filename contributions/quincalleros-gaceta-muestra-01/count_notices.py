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
# The word, looked for in the text without spaces, hyphens or punctuation (see squeeze). Until
# 26 December 2026 it was looked for in the text as it comes, and 13 of the sampled issues that
# have it were missed, because the automatic text spaces the letters out ("q u in quillero").
QUINCALLERO = re.compile(r"q[uü]?[iíl1j]n[cq]u?[aiíeé][l1i]{1,2}e[i]?r[oa]", re.I)
SKIP = set(" \n\t\r\f\x0b\u00ad\u00a0¬-‐–.,;:'’\"!¡|*«»^~_•■\\/()[]<>")
# The word cut at the end of a line, when the text mixes two columns and the other column comes in
# between: "de oficio quin-" / "caso de ser habido." / "quillero, como de unos 30 años".
CUTS = [(re.compile(start + r"[\u00ad\-¬]\s*$", re.I), re.compile(r"^\s*" + rest, re.I)) for start, rest in [
    (r"q\s?u\s?i\s?n\s?", r"(?:q\s?u\s?i|c\s?a)\s?l\s?l\s?e\s?r\s?[oa]"),
    (r"q\s?u\s?i\s?n\s?(?:q\s?u\s?i|c\s?a)\s?", r"l\s?l\s?e\s?r\s?[oa]")]]


def clean(text):
    """Joins the words cut at the end of a line and makes every space a single one."""
    return re.sub(r"\s+", " ", re.sub(r"[\u00ad\-¬]\s*\n\s*", "", text))


def squeeze(text):
    """The text without spaces, hyphens or punctuation, and where each letter was."""
    where = [i for i, letter in enumerate(text) if letter not in SKIP]
    return "".join(text[i] for i in where), where


def mentions(raw):
    """Places in the text that name a quincallero, one per 1,500 letters."""
    letters, where = squeeze(raw)
    found = [where[m.start()] for m in QUINCALLERO.finditer(letters)]
    lines, start = raw.split("\n"), 0
    for i, line in enumerate(lines):
        if any(cut.search(line) and any(rest.match(x) for x in lines[i + 2:i + 7]) for cut, rest in CUTS):
            found.append(start + len(line))
        start += len(line) + 1
    kept, last = [], -10**9
    for place in sorted(found):
        if place - last > 1500:
            kept.append(place)
        last = place
    return kept


def count(raw):
    """All court notices, the criminal ones, and mentions of quincalleros (one per 1,500 letters)."""
    text = clean(raw)
    starts, last = [], -10**9
    for m in OPENS.finditer(text):
        if m.start() - last > 450:
            starts.append(m.start())
            last = m.start()
    criminal = 0
    for i, p in enumerate(starts):
        end = min(p + 1100, starts[i + 1] if i + 1 < len(starts) else len(text))
        criminal += bool(CRIMINAL.search(text[max(0, p - 250):end]))
    return len(starts), criminal, len(mentions(raw))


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
        print(row["date"], *count(text.decode("utf-8", "replace")), sep=",", flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
