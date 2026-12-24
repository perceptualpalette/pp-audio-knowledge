#!/usr/bin/env python3
"""Regression check "entry text against table rows". Must pass before every commit: python3 tools/check_text_tables.py

Three collected tables name entries in their column `related_entry`; the entries cite the tables in their source list:
PERCEPTION-CATALOGUE and CROSSMODAL-CATALOGUE, mostly with the names of the quantities in brackets, and MODULATION-TABLE without them.

Compared with tools/text_table_baseline.csv, by kind of finding:
- cited_quantity_missing    the entry cites a quantity that does not exist in the table
- cited_quantity_unnamed    the entry cites a quantity, but no row of that quantity names the entry
- row_names_missing_entry   a row names an entry that does not exist
- named_but_not_citing      rows name the entry, but the entry does not cite the table
- numbers                   numbers of the entry text that stand in no field of the rows naming the entry; if a number of these rows gives it
                            by rounding, that number follows in brackets, so that a later change of the row is noticed: 28.8 (28.76)
- numbers_any_row           the same for an entry that cites a table as a whole (no row names it, no quantity is cited): numbers that
                            stand in no row of the table

The check fails when the present state differs from the baseline in any way, also when a finding has disappeared.

The baseline is a RECORD OF THE STATE, not a claim that every listed number is right. Most listed numbers are harmless: they come from another
source of the entry, are worked out from the rows (a ratio, another unit) or are rounded; others may be mistakes that nobody has reviewed yet.
The check only notices that an entry or a row has changed so that they no longer fit together as before.
A number of the entry in another unit than the row (1.2 kHz for 1200 Hz) is listed, but a change of that row is not noticed.
Signs are ignored, and a number counts as found wherever it stands in a row, so agreement here is no proof of agreement in meaning.

After a change of an entry or a table: read what the check prints, correct the text or the row if it is a mistake, and accept the rest with
    python3 tools/check_text_tables.py --write-baseline
"""
import csv
import glob
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASELINE = os.path.join(ROOT, "tools", "text_table_baseline.csv")
# table -> (source key by which entries cite it, columns that together name what a row is about)
TABLES = {"perception_catalogue": ("PERCEPTION-CATALOGUE", ("quantity",)),
          "crossmodal_catalogue": ("CROSSMODAL-CATALOGUE", ("quantity",)),
          "modulation_thresholds": ("MODULATION-TABLE", ("modulation", "kind"))}
IGNORED_COLUMNS = ("source_url", "accessed", "related_entry")       # digits there say nothing about the figure of a row
ID = r"[A-Z]{2}(?:-[A-Z]{2,5})?-[0-9]{3}"
NUMBER = re.compile(r"(?<![A-Za-z0-9_.])(?:[0-9]+(?:[.,][0-9]+)*|\.[0-9]+)")     # also ".05" as in "p=.05"
GROUPED = re.compile(r"(?<![0-9.,])[0-9]{1,3}(?:[ \u00a0\u2009\u202f][0-9]{3})+(?![0-9]|[.,][0-9])")     # 12 000


def canonical(token):                  # "1,540" -> "1540", "0,5" -> "0.5", "2.50" -> "2.5", ".05" -> "0.05"
    if token.startswith("."):
        token = "0" + token
    if re.fullmatch(r"[0-9]{1,3}(?:,[0-9]{3})+", token):
        token = token.replace(",", "")
    token = token.replace(",", ".")
    return token.rstrip("0").rstrip(".") if "." in token else token


def numbers(text):
    text = GROUPED.sub(lambda m: re.sub(r"[^0-9]", "", m.group(0)), text)
    return {canonical(m.group(0)) for m in NUMBER.finditer(text)}


def with_rounded_source(number, row_numbers):
    """'28.8' -> '28.8 (28.76)' if a row holds a number that is rounded to it (at most 5 % away), else the number alone."""
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", number):
        return number
    value, half_step = float(number), 0.5 * 10.0 ** -len(number.partition(".")[2])
    near = sorted((n for n in row_numbers if re.fullmatch(r"[0-9]+\.[0-9]+", n) and abs(float(n) - value) <= min(half_step + 1e-9, 0.05 * value)), key=float)
    return f"{number} ({', '.join(near)})" if near else number


def read_entries():
    """Entry ID -> text (continuation lines included) without the leading ID and grade."""
    entries, current = {}, None
    for path in sorted(glob.glob(os.path.join(ROOT, "knowledge", "*.md"))):
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                m = re.match(r"- \*\*(" + ID + r")\*\* \[[A-Z]\]", line)
                if m:
                    current = m.group(1)
                    entries[current] = line[m.end():]
                elif current and line.startswith("  ") and line.strip():
                    entries[current] += line
                else:
                    current = None
    return entries


def read_source_keys():
    with open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8") as fh:
        keys = re.findall(r"^\| ([A-Z0-9][A-Z0-9.\-]+) \|", fh.read(), flags=re.M)
    return re.compile(r"(?<![A-Z0-9.\-])(?:" + "|".join(re.escape(k) for k in sorted(keys, key=len, reverse=True)) + r")(?![A-Z0-9\-])")


