# Changelog

## 2026-12-26 — second reading at the source

State: 1057 entries (A 146, B 685, P 5, E 79, L 4, C 23, X 84, F 31); no entry added, no grade changed.

### Changed

- Content, after 121 statements of 23 entries were read again in a browser (page text, page images of PDF files, abstracts) and every
  difference was read by a second reader: SP-006 (the article's own wording; the review's count of six works against, six for and two
  mixed), SP-022 (opening statement: the review's count instead of "mostly"), SP-025 (reverberation time at 30 Hz; all three stimuli
  above the background noise up to 400–600 Hz), SP-064 (listening tests in the room only), SP-069 (Yamaha: full level at the centre,
  up to +3 dB at the sides), LP-052 (what the authors attribute to compression; the largest rise was in spectral flux), AU-227 (the
  author's caveat on fast updating), AU-244 (random access and its exception).
- `GAPS.md` section 25 and the Mode column of `SOURCES.md` say what was read again and how.

## 2026-12-26 — filters near half the sample rate, mixing and meters, low-frequency direction, spectra, gamma reviews

State: 1057 entries (A 146, B 685, P 5, E 79, L 4, C 23, X 84, F 31).

### Added

- `01-hearing-models-scales.md`: HM-009
- `02-spatial-hearing.md`: SP-022, SP-023, SP-024, SP-025, SP-026, SP-027, SP-064, SP-065, SP-066, SP-067, SP-068, SP-069
- `03-device-physics.md`: DP-COMP-025, DP-COMP-026
- `04-dsp-artifact-audibility.md`: AU-143, AU-144, AU-145, AU-220, AU-221, AU-222, AU-223, AU-224, AU-225, AU-226, AU-227, AU-228, AU-240, AU-241, AU-242, AU-243, AU-244
- `06-hearing-health-listening-practice.md`: LP-048, LP-049, LP-050, LP-051, LP-052
- `07-auditory-neuroscience-crossmodal.md`: NE-114, NE-115, NE-116, NE-117
- `12-interfaces-seeing-hearing.md`: CM-107, CM-108, CM-109, CM-110
- 29 source keys; 12 rows in `data/stimulation_findings.csv` (now 578 rows for 198 entries);
  checks of the computed figures in `tools/verify.py`.

### Changed

- Content: SP-006 (now contested, grade B → X), SP-058 (wording follows SP-006), AU-151 (notches without delay).
- Pointers only: NE-023, NE-108, NE-113.
- `GAPS.md` section 25; rows added to `INDEX.md`.

## 2026-12-26 — table of findings extended to the older entries on brain rhythms and popular claims

No entry changed.

### Changed

- `data/stimulation_findings.csv`: 566 rows for 194 entries (before: 415 rows for 155). New: 151 rows for NE-020…082
  (brain rhythms, rhythm and tempo, steady-state responses, popular claims, music and reward), coded from the entries by one agent and read
  row by row by the main session. The existing rows are unchanged.
- `data/stimulation_index.csv` (generated): 39 more rows, for the same entries; `tools/generate_tables.py` names the six sections.
- `tools/lint.py`: two more words for `study_kind` (`own search`, `own computation`); `healthy adults` is accepted only where the entry
  says healthy. `data/README.md`, `INDEX.md` and the header of file 14 say what the table covers now.

## 2026-12-26 — follow-up to run 4, final check: corrections

State: 1012 entries (A 146, B 654, P 5, E 79, L 4, C 23, X 70, F 31).

### Changed

- Content: NE-113 (three of the five experiments of one study added a binaural beat, not one; a result at 60 Hz added), NE-108 (population
  and methods as the sources state them), EF-072 (at 432 Hz two of the tests did not differ from no music), HM-017 (+12 dB, not +13 dB,
  for 100 Hz at 80 phon).
- `data/stimulation_findings.csv`: 415 rows. 61 rows recoded in `subjects` (new word `adults` for entries that do not say
  healthy), 14 rows corrected and 7 added after the check of a sample of 103 rows. `data/README.md` and `INDEX.md` now say that the table
  has no rows for NE-020…082.
- No grade changed.

## 2026-12-26 — follow-up to run 4: table of the findings of the stimulation entries

No entry changed.

### Added

- `data/stimulation_findings.csv`: 408 rows, one per finding of the 155 entries on stimulation (file 14 and three sections of
  file 07), coded from the entries, with the quoted words of the entry in every row. `data/README.md` says how it is coded and kept.
- `tools/lint.py`: every row must still quote its entry, carry its tags and state only figures of the entry.

## 2026-12-26 — follow-up to run 4: pooled analyses around NE-108, 40 Hz and thinking in healthy adults, the second study of EF-072

State: 1012 entries (A 146, B 654, P 5, E 79, L 4, C 23, X 70, F 31).

### Added

- NE-113 (40 Hz stimulation and thinking in healthy adults: controlled studies, mixed results). Nine source keys.

### Changed

- Content: NE-108 (the figures of the pooled analysis in full; two narrower pooled analyses, one of them with more tinnitus under
  stimulation and no effect on cognition; no grade changed), EF-072 (direction of the second study from its tables; what its correction
  concerns).
- Pointers only: NE-022, NE-023.
- `GAPS.md` section 24: follow-up with the search record. `SOURCES.md`: mode of JEBABLI-2025-ATHL and WU-2025-GAMMAMETA.

## 2026-12-25 — run 4, final check: corrections after verification and critique; measured bands of DMT; index of the stimulation entries

State: 1011 entries (A 146, B 654, P 5, E 79, L 4, C 23, X 69, F 31).

### Added

- NE-112 (isochronic tones: the clause that stood in NE-022, as an entry of its own).
- Measured bands of DMT: six rows in `data/ir_bands_collected.csv`, the new `data/uv_bands_collected.csv` (three rows), source key
  DEOLIVEIRA-2025-DMT; `data/molecule_octave_tones.csv` now holds 44 rows.
- `data/stimulation_index.csv`, generated from files 07 and 14: which entry on stimulation names which rhythm, region and method.
- `README.md`: how a sentence such as "no study was found" is to be read. `INDEX.md`: a row for substances and for molecules as tones.

### Changed

- Content: EF-042 (the measured infrared and ultraviolet bands of DMT and their octave values replace the statement that no bands could be
  read), EF-041 (DMT added), NE-022 (clause on isochronic tones moved to NE-112, a sentence that had become wrong removed, the pilot named),
  ST-252 (what the abstract reports, in full), ST-048 (interval, people in the pooled analysis, subgroups), ST-330 (single-blind), NE-184
  (exploratory trend added), EF-072 (what the abstract of the second study concludes), EF-131 (the review's own statement on efficacy).
- Pointers and remarks only: EF-001, EF-012, EF-030, NE-023, SP-053, SP-205.
- No grade of an entry was changed. The modes of three sources in `SOURCES.md` now name the full text that the checking agent or the main
  session read.

### Verification

- A checking agent compared 52 entries of part 2 with their PubMed records and found no wrong number and no wrong direction;
  details in `GAPS.md` section 24, "Final check".

## 2026-12-25 — run 4, part 2: brain rhythms, brain regions and their stimulation; teachings and products

State: 1010 entries (A 146, B 654, P 5, E 79, L 4, C 23, X 68, F 31).

### Added

- 166 entries: EF-042, EF-070…074, EF-100…103, EF-130…132, NE-100…111, NE-140…155, NE-180…190, ST-001…012, ST-040…058, ST-080…090, ST-120…134, ST-160…170, ST-200…208, ST-240…252, ST-280…292, ST-320…330. New file `knowledge/14-stimulation-other-routes-substances.md` (prefix `ST-`); three new sections in
  file 07; sections H to J in file 13.
- 232 source keys in `SOURCES.md`; `GAPS.md` section 24; routing rows in `INDEX.md`; file 14 in `README.md` and `LIESMICH.md`.
- EF-042 (whether the formula of a molecule can be turned into tones). Table `data/ir_bands_collected.csv` (11 sourced bands of caffeine and nicotine); `data/molecule_octave_tones.csv` now holds 35 rows.

### Changed (a clause was added; no existing statement and no grade was changed)

- EF-021, EF-041, NE-022, NE-023, NE-054.

## 2026-12-25 — run 4, part 1b: the website sengpielaudio.com (lecture sheets of E. Sengpiel)

State: 844 entries (A 143, B 535, P 5, E 79, L 4, C 23, X 34, F 21).

### Added

- 122 entries from 355 lecture sheets and pages: AU-028…029, DP-AIR-024…026, DP-COMP-024, DP-ELEC-006…014, DP-MIC-005…030, DP-ROOM-041…048, DP-SPK-041, DP-XFMR-010, HM-006…008, HM-018…019, HM-170, IN-024…028, IN-086, IN-130…155, IN-180, IN-190…191, SP-020…021, SP-037, SP-061…063, SP-076, SP-083, SP-102…103, SP-200…219. New sections: "I. Loudspeaker stereo and stereo recording: level and time differences" in file 02; "Stereo recording: microphone set-ups, recording angle, spot microphones",
  "Harmonics, overtones and partials" and "Equaliser regions of instruments (advice from lecture sheets)" in file 08.
- Eight collected tables in `data/`: `stereo_mic_systems.csv`, `stereo_coincident_recording_angle.csv`, `stereo_equivalence_spacing.csv`,
  `mic_first_order_patterns.csv`, `instrument_formants.csv`, `concert_halls.csv`, `instrument_sound_power.csv`, `q_bandwidth.csv`.
- `tools/inventory/sengpielaudio.csv`: 716 addresses (278 used, 77 read without a take-over, 361 not read).
- Checks of the formulas of these entries in `tools/verify.py`; source key SENGPIEL-SHEETS; three routing rows in `INDEX.md`; `GAPS.md` section 23.

### Changed (a clause was added; no existing statement and no grade was changed)

- AU-102, AU-150, DP-AIR-001, DP-AIR-003, DP-AIR-004, DP-COMP-021, DP-COMP-022, DP-MIC-001, DP-MIC-002, DP-ROOM-004, DP-TAPE-002, DP-TUBE-012, HM-090, HM-092, HM-163, IN-020, SP-001, SP-007, SP-008, SP-051, SP-052, SP-053, SP-054, SP-056, SP-060, SP-101.

## 2026-12-25 — run 4, part 1a: the website planetware.de (esoteric teaching "Cosmic Octave")

State: 722 entries (A 143, B 417, P 5, E 79, L 4, C 23, X 30, F 21).

### Added

- New file `knowledge/13-esoteric-teachings-fringe-claims.md` with the prefix `EF-`: EF-001, EF-002, EF-010, EF-011, EF-012, EF-020, EF-021,
  EF-030, EF-031, EF-040, EF-041, EF-050, EF-051, EF-060, EF-061. The claims carry grade F; the arithmetic on them is our own.
- IN-120 (history of the reference pitch), in a new section of file 08.
- Tables `data/cosmic_octave_tones.csv` (41 cycles), `data/octave_note_colours.csv` (12 notes) and `data/molecule_octave_tones.csv`
  (24 bands), generated; seven functions in `tools/ppk.py` with their rows in `tools/formula_checks.csv` and checks in `tools/verify.py`.
- `tools/inventory/planetware.csv`: the 117 addresses that were read and the entries that use them; `tools/lint.py` checks the file.
- `GAPS.md` section 23; eight source keys in `SOURCES.md`; routing rows in `INDEX.md`; file 13 in `README.md`, `LIESMICH.md`.

## 2026-12-25 — grade F for esoteric teachings and fringe claims (decision of the owner)

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 30, F 9).

### Changed

- `README.md`: new grade **F** (fringe or esoteric: a statement recorded as what its proponents say, never evidence; the entry begins with
  `Esoteric:` or `Fringe:`), how F and X differ, how inner tags work in an F entry, and the rule of use. `INDEX.md`, `LIESMICH.md` and
  `CLAUDE.md` rule 2 name the grade; `tools/lint.py` accepts it and rejects an F entry without one of the two words.
- Re-tagged, without new research and without a changed number: NE-050, NE-051, NE-052, NE-053, NE-054, NE-056, NE-079, NE-081, NE-082.
  The popular claim now stands first with grade F; the studies and the arithmetic behind it carry inner [X] and [B].
- DR-040 reworded: the name of a band of brain rhythms, of a planet or of a teaching may serve as a name where the owner decides so;
  no name or text states or implies an effect. The DSP remarks of NE-050, NE-056 and NE-081 follow it.

IDs whose content or grade changed: NE-050, NE-051, NE-052, NE-053, NE-054, NE-056, NE-079, NE-081, NE-082 (first grade X → F), DR-040.

## 2026-12-24 — the baseline of the check of text against tables reviewed (decision of the owner)

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39); no entry changed.

