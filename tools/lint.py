#!/usr/bin/env python3
"""Structural checks of the knowledge base. Must pass before every commit: python3 tools/lint.py

- every entry ID is unique and carries exactly one leading grade from the README; an entry of grade F begins with
  "Esoteric:" or "Fringe:"
- every referenced entry ID exists (also both ends of a range like HM-020…030)
- every source key used after 'Src:' is defined in SOURCES.md
- the 'Used for' column of SOURCES.md names exactly the entries that mention the key
- every entry can be reached from a task row of INDEX.md
- no generic references such as 'DP-MIC' without a number
- every row of data/stimulation_findings.csv still quotes its entry, carries its tags and uses the words of the lists below
- a few known patterns of private identifiers (this repository is public); product names only through an optional deny list
  kept outside the repository (environment variable PPK_DENYLIST)
"""
import csv
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
GRADES = set("ABPELCXF")
ID = r"[A-Z]{2}(?:-[A-Z]{2,5})?-\d{3}"
NOT_IDS = {"IS-191", "AG-440", "TC-260", "TR-338"}   # names that look like entry IDs: ATSC IS-191 (a standard), Ampex AG-440 and Sony TC-260 (tape machines),
                                                     # TR-338 (a technical report, in the address of a source)
# data/stimulation_findings.csv (coded by hand from the entries on stimulation; data/README.md says how)
FINDING_COLUMNS = ["id", "row", "first_tag", "clause_tag", "route", "stimulus", "subjects", "n", "study_kind", "method", "quantity", "rhythm",
                   "hz_in_entry", "region", "direction", "size", "words", "meaning"]
FINDING_SUBJECTS = ("healthy adults", "adults", "older adults", "children", "patients: ", "animals: ", "mixed", "not stated")
FINDING_KINDS = ("meta-analysis", "systematic review", "review", "controlled study", "uncontrolled study", "single study", "animal study",
                 "consensus or guideline", "claim", "own search", "own computation")
FINDING_METHODS = {"EEG", "MEG", "fMRI", "MRI", "PET", "SPECT", "intracranial recording", "source model", "sleep recording", "behaviour",
                   "questionnaire", "blood or saliva sample", "heart or breathing measure", "not stated"}
