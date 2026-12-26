# INDEX — start here

Single source of audio knowledge for Perceptual Palette. Research runs 1 and 2 and an audit: 2026-12-22; run 3 and the topic of seeing and hearing: 2026-12-22 to 2026-12-24 (see CHANGELOG.md). This repository is public: general knowledge only.
**How to use it in a session:** find your task below, read only the listed entries (each is one line; the longest fill half a page), cite their IDs in
your plan, SPEC text, commit message and code comments. Then check `GAPS.md` section 5 (topics this repository does not cover yet). Deviations between this knowledge and our own code, and the plugin map, are in the private project notes; their location is stated in the CLAUDE.md of the repository you work in. If it is not stated there, ask the owner before you rely on an entry for existing code.
Explain the entries you rely on to the user in the language of their message, with an example.

**Trust levels** (full definition in README.md): **A** primary source read in full · **B** secondary source, abstract or excerpt · **P** our own code or measurement ·
**E** our engineering rule · **L** legacy, source not recorded · **C** textbook recall, unchecked · **X** contested or weak · **F** fringe or esoteric: a claim, never a fact.
A/B may go into SPEC and tests (figures of our own computations, such as AU-010 or HM-089: as regression values only, README); for B entries with a `…-PKG` source key or MOORE-HB, re-open the source before a number becomes a test threshold (`GAPS.md` sections 2 and 3). C/L are the working default; verify before a number becomes a constant in SPEC, tests or code. X: only with the user's explicit decision. F: never a fact; a value or a name from it only with the user's explicit decision and without any statement of an effect (README, DR-040).

## By task