### Changed

- `tools/text_table_baseline.csv`: new column `review` with a mark for each of its 172 numbers and 34 lines
  (2 open: NE-032, AU-080; `GAPS.md` section 22 has the counts and the open points).
- `tools/check_text_tables.py` reads, keeps and prints the marks; a new number is written as `unreviewed`; an unknown mark is an error.
  `CLAUDE.md` rule 6 and `LIESMICH.md` say so.

## 2026-12-24 — DP-COMP-023 shortened, the detector experiment writes a second table

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39); no ID and no grade changed.

### Changed

- DP-COMP-023: 2343 characters before, 2238 after; no number added; the 9 numbers that left it (ripple at a release of 50 ms, two third
  harmonics, the one-pole RMS detector with a time constant of 3 to 5 periods) stand in the two tables. The statements are the same.
- `tools/experiment_detectors.py`: what it printed about a release of 3 to 5 periods and about the release that a given ripple needs is
  now written as a second table; the first table is unchanged byte for byte.

### Added

- `data/detector_release_in_periods.csv` (14 rows), pinned in `tools/verify.py` like the other tables of the experiments, with checks of
  the figures that DP-COMP-023 quotes from it.

## 2026-12-24 — the longest entries shortened, their figures moved into tables (decision of the owner)

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39); no ID and no grade changed.

### Changed

- Shortened (33984 characters before, 26755 after; no number added; 188 numbers left the texts, 164 of them
  stand literally in the tables behind the entries, the other 24 were looked up one by one: `GAPS.md` section 22):
  DP-TUBE-016, SP-036, DP-SPK-013, DP-SPK-034, SP-075, SP-019, SP-115, HM-149, AU-010, HM-089, SP-011, DP-SPK-010, SP-035, DP-TUBE-015, HM-168. The statements are the same; SP-011 and SP-019 no longer repeat each other's figures.
- `data/tube_model_check.csv`: new last column `ia_solved_deviation_pct`: for the twelve worked-out points the deviation of the plate
  current when the stage is solved with the model's own currents (DP-TUBE-016 printed the range; `tools/verify.py` worked it out).
- `data/perception_catalogue.csv`, row `synchronisation_ioi_range`: the doubt about its lower limit, which HM-149 carried, stands in
  the column `doubt`.

### Added

- `data/sphere_near_field.csv` (generated, 5 rows): the series of SP-019 for a distant source and for
  sources 100, 5, 2 and 1.5 radii away (largest low-frequency level difference, delay at 90°).
- `data/dummy_head_vs_sphere_summary.csv` (generated from the two tables of the evaluation, 35
  rows): the figures of SP-036 over bands and azimuths, each with the columns it was worked out from.
- `tools/verify.py`: the new column and the two tables are held against the values that the checks work out themselves.

## 2026-12-24 — rule of use for own computations (decision of the owner)

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39); no entry changed.

### Changed

- `README.md`: own computations published with script and table (AU-010, AU-066, DP-COMP-023, HM-089, SP-036, SP-075) carry grade B for the arithmetic only; their
  figures are regression values for tests, not thresholds of audibility. `INDEX.md`: the line on trust levels says the same.
  `GAPS.md` section 22: the decisions after the critique.

## 2026-12-24 — restructuring at the end of run 3: file 12 for interfaces, nine entries shortened

State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39); no ID and no grade changed.

### Changed

- New file `knowledge/12-interfaces-seeing-hearing.md`: CM-001…004, CM-007…009, CM-020…033, CM-040…046, CM-050…056, CM-060…068,
  CM-070…073, CM-080…083 and CM-090…106 moved there from file 07 with unchanged text (69 entries). File 07 is now "Auditory
  neuroscience, brain rhythms and popular claims".
- Shortened (figures that stand in the table rows were taken out of the text; no figure added): NE-010, CM-022, CM-033, CM-062, CM-063, CM-065, CM-066, DP-COMP-023, CM-064.
- Order of clauses only (source list in front of the clause without a source): DP-AIR-002, DP-AIR-004, DP-AIR-021, DP-TUBE-005, DP-TUBE-007, DP-TUBE-009, DP-TUBE-010, DP-TUBE-011, DP-TUBE-013, DP-XFMR-002, DP-XFMR-003, DP-BBD-001, DP-BBD-003, DP-ELEC-002, DP-ELEC-004, DP-VA-003, DP-VA-005, AU-121, DP-AMP-015.
- `INDEX.md`: four rows for interfaces, wording and "start with" of seven other rows, the list of files. `README.md`, `LIESMICH.md`:
  the list of files. `tools/verify.py` reads both files for the check of the catalogue. `tools/lint.py`: a note on long entries.

## 2026-12-24 — run 3, stage 4: second reading of 49 entries and critique of the whole run

Three verifying agents read 49 entries of this stage a second time at sources; one critic without web access read the whole base
against itself (`GAPS.md` section 22). State: 706 entries (A 143, B 413, P 5, E 79, L 4, C 23, X 39).

### Changed

- Entries (47): HM-001, HM-016, HM-050, HM-060, HM-063, HM-082, HM-086, HM-089, HM-127, HM-181, SP-006, DP-SPK-020, DP-SPK-033, DP-MIC-003, DP-TUBE-002, DP-TUBE-003, DP-TUBE-006, DP-COMP-023, DP-ELEC-003, DP-VA-006, AU-010, AU-023, AU-062, AU-066, AU-142, AU-150, BC-102, BC-302, HH-008, HH-023, LP-006, LP-022, LP-025, NE-079, NE-082, CM-091, CM-095, CM-097, CM-099, CM-104, CM-105, IN-007, IN-100, DR-005, DR-012, DR-016, DR-018.
- Grade: CM-095 (A to B), CM-104 (A to B) (sources read in part).
- Figures or statements corrected: HM-082 (form of the shelf of K-weighting and its fourth constant), DP-COMP-023 (a second attack
  time; harmonics of the compressed tone), AU-010 (cubic clipper, drive), AU-062, DP-SPK-033, HM-016, CM-095, CM-097, CM-099,
  CM-105, LP-025, LP-006, LP-022, HH-023, NE-079, NE-082, HM-001, HM-050, DP-TUBE-006, BC-102, DP-ELEC-003, AU-023.
- `data/detector_time_constants.csv` and `tools/experiment_detectors.py`: two new columns (third harmonic and sum of harmonics of a
  tone compressed 4:1) with their controls. `data/crossmodal_catalogue.csv`: conditions added to 16 rows, one new row (581 rows).
  `data/k_weighting.json` and `tools/ppk.py`: the exponent of the band gain of the shelf is a named constant.
- `tools/verify.py`: checks for the corrected entries; two tolerances tightened (HM-024, HM-026). `tools/formula_checks.csv`:
  `driver_recomputed` is a consistency check, not a comparison with a printed value.
- `INDEX.md`: reminders 6, 7 and 8 and one task row. `GAPS.md`: lists of sections 4, 5, 7 and 8. `LIESMICH.md`: grades and checks.
  `SOURCES.md`: two sources added, bibliographic details of 14 rows.

## 2026-12-24 — run 3, stage 4, part D: four own computations

State: 706 entries (A 145, B 411, P 5, E 79, L 4, C 23, X 39).

### Added

- AU-010 (aliasing of saturation curves by oversampling factor), AU-066 (how far ahead linear-phase filters ring), DP-COMP-023 (what
  the time constants of level detectors do to a steady tone), HM-089 (loudness of signals with equal LUFS in a model of hearing).
- `tools/experiment_aliasing.py`, `tools/experiment_prering.py`, `tools/experiment_detectors.py`, `tools/experiment_loudness.py` and
  their tables in `data/`; `tools/verify.py` pins the tables and reads the figures of the entries from them.

