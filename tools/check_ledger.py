#!/usr/bin/env python3
"""Checks the take-over ledgers in tools/ledger/: every row of an imported table either names existing entries
whose text contains every 'needle' (the value as it was written into the knowledge base), or carries a reason
why it was not taken over. Run before every commit: python3 tools/check_ledger.py"""
import csv
import glob
import io
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
EXPECTED_ROWS = {"hoerergonomie": 72, "psychoakustik-werte": 50}   # sizes of the imported tables of 2026-12-22


def main():
    entries = {}
    for path in glob.glob(os.path.join(ROOT, "knowledge", "*.md")):
        for line in io.open(path, encoding="utf-8"):
            m = re.match(r"- \*\*([A-Z]{2}(?:-[A-Z]{2,5})?-\d{3})\*\* ", line)
            if m:
                entries[m.group(1)] = line
    problems, counts, mapped, declined = [], {}, 0, 0
    for path in sorted(glob.glob(os.path.join(ROOT, "tools", "ledger", "*.csv"))):
        for row in csv.DictReader(io.open(path, encoding="utf-8")):
            counts[row["package"]] = counts.get(row["package"], 0) + 1
            where = f"{row['package']} row {row['row']} ({row['item']})"
            ids = row["entries"].split()
            if not ids:
                if not row["reason_if_not_taken_over"].strip():
                    problems.append(f"{where}: neither entries nor a reason")
                declined += 1
                continue
            missing = [i for i in ids if i not in entries]
            if missing:
                problems.append(f"{where}: unknown entries {missing}")
                continue
            text = " ".join(entries[i] for i in ids)
            for needle in filter(None, row["needles"].split("|")):
                if needle not in text:
                    problems.append(f"{where}: '{needle}' not found in {ids}")
            mapped += 1
    for pkg, n in EXPECTED_ROWS.items():
        if counts.get(pkg) != n:
            problems.append(f"{pkg}: {counts.get(pkg)} ledger rows, expected {n}")
    print(f"{sum(counts.values())} ledger rows: {mapped} mapped to entries, {declined} not taken over (with reason)")
    for p in problems:
        print("PROBLEM", p)
    print("ledger check passed" if not problems else f"{len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