| If you are about to … | read |
|---|---|
| take a formula of `tools/ppk.py` into code or into a test | `tools/formula_checks.csv`: for every function whether it was compared with a printed value (`published`), with an independent method, only with its own arithmetic, or not at all · `GAPS.md` section 22 |
| choose a frequency scale or band layout (ERB, Bark, mel, ECMA) | HM-020…030 · `data/erb_bands.csv`, `data/bark_bands.csv`, `data/ecma418_2_bands.csv` |
| build or use an auditory filterbank | HM-040…044 |
| measure or match loudness, compute programme loudness (LUFS) or loudness range, use a loudness model (sone, phon), write a detector, build automatic gain matching or a loudness-matched bypass | start with HM-080, HM-086, HM-089, HM-052, DR-012, LP-047; all of it: HM-050…054, HM-060…063, HM-070…075, HM-080…089, DR-007, DR-012, LP-047 · `data/k_weighting.json`, `data/loudness_equal_lufs.csv` |
| apply equal-loudness contours or a hearing threshold, need the basics (range, decibels, spread between people) | HM-001…005, HM-010…017; noise colours and spectrum slopes: HM-009 |
| apply a frequency weighting (A, C, K; 468 is only named) | HM-081, HM-082, HM-090…092 · `data/weighting_curves.csv` |
| reason about masking (what may be hidden, what will be exposed) | HM-100…108 |
| describe "rough", "harsh", "pumping", "bright", "tonal" in numbers, label a control with a sound word | HM-120…128 · `data/timbre_words.csv` |
| pick attack/release/integration/window times | HM-053, HM-104, HM-140…144, DP-COMP-001…004, DP-COMP-020, DP-COMP-023 · `data/detector_time_constants.csv` |
| judge whether a level or pitch change is noticeable, choose the step size of a control | HM-160…169, AU-150 · `data/perception_catalogue.csv` (group `sound`), `data/frequency_dl_model.csv` |
| judge whether a gap, a modulation, a tempo change or a timing difference is noticeable (groove, swing, humanise) | HM-140…150, HM-005 · `data/perception_catalogue.csv` (group `time_rhythm`), `data/modulation_thresholds.csv` |
| reason about what is heard as one object or as several (grouping, streams) | HM-200, HM-201, HM-148 |
| widen, pan, decorrelate, set a Haas or early-reflection delay, make something mono-compatible | SP-050…060, SP-006; bass in stereo and low-frequency direction: SP-022…027, SP-064…067; pan laws: SP-068, SP-069 |
| render over headphones, set ITD/ILD, model a head, build a crossfeed or a binaural mode | start with SP-010, SP-011, SP-013, SP-015, SP-036, SP-070; all of it: SP-001…019, SP-030…036, SP-070…075, SP-113, SP-114, AU-006 · `data/itd_spherical_head.csv`, `data/perception_catalogue.csv` (groups `head`, `headphones`), `data/dummy_head_vs_sphere.csv`, `data/headphone_spread.csv`, `data/headphone_models.csv` |
| need a spatial threshold (smallest audible angle, movement, echo threshold) or binaural unmasking | SP-110…115, SP-060, SP-080…082, HM-106, SP-002…004 · `data/perception_catalogue.csv` (group `space`) |
| model air (temperature, humidity, distance, high level) | DP-AIR-001…023 · `data/air_absorption_db_per_100m.csv` |
| design reverb, measure an impulse response, place a source in depth (distance, pre-delay, envelopment) | DP-ROOM-001…040, SP-090, SP-100, SP-101, SP-115 |
| model a loudspeaker, guitar cabinet or microphone position | DP-SPK-001…040, DP-MIC-001…004 · `data/guitar_speakers.csv`, `data/speaker_drivers.csv`, `data/cabinets.csv` |
| model a tube stage or a guitar amplifier | start with DP-TUBE-006, DP-TUBE-005, and for a parameter set DP-TUBE-016 and DP-TUBE-014; all of it: DP-TUBE-001…016, DP-XFMR-005, DP-XFMR-007, DP-XFMR-008, DP-SPK-030 · `data/tube_datasheet_points.csv`, `data/tube_model_sets.csv`, `data/tube_model_check.csv` |
| build a guitar or bass amplifier in DSP from its schematic; choose between realistic sound, realistic playing feel and 0 ms latency | DP-AMP-001…050 (start with DP-AMP-002, DP-AMP-030, DP-AMP-037) · `data/amp_circuit_values.csv` |
| rebuild a common amplifier from blocks, exchange a preamp tube, tone stack, phase inverter or power stage | DP-AMP-055…058 (tubes), DP-AMP-060…068 (tone stacks), DP-AMP-070…073 (phase inverters), DP-AMP-075…077 (power stages), DP-AMP-080…085 (recipes) · `data/amp_recipes.csv` |
| model a transformer or a preamp | DP-XFMR-001…009, DP-ELEC-001…005 · `data/output_transformers.csv`, `data/studio_transformers.csv` |
| model tape (bias, equalisation, wow and flutter, head bump, noise, saturation) | DP-TAPE-001…035, DP-XFMR-003 (the hysteresis equation), HM-150 (what flutter and vibrato are heard) · `data/tape_equalisation.csv`, `data/tapes.csv`, `data/tape_machines.csv`, `data/modulation_thresholds.csv` |
| design or emulate a compressor (detector, attack and release, ripple and distortion in the bass), set meter ballistics, reference levels | DP-COMP-001…023 · `data/detector_time_constants.csv`; meter attack, scales, fall and hold: DP-COMP-025, DP-COMP-026, CM-107…109 |
| build a chorus, BBD or modulated delay | DP-BBD-001…004, AU-006, AU-142; interpolators for fractional delays: AU-240…244 |
| choose a virtual-analogue or neural modelling method, validate a model | DP-VA-001…006, DP-AMP-010…017, IN-001…004 |
| decide on oversampling and anti-aliasing (saturation, clipping, wave-shaping) | AU-001…010, DP-VA-003, IN-007 · `data/aliasing_by_oversampling.csv` |
| design a digital filter that keeps its analogue shape near half the sample rate (cramping, bilinear, matched-Z, matched designs), or choose an interpolator | AU-220…228, AU-240…244, AU-006 |
| show or judge a spectrum (analyser tilt, noise colours, long-term spectrum of music) | HM-009, CM-108, CM-110, LP-048…052 |
| decide how much distortion, phase shift or pre-ringing is acceptable; build an equaliser or a crossover with a linear-phase mode | for linear phase start with AU-066, AU-062, AU-060, AU-043; all of it: AU-020…027, AU-040…050, AU-060…066, PL-021 · `data/prering_linear_phase.csv` |
| decide whether latency matters | AU-080…084 |
| mix wet and dry or run parallel paths (alignment, comb filtering, leakage) | AU-044, AU-151, AU-004, AU-005, AU-083; mix laws and phase notches: AU-143…145, AU-151 |
| set a ceiling, measure true peak, dither, handle denormals and DC | AU-100…113, AU-122…124 |
| smooth parameters, switch modes without clicks | AU-140…142; crossfading filters and paths: AU-143…145 |
| run a listening comparison | AU-200, AU-201, LP-047 |
| set or state a monitoring level, calibrate a room, relate dBFS to dB SPL | HM-087, LP-001…008 |
| quote a streaming or broadcast loudness target, reason about dynamics | LP-040…046, HM-080…085; long-term spectrum of popular music: LP-048…052 |
| show a noise dose, a level warning or a break hint; quote an exposure limit | HH-001…011, HH-021, DR-013, LP-020, LP-046, HM-087, HM-090, BC-071, BC-102 (**limits only from the current legal text**) |
| reason about listening fatigue, annoyance, risk groups, what the ear itself does to a signal | HH-020…025, HH-040…042, HM-180…184 |
| compare headphone and loudspeaker listening, choose a headphone target | LP-020…025, SP-070…075, GD-004 · `data/headphone_spread.csv` |
| choose defaults, a safety stage or tests for a plugin (proposals, grade E) | DR-001…019, DR-020…027, DR-040 |
| classify a process as natural, plausible or DSP-only (proposal, grade E) | PL-001…021 |
| work with instruments, voice, pickups, synthesis | IN-001…101 |
| quote headphone/loudspeaker research, crossovers, REAPER facts | GD-001…048 |
| touch bone conduction, own-voice sound, occlusion, haptics, infrasound | BC-010…071 |
| touch ultrasound (airborne, transducers, parametric speakers, medical) | BC-100…212 · `data/tissue_acoustic.csv` |
| need electrical properties of tissue or current thresholds | BC-300…306 · `data/tissue_electrical.csv` |
| are tempted by a neuro or wellness claim (binaural beats, 40 Hz, brainwaves, "alpha tempo", 432 or 528 Hz, drumming and trance, notes or tempi that "stimulate" a brain region, the "Mozart effect", noise for sleep or focus, subliminal or backward messages, "solfeggio" tones, music for faster learning) | start with NE-056, NE-055 and DR-040; then NE-020…025, NE-050…054, NE-070…082, NE-030…035, NE-040…045, NE-060, BC-063 · `data/crossmodal_catalogue.csv` (groups `popular_claims`, `beat_rhythm`, `steady_state`, `bands_regions`), `data/eeg_band_tempo_rates.csv`, `data/eeg_band_low_pitches.csv` · 40 Hz in detail: NE-023, NE-104…111 and ST-003…005; isochronic tones: NE-112; 40 Hz and thinking in healthy adults: NE-113…117 · the claim and what studies found about it, one row per finding: `data/stimulation_findings.csv` (coded from the entries: read the entry before relying on a row) |
| design an interface that does not get in the way of listening: decide what moves, flashes or is shown while the user judges by ear | start with CM-033 and DR-015…017; then CM-020…032, CM-040…046 (figures of experiments, not thresholds for a product) · `data/crossmodal_catalogue.csv` (groups `attention`, `capture`, `flashing`) |
| design meters, clip lights and warnings | DR-010, DR-013, DR-016, CM-041, CM-044…046, CM-064, CM-095…097, CM-103…106, DP-COMP-021, HM-084 (figures of experiments, not thresholds for a product) · `data/crossmodal_catalogue.csv` (groups `meter_behaviour`, `visual_dominance`, `flashing`, `interface`); fall rate, peak hold, analyser tilt: CM-107…110, DP-COMP-025, DP-COMP-026 |
| choose contrast and colours, mark tracks by name, symbol or colour | DR-018, CM-100…102, CM-065, CM-066, CM-054, CM-080, CM-081 (figures of experiments, not thresholds for a product) · `data/crossmodal_catalogue.csv` (groups `colour_coding`, `labels`, `vision_bias`, `correspondence`) |
| plan a blind comparison, judge the look of a tool, use a picture as a help for hearing | DR-017, CM-050…056, CM-060…063, CM-067, CM-068, CM-090…094, CM-098, CM-099 (figures of experiments, not thresholds for a product) · `data/crossmodal_catalogue.csv` (groups `vision_bias`, `interface`, `plugin_look`, `av_benefit`, `spatial_capture`) |
| are tempted by a high-resolution, ultrasonic-hearing or jitter claim | HM-220…222, AU-120, AU-121 |
| need background on the auditory pathway or on brain findings, or a figure of the body (latencies, reaction time, discomfort, age) | NE-001…010 · `data/perception_catalogue.csv` (group `body`) |
| synchronise sound with picture or touch, set the allowed lag of a display | CM-001…004, CM-070…073, DR-019, BC-062 · `data/crossmodal_catalogue.csv` (group `av_timing`) |
| touch other crossmodal effects (synaesthesia, speech and vision, sound and taste); choose shapes, colours or positions that stand for sounds | CM-005…011, CM-080…083, DR-018 · `data/crossmodal_catalogue.csv` (group `correspondence`) |
| want to name a preset, a tuning, a tempo or a colour after a planet, the Moon, a chakra, a molecule or another esoteric teaching, or are asked what such a teaching says | EF-001…061 in file 13 (all claims carry grade F: never facts; our own arithmetic is in `data/cosmic_octave_tones.csv`, `data/octave_note_colours.csv` and `data/molecule_octave_tones.csv`), then DR-040 (what a name and a text may say) and NE-052…054, NE-056, NE-081 (what studies found) |
| need the history of the reference pitch (435, 440 and 432 Hz, C = 256 Hz) | IN-120, then NE-052 and EF-002 |
| record or mix in stereo: choose a microphone set-up with its spacing and angle, check its recording angle, place spot microphones, pan mono sources, turn a level or time difference into a direction | SP-200…219 (level and time differences, fitted curves), IN-130…155 (set-ups, recording angle, comb filtering, spot microphones), SP-053, SP-056, tables `data/stereo_mic_systems.csv`, `data/stereo_coincident_recording_angle.csv`, `data/stereo_equivalence_spacing.csv` |
| model or choose a microphone (pattern formulas, directivity, proximity, data-sheet figures, boundary and ribbon types, DI box) | DP-MIC-001…004, DP-MIC-005…030, table `data/mic_first_order_patterns.csv` |
| look up what the lecture sheets of E. Sengpiel added in run 4 (levels and units, sound field, rooms, filters, connections, hearing, instruments) | AU-028…029, DP-AIR-024…026, DP-COMP-024, DP-ELEC-006…014, DP-MIC-005…030, DP-ROOM-041…048, DP-SPK-041, DP-XFMR-010, HM-006…008, HM-018…019, HM-170, IN-024…028, IN-086, IN-130…155, IN-180, IN-190…191, SP-020…021, SP-037, SP-061…063, SP-076, SP-083, SP-102…103, SP-200…219; clauses were added to AU-102, AU-150, DP-AIR-001, DP-AIR-003…004, DP-COMP-021…022, DP-MIC-001…002, DP-ROOM-004, DP-TAPE-002, DP-TUBE-012, HM-090, HM-092, HM-163, IN-020, SP-001, SP-007…008, SP-051…052, SP-054, SP-056, SP-060, SP-101 |
| are asked which brain rhythm or which brain region responds to a stimulus (sound, light, electric current, magnetic field, ultrasound, vibration, breathing, meditation, hypnosis, smell, taste, touch) or under a substance, or want to build a feature on such a response | sound: NE-020…045 and NE-100…117, NE-140…155, NE-180…190; other routes and substances: ST-001…012, ST-040…058, ST-080…090, ST-120…134, ST-160…170, ST-200…208, ST-240…252, ST-280…292, ST-320…330 in file 14 (studies; no doses, no instructions, no safe setting); which entry names which rhythm, region and method: `data/stimulation_index.csv` (an index of words: it does not say whether something rose or fell); what rose, fell or stayed, one row per finding: `data/stimulation_findings.csv` (coded from the entries: read the entry before relying on a row); then DR-040 (what a name and a text may say) |
| meet a "healing" or tuning frequency, a chakra tone or colour system, cymatics or a brainwave entrainment product | EF-070…074, EF-100…103, EF-130…132 in file 13 (claims carry grade F; what tests found follows with its own grade), NE-052…054, NE-081 |
| are asked what a substance does to brain rhythms (caffeine, nicotine, alcohol, sedatives, psychedelics such as DMT, LSD, psilocybin and mescaline, MDMA, cannabis, ketamine) or whether a molecule or its formula can be turned into tones, tempi or colours | measured EEG and imaging results: ST-200…208, ST-280…292, ST-320…330 in file 14 (no doses, no instructions); the octave arithmetic on measured absorption bands: EF-041, EF-042 and `data/molecule_octave_tones.csv` (grade F: arithmetic on a number, never a statement about an effect); then DR-040 |
| need the current edition of a standard | `STANDARDS.md` |
| work on a specific plugin or module of ours | the plugin map in the private project notes (not in this public repository) |
| design a limiter or true-peak-safe clipper | AU-100…103, AU-122…126, AU-027, then `GAPS.md` section 5 (**partly covered**: release shaping, algorithms and thresholds for pumping are missing) |
| do STFT/spectral processing, crossovers, multiband splitting, time-stretching | AU-152…154 (frame length and musical noise in spectral noise reduction), AU-048, AU-049, AU-064, AU-065, GD-027, GD-028 (crossovers and band splits); **time-stretching and other spectral effects are not covered**: `GAPS.md` section 5; say so to the user instead of improvising numbers |