### Changed

- HM-086 (reworded: the computation of HM-089 does not show that the level measure under-reads bass-heavy material); pointers in
  DP-COMP-004, AU-009 and AU-061. `INDEX.md`, `data/README.md`, `SOURCES.md` (two libraries).

## 2026-12-24 — run 3, stage 4, part A: formulas against printed values

State: 702 entries (A 145, B 407, P 5, E 79, L 4, C 23, X 39).

### Added

- `tools/ppk.py`: `k_weighted_sine_power`, `power_to_lkfs`, `window_powers`, `gated_loudness_lkfs`, `loudness_range_lu` (HM-080, HM-084, HM-085).
- `tools/verify.py`: 75 checks, 73 of them against printed values; 90 existing checks marked as comparisons with printed values;
  the inventory `tools/formula_checks.csv` (one row per function of `tools/ppk.py`) and its check.
- `tools/check_text_tables.py` with `tools/text_table_baseline.csv`; it runs with the other checks (`CLAUDE.md` rule 6, the workflow).

### Changed

- One sentence on what was compared with what: HM-020, HM-021, HM-023, HM-025, HM-028, HM-029, HM-080, HM-084, HM-085, HM-090, SP-010, SP-011, DP-AIR-010, DP-SPK-032, AU-101, NE-022, IN-081.
- `data/perception_catalogue.csv`: eleven rows name the entry that quotes them (HM-142, HM-182, IN-081, IN-083, SP-002).
- `tools/lint.py` also scans `tools/*.csv`. `README.md`, `CLAUDE.md`, `INDEX.md`, the workflow: the new checks.

## 2026-12-24 — run 3, stage 4, part E: interfaces and further popular claims

Two collections of research agents (`GAPS.md` section 22). State: 702 entries (A 145, B 407, P 5, E 79, L 4, C 23, X 39).

### Added

- CM-056 (the look of plug-ins: no study found), CM-090…094 (a picture that helps hearing), CM-095…099 (the picture taking over:
  dominance, capture of position), CM-100…102 (colour as a code, contrast), CM-103…106 (meters and warnings as displays).
- NE-070…082 (the "Mozart effect", noise for sleep and attention, subliminal and backward messages, "solfeggio" tones, music for
  learning).
- `data/crossmodal_catalogue.csv`: 140 rows in the groups `av_benefit`, `visual_dominance`, `spatial_capture`, `colour_coding`,
  `meter_behaviour`, `plugin_look` and `popular_claims` (580 rows now); three sources read from copies name their address of record in `note`.

### Changed

- NE-022 (isochronic tones: looked for twice), NE-053 (a second text on 528 Hz, a preprint), DR-040 (more words, more entries named).
- `STANDARDS.md`: WCAG criteria 1.4.1, 1.4.3 and 1.4.11, ITU-R BS.1771, IEC 60268-18, MIL-STD-1472. `INDEX.md`, `data/README.md`: the new
  entries and groups. `tools/verify.py`: counts of the table and eight checks of the new entries against their rows.

## 2026-12-24 — run 3, stage 4, part C: the remaining entries without a source in files 01, 02, 03, 04 and 07

Two research agents checked 48 entries clause by clause (`GAPS.md` section 22). State: 671 entries (A 135, B 396, P 5, E 79, L 4, C 23, X 29).

### Changed

- Grade and text: HM-126 (C to B), HM-181 (C to B), SP-018 (C to A), SP-052 (C to B), SP-056 (C to B), SP-101 (C to B), SP-111 (C to B), DP-ROOM-002 (L to B), DP-ROOM-003 (C to B), DP-ROOM-020 (C to B), DP-SPK-020 (L to B), DP-SPK-025 (C to B), DP-SPK-032 (C to B), DP-SPK-033 (C to B), DP-MIC-002 (C to B), DP-MIC-003 (C to B), DP-COMP-004 (C to B), DP-COMP-020 (C to B), DP-ELEC-001 (C to B), DP-ELEC-003 (C to B), DP-ELEC-005 (C to B), DP-VA-006 (C to B), AU-022 (C to B), AU-023 (C to X), AU-083 (C to B), AU-103 (C to B), AU-111 (C to B), AU-140 (C to B), AU-141 (C to B), AU-142 (C to B), AU-150 (C to B), AU-200 (C to B), NE-001 (C to B), NE-002 (C to B), NE-003 (C to B).
- Text only, grade unchanged: HM-015, HM-016, HM-062, HM-100, CM-003.
- Figures or statements corrected: DP-ELEC-003 (slew rate and bandwidth of the current data sheet; cause of the falling treble),
  DP-SPK-025 (onset of cone breakup), DP-COMP-004 (30–50 ms instead of 20–50 ms), NE-003 (11,000 instead of 12,000 outer hair cells),
  DP-SPK-020, DP-SPK-032, DP-SPK-033, DP-VA-006, HM-181, AU-022, AU-150. AU-023 is graded X now.
- `STANDARDS.md`: title and status of ITU-R BT.1702; note on ATSC IS-191. `tools/lint.py`: one more name that only looks like an entry ID. `GAPS.md`: the lists of sections 3 and 8 follow the new state.
- `SOURCES.md`: 50 sources added; its section of stage 4 now covers files 01 to 09. `tools/verify.py`: arithmetic of
  DP-ELEC-001, DP-ELEC-003, DP-COMP-004, DP-SPK-032, DP-VA-006, DP-MIC-002, HM-015, HM-062, AU-083, AU-111, AU-142, SP-052, SP-056.

## 2026-12-24 — run 3, stage 4, part B (last part): hearing health and listening practice checked at sources

One research agent checked the unsourced entries of file 06 clause by clause (`GAPS.md` section 22). State: 671 entries (A 134, B 363, P 5, E 79, L 6, C 56, X 28).

### Changed

- Grade and text: HH-009 (C to B), HH-010 (C to B), HH-023 (C to B), HH-040 (C to B), LP-006 (C to B), LP-020 (C to B), LP-022 (C to B), LP-023 (C to B), LP-025 (C to A), LP-040 (C to B).
- Text only, grade unchanged: HH-008, HH-011, HH-021, HH-022, HH-025, HH-041, HH-042, LP-024.
- Statements corrected: HH-009, HH-023, HH-040, LP-006, LP-022, LP-025, LP-040. HH-008: its unchecked clause now names two sources.
- `SOURCES.md`: 33 sources added.

## 2026-12-24 — run 3, stage 4, part B (second half): bone conduction, vibration, ultrasound and tissue checked at sources

Two research agents checked the unsourced entries of file 05 clause by clause (`GAPS.md` section 22). State: 671 entries (A 133, B 354, P 5, E 79, L 6, C 66, X 28).

### Changed

- Grade and text: BC-013 (C to B), BC-014 (C to B), BC-016 (C to B), BC-017 (C to B), BC-019 (L to B), BC-021 (C to B), BC-060 (L to A), BC-061 (L to B), BC-062 (L to A), BC-064 (C to B), BC-065 (C to B), BC-066 (C to B), BC-100 (C to B), BC-110 (C to B), BC-111 (C to B), BC-120 (C to B), BC-121 (C to B), BC-200 (C to B), BC-201 (C to B), BC-203 (C to B), BC-204 (C to B), BC-205 (C to B), BC-206 (C to B), BC-207 (C to B), BC-211 (C to B), BC-212 (C to B), BC-302 (C to B), BC-303 (C to B), BC-306 (C to B).
- Text only, grade unchanged: BC-018, BC-304.
- Figures corrected: BC-013, BC-016, BC-064, BC-066, BC-100, BC-110, BC-111, BC-200, BC-204, BC-211, BC-302, BC-303.
- Unchanged: BC-011, BC-063, BC-071 (not reached).
- `SOURCES.md`: 58 sources added. `tools/verify.py`: checks for BC-060, BC-110, BC-111, BC-121, BC-201, BC-203, BC-204.

## 2026-12-24 — run 3, stage 4, part B (first half): instruments, voice, synthesis, transducers, gear and REAPER checked at sources

Two research agents checked the entries of files 08 and 09 clause by clause (`GAPS.md` section 22). State: 671 entries (A 131, B 327, P 5, E 79, L 10, C 91, X 28).

### Changed

- Grade and text: IN-001 (L to A), IN-002 (L to A), IN-003 (L to A), IN-004 (L to B), IN-005 (C to A), IN-006 (C to B), IN-007 (C to B), IN-008 (C to B), IN-020 (C to B), IN-022 (C to B), IN-023 (C to B), IN-040 (L to B), IN-041 (L to B), IN-043 (C to B), IN-060 (L to B), IN-061 (L to B), IN-080 (L to B), IN-082 (L to B), IN-083 (L to B), IN-084 (L to B), IN-085 (C to B), IN-100 (L to B), IN-101 (C to B), GD-001 (L to B), GD-002 (L to B), GD-005 (L to B), GD-006 (L to A), GD-007 (L to B), GD-009 (L to B), GD-010 (C to B), GD-020 (L to B), GD-021 (C to B), GD-022 (C to B), GD-023 (L to B), GD-024 (L to B), GD-025 (C to B), GD-026 (C to B), GD-040 (L to A), GD-041 (L to A), GD-042 (L to A), GD-043 (L to B), GD-044 (L to A), GD-045 (L to A), GD-046 (L to A), GD-047 (C to B), GD-048 (C to B).
- Text only, grade unchanged: IN-021, IN-042, IN-044, GD-008.
- Wrong before: IN-100 (the 3:1 rule). Figures corrected: IN-008, IN-020, IN-041, IN-080, IN-085, GD-005, GD-020, GD-025, GD-026, GD-042, GD-045.
- Unchanged: IN-062, IN-081 (no usable source), GD-003, GD-004, GD-027, GD-028 (sourced before).
- `SOURCES.md`: 69 sources added (section of run 3, stage 4). `tools/verify.py`: checks for IN-020, IN-040, IN-060, GD-006 and GD-025.

## 2026-12-24 — seeing and hearing: wording of two sections, small corrections after the critic

State: 671 entries (A 120, B 292, P 5, E 79, L 39, C 108, X 28), grades unchanged.

