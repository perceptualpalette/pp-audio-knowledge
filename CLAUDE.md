# Rules for sessions working in this repository

This repository is the single source of audio knowledge for Perceptual Palette. Read `README.md` for the entry
format and the evidence grades. These rules apply to any session that **edits** it.

1. **Reply to the user in the language of their message; this repository is written in English.**
2. **Never state a number you did not check.** Grade A only when you fetched and read the full primary source in this run;
   grade B for secondary sources, abstracts and search excerpts (record every source in `SOURCES.md` with date and mode).
   Facts taken from our own code or measurements are grade P, design advice is grade E, everything else is grade C.
   A statement of an esoteric teaching or a claim from the fringe of science is grade F in its opening statement, whatever the source
   (README says how F and X differ); what was measured or computed about it follows with its own tag.
   Never upgrade a grade without opening a source (one exception: rule 13).
3. **One fact, one place.** Before adding, `grep` for the topic. Cross-reference by ID instead of repeating.
4. **IDs are permanent.** Append new IDs at the end of a section's range; never renumber.
5. **Write in your own words.** Formulas and constants are facts; prose from papers and standards is not to be copied.
   Do not reproduce tables from paywalled standards; state where the table lives and what it contains.
6. **Tables are generated.** Change `tools/generate_tables.py`, run it, commit script and output together.
   Run `python3 tools/verify.py`, `python3 tools/lint.py`, `python3 tools/check_ledger.py` and `python3 tools/check_text_tables.py` before every commit;
   all must pass. The last one compares the numbers of entries with the table rows they cite; after a reviewed change of such an entry or row, record
   the new state with `--write-baseline` and give every number that it lists as `unreviewed` its mark in the column `review`. A new function in `tools/ppk.py` needs a row in `tools/formula_checks.csv`.
   A GitHub Action (`.github/workflows/checks.yml`) repeats them on every push; a red run means: fix it before anything else.
7. **Contested stays contested.** If sources disagree, record both and grade X; put the disagreement in `GAPS.md`.
8. **Ask before pushing.** The user's working rules apply: show the plan once, get one OK, then do it and verify.
9. Update `CHANGELOG.md` and the "last research run" date in every file you touched. The changelog must list the IDs whose
   *content or grade* changed, because SPECs and code comments cite them.
10. Entries that describe our own code carry grade P and the source key `OWN-CODE`. The revision they were read from is recorded
    in the private project notes, not here. When that code changes, re-check those entries (search for `OWN-CODE` and for grade P).
11. Explain every entry you rely on to the user in the language of their message, with an example, before asking for a decision.
12. **This repository is public.** Never write into it: names of private repositories; file, class or function names of private
    code; how private code is built; deviations between this knowledge and our code; plugin or product plans; dated decisions
    of the owner about products; personal data. Such notes belong in the private project notes. `tools/lint.py` rejects the
    identifiers it knows; it cannot recognise new ones, so read what you add.
13. Values taken over from the owner's own research packages keep a row in `tools/ledger/` (value → entry IDs, or the reason why
    it was not taken over). Grade them B only if the package says a source was read, and cite the package key; otherwise C.
