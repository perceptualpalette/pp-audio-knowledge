# tools/inventory/

One file per website that was read in full. One row per address: `address`, `keyword` (what the page is about, in a few words), `decision` (`used`, `read, nothing taken` or `not read`) and `entries` (the IDs that rest on it, separated by spaces).
`tools/lint.py` checks the columns and that every ID exists. The pages themselves are not copied here.