### Changed

- CM-062: the numbers of channels matched with each design added (from the rows of the table; no new source).
- CM-071, CM-072: a pointer to the remark that stands at CM-073.
- `data/crossmodal_catalogue.csv`: 47 rows of 13 sources that were read from a copy (course page, wiki attachment, library
  proxy, file store, sharing platform) say so in the column `note`; no figure changed.
- `GAPS.md` sections 20 and 21: opening sentences reworded, two lines on the working of the agents removed, the line on copied
  addresses made exact.
- `STANDARDS.md`: the two rows on WCAG success criterion 2.3.1 merged into one.

## 2026-12-24 — follow-up of seeing and hearing: second reading, EBU R37 in its own text, displays, meters and labels

Chosen by the owner on 2026-12-24. A re-check agent read the entries that had been read once and looked for two broadcast standards; a
collecting agent searched for studies on displays, meters, labels and eye movements in audio production (`GAPS.md` section 21).
State: 671 entries (A 120, B 292, P 5, E 79, L 39, C 108, X 28).

### Added

- DR-040 (file 10, new section F): a proposal on words about brain and health in names, manuals and marketing.
- CM-063…068 (file 07, interfaces of audio software): mixing with and without the screen; the kind of meter and the level that is set;
  finding a named track by text, colour or symbol; labels, icons and colour in general; eye movements; editing speech by transcript or waveform.
- `data/crossmodal_catalogue.csv`: 440 rows now (64 rows of the targeted search, group `labels` new; six rows with the mean cost per experiment
  behind CM-028; one row for the second experiment behind CM-041; two rows of a third source for the ATSC limit).

### Changed (content, grade or both)

