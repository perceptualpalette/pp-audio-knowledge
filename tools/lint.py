#!/usr/bin/env python3
"""Structural checks of the knowledge base. Must pass before every commit: python3 tools/lint.py

- every entry ID is unique and carries exactly one leading grade from the README
- every referenced entry ID exists (also both ends of a range like HM-020…030)
- every source key used after 'Src:' is defined in SOURCES.md
- no generic references such as 'DP-MIC' without a number
- a few known patterns of private identifiers (this repository is public); product names only through an optional deny list
  kept outside the repository (environment variable PPK_DENYLIST)
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GRADES = set("ABPELCX")
ID = r"[A-Z]{2}(?:-[A-Z]{2,5})?-\d{3}"
NOT_IDS = {"IS-191"}   # ATSC IS-191 is a standard name


def main():
    problems = []
    files = sorted(glob.glob(os.path.join(ROOT, "knowledge", "*.md")))
    others = [os.path.join(ROOT, n) for n in ("INDEX.md", "GAPS.md", "STANDARDS.md", "README.md", "SOURCES.md", "LIESMICH.md",
                                              "CLAUDE.md", "CHANGELOG.md", "data/README.md")]
    defined = {}
    for path in files:
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            m = re.match(r"- \*\*(" + ID + r")\*\* \[([A-Z])\]", line)
            if line.startswith("- **") and not m:
                problems.append(f"{os.path.basename(path)}:{n}: entry line without 'ID [grade]'")
            if m:
                if m.group(1) in defined:
                    problems.append(f"{os.path.basename(path)}:{n}: duplicate ID {m.group(1)}")
                if m.group(2) not in GRADES:
                    problems.append(f"{os.path.basename(path)}:{n}: unknown grade {m.group(2)}")
                defined[m.group(1)] = m.group(2)

    sources = open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8").read()
    keys = set(re.findall(r"^\| ([A-Z0-9][A-Z0-9.\-]+) \|", sources, flags=re.M))

    for path in files + [p for p in others if os.path.exists(p)]:
        name = os.path.relpath(path, ROOT)
        text = open(path, encoding="utf-8").read()
        for m in re.finditer(r"\b(" + ID + r")(?:(?:…|\.\.\.)(?:-?)(\d{3}))?", text):
            first = m.group(1)
            if first in NOT_IDS:
                continue
            if first not in defined:
                problems.append(f"{name}: reference to missing entry {first}")
            if m.group(2):
                last = first[:-3] + m.group(2)
                if last not in defined:
                    problems.append(f"{name}: range {m.group(0)} ends at missing entry {last}")
        for m in re.finditer(r"\b((?:AU|HM|SP|BC|NE|CM|IN|GD|DP|HH|LP|DR|PL)-[A-Z]{2,5})\b(?!-\d)", text):
            problems.append(f"{name}: generic reference {m.group(1)} without number")
        if "knowledge" in name:
            for m in re.finditer(r"Src: ([^\n\[]+?)(?:\. |\.$|$)", text, flags=re.M):
                for key in re.split(r"[,;]\s*", m.group(1)):
                    key = key.strip().split(" ")[0].rstrip(".")
                    if re.fullmatch(r"[A-Z0-9][A-Z0-9.\-]+", key) and key not in keys:
                        problems.append(f"{name}: source key {key} not in SOURCES.md")

    # this repository is public: private identifiers must not come back
    private = re.compile(r"\bpp-(?!audio-knowledge\b)[a-z]+(?:-[a-z]+)+|\bPP[A-Z][A-Za-z]+\.h\b|\bpp::|core-\d\.\d\.\d`|[A-Z]+_RAHMEN|\bE\d{2,3} \(")
    tracked = files + [p for p in others if os.path.exists(p)] + sorted(glob.glob(os.path.join(ROOT, "tools", "*.py"))) \
        + sorted(glob.glob(os.path.join(ROOT, "tools", "ledger", "*.csv"))) + sorted(glob.glob(os.path.join(ROOT, "data", "*")))
    # Optional deny list kept OUTSIDE this repository (one term per line, case-insensitive): PPK_DENYLIST=/path/to/file
    deny = []
    deny_path = os.environ.get("PPK_DENYLIST", "")
    if deny_path and os.path.exists(deny_path):
        deny = [t.strip().lower() for t in open(deny_path, encoding="utf-8") if t.strip() and not t.startswith("#")]
        print(f"deny list: {len(deny)} terms")
    for path in tracked:
        if os.path.abspath(path) == os.path.abspath(__file__):
            continue
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            m = private.search(line)
            if m:
                problems.append(f"{os.path.relpath(path, ROOT)}:{n}: private identifier '{m.group(0)}'")
            low = line.lower()
            for term in deny:
                if term in low:
                    problems.append(f"{os.path.relpath(path, ROOT)}:{n}: term from the private deny list")

    counts = {}
    for g in defined.values():
        counts[g] = counts.get(g, 0) + 1
    print(f"{len(defined)} entries: " + ", ".join(f"{g} {counts.get(g, 0)}" for g in "ABPELCX"))
    for p in sorted(set(problems)):
        print("PROBLEM", p)
    print("lint passed" if not problems else f"{len(set(problems))} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