def table_citation(key):               # the source key with its bracket, if it has one
    return re.compile(r"(?<![A-Z0-9.\-])" + re.escape(key) + r"(?![A-Z0-9\-])(?:\s*\(([^)]*)\))?")


def findings():
    """Returns {(entry, table, kind): set of items} and one summary line per table."""
    entries, source_keys = read_entries(), read_source_keys()
    found, summary = defaultdict(set), []
    numbers_naming = defaultdict(set)      # entry -> numbers of all rows that name it, in the tables that the entry cites
    numbers_table = {}                     # table -> numbers of all its rows
    cited_by = defaultdict(list)           # entry -> tables it cites
    whole_table = {}                       # (entry, table) -> True if the entry cites it as a whole
    for table, (key, name_columns) in TABLES.items():
        with open(os.path.join(ROOT, "data", table + ".csv"), encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        quantities, naming = defaultdict(set), defaultdict(list)       # quantity -> entries its rows name; entry -> rows
        for row in rows:
            row["_name"] = " ".join(row[c] for c in name_columns)
            named = re.findall(ID, row["related_entry"]) or ([row["related_entry"].strip()] if row["related_entry"].strip() else [])
            quantities[row["_name"]].update(named)
            for entry in named:
                naming[entry].append(row)
                if entry not in entries:
                    found[entry, table, "row_names_missing_entry"].add(row["_name"])
        row_numbers = {id(r): numbers(" ; ".join(v for c, v in r.items() if c not in IGNORED_COLUMNS and c != "_name")) for r in rows}
        numbers_table[table] = set().union(*row_numbers.values())
        cites = {e: [q for bracket in table_citation(key).findall(text) for q in re.findall(r"`([^`]+)`", bracket)]
                 for e, text in entries.items() if table_citation(key).search(text)}
        for entry, quoted in cites.items():
            cited_by[entry].append(table)
            whole_table[entry, table] = not quoted and entry not in naming
            for r in naming.get(entry, ()):
                numbers_naming[entry] |= row_numbers[id(r)]
            for q in quoted:
                if q not in quantities:
                    found[entry, table, "cited_quantity_missing"].add(q)
                elif entry not in quantities[q]:
                    found[entry, table, "cited_quantity_unnamed"].add(q)
        for entry in naming:
            if entry in entries and entry not in cites:
                found[entry, table, "named_but_not_citing"].update(r["_name"] for r in naming[entry])
        summary.append(f"{table}: {len(rows)} rows, {sum(1 for r in rows if r['related_entry'].strip())} of them name an entry; {len(naming)} entries named, "
                       f"{len(cites)} entries cite the table, {sum(1 for e in cites if e in naming)} of them are named by rows")
    for entry, tables in cited_by.items():
        text = entries[entry]
        for key, _ in TABLES.values():
            text = table_citation(key).sub(" ", text)
        text = source_keys.sub(" ", text)
        text = re.sub(r"\b" + ID + r"(?:(?:…|\.\.\.)-?[0-9]{3})?(?![0-9])", " ", text)
        text = re.sub(r"`(?:data|tools)/[^`]*`", " ", text)            # file names
        as_whole = all(whole_table[entry, t] for t in tables)
        supported = set().union(*(numbers_table[t] for t in tables)) if as_whole else numbers_naming[entry]
        left = numbers(text) - supported
        if left:
            found[entry, " + ".join(tables), "numbers_any_row" if as_whole else "numbers"] = {with_rounded_source(n, supported) for n in left}
    return dict(found), summary


def as_text(items):
    return "; ".join(sorted(items, key=lambda i: (0, float(i.split()[0]), i) if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?(?: \(.*\))?", i) else (1, 0.0, i)))


def main():
    found, summary = findings()
    for line in summary:
        print(line)
    baseline = {}
    if os.path.exists(BASELINE):
        with open(BASELINE, encoding="utf-8", newline="") as fh:
            baseline = {(r["entry"], r["table"], r["kind"]): set(r["items"].split("; ")) for r in csv.DictReader(fh)}
    differences = []
    for key in sorted(set(found) | set(baseline)):
        new, gone = found.get(key, set()) - baseline.get(key, set()), baseline.get(key, set()) - found.get(key, set())
        if new:
            differences.append(f"{key[0]} ({key[1]}), {key[2]}: new: {as_text(new)}")
        if gone:
            differences.append(f"{key[0]} ({key[1]}), {key[2]}: no longer found: {as_text(gone)}")
    write = "--write-baseline" in sys.argv[1:]
    for d in differences:
        print("ACCEPTED" if write else "DIFFERENT", d)
    if write:
        with open(BASELINE, "w", encoding="utf-8", newline="") as fh:
            out = csv.writer(fh, lineterminator="\n")
            out.writerow(["entry", "table", "kind", "items"])
            out.writerows([*key, as_text(found[key])] for key in sorted(found))
        print(f"baseline written: {len(found)} lines")
        return
    if differences:
        print(f"{len(differences)} differences from tools/text_table_baseline.csv. Correct the entry or the table if this is a mistake; accept a reviewed "
              "change with: python3 tools/check_text_tables.py --write-baseline")
        sys.exit(1)
    print("text and tables agree with the baseline")


if __name__ == "__main__":
    main()