FINDING_RHYTHMS = {"slow oscillation", "delta", "theta", "alpha", "mu", "spindles", "beta", "gamma", "stimulus rate", "broadband", "none"}
FINDING_DIRECTIONS = {"up", "down", "no change", "mixed", "follows the stimulus", "correlates", "differs", "claimed only", "no finding"}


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
                if m.group(2) == "F" and not re.match(r" (?:Esoteric|Fringe): ", line[m.end():]):
                    problems.append(f"{os.path.basename(path)}:{n}: entry of grade F must begin with 'Esoteric:' or 'Fringe:'")
                defined[m.group(1)] = m.group(2)

    sources = open(os.path.join(ROOT, "SOURCES.md"), encoding="utf-8").read()
    keys = set(re.findall(r"^\| ([A-Z0-9][A-Z0-9.\-]+) \|", sources, flags=re.M))

    for path in files + [p for p in others if os.path.exists(p)]:
        name = os.path.relpath(path, ROOT)
        text = open(path, encoding="utf-8").read()
        for m in re.finditer(r"\b(" + ID + r")(?!\d)(?:(?:…|\.\.\.)(?:-?)(\d{3}))?", text):   # (?!\d): "UA-33609" is a source key, not an entry
            first = m.group(1)
            if first in NOT_IDS:
                continue
            if first not in defined:
                problems.append(f"{name}: reference to missing entry {first}")
            if m.group(2):
                last = first[:-3] + m.group(2)
                if last not in defined:
                    problems.append(f"{name}: range {m.group(0)} ends at missing entry {last}")
        for m in re.finditer(r"\b((?:AU|HM|SP|BC|NE|CM|IN|GD|DP|HH|LP|DR|PL|EF|ST)-[A-Z]{2,5})\b(?!-\d)", text):
            problems.append(f"{name}: generic reference {m.group(1)} without number")
        if "knowledge" in name:
            for m in re.finditer(r"Src: ([^\n\[]+?)(?:\. |\.$|$)", text, flags=re.M):
                for key in re.split(r"[,;]\s*", m.group(1)):
                    key = key.strip().split(" ")[0].rstrip(".")
                    if re.fullmatch(r"[A-Z0-9][A-Z0-9.\-]+", key) and key not in keys:
                        problems.append(f"{name}: source key {key} not in SOURCES.md")

    # every entry must be reachable from a task row of INDEX.md (added after the audit of 2026-12-22)
    def expand(text):
        out = set()
        for m in re.finditer(r"(?<![A-Z0-9\-])(" + ID + r")(?:(?:…|\.\.\.)(?:-?)(\d{3}))?", text):
            first = m.group(1)
            if first not in defined:
                continue
            if m.group(2):
                prefix, lo, hi = first[:-3], int(first[-3:]), int(m.group(2))
                out |= {k for k in defined if k[:-3] == prefix and lo <= int(k[-3:]) <= hi}
            else:
                out.add(first)
        return out

    index_rows = [l for l in open(os.path.join(ROOT, "INDEX.md"), encoding="utf-8")
                  if l.startswith("| ") and not l.startswith("| If you are about to")]
    reachable = set()
    for row in index_rows:
        reachable |= expand(row)
    for key in sorted(set(defined) - reachable):
        problems.append(f"INDEX.md: entry {key} is not reachable from any task row")

    # the 'Used for' column of SOURCES.md must name exactly the entries that mention the key
    entry_text, current = {}, None
    for path in files:
        for line in open(path, encoding="utf-8"):
            m = re.match(r"- \*\*(" + ID + r")\*\* ", line)
            if m:
                current = m.group(1)
                entry_text[current] = line
            elif current and line.startswith("  ") and line.strip():
                entry_text[current] += line
            else:
                current = None
    for line in sources.splitlines():
        m = re.match(r"\| ([A-Z0-9][A-Z0-9.\-]+) \|.*\|([^|]*)\|\s*$", line)
        if not m or m.group(1) == "Key":
            continue
        key, listed = m.group(1), expand(m.group(2))
        pat = re.compile(r"(?<![A-Z0-9.\-])" + re.escape(key) + r"(?![A-Z0-9\-])")
        citing = {k for k, text in entry_text.items() if pat.search(text)}
        for k in sorted(citing - listed):
            problems.append(f"SOURCES.md: {key} is used by {k}, which its 'Used for' column does not list")
        for k in sorted(listed - citing):
            problems.append(f"SOURCES.md: {key} lists {k}, which does not mention the key")

    # tools/inventory/*.csv: for a website that was read in full, which address was read and which entries use it
    for path in sorted(glob.glob(os.path.join(ROOT, "tools", "inventory", "*.csv"))):
        name = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or list(rows[0].keys()) != ["address", "keyword", "decision", "entries"]:
            problems.append(f"{name}: the columns must be address, keyword, decision, entries")
            continue
        for n, row in enumerate(rows, 2):
            if row["decision"] not in ("used", "read, nothing taken", "not read"):
                problems.append(f"{name}:{n}: unknown decision '{row['decision']}'")
            if (row["decision"] == "used") != bool(row["entries"].strip()):
                problems.append(f"{name}:{n}: 'used' needs entries, the other decisions have none")
            for key in row["entries"].split():
                if key not in defined:
                    problems.append(f"{name}:{n}: entry {key} does not exist")

    # data/stimulation_findings.csv: every row must still quote its entry; a changed entry makes its rows fail until they are coded again
    findings = os.path.join(ROOT, "data", "stimulation_findings.csv")
    if os.path.exists(findings):
        with open(os.path.join(ROOT, "data", "stimulation_index.csv"), encoding="utf-8", newline="") as fh:
            scope = [row["id"] for row in csv.DictReader(fh)]
        text_of = {}
        for path in files:
            for line in open(path, encoding="utf-8"):
                m = re.match(r"- \*\*(" + ID + r")\*\* (.*)$", line.rstrip("\n"))
                if m:
                    text_of[m.group(1)] = m.group(2)
        with open(findings, encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if not rows or list(rows[0].keys()) != FINDING_COLUMNS:
            problems.append("data/stimulation_findings.csv: the columns must be " + ", ".join(FINDING_COLUMNS))
            rows = []
        seen = set()
        for n, row in enumerate(rows, 2):
            where = f"data/stimulation_findings.csv:{n} ({row['id']})"
            text = text_of.get(row["id"])
            if text is None or row["id"] not in scope:
                problems.append(f"{where}: not an entry on stimulation")
                continue
            seen.add(row["id"])
            at = text.find(row["words"])
            if at < 0 or len(row["words"]) < 20:
                problems.append(f"{where}: the quoted words do not stand in the entry (any more): code the rows of this entry again")
                continue
            tags = [m.group(1) for m in re.finditer(r"\[([ABPELCXF])\]", text) if m.start() <= at]
            if row["first_tag"] != defined[row["id"]] or not tags or row["clause_tag"] != tags[-1]:
                problems.append(f"{where}: first_tag or clause_tag differs from the entry")
            flat = re.sub(r"(?<=\d),(?=\d{3})", "", text)
            for field in ("n", "size", "hz_in_entry"):
                for number in re.findall(r"\d+(?:\.\d+)?", row[field]):
                    if number not in text and number not in flat:
                        problems.append(f"{where}: number {number} of {field} is not in the entry")
            if not row["subjects"].startswith(FINDING_SUBJECTS) or not row["study_kind"].startswith(FINDING_KINDS) \
                    or row["direction"] not in FINDING_DIRECTIONS or not row["stimulus"] or not row["quantity"] \
                    or any(x not in FINDING_METHODS for x in row["method"].split("; ")) \
                    or any(x not in FINDING_RHYTHMS for x in row["rhythm"].split("; ")):
                problems.append(f"{where}: a field holds a word outside its list (lists at the top of tools/lint.py)")
            if row["subjects"] == "healthy adults" and "health" not in text.lower():
                problems.append(f"{where}: subjects says healthy adults, the entry does not say healthy")
            if row["study_kind"].startswith(("own search", "own computation")) and row["direction"] != "no finding":
                problems.append(f"{where}: a search or a computation of our own is no finding of a study")
        for key in scope:
            if key not in seen:
                problems.append(f"data/stimulation_findings.csv: entry {key} has no row")

    # this repository is public: private identifiers must not come back
    private = re.compile(r"\bpp-(?!audio-knowledge\b)[a-z]+(?:-[a-z]+)+|\bPP[A-Z][A-Za-z]+\.h\b|\bpp::|core-\d\.\d\.\d`|[A-Z]+_RAHMEN|\bE\d{2,3} \(")
    tracked = files + [p for p in others if os.path.exists(p)] + sorted(glob.glob(os.path.join(ROOT, "tools", "*.py"))) \
        + sorted(glob.glob(os.path.join(ROOT, "tools", "*.csv"))) + sorted(glob.glob(os.path.join(ROOT, "tools", "ledger", "*.csv"))) + sorted(glob.glob(os.path.join(ROOT, "tools", "inventory", "*.csv"))) + sorted(glob.glob(os.path.join(ROOT, "data", "*")))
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
    print(f"{len(defined)} entries: " + ", ".join(f"{g} {counts.get(g, 0)}" for g in "ABPELCXF"))
    lengths = {}                         # a note, not a problem: entries are meant to be read as one line
    for path in files:
        for line in open(path, encoding="utf-8"):
            m = re.match(r"- \*\*([A-Z]{2}(?:-[A-Z]{2,5})?-\d{3})\*\* ", line)
            if m:
                lengths[m.group(1)] = len(re.sub(r"-CATALOGUE \([^)]*\)", "-CATALOGUE", line.rstrip("\n")))
    long_ones = sorted((n, i) for i, n in lengths.items() if n > 900)
    if long_ones:
        print(f"note: {len(long_ones)} entries are longer than 900 characters (lists of quantity names not counted); the longest: "
              + ", ".join(f"{i} {n}" for n, i in long_ones[-3:][::-1]))
    for p in sorted(set(problems)):
        print("PROBLEM", p)
    print("lint passed" if not problems else f"{len(set(problems))} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
