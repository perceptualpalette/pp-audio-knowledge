# data/

| File | Origin | Entries |
|---|---|---|
| `erb_bands.csv` | generated (`tools/generate_tables.py`) | HM-020, HM-021 |
| `bark_bands.csv` | generated; band edges from Zwicker 1961 | HM-023…026 |
| `ecma418_2_bands.csv` | generated | HM-030 |
| `weighting_curves.csv` | generated (A, C, K weighting; threshold in quiet) | HM-015, HM-081, HM-090 |
| `k_weighting.json` | generated; 48 kHz coefficients are literal BS.1770-5 values | HM-081, HM-082 |
| `air_absorption_db_per_100m.csv` | generated (ISO 9613-1 formula) | DP-AIR-010 |
| `itd_spherical_head.csv` | generated | SP-010, SP-011 |
| `guitar_speakers.csv` | manufacturers' specification sheets, hand-written, one row per impedance version (checked 2026-12-22) | DP-SPK-010 |
| `speaker_drivers.csv` | makers' pages and sheets, collected by research agents on 2026-12-22, one row per model and impedance version; address, mode and date per row | DP-SPK-013 |
| `speaker_drivers_derived.csv` | generated from `speaker_drivers.csv` (impedance peak, closed-box values, self-consistency of each set) | DP-SPK-013, DP-SPK-001, DP-SPK-002, DP-SPK-032 |
| `cabinets.csv` | makers' pages and manuals (some dealer pages), collected by research agents on 2026-12-23, one row per cabinet or combo; address, kind of source, mode and date per row | DP-SPK-034 |
| `cabinets_derived.csv` | generated from `cabinets.csv` (outer volume, outer volume per driver, weight per litre, unusual sizes marked) | DP-SPK-034 |
| `cabinets_estimated.csv` | generated ESTIMATE from `cabinets.csv`: inner dimensions as outer dimensions minus twice the published wall thickness, gross internal volume, first axial modes; assumptions in the entry | DP-SPK-035 |
| `tape_equalisation.csv` | literature values, hand-written | DP-TAPE-002 |
| `tissue_acoustic.csv`, `tissue_electrical.csv` | literature values, hand-written | BC-200 ff., BC-300 ff. |

Constants that already live in our own code (ISO 226:2023 parameter table) or in a free standard (ECMA-418-2 ear-filter coefficients) are deliberately **not** copied here.