## Files

`knowledge/01-hearing-models-scales.md` (HM) · `02-spatial-hearing.md` (SP) · `03-device-physics.md` (DP) · `04-dsp-artifact-audibility.md` (AU) ·
`05-body-conduction-ultrasound-tissue.md` (BC) · `06-hearing-health-listening-practice.md` (HH, LP) · `07-auditory-neuroscience-crossmodal.md` (NE, four CM) · `12-interfaces-seeing-hearing.md` (CM) · `13-esoteric-teachings-fringe-claims.md` (EF; grade F: claims, never facts) · `14-stimulation-other-routes-substances.md` (ST; studies, no doses and no instructions) ·
`08-instruments-synthesis.md` (IN) · `09-transducers-gear-daw.md` (GD) · `10-design-rules-process-plausibility.md` (PL, DR; proposals) · `11-amp-modelling-guide.md` (DP-AMP-001…085; mostly proposals) ·
`data/` (tables) · `tools/ppk.py` (the formulas as code) · `tools/verify.py` (numeric self-checks).

Constants that live in our own code (the ISO 226:2023 parameter table) are referenced, not copied.

## Ten reminders (pointers only: cite the entries, never this list)

1. Equal RMS is not equal loudness; a wider spectrum is louder (HM-052). BS.1770 is a weighted level meter, not a loudness model (HM-086, HM-089).
2. A psychoacoustic model needs a playback-level anchor (HM-087); without one, results are only relative.
3. One sample of wet/dry misalignment costs 3 dB at fs/4 in a 50% mix (AU-044).
4. Sample peak is not true peak (3 dB for an fs/4 sine; AU-102); a 4× detector still under-reads by up to 0.69 dB (AU-100); a ceiling set before down-sampling does not hold after it (AU-103).
5. How much aliasing suppression is needed depends on pitch and masking, not on one number (AU-001, AU-002).
6. Linear phase at low frequencies means long pre-ringing (AU-066: count it in periods of the frequency); how much of it is masked is contested, from 1–2 ms to about 20 ms (AU-060, HM-104).
7. One group-delay peak below ≈ 0.5 ms (500 Hz to 4 kHz, headphones) was inaudible even with impulses (AU-040); a difference between the two ears shifts the image from about 35 µs (AU-044).
8. ITD below ≈ 1.5 kHz dominates direction; whether direction is usable below ≈ 80 Hz with loudspeakers in rooms is disputed (SP-001, SP-006, SP-072).
9. A side signal added as +S/−S cancels in mono; delay-based widening combs (SP-055, SP-056).
10. 4 Hz modulation is the most noticeable fluctuation, 70 Hz the roughest (HM-121, HM-124).