- Entries: CM-002, CM-003, CM-004, CM-006, CM-007, CM-022, CM-023, CM-024, CM-025, CM-028, CM-029, CM-030, CM-033, CM-040, CM-041, CM-042, CM-043, CM-046, CM-051, CM-052, CM-054, CM-055, CM-060, CM-061, CM-062, CM-063, CM-064, CM-065, CM-066, CM-070, CM-071, CM-072, CM-073, CM-080, CM-081, DR-015, DR-016, DR-017, DR-018, NE-008, NE-009, NE-021, NE-030, NE-033, NE-035, NE-040, NE-041, NE-042, NE-051, NE-052, NE-056, NE-060.
- Grades: none; inside CM-002 the EBU clause is grade A now (read in the EBU's own text), and the clause of CM-028 on spoken letters as well.
- Corrected after the second reading: CM-028 (cost of an odd tone 13–55 ms, not 38–65 ms), NE-033 (14 % is a spread of reaction times, not a
  gain between phases; quantity `reaction_time_gain_at_favourable_delta_phase` renamed to `reaction_time_fast_against_slow_quarter`), NE-030
  (three speeds in the second study), CM-040 (people per condition; sudden appearances), CM-042 (kind of search), CM-080 (which group sizes
  do not add up; the task was not speeded).
- Corrected after the targeted search: CM-062 and CM-033 no longer say that nothing exists on screens and meters in mixing (CM-063, CM-064);
  DR-017 and DR-018 reworded accordingly (names of tracks stay visible, colour for groups, symbols in addition).
- `data/crossmodal_catalogue.csv`: cells corrected in the rows of nine sources, the four rows of EBU R37 now rest on the recommendation itself,
  authors and titles of ten sources completed.
- After the critic (an agent without web access that read the unpublished state; `GAPS.md` section 21): CM-046 corrected (the exempt
  area of flashing is a quarter of the 10° field); CM-065, CM-024, CM-033, NE-056, NE-008, NE-035 and DR-015…018 reworded; openings and
  remarks of further entries narrowed to what their rows hold; `README.md` rule 2, two rows of `INDEX.md` and `LIESMICH.md` extended;
  `data/eeg_band_tempo_rates.csv` and `data/eeg_band_low_pitches.csv` regenerated without the 432 Hz columns and with a column that
  carries the disclaimer; in the catalogue one row added, the tiers of two press texts and of one paper set anew, notes added to rows
  whose entries said more than the row.
- `INDEX.md`, `data/README.md`, `SOURCES.md` (row of CROSSMODAL-CATALOGUE), `STANDARDS.md` (EBU R 037 read; ATSC IS-191 dated),
  `GAPS.md` (section 21; sections 2, 5 and 20 updated), `tools/verify.py` (new counts and checks for the added rows and entries).

## 2026-12-24 — seeing and hearing, attention, interfaces of audio software, brain rhythms

Requested by the owner on 2026-12-23. Collected that day by three research agents and compared at the sources by a verifying agent (read-only;
221 searches, 307 page reads); worked into the base on 2026-12-24 (`GAPS.md` section 20). State: 664 entries (A 118, B 288, P 5, E 78, L 39, C 108, X 28).

### Added

- File 07, brain: NE-030…035 (rhythm, beat and tempo), NE-040…045 (steady-state responses to sound, light and touch; earliest cortical activity
  by sense), NE-050…056 (popular claims on tempo, drumming, 432 Hz, 528 Hz, 7.83 Hz; the plain arithmetic between band limits, tempo and pitch;
  the claim that notes or tempi match bands or regions), NE-060 (music and dopamine).
- File 07, seeing and hearing: CM-020…033 (attention between seeing and hearing, with a summary of what the evidence does and does not show),
  CM-040…046 (what draws the eye; limits for flashing content), CM-050…055 (what is seen or known and the judgement of sound), CM-060…062
  (interfaces of audio software), CM-070…073 (simultaneity of picture and sound), CM-080…083 (correspondences between seeing and hearing).
- File 10: DR-015…019 (proposals for interfaces, grade E).
- `data/crossmodal_catalogue.csv` (366 rows from 129 addresses, columns as in the first catalogue); `data/eeg_band_tempo_rates.csv` and
  `data/eeg_band_low_pitches.csv` (generated; arithmetic only); `tools/ppk.py`: `eeg_band`; `tools/generate_tables.py`: the two tables;
  `tools/verify.py`: the form of the new catalogue, the link between its rows and the entries that cite it, figures of the entries against
  the table and against counts of the papers, the arithmetic of NE-055.

### Changed (content, grade or both)

- Entries rewritten from sources: CM-002, CM-003, CM-004, CM-005, CM-006, CM-007, CM-008, CM-009, NE-007, NE-008, NE-009, NE-020, NE-021, NE-022, NE-023.
- Grades: CM-002 L to B; CM-003 L to B; CM-004 L to B; CM-005 L to B; CM-006 L to B; CM-007 C to A; CM-008 C to X; CM-009 C to A; NE-007 L to A; NE-008 L to B; NE-009 L to A; NE-020 C to A; NE-021 C to A.
- Corrected against what the base said before: NE-020 (limits as the clinical glossary defines them: alpha 8–13, beta 14–30, gamma above 30 to
  80 Hz), CM-009 (72 % across 25 languages, not about 95 %), CM-007 (the fused percept occurs in 37 % of trials on average), CM-008 (the optimal
  weighting is contested), CM-004 (57 ms is the spacing that was used, not a threshold; the number of observers is not confirmed), CM-002 (the
  ATSC figures apply at the encoder input; end-to-end figures added), NE-023 (the controlled trial missed its primary endpoint), NE-022 (the
  review of EEG studies added).
- `INDEX.md`: one new task row (interfaces that do not get in the way of listening), three rows extended. `README.md`, `data/README.md`:
  descriptions. `SOURCES.md`: key CROSSMODAL-CATALOGUE; WCAG-231 completed. `STANDARDS.md`: ITU-R BT.1702-3 and WCAG 2.2 checked; EBU R37
  and ATSC IS-191 moved from "recalled" to "checked" with what was and was not read. `GAPS.md`: section 20; additions to sections 2, 4 and 5.

## 2026-12-23 — follow-up of the open check points of research run 3, stage 3

Requested by the owner on 2026-12-23. Three re-check agents (read-only; 109 searches, 165 page reads) went through what the verification of
the stage had not reached (`GAPS.md` section 19). State: 601 entries (A 81, B 266, P 5, E 72, L 47, C 113, X 17).

### Changed (content, grade or both)

- Entries: AU-009, AU-026, AU-040, AU-047, AU-048, AU-064, AU-081, AU-122, AU-123, AU-126, AU-154, DP-TUBE-016, HM-160, SP-011.
- Grade B to A: AU-040, AU-081, AU-122, AU-123 (the full papers were read again; figures the same in two or more passes).
- Corrected at the source: AU-009 (no 6 dB for ADAA near the Nyquist frequency in the note), AU-040 and AU-047 (one narrow group-delay peak at a time;
  negative peaks only slightly more audible), AU-081 (conditions; drums and keyboard are the exception; the paper's air path of a wedge is longer than
  the distance allows), AU-122 (units tested), AU-123 (test signals), AU-126 (the patent reports a listening test), AU-154 and AU-064 (what the
  sources do not state), HM-160 (range of the fit, basis of the later figure), SP-011 (Kuhn's abstract added, new key KUHN1977).
- DP-TUBE-016: the twelve worked-out points were recomputed by a second reader; the entry now says that the model is evaluated at voltages that follow
  from the sheet's currents, and where the models settle when the printed circuit is solved with their own currents; one row's +32 % depends on where
  its screen is fed from. `tools/generate_tables.py`: the text of three derivations (`DERIVED_POINTS`); `data/tube_model_check.csv` regenerated
  (column `derived_from` of three rows; no figure changed).
- `data/perception_catalogue.csv`: the two listener groups of one thesis exchanged back (eight rows; ten listeners per group), the listeners of one
  row corrected, conditions completed in the rows of four sources (Lester & Boley; Schacknow & Raab; Moore, Glasberg & Peters; ten Hoopen and
  others), doubts cleared where a second reading confirmed a table, authors, year and title of 20 addresses completed, one historical figure moved
  from tier `weak` to `secondary` with a second source. `data/modulation_thresholds.csv`: one carrier
  corrected, two notes.
- `SOURCES.md`: JESTEADT1977 and KUHN1977 added; LESTER2007, NIELSEN2003, US9661438, VICANEK-AA, MOORE2016, LISKI2021, KORHOLA2008, MSU-DISPERS,
  MIT-KEMAR, PERCEPTION-CATALOGUE and AUTOEQ-DATA completed.
- `GAPS.md`: section 19 (this follow-up); section 16 (what the measurement sources state on the use of their data); section 17 (the settled
  currents); section 15 (tables no longer doubtful).
- `tools/verify.py`: the settled currents of the twelve worked-out tube points, the conversion of Weber fractions in dB into level steps, the air
  path of a wedge, the ratio of the low-frequency ITD to Woodworth's formula.

## 2026-12-23 — Ampeg SVT and B-15-N: factory drawings read

Requested by the owner on 2026-12-23. 601 entries (A 77, B 270, P 5, E 72, L 47, C 113, X 17).

### Changed

- DP-AMP-056 (four SVT stages added), DP-AMP-060, DP-AMP-070, DP-AMP-075, DP-AMP-080: Ampeg rows now grade A. Corrected: output capacitors of the SVT inverter 0.1 µF (not 0.01 µF), feedback of the SVT from the 4 Ω output, rectifier and screen supply of the SVT.

### Added

- DP-AMP-067 (tone network), DP-AMP-068 (SVT mid control), DP-AMP-073 (two inverters), DP-AMP-077 (level plan of the SVT power amplifier), DP-AMP-085 (bass amplifiers compared); two rows in `data/amp_tone_stacks.csv`, two recipes, 2 source rows.

## 2026-12-23 — research run 3, stage 3, part 6: corrections after the verification of the stage

A verification agent (read-only; 42 searches, 45 pages read) checked parts 2 to 4; its findings are applied here (`GAPS.md` section 18).
State: 596 entries (A 73, B 270, P 5, E 71, L 47, C 113, X 17).

### Changed (content, grade or both)

- Entries: AU-027, AU-049, AU-064, AU-125, AU-150, DP-TUBE-016, HM-149, HM-150, HM-168, HM-169, NE-010, SP-002, SP-003, SP-011, SP-012, SP-019, SP-035, SP-036, SP-074, SP-075.
- Grade C to B: SP-019 (the series was derived a second time, equals a second implementation and reproduces printed figures; new key AARONSON2014).
  Inner clause X to B: SP-035 (the fit behind the radius of 11.5 cm was read: it used low-frequency ITDs).
- Corrected at the source: SP-011 (at high frequencies the ITD is that of the Woodworth model; two thirds of the low-frequency limit holds near the
  front only), six catalogue rows (thresholds of H1−H2 of a voice, quantity `h1_h2_jnd`, before `spectral_slope_jnd`), HM-149 (tapping ahead of the
  beat: musicians and untrained people), HM-150, HM-168 and AU-150 (eight listeners), NE-010, SP-002, SP-003, SP-074, AU-027, AU-049, AU-064, AU-125,
  DP-TUBE-016 (rows against points; one cathode-bias row; the screen equation near cut-off).
- SP-036 and SP-075 are written from their tables. Both evaluations were produced again: manikin and models are now averaged over a band in the same
  way (ILD figures move by up to 0.1 dB), the onset ITD is also listed for thresholds of −10 and −30 dB, band means of the headphone curves are
  integrated exactly (values per curve move by up to 0.1 dB), and `data/headphone_spread.csv` gained four kinds of rows (one value per model name, two
  curves of one group, share inside ±4 dB, file names with a variant) and the column `share_pct`. The headphone evaluation still uses all 6815 curves of 22 sources.
- `data/perception_catalogue.csv`: authors and titles of 79 rows from eight addresses completed, conditions and listeners of 19 rows corrected.
- `SOURCES.md`: AARONSON2014 added; MICHEYL2012, CAPPE-EVAL, ARXIV-2005.10228, MOUTERDE2024, KORHOLA2008, CROGHAN2013, HARTMANN2014, MIT-KEMAR and
  AUTOEQ-DATA completed.
- `tools/verify.py`: independent references for SP-019 (printed figures), GD-028 (the filter from its poles) and DP-TUBE-016 (three more rows step by
  step, a set comparison for KG2); the four tables of the evaluations pinned by their hash; the two evaluation scripts are run again when the
  measurements are at hand.

## 2026-12-23 — research run 3, stage 3, part 5: tube model check at rows that print a resistor instead of a voltage

Owner's decision of 2026-12-23: work the missing voltages out and mark such comparisons. State: 596 entries (A 73, B 269, P 5, E 71, L 47, C 114, X 17).

### Changed (content)

- DP-TUBE-016: 92 comparisons instead of 80; the 80 are unchanged. Twelve new ones at points whose grid voltage (eight rows with a cathode
  resistor) or screen voltage (four rows with a screen resistor) was worked out from the resistor, the supply and the printed currents: EL34 with
  Koren's set 0 to +32 %, with Reefman's set for the triode-connected tube −16 %; EF86 with Reefman's set for the triode-connected tube −47 %.
- `tools/generate_tables.py`: `DERIVED_POINTS` (the recipe of each such row) and `derived_point`; `data/tube_model_check.csv`: column
  `derived_from` added at the end; `tools/verify.py`: counts, ranges with printed and with worked-out voltages apart, one worked-out row step by step.
- `GAPS.md`: section 17 (rows still left out, what the worked-out points assume); section 16 records the owner's decision to publish the
  headphone table per model. `data/README.md`: one row.

## 2026-12-23 — research run 3, stage 3, part 4: the model check of the tube parameter sets, extended

Owner's decision of 2026-12-23. State: 596 entries (A 73, B 269, P 5, E 71, L 47, C 114, X 17).

### Changed (content)

- DP-TUBE-016: the check now covers typical-operation rows of the data sheets (single-ended and push-pull, currents per tube) and sets for
  triode-connected power tubes: 80 comparisons instead of 53, the earlier ones unchanged. New figures for 6L6GC, 6550, EL34 and KT88, the 6SL7
  named, and the screen currents of Koren's pentode sets compared for the first time (far off: fit KG2 before relying on it).
- `tools/generate_tables.py` (`tube_model_check`), `data/tube_model_check.csv` (three columns added at the end: `sheet_operation`,
  `sheet_connection`, `tubes_in_sheet_row`), `tools/verify.py` (counts, ranges per set, one new row worked out step by step).
- `data/README.md`: one row; `GAPS.md`: section 17.

## 2026-12-23 — research run 3, stage 3 (hearing), part 3: the exact sphere and two own evaluations

Owner's decisions of 2026-12-23: evaluate a measured dummy head against the sphere models and an open collection of headphone measurements; keep
scripts and results here, not the measurements; publish the headphone figures per model as well. Written and run by the main session; no second reader
yet (`GAPS.md` section 16). State: 596 entries (A 73, B 269, P 5, E 71, L 47, C 114, X 17).

### Added

- SP-019 (grade C, one clause grade B): the exact series for the pressure on a rigid sphere, for near and distant sources, with
  `ppk.sphere_terms`, `ppk.sphere_pressure` and `ppk.sphere_interaural`; figures of a paper on the dependence on distance.
- SP-036 (grade B): one measured manikin against the exact sphere, the two ITD formulas and the head-shadow filter; the ITD read off in three ways and
  the radius that fits each; `tools/evaluate_dummy_head.py`, `data/dummy_head_vs_sphere.csv` (37 rows), `data/dummy_head_vs_sphere_errors.csv` (30 rows).
- SP-075 (grade B): spread of bass, upper mid and treble between headphone models, the disagreement of two sources on one model, and five makers;
  `tools/evaluate_headphones.py`, `data/headphone_spread.csv` (322 rows), `data/headphone_models.csv` (646 rows).
- `tools/ppk.py`: also `head_shadow_filter` (SP-013). `tools/verify.py`: checks of the series against the limits of SP-010 and SP-011 and against the
  figures of the paper, and of every figure of SP-036 and SP-075 against the tables.
- `SOURCES.md`: five keys (one paper, two data sets, two own evaluations).

### Changed (text only, no grade changed)

- SP-011: a clause computed with the series: at 90° the high-frequency phase delay stays near Woodworth's formula; the two-thirds limit holds near the front.
- SP-015: figures of the evaluation added to the advice (magnitude-only shadow filter against minimum-phase filter).
- Pointers to the new entries: SP-012, SP-013 (also names the code), SP-018, SP-035, SP-074.
- `INDEX.md`: two task rows; `data/README.md`: four rows; `GAPS.md`: section 16, two remarks in section 15.

## 2026-12-23 — research run 3, stage 3 (hearing), part 2: tables and facts on artefacts

Owner's decision of 2026-12-23: merge the collections of the research agents. The agents read their sources through a summarising fetch tool; the main
session read every collected row and every proposed line, classified the rows and re-read one source itself (HM-169). No second reader has checked the
rows at their sources yet (`GAPS.md` section 15). State: 593 entries (A 73, B 267, P 5, E 71, L 47, C 113, X 17).

### Added

- `data/perception_catalogue.csv` (649 rows: smallest audible changes and key figures in the groups sound, space, time and rhythm, body, heads and
  headphones), `data/modulation_thresholds.csv` (34 rows), `data/timbre_words.csv` (154 rows), each row with source, address, mode, date and the column
  `tier`; the generated `data/frequency_dl_model.csv` (168 rows).
- Entries that describe the tables: HM-128, HM-149, HM-150, HM-168, SP-035, SP-074, SP-115, NE-010 (grade B).
- HM-169 (grade A): frequency difference limen of pure tones as a function of frequency, duration and level, with `ppk.frequency_dl_hz`.
- Artefacts, from sources read by a research agent: AU-007, AU-008, AU-009, AU-026, AU-027, AU-047, AU-048, AU-049, AU-050, AU-064, AU-065, AU-122, AU-123, AU-124, AU-125, AU-126, AU-152, AU-153, AU-154, GD-027, GD-028.
- `tools/ppk.py`: `frequency_dl_hz`, `level_dl_db_jesteadt`, `square_wave_peak_after_highpass`, `linkwitz_riley_edge`, `power_law_delay_ms`;
  `tools/verify.py`: checks of the row counts, of the tiers, of every entry named in a table, of the headline figures and of every computed number.
- `SOURCES.md`: 17 keys, three of them for whole tables; `STANDARDS.md`: ITU-R BT.1359-1 moved from "recalled" to "checked".

### Changed (content, grade or both)

- Grade C or L to B: HM-161, SP-054, NE-006, CM-001, GD-004.
- Grade B to A: AU-041 (the manuscript was read; figures for 2 ms, for the bass and the number of listeners added).
- Grade kept, a sourced clause added or a clause corrected or marked: HM-142, HM-160, HM-182, HM-183, SP-002, SP-003, SP-034, SP-112, AU-043, AU-044, AU-062, AU-081, AU-102, AU-150, IN-081, IN-083, LP-024.
- Corrections of content: SP-054 (level difference for full lateralisation 15–20 dB instead of 10–15 dB), GD-004 (bass steps of the three groups of
  listeners), HM-142 (naming the order of two sounds needs far more than 2 ms), AU-102 (the ≈ 1 dB of lossy coding is not an upper bound), AU-062 (linear
  phase is not safe for splits whose branches do not recombine), AU-081 (figures per instrument).
- `INDEX.md`: thirteen task rows point to the new entries and tables; the rows on limiters and on spectral processing no longer say "not covered".
- `GAPS.md`: section 15 (how to use the tables, rows left out, contested items, what was not found); sections 2, 4 and 5 updated.

## 2026-12-23 — amplifier building blocks: Mesa, Peavey and ENGL drawings read

Requested by the owner on 2026-12-23. 563 entries (A 62, B 243, P 5, E 71, L 49, C 116, X 17).

### Changed (makers' drawings opened, values that rested on an earlier reading now grade A)

- DP-AMP-056: eleven stages instead of seven; the claim that the tube models fail in the cold stage is withdrawn, because the printed values of that stage contradict each other.
- DP-AMP-060, DP-AMP-061: Peavey 5150 corrected (treble capacitor 570 pF, 24 dB divider and 47 kΩ added), Mesa Mark type with its real middle control, Mark V treble capacitor 1000 pF, Rectifier Red with its presence network, ENGL loads and a second position. Curves recomputed; earlier curves of these rows are superseded.
- DP-AMP-070, DP-AMP-075, DP-AMP-080, DP-AMP-081: Mark V, Mark IIC+ and Savage added; feedback of the 5150 and both ENGL amplifiers comes from the 8 Ω tap; the lead stages of the Mark IIC+ have 1000 pF (not 0.047 µF) and 0.22 µF (not 2.2 µF).

### Added

- DP-AMP-066 (Peavey 5150 divider), DP-AMP-084 (Mesa Mark lead chain); 4 source rows; column `extra_parts` in `data/amp_tone_stacks.csv`.

## 2026-12-23 — guide: from an official schematic to an amplifier in DSP

Requested by the owner on 2026-12-23. 561 entries (A 60, B 243, P 5, E 71, L 49, C 116, X 17). No existing entry changed its content or grade.

### Added

- `knowledge/11-amp-modelling-guide.md`: DP-AMP-001, DP-AMP-002, DP-AMP-010…017, DP-AMP-020…023, DP-AMP-030…037, DP-AMP-040…045, DP-AMP-050, and the building blocks DP-AMP-055…058 (preamp tubes), DP-AMP-060…065 (tone stacks), DP-AMP-070…072 (phase inverters), DP-AMP-075, DP-AMP-076 (power stages), DP-AMP-080…083 (recipes).
- `data/amp_tone_stacks.csv` (15 circuits), `amp_phase_inverters.csv` (13), `amp_power_stages.csv` (14), `amp_recipes.csv` (11 amplifiers), `amp_stage_voltages.csv` (7 stages); generated: `amp_tone_stack_curves.csv`, `amp_preamp_tubes.csv`, `amp_stage_check.csv`.
- `data/amp_circuit_values.csv`: 61 component values of the Marshall 2204, read from two factory drawings.
- `tools/ppk.py`: triode stage gain, RC corner, group delay of a Kaiser-designed filter, tone-stack response for three topologies, operating point of a triode stage. `tools/verify.py`: checks for every computed figure, and tube models against printed voltages.
- 17 source rows; `GAPS.md` section 14; index rows. File 03 states the exception for circuit values of the worked example.

## 2026-12-23 — research run 3, stage 3 (hearing), part 1: entries checked at sources

Owner's decision of 2026-12-23: check the entries of files 01, 02 and 04 that had no source. Four research agents checked 99 entries
clause by clause; the main session read every proposed line. State: 513 entries (A 48, B 233, P 5, E 45, L 49, C 116, X 17).

### Changed (content, grade or both)

- Grade C or L to A: HM-004, SP-034, SP-081, AU-021, AU-025, AU-043, AU-044, AU-102, AU-110, AU-201.
- Grade C or L to B: HM-001, HM-002, HM-003, HM-013, HM-014, HM-016, HM-022, HM-027, HM-028, HM-041, HM-043, HM-050, HM-052, HM-053, HM-063, HM-091, HM-100, HM-101, HM-104, HM-105, HM-106, HM-107, HM-120, HM-122, HM-123, HM-127, HM-140, HM-141, HM-144, HM-162, HM-164, HM-165, HM-180, HM-182, HM-184, HM-200, HM-201, SP-007, SP-008, SP-009, SP-017, SP-030, SP-031, SP-032, SP-033, SP-053, SP-057, SP-070, SP-071, SP-072, SP-073, SP-080, SP-090, SP-100, AU-006, AU-020, AU-024, AU-060, AU-061, AU-063, AU-080, AU-112, AU-113, AU-151.
- Grade kept, text changed (a sourced clause added, a clause corrected or marked): HM-148, HM-161, SP-018, SP-052, SP-054, SP-055, AU-022, AU-023, AU-103, AU-141, AU-150, AU-200.
- HM-106 now points to SP-080 for the size of the binaural masking level difference (one fact, one place).
- Corrections of content: see GAPS.md section 13, second item.

### Added

- 83 source rows in SOURCES.md (section "Research run 3, stage 3"); notes on MOORE-HB, MOELLER2004 and ISO226-2023.
- `tools/ppk.py`: group delay of analogue prototypes (all-pass, bell, Butterworth high-pass). `tools/verify.py`: checks for the
  figures that the corrected entries compute (AU-006, AU-043, AU-103, AU-113, HM-027, HM-091, HM-105, HM-144, SP-017, SP-055).
- `tools/ledger/`: three rows follow the new wording of HM-104, HM-180 and AU-102.

## 2026-12-23 — tube table supplemented after stage 2

Operating points that were read after the stage were taken over with the owner's OK. 513 entries, grades unchanged.

### Changed

- DP-TUBE-015: `data/tube_datasheet_points.csv` has 233 rows instead of 226. New: five rows of the 6550A (two single-tube
  and three push-pull columns) and two characteristics rows of the EF86, from two tube databases that do not name the sheets
  behind them. The characteristics row of the EL84 now carries its grid and screen voltage and its screen current (same sheet,
  read again). The rows of the Svetlana sheet carry the tube name 6550C, and its two fixed-bias rows a remark: their bias is
  22.5 V more negative than the 6550A row at the same voltages, so they are not operating points of a 6550.
- DP-XFMR-008: `data/tube_loads.csv` (generated) has 71 rows instead of 66; its 6550 examples are named 6550C.
- DP-TUBE-016 is unchanged in its figures: `data/tube_model_check.csv` still holds 53 comparisons. Its generator now leaves out
  data-sheet rows that give the currents of two tubes (no such row had been used).
- `tools/verify.py`: checks for the new rows (the printed cathode resistor of the EF86 gives the printed bias; the bias
  difference between 6550C and 6550A; why the push-pull rows of the 6550A must be two-tube figures).
- `GAPS.md` section 12: no original sheet of the 6550 was read.

## 2026-12-23 — research run 3, stage 2 (device data tables)

Owner's decisions of 2026-12-23: collect the published data of tapes, tape machines, tubes and transformers with research agents;
for tubes the data needed to build and to check simplified models (data-sheet operating points, published parameter sets, grid
current and rectifiers); read the tape sheets twice, independently. No entry of earlier runs was changed in its facts.
State after the stage: 513 entries (A 38, B 169, P 5, E 45, L 58, C 181, X 17).

### New

- DP-TAPE-034 with `data/tapes.csv` (594 figures of nine tape types; 169 of them read twice with equal result) and DP-TAPE-035
  with `data/tape_machines.csv` (172 figures of three machines).
- DP-TUBE-015 with `data/tube_datasheet_points.csv` (226 rows, operating points and typical operation of the amplifier tubes) and
  DP-TUBE-016 with `data/tube_model_sets.csv` (36 published parameter sets) and the generated `data/tube_model_check.csv`.
- DP-XFMR-007 with `data/output_transformers.csv` (97 models), DP-XFMR-008 with the generated `data/tube_loads.csv`,
  DP-XFMR-009 with `data/studio_transformers.csv` (43 models).

### Findings (cite-relevant)

- DP-TUBE-016: evaluated at the data-sheet operating points, Koren's 12AX7 sets of 1996 and 2001 give 21% too little plate
  current at 250 V and about 80% too little at 100 V; his optimised 7025 set stays within 3%. Parameter sets fitted by Reefman
  use the equation without the factor 2 and must not be put into Koren's own form.
- DP-TAPE-034: the saturation and maximum-output figures of DP-TAPE-011 were read again twice and agree.
- DP-TAPE-034: the data sheets of the 456 and its sister types name neither tape speed nor reference level.

### Structure and tools

- `tools/ppk.py`: Koren's triode and pentode equations, a parser for parameter sets, grouping of equivalent tube names.
  `tools/generate_tables.py`: `tube_model_check.csv`, `tube_loads.csv`. `tools/verify.py`: 222 checks.
- SOURCES.md: five keys for the new tables (addresses in the rows). INDEX.md: three rows widened. GAPS.md: new section 12.

## 2026-12-23 — research run 3, stage 1 (device physics checked at sources; driver and cabinet data collected)

Owner's decision of 2026-12-22: verify the entries of file 03 that had no source first, with up to four research agents in parallel.
Four agents checked 86 of those 94 entries clause by clause (296 clauses: 171 confirmed, 74 partly, 8 wrong, 43 not found in a
source); the main session read every proposed text before taking it over. 82 entries changed; 80% of the entries of file 03
now carry grade A or B (before: 10%). An independent spot check by a second agent on 2026-12-23 compared 16 entries, 18 driver rows and 13 cabinet rows with the pages
(39 searches, 50 fetches): 41 agree, 6 agree in part (a field not returned, rounding, unlabelled axes), none differs. It led to
the `axes` marks of 13 further cabinet rows and to notes in three table rows.
A second collection on 2026-12-23 enlarged the driver table from 262 to 349 rows (13 makes); one maker's second reading was left
out because of copying errors between rows (GAPS.md section 11). A second spot check of 17 of the new rows found no differing value.
The consistency flags of the derived driver table now allow for the rounding of the printed figures.
State after this stage: 506 entries (A 38, B 162, P 5, E 45, L 58, C 181, X 17).

### Corrected facts (cite-relevant)

- DP-XFMR-003: the differential equation of the Jiles–Atherton model was wrong and is replaced by the published form.
- DP-XFMR-001: "6 dB per octave" describes flux and magnetising current, not distortion; the distortion of a nickel core rises by
  about 12 dB per octave downward. DP-XFMR-004: self-resonance of valve output transformers between about 50 kHz and several hundred kHz.
- DP-TAPE-011: at 15 ips the saturation output at 10 and 16 kHz lies only about 2 and 5 dB below the mid-band maximum; the figure of
  about 10 dB belongs to 7.5 ips. The values of one manufacturer's data sheet are entered (grade A).
- DP-TAPE-004: the 185 nWb/m level is defined at 700 Hz; the German "320 nWb/m" corresponds to about 290 nWb/m by the later
  measurement (about +4 dB). DP-TAPE-032: a 24-track on 2-inch tape is about 0.037 in wide, the 16-track is about 2.8 dB quieter.
  DP-TAPE-021: the worked example of the spacing loss (10.9 dB) now states both lengths.
- DP-COMP-002: time constant and 10–90% rise time differ by ln 9 ≈ 2.2. DP-COMP-021: fall-back times of the two PPM types.
  DP-COMP-022: SMPTE RP 155 fixes only the digital reference of −20 dBFS.
- DP-AIR-023: "Γ ≪ 1 at musical levels" was wrong; the Gol'dberg number is about 0.08 / 0.26 / 0.8 / 2.6 at 80 / 90 / 100 / 110 dB SPL
  (1 kHz). DP-AIR-011: the humidity of maximum absorption and the rise with frequency are now computed values (`tools/verify.py`).
- DP-ROOM-031: the mode-density rule is 0.15 modes per Hz for T60 = 1 s (delay length ≥ 0.15·T60·fs), not about 3 per Hz.
  DP-ROOM-021: the limits 0.2–0.4 s belong to EBU Tech 3276, not to ITU-R BS.1116. DP-ROOM-006: 115/W is the centre of the step.
- DP-SPK-030: output impedance of valve output stages at the 8 Ω tap: over 100 Ω without feedback, about 8 Ω with 12 dB of feedback;
  the imprint of the loudspeaker's impedance curve is therefore about +5 to +15 dB (computed), not +2 to +6 dB.
- DP-SPK-011: all values belong to the 16 Ω version; the entry now says which of them are on the manufacturer's sheet and which
  come from a third-party database. DP-SPK-012: spread recomputed from DP-SPK-010 (9.7 dB; 8.3 dB among the 8 Ω versions).
- DP-SPK-022, DP-SPK-023, DP-SPK-031: figures and frequency dependences reworded after the sources; what was not found
  (among others the 15 dB of shorting rings and a limit of 200 Hz) is tagged inside the entries.
- DP-MIC-002: at low frequencies a cardioid has about 6 dB less proximity boost than a figure-of-eight, not half the dB value
  (derived from the entry's own formula; no source found, grade stays C).
- DP-TUBE-004: the triode and pentode models of Koren do contain a simple grid-current path. DP-TUBE-006: worked example recomputed
  (gain 61.5, input capacitance about 105 pF, bypass corner 156 Hz). DP-TUBE-014: the origin of two parameter sets was found.
- DP-BBD-004: a published variable-rate model added. DP-VA-003: an author's name corrected (Le Bivic). DP-VA-005: the figures of the
  paper per model (grade A).

### All entries whose text or grade changed (old → new grade of the entry)

- L → B: DP-AIR-001, DP-AIR-002, DP-ROOM-001, DP-ROOM-004, DP-ROOM-005, DP-ROOM-030, DP-SPK-011, DP-SPK-012, DP-SPK-022, DP-SPK-023, DP-SPK-026…031
- C → B: DP-AIR-003, DP-AIR-004, DP-AIR-011, DP-AIR-020…023, DP-ROOM-006, DP-ROOM-011, DP-ROOM-031, DP-SPK-001…003, DP-SPK-024, DP-MIC-001, DP-TUBE-001, DP-TUBE-004…014, DP-XFMR-001…004, DP-XFMR-006, DP-TAPE-001, DP-TAPE-010, DP-TAPE-012…032, DP-COMP-003, DP-COMP-012, DP-COMP-014, DP-COMP-015, DP-COMP-021, DP-COMP-022, DP-BBD-001…003, DP-ELEC-002, DP-ELEC-004, DP-VA-001…003
- L → A: DP-ROOM-010, DP-VA-005
- C → A: DP-ROOM-021, DP-TAPE-004, DP-TAPE-011, DP-COMP-001, DP-COMP-002
- C → C: DP-SPK-032, DP-MIC-002, DP-XFMR-005, DP-COMP-020, DP-BBD-004, DP-ELEC-003

A clause tagged [C] or [L] inside an entry of grade A or B was looked for and not found; 46 entries have such a clause.

### New

- DP-SPK-013 with `data/speaker_drivers.csv` (349 rows, 13 makes, collected by research agents from the makers' pages and
  sheets) and the generated `data/speaker_drivers_derived.csv` (impedance peak, closed-box values, self-consistency of each
  published parameter set). The existing small table of DP-SPK-010 is contained in it with equal figures.

- DP-SPK-034 with `data/cabinets.csv` (139 rows, 26 makes: outer dimensions, weight, back type, material, wall thickness,
  drivers loaded, as far as published) and the generated `data/cabinets_derived.csv` (outer volume, outer volume per driver, weight
  per litre). The entry states typical outer sizes of 1x12, 2x12 and 4x12 guitar cabinets as medians of the table.

- DP-SPK-035 (grade E, an estimate) with the generated `data/cabinets_estimated.csv`: internal dimensions, gross internal volume
  and first axial modes for the 30 cabinet rows that publish a wall thickness, under assumptions named in the entry.

### Structure and tools

- SOURCES.md: 109 sources of this stage (new section); the "Used for" column recomputed.
- `tools/ppk.py`: shock distance, Gol'dberg number, humidity of maximum absorption, small-signal loudspeaker formulas, impedance
  peak, closed-box resonance, load imprint of an amplifier's output impedance. `tools/verify.py`: 197 checks (before: 106), among them the consistency of the two collected tables.
- `tools/lint.py`: product names that look like entry IDs (two tape machines) and source keys with more than three digits are no
  longer mistaken for entry references.
- STANDARDS.md: SMPTE RP 155, AES6 and the listening-room clauses of ITU-R BS.1116. GAPS.md: section 3 updated, new section 11.

## 2026-12-22 — audit after run 2 (owner's request: check all data)

Not a research run. Every entry was read once against the model's own knowledge, 111 stated numbers were recomputed independently
of `tools/ppk.py` (110 agree, the remaining pair of numbers is printed like that in its source), 18 items were looked up, and the
findings were corrected with the owner's OK. Grade C and L entries stay unverified (GAPS.md section 10).
State after the audit: 503 entries (A 31, B 91, P 5, E 44, L 73, C 242, X 17).

### Changed facts or grades (cite-relevant)

- DP-SPK-010: grade L → B. The resonance frequencies of two loudspeakers belonged to their 16 Ω versions without saying so
  (Eminence Swamp Thang: 97 Hz with 8 Ω, 113 Hz with 16 Ω; Jensen C12N: 113 Hz with 8 Ω, 110 Hz with 16 Ω). The entry and
  `data/guitar_speakers.csv` now give every figure with its impedance version; the magnet weight of the Legend 1258 was added.
- BC-202: the row "air" was removed from `data/tissue_acoustic.csv` and the reason added to the entry (the figure of the cited
  table contradicts DP-AIR-010 by a factor of several hundred at 1 MHz).
- HM-221: 276 of 554 trials, 49.82% (the legacy digest's 49.5% was wrong); that clause is now grade B.
- SP-011: the clause with the low- and high-frequency limits of the sphere, grade C → B (two sources). SP-114, which is computed
  from it, keeps its grade B and is now covered by the rule for computed numbers.
- HM-060: the second edition of ISO 532-3 has moved on from the committee draft according to one catalogue (STANDARDS.md).
- HM-090: the first edition of IEC 61672-1 is of 2002, not 2003.
- GD-040: a newer version exists; the version facts of GD-040…045 are marked as short-lived.

### Structure and tools

- INDEX.md: 35 entries could not be reached from any task row (among them AU-151, HM-201, SP-080, SP-081, SP-100); five rows were
  added and four widened. Every entry is reachable now.
- SOURCES.md: 15 sources of the audit added; the "Used for" column corrected in eight rows.
- STANDARDS.md: ISO 532-3, IEC 61672-1 and ISO 3382-1 updated; a note on what was re-confirmed.
- `tools/lint.py`: two new checks (every entry reachable from INDEX.md; the "Used for" column of SOURCES.md matches the entries).
- `.github/workflows/checks.yml`: the three check scripts and the table generator run on every push (owner's decision of 2026-12-22).
- GAPS.md: new section 10 (what the audit did and what it leaves open).

## 2026-12-22 — research run 2 (two research packages of the owner taken over; repository made fit for public visibility)

Decisions of the owner on 2026-12-22: take both packages over into this base; take over the design rules and the
classification of processes as well (as grade E); keep the repository public and keep private project details out of it.
State after the run: 503 entries (A 31, B 90, P 5, E 44, L 74, C 242, X 17).

### New

- `knowledge/06-hearing-health-listening-practice.md`: HH-001…011 (noise dose and limits), HH-020…025 (threshold shift, fatigue,
  annoyance), HH-040…042 (risk groups), LP-001…008 (monitoring level and calibration), LP-020…025 (headphones versus
  loudspeakers), LP-040…047 (loudness and dynamics in practice).
- `knowledge/10-design-rules-process-plausibility.md`, grade E throughout: PL-001…003, PL-010…014, PL-020, PL-021 (classification
  of processes, artefacts, phase), DR-001…014 (design rules), DR-020…027 (deterministic failure cases).
- New entries in existing files: HM-005, HM-054, HM-108, HM-145…148, HM-166, HM-167, HM-183, HM-184; SP-060, SP-082, SP-110…114;
  AU-046; BC-020, BC-021, BC-065, BC-066, BC-071, BC-102.
- `tools/ledger/2026-12-22-run2-packages.csv` and `tools/check_ledger.py`: each of the 122 values of the two package tables is
  mapped to the entries that now hold it (120) or carries the reason why it was not taken over (2).
- `tools/verify.py` now holds 106 checks (new: dose arithmetic, sound exposure, listening level, ITD per degree, bandwidth
  definitions at 1420 Hz; a comment says which of them rest on published figures). `tools/lint.py` rejects a few known patterns
  of private identifiers and can read a deny list kept outside the repository.

### Changed facts or grades in existing entries (cite-relevant)

- HM-160: level JND of a 1 kHz tone at 80 dB SL is 0.3 dB (Riesz's data as quoted in a handbook chapter), grade C → B; the
  former 0.5 dB is kept as the figure of another method.
- Grade C → B after reading a handbook chapter: HM-142, HM-143, HM-163 (now with numbers and direction).
  Grade L → B: SP-003 (book excerpt opened by the verifier).
- Clauses added with their own grade: HM-053 (meter windows are not the ear's integration time), HM-104, HM-182, NE-004, AU-042, BC-061.
- HM-087 and HM-088 are now pointers to LP-001…005 and LP-042…045. BC-015 points to BC-020 for the size of the effect.
- SP-010: the second example radius was removed (also from `data/itd_spherical_head.csv`). SP-015: the statement about one
  specific implementation became a general DSP remark with the same numbers.
- The source key of our own code is now `OWN-CODE` (HM-011, HM-017, HM-020, HM-072, HM-082, SP-013).

### Reworded without change of fact

HM-011, HM-013, HM-017, HM-044, HM-072, HM-075, HM-082, HM-086, HM-165, SP-006, SP-014, SP-017, SP-055, SP-056, SP-058, SP-059, SP-070, SP-071,
SP-073, DP-AIR-001, DP-AIR-004, DP-AIR-010, DP-AIR-012, DP-AIR-022, DP-AIR-023, DP-SPK-021, DP-TUBE-007, DP-XFMR-006, DP-TAPE-004,
DP-TAPE-022, DP-TAPE-030, DP-COMP-010, DP-COMP-020, DP-COMP-022, DP-BBD-003, DP-ELEC-005, AU-003, AU-004, AU-005, AU-044, AU-062,
AU-111, AU-113, AU-141, AU-142. Project-specific files and checks are no longer part of this repository.

### Review on 2026-12-22 (critic agent without web; verifier agent with 30 searches and about 90 page fetches) and what it changed

Both agents ran on the first commit of run 2; the entries listed under "New" above are stated as they are after these corrections.

- Wrong as first written and corrected: SP-060 (echo threshold after build-up is 15–25 ms, not 10–25 ms); HH-007 (the Commission
  Decision holds neither 85 nor 100 dB(A): it sets 80 dB(A) for 40 h and 89 dB(A) for 5 h per week; the two familiar figures
  come from an amendment to the product standards); SP-082 (the values are from cochlear-implant users, not normal hearing);
  HH-008 (50 dB is a limit for nurseries, not for the machines); HH-005 (printed formula now matches the code);
  SP-114 (now names both ITD models: 8.9 and 13.4 µs per degree).
- Sharpened from an opened source: HH-020 (mean shift 6.3 ± 3.9 dB, range 0–13 dB), HH-024, LP-001 (C → A), LP-003, LP-004
  (minus sign and ±0.25 dB confirmed in ITU-R BS.1116-1; 73 dB(C) procedure of EBU Tech 3343), LP-021, LP-041 (C → B; the
  8–12 dB figure was not found), LP-043, LP-044, LP-045 (B → A), HH-002 (B → A), HH-003, HH-004, HM-163, HM-183 (C → B),
  SP-111, SP-112, BC-020, BC-061, BC-071, BC-102, DR-010.
- From the critic: HH-011 added (a prose statement of the package that the ledger did not cover); DR-013 and HH-005 now say that a
  channel insert cannot know the listening level and that the reference for 100% dose is a product decision; DR-012, LP-047,
  LP-022, LP-023, LP-024, LP-040, LP-007, PL-001, PL-013, HM-005 reworded; SP-060 states the unreconciled difference to SP-050;
  routing rows in `INDEX.md` extended; `GAPS.md` section 9 extended to 22 rows.
- Left open on purpose: splitting PL-010…014 into one entry per process (suggested by the critic; nothing cites them yet).
- Decided by the owner after the review: no licence (all rights reserved, see README.md), and the Git history of this
  repository was restarted with the state after run 2.

### Other files

- `GAPS.md`: section 1 is now a pointer; section 3 lists what still rests on the packages alone and what the verifier could not
  find; new section 9 lists where the packages and this base differed and how each case was decided.
- `STANDARDS.md`: new block "checked in run 2" (13 rows); EBU Tech 3276 and AES TD1008 moved from "recalled" to "checked".
- `SOURCES.md`: 52 sources of run 2, new access mode `package`. `INDEX.md`: new task rows for files 06 and 10 and for thresholds.
  `README.md`, `CLAUDE.md`, `LIESMICH.md`: public status, new rules 12 and 13.

## 2026-12-22 — research run 1 (repository created)

- Repository skeleton, entry format, evidence grades (README.md, CLAUDE.md).
- Migrated the owner's earlier audio digest of 2026-10-30 into numbered entries (grade L).
- New research: hearing models and scales, spatial hearing, device physics, audibility of DSP artefacts,
  body conduction / ultrasound / tissue. See the per-file headers for what was verified in sources.

### Review on 2026-12-22 (critic agent, read-only) and the resulting changes

- Grades tightened: **A** now requires the fetched full text of a primary source; abstracts and search excerpts are **B**.
  New grades **P** (our own code or measurement) and **E** (engineering rule).
- Regraded A → B: HM-010, HM-012, HM-024, HM-025, HM-061, HM-070, HM-074, SP-016, DP-TAPE-002, AU-001, AU-040, AU-041, AU-042, BC-010.
  Regraded to P: HM-011, HM-017, HM-082, AU-005. Regraded to E: HM-044, HM-086, DP-SPK-040, DP-VA-004, AU-002, AU-003, AU-004, AU-062.
- Content corrected: AU-002 (meaning of the Lehtonen figures), AU-004, AU-006 (linear interpolation image lobe is −26 dB, not −13 dB),
  AU-102 (fs/4 case is not an upper bound), HM-144 (Glasberg & Moore time constants), HM-161 (2–5 Hz), HM-083 (tolerances),
  SP-055, SP-056 (mono compatibility comes from ±S cancellation, quadrature keeps the channels level-balanced), DP-VA-003 (ADAA),
  BC-111, BC-120, BC-305 and the header of file 05 (no number defines a safe exposure).
- New entries: AU-103 (a ceiling set before down-sampling does not hold after it), HM-165 (Shepard tones).
- GAPS.md: status column decided/open; one new deviation between knowledge and code (moved to the private project notes in run 2); new uncovered topics.
- INDEX.md: "Ten facts" replaced by pointers; routing rows for topics that are not covered.
- New `tools/lint.py`.

### Verification on 2026-12-22 (verifier agent, read-only, 32 searches, pages fetched from its own results)

- Scripts pass; every formula in `tools/ppk.py` was read against its entry: no error found. The ISO 9613-1 implementation reproduces
  all six rows of ISO 9613-2:1996 Table 2.
- Confirmed against the fetched source: HM-080, HM-081, HM-083…085, HM-024…026, HM-030, HM-042, HM-070…074, HM-121, HM-124, SP-014,
  SP-016, SP-050, SP-051, AU-001, AU-040…042, AU-100, AU-101, DP-TAPE-002, BC-010, BC-202, BC-300 and the Wikipedia-based SP entries.
- Upgraded after confirmation: HM-015, HM-029, HM-040, HM-090, HM-102, HM-103, HM-125 (C → B); HM-070, SP-016 (→ A);
  DP-TUBE-002, DP-TUBE-003 (C → A, primary article read); DP-AIR-010, DP-AIR-012, DP-COMP-010, DP-COMP-011, DP-COMP-013, DP-TAPE-033,
  AU-081, AU-082, AU-121, BC-101, BC-210, BC-305, GD-003 (→ B); BC-070 (L → B, rewritten).
- Corrected content: HM-125 (three sharpness weightings were mixed), HM-027 (ERB percentages), HM-092 (numbers back to C), HM-124,
  HM-221, AU-006, AU-042 (Blauert & Laws values, attributions), AU-081, AU-100, AU-121, DP-TUBE-006 (Miller capacitance),
  DP-COMP-013 (dbx release rate, SSL steps), DP-TAPE-003, DP-TAPE-033 (Dolby A), DP-SPK-020, BC-070 (infrasound thresholds),
  BC-101, BC-210, BC-211, GD-003, GD-006.
- New entry: DP-TUBE-014 (parameter sets that are not in Koren's article).
- STANDARDS.md: ISO 9613-2 is now 2024 edition 2 (1996 withdrawn); ISO 7029:2017 has Amd 1:2024; ISO 3382-1 is under revision;
  several ITU-R, AES, DIN and ECMA editions moved to "checked".
- Still unverified after the check: GAPS.md section 8.

### 2026-12-22, later

- The full reports of both agents were filed (kept privately since run 2). No entry changed.
