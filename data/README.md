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
| `tapes.csv` | tape makers' data sheets, two independent readings on 2026-12-23, one row per figure; column `readings` says whether both agree | DP-TAPE-034 |
| `tape_machines.csv` | manual scan, dealer page and other pages, collected 2026-12-23, one row per figure | DP-TAPE-035 |
| `tube_datasheet_points.csv` | tube data sheets, collected 2026-12-23, one row per operating point, typical-operation column, limits or capacitances | DP-TUBE-015 |
| `tube_model_sets.csv` | published parameter sets of tube models with author and source, collected 2026-12-23 | DP-TUBE-016 |
| `tube_model_check.csv` | generated: every set in Koren's form evaluated at the points that the data sheets of its type print with electrode voltages and plate current (characteristics and typical operation; currents of push-pull rows halved, column `tubes_in_sheet_row`; a text in the column `derived_from` marks a point whose voltages were worked out from a printed resistor and the currents of the sheet; the model is evaluated at those voltages, the stage is not solved with the model's own currents) | DP-TUBE-016 |
| `tube_loads.csv` | generated from `tube_datasheet_points.csv`: rows that print a load and an output power | DP-XFMR-008 |
| `output_transformers.csv`, `studio_transformers.csv` | transformer makers' data sheets and pages, collected 2026-12-23, one row per model | DP-XFMR-007, DP-XFMR-009 |
| `amp_circuit_values.csv` | component values read from makers' own amplifier drawings, one row per part with designator, drawing and issue; so far the Marshall 2204 | DP-AMP-040 |
| `amp_tone_stacks.csv`, `amp_phase_inverters.csv`, `amp_power_stages.csv` | building blocks: values from amplifier drawings, one row per circuit with drawing, grade, mode and doubt; same `id` in all three. `extra_parts` of the tone stacks: further parts as "kind node node value" (nodes in `tools/ppk.py`) | DP-AMP-060, DP-AMP-070, DP-AMP-075 |
| `amp_recipes.csv` | preamp stages and block ids per amplifier, and what is missing | DP-AMP-080 |
| `amp_stage_voltages.csv` | operating voltages printed on makers' drawings | DP-AMP-056 |
| `amp_tone_stack_curves.csv` | generated from `amp_tone_stacks.csv`: response with controls at 5, notch, range of each control | DP-AMP-061 |
| `amp_preamp_tubes.csv` | generated: four triode types in the same two stages | DP-AMP-055 |
| `amp_stage_check.csv` | generated: computed against printed voltages | DP-AMP-056 |
| `tape_equalisation.csv` | literature values, hand-written | DP-TAPE-002 |
| `tissue_acoustic.csv`, `tissue_electrical.csv` | literature values, hand-written | BC-200 ff., BC-300 ff. |
| `perception_catalogue.csv` | papers, reviews, theses, standards and web pages, collected by research agents on 2026-12-23, one row per figure and condition; groups `sound`, `space`, `time_rhythm`, `body`, `head`, `headphones`; the column `tier` says how the figure reached us (`primary`, `secondary`, `excerpt`, `computed`, `weak`); author, title, address, kind of source, mode and date per row; remarks in `note` and `doubt` that compare a figure with an entry describe that entry as it stood before the merge | HM-168, HM-149, SP-115, NE-010, SP-035, SP-074 |
| `modulation_thresholds.csv` | the same kind of collection for amplitude and frequency modulation and for wow and flutter; the column `kind` says whether a row is a threshold, a characteristic rate, a typical value, a typical value of a device or a formula | HM-150 |
| `timbre_words.csv` | studies and data sets on sound words (English), collected by a research agent on 2026-12-23, one row per word, study and finding | HM-128 |
| `frequency_dl_model.csv` | generated: frequency difference limen of pure tones from the model of HM-169 (125 Hz–8 kHz, 10–500 ms, 10–80 dB above threshold) | HM-169 |
| `dummy_head_vs_sphere.csv` | own evaluation (`tools/evaluate_dummy_head.py`) of one measured manikin in the horizontal plane, one row per azimuth: its ITD read off in three ways (the onset also at thresholds of −10 and −30 dB), the ITD of the exact sphere, of the two formulas and of the filter model, and the ILD per octave of manikin, sphere (ears at ±90°) and filter model (ears at ±100°). The measurements themselves are not in this repository | SP-036, SP-019 |
| `dummy_head_vs_sphere_errors.csv` | the same evaluation: model minus manikin per quadrant and third-octave band, rms and mean over the azimuths (manikin and models averaged over a band in the same way); columns `sphere90…` and `sphere100…` (exact sphere, ears at ±90° or ±100°), `filter…` (head-shadow filter with its phase), `rays…` (ray delay alone) | SP-036 |
| `headphone_spread.csv` | own evaluation (`tools/evaluate_headphones.py`) of an open collection of headphone measurements: percentiles of three level differences per group, per maker and pooled (also with one value per model name), the difference of two curves of one group, the disagreement of two sources on one model, and the share of curves inside ±4 dB (in-ear ±3.5 dB); the column `scope` says what a row is. The measurements themselves are not in this repository | SP-075 |
| `headphone_models.csv` | the same evaluation: one row per curve of five makers with the three level differences and their distance from the median of the group; model names as in the collection | SP-075 |
| `crossmodal_catalogue.csv` | papers, reviews, theses, standards, press texts and web pages on attention between seeing and hearing, on what is seen and the judgement of sound, on interfaces of audio software, on the simultaneity of picture and sound, on correspondences between the senses and on brain rhythms, collected by research agents on 2026-12-23 and 2026-12-24, one row per figure and condition; same columns as `perception_catalogue.csv`; groups `attention`, `capture`, `flashing`, `vision_bias`, `interface`, `labels`, `av_timing`, `correspondence`, `beat_rhythm`, `steady_state`, `popular_claims`, `bands_regions`, and from run 3, stage 4 `av_benefit`, `visual_dominance`, `spatial_capture`, `colour_coding`, `meter_behaviour`, `plugin_look`; tiers `primary`, `secondary` (also a press text of a publisher, a university or a learned society about a published paper), `excerpt`, `weak` (blog, trade news: the entry then says what kind of text it is, and such a row supports at most grade B); a row of kind `statement` or with the unit `none` records a finding in words (column `statistic`); corrections after the second reading are named in `note` | NE-007…009, NE-020…023, NE-030…035, NE-040…045, NE-050…054, NE-060, NE-070…082, CM-002…009, CM-020…032, CM-040…046, CM-050…056, CM-060…068, CM-070…073, CM-080…083, CM-090…106 |
| `eeg_band_tempo_rates.csv` | generated, arithmetic only: the rate in Hz of eight note values at tempi of 40–240 beats per minute and the EEG band whose limits (NE-020) that number falls into; no effect is implied (NE-056), and every row says so in the column `meaning` | NE-055 |
| `eeg_band_low_pitches.csv` | generated, arithmetic only: the equal-tempered pitches from MIDI note 0 to E2 for A4 = 440 Hz and the EEG band whose limits their frequency falls into; no effect is implied (NE-056), and every row says so in the column `meaning` | NE-055 |

Constants that already live in our own code (ISO 226:2023 parameter table) or in a free standard (ECMA-418-2 ear-filter coefficients) are deliberately **not** copied here.
