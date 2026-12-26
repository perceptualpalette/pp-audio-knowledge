# Gaps, open checks and contested items

Sections 1 to 5 give the present state (brought up to date on 2026-12-24, after run 3, stage 4); sections 6 to 22 are the log of the runs, each as it stood when it was written. This file is the honest remainder: what the knowledge base does **not** yet know or has
not verified. Work it down in later runs; delete a line only when the corresponding entry has been upgraded.

## 1. Deviations between this knowledge and our code

Kept in the private project notes since 2026-12-22 (this repository is public and describes no private code).
A session that works on our code must read that list there; sections 2–9 below are about the knowledge itself.

## 2. Read by machine extraction only: re-read the original before coding

- ECMA-418-2 clause 5.1.7 nonlinearity (threshold/exponent table) and clause 8 exponent function e(z): our extraction was garbled (HM-073, HM-074).
- Brown & Duda 1998: equations and Tables I/II (pinna reflection coefficients, delays) did not survive extraction; SP-013 rests on a patent's quotation and on the constants in our code.
- Traunmüller's critical-bandwidth formula (as a function of z): extraction ambiguous; not entered.
- ISO 226:2023: the limits of validity were read in the public scope text on 2026-12-23 (HM-013); the parameter table of the standard stays unread (paywalled).
- EBU Tech 3276 listening-level formula (LP-004): the sign was lost in extraction of the EBU Technical Review; minus and the ±0.25 dB tolerance were then read in Recommendation ITU-R BS.1116-1 (an edition of 1997). The Tech 3276 PDF itself could not be opened, and the BS.1116 edition in force was not compared.
- Saberi & Perrott 1990 (SP-112) was read from a scan: the fastest velocity (320°/s in the abstract, 230°/s in the method section as extracted) and the vertical optimum are uncertain.
- Run 3, stage 3, part 2: every row of `data/perception_catalogue.csv`, `data/modulation_thresholds.csv` and `data/timbre_words.csv` was read by research agents through a summarising fetch tool; rows whose `doubt` cell says so come from tables or figures (list in section 15). HM-169: the equation was read from the alternative text of the formula on the article page (twice, same result); the paper prints no worked example to check against.
- Run 3, stage 4: table VIII of the paper behind IN-001 (fundamentals up to which a corrected sawtooth is free of audible aliasing) and the
  formula of the membrane fundamental (IN-060: an image on the page; the constant was recomputed instead) did not arrive as printed.
- No fetched page was seen verbatim (summarising tool). For every A or B number that becomes a constant or a test threshold, open the source yourself.
- Moore's handbook chapter (MOORE-HB) and his textbook (MOORE-INTRO6, first 100 000 characters of a course copy) were read through a summarising fetch; re-read the page before a threshold becomes a test value.
- Run 3, stage 1: the agents read their sources through a text-extraction tool that drops or garbles formulas and tables. Seen only in an equivalent form, in garbled form or as worked examples: the small-signal formulas of DP-SPK-001, the state equations of DP-SPK-024, the hysteresis equation of DP-XFMR-003, the resonator formula of DP-ROOM-005, the EBU part of DP-ROOM-021, the level tables behind DP-TAPE-004.
- Seeing and hearing, brain rhythms (collected 2026-12-23): every row of `data/crossmodal_catalogue.csv` and every entry that cites it was read by research agents through the summarising tool, long pages only in their first part. The entries first graded A after one reading were read a second time on 2026-12-24 (section 21). Read once and graded A now: CM-065 and CM-068; the theses behind CM-063 and CM-064 were read in parts. Figures that came from garbled tables: the six percentages behind CM-061 (they fit multiples of 1/13, which the check script tests) and the times behind CM-060 (no unit in the paper).
- Run 3, stage 4: the test signals and expected readings of EBU Tech 3341 and 3342 (HM-084, HM-085, AU-101), the table values behind the checks of HM-090 and the sample table of ISO 9613-1 (DP-AIR-010) were read through the summarising tool; compare them with the documents before a test of a product relies on them.

## 3. Grade C numbers that a SPEC or a test would lean on (verify first, highest value first)

1. Tubes and transformers: checked at sources in run 3, stage 1 (section 11). The plate-current parameter sets are fits to published curves, not measurements; the supply sag figures are one worked example (DP-TUBE-011). DP-XFMR-005 keeps grade C.
2. Tape: checked at sources in run 3, stage 1. Maximum-output and saturation figures come from one data sheet (DP-TAPE-011); every other tape type needs its own sheet.
3. Compressors: the time constants of vari-mu, diode-bridge and PWM designs (DP-COMP-012, DP-COMP-014, DP-COMP-015) now rest on reviews and makers' notes (grade B), not on service documents. DP-COMP-004 and DP-COMP-020 were checked in run 3, stage 4 (section 22): what a tutorial paper and makers' texts say is sourced now; the rule of 3–5 periods and the 5–50 ms of RMS detectors were not found.
4. Masking: the lower slope and the growth with level now rest on sources (HM-100, HM-101, grade B). The upper-slope formula of HM-100 was found in a second source with the same sign (stage 4); that it is Terhardt's was not. Still unverified: the bracket of the Zwicker specific-loudness formula (HM-062; two flawed copies were seen).
5. Distortion, latency and spectral thresholds: checked in run 3, stage 3 (section 13). AU-020 rests on figures reported second-hand; since stage 4 (section 22) AU-022 rests on a review, AU-023 is recorded as contested and AU-150 names a review for its figures.
6. Hearing-threshold formula (HM-015) and the 8 kHz figure of the age statistics (HM-016): sourced second-hand in stage 4 (a dissertation; a university report that quotes the standard). The temporal-processing constants HM-140, HM-141 and HM-144 were checked in run 3, stage 3.
7. Loudspeakers: DP-SPK-020 (magnets), DP-SPK-025 (cone breakup; two magazine articles) and DP-SPK-033 (near field) were checked in stage 4 (section 22); in DP-SPK-032 the closed-box formula and the coupling of several drivers are sourced, its open-back and standing-wave clauses are not; DP-SPK-021 stays contested. Small-signal data beyond the manufacturers' sheets come from a third-party database (DP-SPK-011).
8. Spatial: checked in run 3, stage 3 (section 13). The panning laws of SP-052 are sourced since stage 4. Still grade C: the full-lateralisation values of SP-054 and the coherence JND near 0 (SP-057).
9. Ultrasound exposure limits, medical output limits, electrical thresholds (BC-101, BC-102, BC-210, BC-305): quote only from the current standard.
10. Noise-exposure limits and dose rules (HH-001…009, BC-071): quote only from the current legal text or standard, never from this file, in anything a user will read.
11. Clauses whose grade B still rests only on the owner's research packages (source mode `package`, not re-opened): the H.870 editions in HH-006, the third study in HH-024, the EN 50332-1/-2 clause of HH-007, the appended clause of HM-182, the dynamic-range clause of HM-005, the 1000 Hz clause of HM-146, the interval clause of HM-167. LP-043 rests on third-party pages, not on the services themselves.
12. Numbers the verifier of run 2 looked for and did not find in a source (grade C): 79 or 82 dB weighting (LP-002), K-12 (LP-003), 78 dB(A) for five channels (LP-004), peaks of 139 dB SPL (LP-021), crest-factor and loudness-range ranges (LP-040), the 8–12 dB loudness-war figure (LP-041), true-peak limit of AES TD1008 and the TD1004 window (LP-044), ATSC A/85 tolerance (LP-045), 40 hours in EN 50332-3 (HH-007), 120 dB peak for children and 118 dB limiters (HH-008), the ear canal alone (HM-183), Mills' numbers beyond "about 1° in front" (SP-111), 0–5 dB for deep fits (BC-020), BC-021, BC-065, BC-066, the band range of the ACGIH limit (BC-071).

## 4. Contested or weak (grade X): never present as established

Entries graded X as a whole: HM-051 (10 dB per loudness doubling as a universal rule) · HM-220 (hypersonic effect) · HM-221 / AU-120 (high-resolution playback audibility) ·
HM-222 and NE-025 (hidden hearing loss in humans) · NE-022 (binaural-beat efficacy) · NE-023 (40 Hz stimulation) ·
SP-058 (low-frequency decorrelation and envelopment) · AU-023 (the level dependence of a distortion against its amount) · AU-045 (absolute polarity) · DP-SPK-021 (alnico "sag" by demagnetisation) · DP-ROOM-040 (frontier acoustics) ·
IN-021 (Stradivari explanations) · IN-044 (electric tonewood) · GD-008 (MEMS speaker claims) · BC-018 (soft-tissue conduction weight) · BC-063 (vibroacoustic therapy) ·
NE-071, NE-073, NE-074, NE-076, NE-078…082 (popular claims on music, noise and hidden messages) · CM-056 (the look of plug-ins).
Entries of another grade with one clause marked X: NE-004 (human phase-locking limit) · NE-008 (oscillator entrainment) · BC-019 (mechanism of ultrasonic hearing) · BC-061 (spike-timing pitch of vibration) ·
BC-101 (adequacy of ultrasound limits) · LP-020 (the "missing 6 dB" of headphone listening) · BC-211 (LIPUS) · BC-212 (ultrasonic neuromodulation) · BC-301 (skull/brain conductivity ratio) · HH-010 (hidden hearing loss in humans) ·
the duration of backward masking (HM-104, AU-060: about 1–2 ms in a review of perceptual coding, up to 20 ms on a course page) · the loudness formula below 40 phon (HM-050: two web pages against an open implementation, constants ten times apart) · the true-peak recommendation for lossy codecs (AU-102, quoted third-hand).
Clauses marked X in run 3, stage 3, part 2: agreement on the word *warm* (HM-128) · the order of two clicks (HM-142) · the best velocity for hearing movement (SP-112) · the just-noticeable change of the direct-to-reverberant ratio and of the early decay time (SP-115).
Marked X in the run on seeing and hearing (2026-12-23, section 20): the oscillator reading of beat-rate peaks in the EEG (NE-031) · the popular mappings of tempo, drumming, tuning and single frequencies onto brain states (NE-050…054, NE-056) · whether a visual task weakens the early processing of sound (CM-022) · one attention capacity or one per sense (CM-027) · sight over sound in music competitions (CM-052) · optimal weighting of what is seen and heard (CM-008) · capture of attention by salience (clause of CM-040).

## 5. Not covered yet

- Spectral (STFT) processing artefacts: frame length against residual noise and against the smearing of transients in noise reduction is covered by model-based figures since run 3, stage 3 (AU-152…154); still missing: listening tests, window and hop in other spectral effects, phase-vocoder phasiness (needed for spectral compressors and loudness detectors).
- Time-stretch and pitch-shift artefacts; formant preservation.
- Limiter and clipper design: some figures since run 3, stage 3 (AU-122…126: playback hardware and codecs fed with overs, a high-pass after a clipper, the tolerated depth of fast limiting, time constants named in a patent); still missing: release shaping, true-peak limiting algorithms, clip-and-filter iteration, thresholds for pumping and intermodulation.
- Found missing by the critic of run 3 (section 22), each for a task that a session may meet: a rule that turns a level of aliasing or of distortion into "heard or not" for music (AU-010 and DP-COMP-023 give levels for sines only); aliasing of two tones; a listening test of pre-ringing, and shelves and tilt filters in the table of AU-066; the parameters of the equal-loudness contours of 2023 (HM-013) and a coded, verified model of spectral loudness (HM-060…063 name the methods, HM-062 is unverified, HM-063 lacks its constants); the 468 weighting as a formula (HM-092 only names it); hysteresis parameters fitted to one of the tapes of `data/tapes.csv` and a spectrum of wow and flutter (only weighted totals); small-signal sets (Qms, Vas, Bl) for many guitar loudspeakers, the saturation level of guitar output transformers and a model of a cone above its breakup; a table of the interaural level difference by frequency and angle under a name of its own (it stands in the octave columns of `data/dummy_head_vs_sphere.csv`, for one manikin); for interfaces: smallest sizes of text, controls and click targets, dark backgrounds, the refresh rate and the peak-hold time of meters, a tested palette.
- Crossovers and multiband splitting: the audibility of steep and of linear-phase splits, alignment between bands, lobing and overlap are covered since run 3, stage 3 (AU-048, AU-049, AU-064, AU-065, GD-027, GD-028); still missing: band linking, general filter-design practice, parameter scaling and control laws.
- Noise-shaped dither curves; word-length handling in hosts.
- Speech-intelligibility and hearing-loss models (STI, sEPSM, Cambridge hearing-loss simulation).
- Reverberation perception in depth (mixing time, echo density thresholds, modulation in tails).
- Externalisation and HRTF-individualisation literature (only recalled, SP-070); Ambisonics and object-based rendering.
- State of neural modelling after 2020 (DP-VA-005 is legacy plus recall; the field moves quickly).
- Licensing and availability of reference implementations (ISO 532-3 source code, ECMA-418-2 implementations, libebur128).
- Wind and brass instrument physics; frontier acoustics (both already thin in the legacy digest).
- Quantitative bone-conduction data (transfer functions, own-voice ratios): only abstracts were read.
- Model-specific hardware data are not recorded here.
- Conversion of headphone levels to free-field or diffuse-field equivalents (ISO 11904), needed for any dose display on headphones: only named (LP-020).
- A measured comparison of minimum-phase and linear-phase impulse responses for narrow bass filters against backward masking (the demonstration that PL-021 and AU-060 ask for); how far ahead the pre-ringing reaches is computed since run 3, stage 4 (AU-066), a listening test is still missing.
- Seeing and hearing (sections 20 and 21): what a spectrum analyser alone, a gain-reduction meter, a waveform display or a displayed setting value does to decisions made by ear; eye movements during mixing; finding one's own tracks by name, symbol or colour; cutting music or editing notes by eye against by ear; whether the laboratory effect of inattentional deafness carries over to mixing with clearly audible material; controlled tests of price or brand labels on headphones; the size of the sighted bias in loudspeaker tests; isochronic tones; any tested mapping of notes or tempi onto brain rhythms or regions.

## 6. Sources that could not be read in run 1

- J-STAGE full text of the ISO 226 revision review (blocked for robots): only the abstract.
- dafx.de paper archive (not reachable): Chowdhury 2019 tape model, Yeh papers, Holters & Parker BBD model.
- normankoren.com was read later by the verification agent (DP-TUBE-002, DP-TUBE-003).
- Wikipedia formulas are images and were not captured; tables and text were.
- JASA, JAES, IEEE full texts behind paywalls: abstracts and open-access copies only.
- Run 2: paywalled or blocked and therefore not read: ISO 1999:2013 (catalogue abstract only), EN 50332-1/-2/-3 (preview of part 3 only), EN IEC 62368-1, ISO 11904, ATSC A/85, the full texts of AES TD1008 and AES77, of ITU-T H.870 (2018 and 03/2022) and of the ICNIRP statement of 2024; the consolidated EUR-Lex text of Directive 2003/10/EC; the EBU Tech 3276 PDF itself. Two addresses recorded in SOURCES.md redirected later the same day (NETFLIX-MIX, AES-13428).
- Run 2: abstract or excerpt only: Perrott & Saberi 1990, Flanagan, Moore & Stone 2005, Bolanowski et al. 1988, Hjortkjær & Walther-Hansen 2014, Chandler & Grantham 1992; read in part: Le Prell 2012, the NIOSH criteria document, Moore's handbook chapter (first half), Croghan's thesis. Never opened: Mills 1958, Shaw 1974, Fligor & Cox 2004 itself, Vickers 2010, Katz's own text on the K-System, Killion 1988.

## 7. Known weak spots of the legacy digest

- Corrected on 2026-12-22 after verification: BC-070 (infrasound thresholds were off by up to 12 dB), GD-003 (the two Olive correlations are not conflicting), GD-006 (wave-field-synthesis spacing), HM-221 (percentage).
- CM-001: the lip-sync values were first read on a vendor page; since 2026-12-23 the entry rests on ITU-R BT.1359-1 itself.
- All remaining "L" entries: the 2026-10-30 run did not record which source a number came from. Files 08 and 09 were checked at
  sources on 2026-12-24 (section 22); the tags L and C that remain there mark single clauses that were looked for and not found.

## 8. Checked by the verification agents and still unverified

Run 2: see section 3, items 11 and 12. Run 1:

HM-062 (textbook specific-loudness formula; the standard uses another parameterisation; two flawed copies seen in stage 4) · HM-092 (+12.2 dB at 6.3 kHz) · SP-013 (αmin = 0.1, θmin = 150° not legible in the paper copy; they rest on a patent quotation and on our code) ·
SP-017 (regression coefficients, paywalled) · DP-TUBE-014 (12AT7 and EL34 parameter sets) · DP-TAPE-021 (thickness- and gap-loss formulas) ·
AU-081 (thresholds per instrument) · AU-110 (attribution) · AU-121 (figure for test tones) · BC-305 (body impedance, leakage limits) · GD-003 (r = 0.86).
Standards not opened: ITU-R BS.1387, ISO 3382-2, ISO 389-3, IEC 60479-1 status, current catalogue status of ISO 532-1/-2 and ISO 9613-1.
A/B entries not re-opened by the verifier: HM-010, HM-012, HM-061, HM-075, SP-010, BC-012, BC-015, BC-301, DP-AIR-020.
`tools/verify.py` checked DP-AIR-010 at nominal instead of exact mid-band frequencies and against two of the six table rows only; since run 3, stage 4 it also compares the formula with printed values at exact mid-band frequencies (section 22, part A).

Run 3, stage 1: see section 11. Verified there and no longer open from the run-1 list above: DP-TUBE-014, DP-TAPE-021, DP-AIR-020.
Run 3, stage 3: see section 13. No longer open from the run-1 list above: the formula of SP-017 (seen in an equivalent form) and the attribution of AU-110 (the survey paper was read).

## 9. Differences between the imported packages and this base (run 2, 2026-12-22)

Each row was decided as shown; the ledger in `tools/ledger/` records the table values one by one. Rows marked (V) were settled by the verifier of run 2 at the source.

| Topic | Package | This base | Decision |
|---|---|---|---|
| Infrasound threshold | "above 120 dB below 4 Hz" | 107 dB at 4 Hz, ≈ 112 dB at 3 Hz (BC-070, sources read in run 1) | not taken over; 120 dB is reached only near 2 Hz |
| EBU R 128 tolerance | ±0.5 LU, ±1 LU live | ±1.0 LU where exact normalisation is impractical, ±0.2 LU measurement error (HM-083) | ±0.5 LU belongs to the 2014 edition and is superseded (LP-045) (V) |
| Group-delay thresholds of Blauert & Laws | 3.2 / 2 / 1 / 1.5 / 2 ms | 3.2 / 2.1 / 0.9 / 1.3 / 1.9 ms (AU-042) | the package's values are the usual rounding; unrounded values kept |
| Level JND of a 1 kHz tone at 80 dB SL | 0.3 dB (handbook chapter read) | 0.5 dB (recalled) | 0.3 dB adopted with its method named; 0.5 dB kept as the figure of another method (HM-160) |
| Output limits of personal music players | 85 and 100 dB(A) "from Decision 2009/490/EC" | — | the Decision holds neither figure (it says 80 dB(A) for 40 h and 89 dB(A) for 5 h per week); 85 and 100 dB(A) come from an amendment to the product standards (HH-007) (V) |
| "50 dB for infant sleep machines" | advice for the machines | — | it is a limit for nurseries, used as yardstick in a study of such machines (HH-008) (V) |
| Threshold shift after 4 h of music | "typically 5–15 dB at 4 kHz", recovery in 1–2 days | — | mean 6.3 ± 3.9 dB, range 0–13 dB; within 2 dB the next day, complete after one week (HH-020) (V) |
| Binaural masking level difference with pulse trains | listed among normal-hearing thresholds | — | the study is on cochlear-implant users with electrical stimulation (SP-082) (V) |
| Loudness war | RMS level of pop CDs up ≈ 8–12 dB (Vickers 2010) | — | not found in a source; the one analysis read gives roughly 5 dB since the 1970s and a 3 dB lower crest factor (LP-041) (V) |
| K-System | "Katz later suggested ≈ 77 dB for small rooms" | — | 77 dB is the K-14 calibration itself; a room-size table from another source is recorded instead (LP-003) (V) |
| Portable players, reference of the level | diffuse-field equivalent | — | two secondary sources say free-field equivalent (LP-021) (V) |
| AES TD1008, mixed content | −17 LUFS | −18 LUFS for "assorted" content | both stand in the document for different cases: −18 for assorted on-demand content, −17 for mixed-format and sports streams (LP-044) (V) |
| True-peak advice of one streaming service | "contradictory (−1 or −2 dBTP)" | — | not contradictory: −1 dBTP in general, −2 dBTP for masters louder than −14 LUFS (LP-042) |
| Echo threshold after build-up | 15–25 ms | — | confirmed (SP-060) (V) |
| Echo threshold for speech and music | 30–50 ms | 40–50 ms for speech, 80–100 ms for music (SP-050, another secondary source) | **not reconciled**; both ranges stand, SP-060 says so. The 30–50 ms of the cited paper are stimulus delays, not a measured threshold |
| "Critical bandwidth" at 1420 Hz | 250–300 Hz | ERB 178 Hz, Zwicker–Terhardt 214 Hz | all three kept as different definitions (HM-054) |
| Tactile channels | Meissner 5–50 Hz, Pacinian 40–500 Hz | 2–40 Hz, 40–400 Hz (legacy) | both ranges kept as approximate; best sensitivity about 30 Hz and about 300 Hz from an abstract (BC-061) (V) |
| Occlusion effect | up to 20–30 dB shallow, 0–5 dB deep | — | a source read gives more for a shallow seal (about 34–38 dB at 200 Hz); the package's figures kept as unverified (BC-020) (V) |
| Variation of headphone response between people | ±5–10 dB above ≈ 2 kHz | above ≈ 6 kHz (SP-034) | both unverified; LP-024 names both |
| Onset asynchrony | under 1 ms detectable | 20–40 ms segregate a partial (HM-201) | two different questions; both kept (HM-148) |
| Audibility of small level changes | "broadband changes below about 0.5 dB are practically inaudible" (evaluation text of the second package) | a broad resonance is detectable from about 0.3 dB, as a review states (AU-150); that 0.2–0.5 dB already bias a comparison was not found at a source (AU-200) | not taken over |
| ACGIH infrasound limit, band range | 1–80 Hz | — | 1–100 Hz in the one source seen; open (BC-071) (V) |

## 10. Audit of 2026-12-22 (after run 2): what it did and what it leaves open

- Every entry was read once against the model's own knowledge, and 111 stated numbers were recomputed independently of `tools/ppk.py`
  (110 agree; the 0.35 ms and 13 cm of SP-016 are both printed in the paper and differ by about 1 cm of path). That is a consistency
  check, **not** source verification: grade C and L entries stay what they are.
- Looked up that day and corrected: DP-SPK-010 (two rows had carried the resonance of the 16 Ω version without saying so), HM-221,
  SP-011, the status of three standards (STANDARDS.md), GD-040; the air row of `data/tissue_acoustic.csv` was removed (BC-202).
- Left open by it: the voice-coil diameter of the Legend 1258 and the 102.3 dB of the Swamp Thang (dealer page or third-party database only);
  the resonance of the P12R per version (third-party database only); the rated power of the 32 Ω P12Q (40 W in one version of the sheet, 50 W in another);
  the authors of the second source of SP-011 (not visible in the excerpt).
- Share of entries with a source (grade A, B or P) per file: 01 50%, 02 43%, 03 10%, 04 24%, 05 26%, 06 50%, 07 0%, 08 0%, 09 4%.
  Device physics is the part that design work leans on most and that is sourced least: verify it first (section 3, items 1–3 and 7).
- Ideas for data that the base does not hold yet (complete driver parameter sets per impedance version, cabinet dimensions, tape and
  transformer data sheets, digitised tube curves, HRTF and headphone measurement databases, modulation-detection thresholds over rate,
  just-noticeable differences of control parameters, studies of timbre words, reference values from open implementations of the loudness
  models) were proposed to the owner on 2026-12-22; what is taken up is decided per research run.

## 11. Research run 3, stage 1 (2026-12-22): device physics checked at sources

- Four research agents checked 86 of the 94 entries of file 03 that had no source, clause by clause (296 clauses: 171 confirmed,
  74 partly, 8 wrong, 43 not found). 82 entries changed (CHANGELOG.md); 80% of the entries of file 03 now carry grade A or B.
- Not reached (search and fetch budget used up): DP-SPK-020, DP-SPK-025, DP-SPK-033, DP-MIC-003, DP-MIC-004, DP-ROOM-003,
  DP-ROOM-020, DP-ELEC-005. Stage 4 reached all of them (section 22).
- Looked for, nothing usable found, grade kept: DP-XFMR-005, DP-COMP-004, DP-COMP-020, DP-ELEC-001, DP-VA-006, DP-ROOM-002,
  DP-MIC-002 (its cardioid clause was corrected by calculation). Partly sourced with the entry's grade kept at C: DP-SPK-032,
  DP-BBD-004, DP-ELEC-003. Stage 4 came back to these entries (section 22).
- 46 entries of grade A or B contain a clause tagged [C] or [L]: that clause was looked for and not found, for example the
  15 dB attributed to shorting rings (DP-SPK-023), an output impedance of 4–6 Ω (DP-SPK-030), 3 dB as the typical thermal
  compression (DP-SPK-022), the Eyring formula (DP-ROOM-001). The entry's grade holds only for the clauses before that tag.
- Grade A in this stage means that an agent fetched the primary document (data sheet, paper, recommendation) and read the clause
  there, through the extraction tool named in section 2: DP-TAPE-004, DP-TAPE-011, DP-COMP-001, DP-COMP-002, DP-VA-005,
  DP-ROOM-010, DP-ROOM-021 and single clauses of DP-TUBE-006, DP-TUBE-014, DP-SPK-011, DP-SPK-024, DP-COMP-022.
- Driver table (DP-SPK-013) after two collections (2026-12-22 and 2026-12-23). Nothing found or not confirmed: JBL (no current
  driver for guitar or bass guitar found), Avatar and Panama (no driver data found), Electro-Voice (one model; its product pages
  redirect, so it is not confirmed as current), Vox and Boss (no driver parameters published; four models each seen by name).
  Makers that publish little: Weber (no resonance, sensitivity or small-signal data; 32 models seen by name only and left out; most
  series unopened), Scumback (no resonance; power versions only in the notes), Celestion (guitar drivers without small-signal sets;
  Re of the Heritage G12M (55 Hz), magnet weight of the F12-X200 and the sheet of the BL10-100X still missing). Partial: Eminence
  (several 10- and 12-inch and bass models missing), Jensen (some Jet 10-inch models; five rows carry two readings of the voice-coil
  diameter, 1 in and 0.98 in), WGS (nine pages of 8-, 10- and 15-inch models unread; the maker does not say which impedance version
  its parameter set describes), ToneSpeak (New Orleans, the 8- and 10-inch models and all 16 Ω versions; its sheets were read as
  dealer copies and print Cms with one digit), Mojotone (several rows from search-result titles only), Fane (one series), Hesu (one
  model), Peavey (sheets read from stored copies; the 1203 is discontinued, and its sheet and the maker's web page print different parameter sets; three models were seen as still sold, the others not checked). Tone Tubby: a second reading
  of the tables on the maker's shop page returned small-signal values with evident copying errors between rows (identical sets for
  different sizes) and was left out; the rows keep impedance, magnet and power only, and each product page has to be read by itself.
  Flagged as inconsistent in the derived table: Jensen Falcon 50 (12 inch) 8 Ω (vas -17%); Peavey 1208-8 SPS BWX 8 Ω (fs +6%); Peavey 1508-8 SPS BWX 8 Ω (fs +8%; vas -15%); Peavey 1203-4 BW 4 Ω (Re is 1.30 of the nominal impedance); Peavey 1203-8 BW 8 Ω (fs +9%; qes -15%); WGS Veteran (qes +12%); WGS Reaper HP 4 or 8 or 16 Ω (qes -13%). One figure differs from DP-SPK-010: the maker's page of the 16 Ω
  Swamp Thang gives 102.3 dB where the small table has 102 dB.
- Cabinet table (DP-SPK-034), collected on 2026-12-23 with a small budget per group; most rows rest on a single page. Hardly
  covered: famous discontinued cabinets (3 rows in all) and combos (18 rows of 7 makes; no back type for the Fender combos).
  Per make, missing or doubtful: Marshall (8 of the 34 cabinets on its page; it publishes neither material nor back type; 1960BV,
  Origin, Studio Vintage and all combos missing); Vox (V112TV, AC10, AC4 missing; depth of the V212C 266 or 268 mm; two combos with
  unconfirmed status); Orange (PPC212OB, OBC115C and the combos missing; weight and wall thickness of the OBC810C differ between
  pages); Blackstar (two pages of the maker give different dimensions for the St. James 412 and 212VOC; the St. James 112 row is
  doubtful); Victory (most cabinets missing); Mesa/Boogie (1x12 models, straight 4x12 and further bass models missing); Fender
  (Princeton missing; the two Bassbreaker rows come from a doubtful manual extraction and have an unconfirmed status); Peavey
  (112-6 and combos missing; status of four PVH bass enclosures unconfirmed); PRS (no back type for seven rows); Supro (two rows
  with depth only); Bogner, Bad Cat, Jackson Ampworks and TWS (dealer pages only; one Jackson row without dimensions);
  Hughes & Kettner (TS 112 Pro, CC 412, MC 412 not found); Hiwatt (two rows without dimensions); Zilla Cabs (no weights; no 1x12
  or 4x12); Barefaced (no plywood thickness); Hesu (B810 not read; one height label doubtful; its pages show two weights);
  Engl (E412XXL not read). Marked in the derived table for an unusual outer volume: Blackstar HTV-112 MK III, BluGuitar NanoCab
  (two rows), Peavey PVH 212, Peavey invective.412; check there whether the published figures describe the cabinet or its packaging.
- Spot check by a second agent on 2026-12-23 (16 entries, 18 driver rows, 13 cabinet rows against the pages): 41 agree, 6 agree in
  part, none differs. Not reached: seven cabinet rows (Fender, PRS, BluGuitar, Hughes & Kettner, Zilla Cabs, Revv, Soldano) and
  single clauses (the manual figure of the Vox V212C, Re and Qts of DP-SPK-011, parts of DP-VA-005, DP-ELEC-003, DP-BBD-001,
  DP-TUBE-006 and the EBU part of DP-ROOM-021). Its remarks, not followed up yet: the current revision of the TL07x data sheet is
  said to print a higher typical slew rate (20 V/µs) than the revision cited in DP-ELEC-003, so re-read it before using the figure (re-read in stage 4: DP-ELEC-003 gives both revisions);
  the maker's page of the Tone Tubby Humboldt Ceramic holds sensitivity, resonance and frequency range that the driver table lacks;
  the sheet of the Peavey invective.412 does not say whether its dimensions are those of the product or of the packed product.
- Second spot check on 2026-12-23 (17 rows of the second driver collection against the makers' pages and sheets): all agree; its remarks are in the notes of the rows.

## 12. Research run 3, stage 2 (2026-12-23): device data tables

- Collected by research agents: the tables of DP-TAPE-034, DP-TAPE-035, DP-TUBE-015, DP-TUBE-016 and DP-XFMR-007…009. Every row
  carries its address, the kind of source and remarks on doubtful readings. All documents were read through text extraction, and
  scans of historical sheets lose their columns: use a row with a remark in `doubt` only after opening the document yourself.
- Tapes: the Quantegy sheets of 456, 499, GP9, 406 and 407 print neither tape speed nor reference level, bias, saturation output
  or weighted noise; per-speed figures of the 456 were not found as numbers. No data sheet of the 3M 996 and none of the Agfa
  PEM 468 was found. SM 900: saturation flux 2930 nWb/m in the EMTEC sheet against 2320 nWb/m in the later sheets, coating 19.0
  against 17.5 µm, total thickness 50.5 against 52.0 µm; its distortion figures in percent and in dB above the reference level do
  not match each other as read. A historical table of the AES differs from the makers' sheets for SM 900 and SM 468.
  27 figures whose speed column had only been inferred were left out.
- Tape machines: the technical data in the manual of the A827 could not be read (a dealer's page was used); no signal-to-noise or
  response figures for the half-inch ATR-102; wow and flutter and several signal-to-noise columns of the A820 were lost in the
  scan text, and the speed assignment of three of its response rows is unresolved; two ATR-100 figures are contested between
  secondary pages; head-gap lengths and Dolby HX Pro were found nowhere. Eight rows with inferred labels were left out.
- Tubes: no data sheet that was read states where grid current starts; a rectifier's voltage drop only for the 5U4GB; weak sources
  for 5879, EF86, 6SL7, 6SJ7 and 5751 (the characteristics of the EF86 and the operating points of the 6550A come from tube
  databases that do not name their sheets); no original Tung-Sol or GE sheet of the 6550 was read, and the sheet of the 6550C that
  was read prints a bias 22.5 V more negative than the 6550A rows at the same voltages and idle current, so it gives no operating
  points for a 6550; no GE or RCA sheet of the 6L6GC (the sheet used carries the ratings of the older 6L6, and
  its single-ended point of 16.5 W contradicts 6.5 W elsewhere); KT88 and KT66 from garbled scans (the distortion of two KT88 rows
  was left out); 5881, KT77 and 7027A from one current maker only; the limits of the 7591 differ between sources. Differences
  between makers: amplification factor and plate resistance of the 12AY7 (40 and 22.8 kΩ against 44 and 25 kΩ), output
  capacitance of the ECC82 (1.9 against 0.4 pF), output voltage of the GZ34 at 550 V (640 against 610 V). Seven rows with
  inferred columns were left out.
- Model sets: none for 5881, KT66, KT77 and 7591; the paper of Cohen and Hélie and the model libraries of Munro and of Nakabayashi
  could not be read; Koren's KG2 of the 6550 is 4200 in one of his tables and 4800 in another; the Cardarilli set comes from a
  reprint with garbled exponents; five sets by unnamed or pseudonymous authors or with incomplete parameters were left out;
  pentode sets in Reefman's own equations and his sets for triode-connected power tubes are recorded but not evaluated.
- Output transformers: inductances are printed only by Lundahl, Toroidy, for some Sowter types and for one Monolith type; most
  ClassicTone and TAD rows lack the primary impedance, and the ClassicTone rows are dealer data; Sowter's sheets and its catalogue
  disagree on the DC current of four types; one maker of replacement parts prints no figures at all.
- Studio transformers: Jensen's PDF tables could not be read (level limits and distortion come from its selector guides, without
  the distortion condition); Carnhill prints only ratio, impedances and winding resistances; most Lundahl types lack a 20 Hz
  level; conflicts for the Cinemag CMLI-15 (common-mode rejection 105 or 103 dB) and for two Sowter types.
- Spot check by a second agent on 2026-12-23 (63 report lines, 43 searches, 55 fetches): 52 confirmed, 6 in part, 4 differ, 1 not
  opened. Corrected after it: the push-pull rows of the EL84 from one sheet (its 250 V and 300 V columns had been mixed up).
  Marked as contested or left out: the two ATR-100 figures, the distortion of two KT88 rows. It confirmed at the author's own
  text that Reefman's equation has no factor 2 (DP-TUBE-016) and that the 456 sheet names neither speed nor reference level.
  Not spot-checked: the Cinemag, Carnhill and Sowter rows of the studio table, the second collection of output transformers,
  the 6V6 rows, the makers' own manuals of the A827 and the ATR-100.

## 13. Research run 3, stage 3 (2026-12-23), part 1: hearing entries checked at sources

- Four research agents checked the 99 entries of files 01, 02 and 04 that had no source, clause by clause. 86 entries changed
  (CHANGELOG.md). Share of entries with a source (grade A, B or P) now: file 01 88%, file 02 81%, file 04 62%.
- Wrong as they stood, and corrected: SP-055 (widening by a delay is mono-compatible when the delayed copy is added to one channel
  and subtracted from the other), AU-043 (a bell filter is not automatically below the group-delay threshold: about 19 ms for
  +12 dB, Q 4 at 100 Hz), AU-151 (comb colouration stays audible with the copy more than 20 dB down), AU-103 (2.10 dB overshoot
  when only the fundamental of a clipped wave remains), HM-013 (the formula of ISO 226:2023 is valid from 20 phon, not from the
  threshold), HM-028 (the mel scale dates from 1937), HM-053 (short sounds are judged by their onset, long ones by late peaks),
  HM-165 (six octaves are enough for Shepard tones), HM-141 (bandwidths of the modulation filterbank), SP-070 (no fixed order of
  the externalisation factors).
- Looked for and not found, grade kept: the bracket of HM-062, the pure-tone difference limen of HM-161, HM-126 (Aures tonality,
  DIN 45681, spectral flatness), HM-181 (level of the cubic difference tone), SP-059, the pre-delay clause of SP-101, the angles
  of SP-111 beyond the frontal value, AU-140, AU-142, the host clause of AU-083, the filter clause of AU-111, the level figures
  of AU-200. Not checked at a source: HM-087, HM-088 (pointers and advice), AU-084 (pointer), SP-056 (arithmetic only).
  Single clauses that were not found stay in their entries behind a [C] or [L] tag.
- Contested between sources: the duration of backward masking (section 4); the frequency region that dominates pitch (HM-162:
  harmonics 3 to 5 against the older 400–1500 Hz); cochlear compression at low frequencies (HM-180: human estimates about 0.3,
  animal data about 0.5); whether the split at 80 ms between source width and envelopment is perceptually relevant (SP-090).
- Weak sources behind grade B, to be replaced when a better one is read: trade sites (AU-020, AU-201), magazines (AU-024, SP-071),
  a maker's knowledge page (HM-123), a mailing-list posting (HM-100, HM-101), calculator pages of one lecturer (SP-053, HM-050),
  a patent's background section (SP-073), software documentation (AU-102, SP-071), encyclopaedia articles
  (HM-028, HM-050, HM-144, HM-162, HM-165, HM-182, AU-112). Standards were read in their public previews only (HM-013, HM-014, HM-016);
  the reference threshold at 3150 Hz was seen for the 2005 edition of ISO 389-7 only and is not entered.
- Bibliographic details are incomplete (authors, title or year not captured by the reading tool) for these source keys:
  DCGC-PMC2661063, ARXIV-1705.10805, PMC2825387, PMC6869874, OBERFELD-TEMPORAL, SUSINI2002, ARXIV-2504.16223, JAIST-PLEASANTNESS,
  SHEN2014, JAATINEN-OCTAVE, PMC5953344, PMC3202736, PMC8581223, PMC3073004, SO2011, AALTO-DIRBAND2022, HRTFFIELD2022,
  BRUNGART-LATENCY, ACTA-HPTF2021, PMC4769260-REVIEW, PMC3566657, MASON-SPATIAL, PMC4744263-REVIEW, ESP-IMD, ARXIV-2212.01467,
  JMTE-LATENCY, LIPSHITZ1992, AES-14032. The addresses are complete.
- Computed here and checked in `tools/verify.py`, not read in a source: the group delays of AU-043 (bell filters, Butterworth
  high-pass), the percentages of HM-027, the conversions of HM-144, the under-weighting of HM-091, the ratios of HM-105, the
  2.10 dB of AU-103, the 35 Hz of AU-113.

## 14. Amplifier modelling guide (2026-12-23)

- The ratings of DP-AMP-030 are judgement. No study was found that compares all methods on one amplifier for sound, feel and load.
- The worked example covers one amplifier; the building blocks (DP-AMP-055…085) cover more. Twelve amplifiers are complete from makers' drawings read in this run. Still weak: Soldano (redrawn schematic), Mark IIC+ sheet 2 (scan hardly legible; read together with the Mark V sheet), and the resistor between the lead stages of the IIC+ (470 kΩ read, first digit weak; 270 kΩ in the Mark V).
- Not read or missing: relay logic of the ENGL amplifiers (second sheets), so the mode names in the recipes are taken from the switch labels; bias voltages of 5150 and SLO; Peavey Invective (no official schematic found); Orange and Laney; Ampeg V-4B (only a redrawn schematic with missing values was found).
- Ampeg SVT: inductance of the mid-control coil not known (values in DP-AMP-068 are calculated from the frequencies of a later manual); the voltages printed at V3a (200 V, 3.2 V) do not fit the printed 4.7 kΩ but fit 1.5 kΩ, the value of another version with the 12DW7 tube.
- The two-channel Dual Rectifier prints voltages of its cold stage that contradict each other (DP-AMP-056).
- Tapers of controls are printed on few drawings. The curves of DP-AMP-061 assume linear treble and middle and logarithmic bass where nothing is printed.
- EF86: no model set checked; the gain in DP-AMP-057 is an estimate. Published 12AX7 sets are untested near cut-off (DP-AMP-056).
- The cathode voltage printed for the phase inverter of the Fender 5F6-A (34 V) does not fit the printed plate voltages.
- No operating voltages, transformer data or supply resistance for the Marshall 2204 (DP-AMP-041); no value was assumed.
- Read as abstract or excerpt only: PAIVA2011, EICHAS2017, EICHAS2018. The push-pull paper of Macak & Schimmel (DAFx-11, with output
  transformer and loudspeaker) was found but its text could not be opened; it is the most useful next source for DP-AMP-034 and DP-AMP-035.
- Computed here and checked in `tools/verify.py`, not read in a source: all figures of DP-AMP-021 (filters), DP-AMP-023, DP-AMP-042, DP-AMP-043, DP-AMP-044, DP-AMP-055, DP-AMP-061, DP-AMP-064, and the marked parts of DP-AMP-067, DP-AMP-068, DP-AMP-077.
- The papers were read through a summarising tool: re-read the original before a figure of DP-AMP-012…016 becomes a requirement.

## 15. Research run 3, stage 3 (2026-12-23), part 2: tables of the hearing stage

What was done: ten collected tables and one collection of facts on artefacts, produced by nine runs of research agents, were merged into
`data/perception_catalogue.csv` (649 rows from 134 addresses), `data/modulation_thresholds.csv` (34 rows) and `data/timbre_words.csv` (154 rows);
24 collected facts on artefacts became 21 new entries and additions to AU-041, AU-043 and AU-044. The main session read every collected row and every
proposed line, classified each row by the way its figure reached us (column `tier`) and re-read one source itself (HM-169).
A verification agent compared 110 catalogue rows from 15 sources, 12 modulation rows and 5 sound-word rows with their sources on 2026-12-23 and corrected what it found (section 18); the other rows have not been re-read by a second reader.

- **How to use the tables.** `primary` (356 catalogue rows) and `secondary` (237) rows support grade B statements; `excerpt` rows (13) come from abstracts or search
  excerpts; `computed` rows (18) were worked out by the collecting agent from printed fits, printed note names or printed single values, and the fourteen that rest
  on a fit or on note names are worked out again in `tools/verify.py`; `weak` rows (25, all in group `sound`: two magazine articles that summarise older distortion studies, an anonymous web
  review of resonance thresholds, the answer page of a recording magazine and a blog) must never become a constant. A figure with a non-empty `doubt`
  cell needs its source re-read first.
- **Rows left out** (71 of 720 catalogue rows, 2 of 36 modulation rows; the list with the reason for each row is kept in the private project notes):
  38 rows of a model that the collector had evaluated or whose parameters it had listed (replaced by HM-169 and a generated table), 24 figures that
  two collectors had both found, 4 rows whose unit was not reliable (panning rates of one study, printed by the tool as degrees), 3 rows without a figure,
  2 rows that only state the size of a study; modulation: one figure that was probably garbled (rate of maximum roughness at 125 Hz given as 5 Hz, against
  the ≈ 30 Hz of HM-122) and one duplicate.
- **Incomplete bibliographic details.** 56 catalogue rows from 22 addresses still carry no author names (the cell says "not captured" or "not returned"); the address is always given.
  Confirmed by the verification of 2026-12-23: the tempo study behind eight rows is Drake & Botte 1993 and the study on the direct-to-reverberant ratio is
  Larsen, Iyer, Lansing & Feng 2008. Completed there as well: the authors and titles behind 79 rows from eight addresses, and the keys MICHEYL2012, CAPPE-EVAL,
  ARXIV-2005.10228, MOUTERDE2024 (23 listeners) and CROGHAN2013. Still open: the sampling rate and the number of headphone listeners of KORHOLA2008; the
  authors of MSU-DISPERS and of the review of sensorimotor synchronisation; the venue of DUDA-MARTENS1997.
- **Contested, both values recorded** (rule 7 of this repository): the order of two clicks (HM-142) · the best velocity for hearing movement (SP-112) ·
  the level difference for full lateralisation, 15–20 dB against the earlier 10–15 dB (SP-054) · the just-noticeable change of the direct-to-reverberant
  ratio and of the early decay time (SP-115) · agreement on the word *warm* (HM-128) · the decay of the acoustic reflex in sustained sound (HM-182) ·
  effective quiet: 74–82 dB SPL per octave band against 55 dB(A) and 65–70 dB(A) for undisturbed recovery (group `body`; the page behind the first figures
  contradicts itself) · loudness discomfort level: ≈ 101–104 dB HL for normal-hearing listeners against 107–115 dB HL in older data from hearing-impaired
  listeners · slope of the Lombard effect: 0.65 against 0.19 dB per dB · advantage of musicians in pitch discrimination: a factor of 1.7 against more than 6 ·
  Weber fraction of duration: 0.18–0.19 for students (pooled with vision) against the ≈ 0.06 that HM-147 implies at 1 s · typical flutter of professional tape
  machines: 0.03 % in a vendor's text against the 0.02 % of DP-TAPE-030 · fitted head radius 11.5 cm against 8.75 cm (SP-035; settled by the verification: a fit of Woodworth's formula to low-frequency ITDs; another paper uses 8.5 cm for
  the manikin) · gain change of one equaliser band: 3.5–7 dB measured against the unverified 0.25–0.5 dB of AU-150 (another task, other listeners).
- **Marked doubtful in the tables, re-read before use:** minimum audible angles of one study (units lost in the extraction); the vibration thresholds
  of one study; the preference shares behind GD-004 (not tied to one test in the text read). Read again on 2026-12-23 and no longer doubtful
  (section 19): the level-discrimination table of Schacknow & Raab (its figures are 10·log ΔI/I, not level steps, as the table says); the
  mistuned-harmonic table of Moore, Glasberg & Peters (harmonic 6 is printed as 0.29 %); the two listener groups of one thesis on frequency
  discrimination (the labels of its table are exchanged; the rows now follow its raw data: the musicians are the better group); the table per
  instrument behind AU-081; the converter and codec tables behind AU-122 and AU-123.
- **Not found** (searched, no usable figure):
  - Sound: measured frequency difference limens as a table over frequency, level and duration (only the model of HM-169); fundamental-frequency limens of
    the classic kind for low resolved harmonics; just-noticeable change of spectral tilt, of a shelving filter, of bandwidth or Q and of the spectral centroid;
    audibility of beats in cents or dB; distortion thresholds from a primary source; the smallest audible level change in music; the audibility of a noise
    floor (only an informal blog); a second primary source on loudness doubling.
  - Space: the smallest audible shift of a phantom source (only panning curves); minimum audible angle by azimuth and frequency as numbers (graphs only);
    limens of apparent source width, envelopment and reverberation level; a true pre-delay limen (one preprint on the initial time-delay gap); ILD thresholds
    by frequency in dB.
  - Time and rhythm: tremolo rate and extent in performance; the range of vibrato extent that listeners accept; preferred tempo in beats per minute;
    just-noticeable change of attack time other than the rise time of a 1 kHz tone; the perceptual effect of the swing ratio as a ratio; the full text of the
    study on displaced tones (abstract only).
  - Body: startle threshold in dB SPL; acoustic-reflex thresholds in dB HL by frequency and the reflex attenuation by frequency; simple reaction time by sound
    level (slopes only); middle-ear gain of humans in dB; thresholds of body vibration caused by airborne sound, by frequency; the upper frequency limit of
    listeners under 21.
  - Heads and headphones: the spread of the largest ITD and of the head radius over people; ILD by frequency and angle for measured heads; the effect of a
    leak on bass in dB; the spread between headphone models and between measurement rigs in dB (the first was since worked out from open data, SP-075 and section 16); re-seating figures for on-ear models and for models of Sony,
    AKG, Audio-Technica and Shure; one figure (largest ITD of the measured heads of one data base) was garbled and not entered.
  - Modulation: thresholds of frequency modulation over rate for several carriers (nothing above 20 Hz); amplitude-modulation thresholds above 64 Hz (slopes
    only) and their dependence on carrier level; the weighting table of the flutter standards; listening studies on flutter with numbers (two older studies are
    known by title only); thresholds for pitch drift in music and for vibrato extent.
  - Sound words: curves or parameters per word in numbers (they sit in open data sets or in graphs); the weights of the published timbre models; correlates
    of most words used for compressors.
  - Artefacts: measured distortion against release time at low frequencies (the rule of DP-COMP-004 stays unverified); thresholds for pumping and for
    intermodulation of limiters and multiband compressors; listening studies on the pre-ringing of linear-phase equalisers (found for crossovers only);
    window length and overlap in current spectral effects; clip-and-filter iteration and true-peak limiting algorithms.
- **Where more data sits** (seen, not read off; nothing was downloaded): values per condition in figures of several studies, named in the `note` cells;
  open data sets of measured heads and of headphone responses (some with headphone transfer functions measured on people) and of sound words with their
  effect settings. One set of a manikin and one collection of headphone responses were evaluated afterwards (section 16). Large collections of other people stay outside this repository; only evaluations and scripts go in.

## 16. Research run 3, stage 3 (2026-12-23), part 3: the exact sphere and two own evaluations

What was done: the series for a rigid sphere was written out and coded (SP-019); one open set of manikin measurements was evaluated against the sphere,
the two ITD formulas and the head-shadow filter (SP-036); one open collection of headphone measurements was evaluated for the spread between models
(SP-075). Scripts and results are in this repository, the measurements are not. The entries are graded B like other figures computed from collected
data. The verification agent of the stage ran both scripts again (tables identical byte for byte), read them and worked figures out with code of its own;
what it found is corrected (section 18). The tables can be reproduced with the commands in the heads of the two scripts.

- **The series of SP-019 has not been seen in print, but it is confirmed three ways** (verification of 2026-12-23: derived a second time; an implementation on library Bessel functions agrees in 780 cases to 13 digits; it reproduces the differences from Woodworth's formula printed in AARONSON2014). The paper that evaluates it (two addresses, both returned a text without the series)
  cites an older paper for it, which was not read; the journal version of 1998 was not read either. The code is held against the limits of SP-010 and
  SP-011, against the figures of that paper and, in the run that produced it, against a second implementation built on library functions (agreement to
  thirteen digits). The source must not be closer than 1.5 radii (the recurrence overflows before the series has converged).
- **The high-frequency limit in SP-011**: one of the two sources was read in the verification (HARTMANN2014). It names the Woodworth model as the
  high-frequency case, 33 % below the low-frequency limit for small azimuths and 14 % below at 90°, which is what the series shows. The other source
  (MSU-DISPERS) could not be opened, and Kuhn's paper of 1977 was not seen.
- **Dummy head: limits.** One manikin; the copy that was read has the right ear mirrored from the left, so there are no left-right differences; source at
  1.4 m (the sphere was computed for the same distance); horizontal plane only; impulse responses of 512 samples, so the low-frequency ITD rests on few
  independent points below 500 Hz. The measurement report was not opened: number of directions, distance and sampling rate were read from the file, the
  origin from the documentation of the package that ships it. The published comparison of SP-035 used another measurement of a manikin and tones, so
  the agreement (20 µs and 2.1 dB here against 29 µs and 1.9 dB) is one of order, not a replication. The onset ITD depends on the threshold (852, 689,
  619, 612 and 608 µs at −10, −15, −20, −25 and −30 dB for the source at 90°, as worked out in the verification). The ray delay and the two ITD
  formulas are for a distant source; the manikin was measured 16 radii away.
- **Not evaluated:** a second public manikin set (its data files sit in a large-file store that this run could not reach); sets of measured people, so
  the spread of the largest ITD and of the fitted radius over people is still open (SP-035, clause marked X); elevation; ears at other positions than ±90° and ±100°.
- **Headphone collection: limits.** The models are those that reviewers chose to measure, not those that are sold most; one model name can stand for
  several revisions, and 29 curves are filed under two names by their source (eight sources; counted once per group); on-ear models are filed under over-ear; differences
  between units, between seatings and between rigs are inside the figures; raw curves contain the ear simulator, so the medians of the groups are not
  target curves; three bands only, nothing above 10 kHz, nothing on distortion, isolation or leakage.
- **Terms of the measurement providers: looked up on 2026-12-23, as far as they could be reached.** The project that gathers the curves states a licence for its code and none for the
  measurements. This repository holds three level differences per curve and percentiles, no curves; `data/headphone_models.csv` names models and sources.
  The owner decided on 2026-12-23 to publish that table as well.
  The terms of use of one of the sources (Rtings, page rtings.com/company/terms-of-use, read on 2026-12-23) allow personal, non-commercial use and
  exclude systematic downloading to build a data base and the reproduction of the material; 795 of the 6815 curves and 106 of the 646 rows of
  `data/headphone_models.csv` come from that source (column `source`); the script's option `--without` produces both tables without a source.
  The other 21 sources were looked up the same day by a re-check agent (35 searches, 40 pages; facts only, no legal assessment):
  oratory1990: two mirrors of its wiki pages show nothing on licence, copying or reuse and say that part of its curves come from other measurers;
  a third party quotes, in issue 1101 of the collection's repository, a line of that source saying that unlicensed commercial use is prohibited
  (the page the line comes from was not reached). Innerfidelity (now on the site of a magazine): the page read states nothing on reuse; the terms
  of use of its publisher were not reached. Headphone.com Legacy: the general terms of the present headphones.com site forbid reproducing or
  copying any part of its service without written permission, and scraping; which page published the legacy set of the collection is not settled.
  Eleven sources publish through one graph-tool platform (Super Review, Kuulokenurkka, Auriculares Argentina, RikudouGoku, DHRME, Fahryst, Kazi,
  Harpo, Jaytiss, ToneDeafMonk, Regan Cipher): no terms were found on the pages reached, which is weak evidence, because those pages draw their
  content by script and only their static text was seen; no common terms of the platform for measurement data were found. Not reached: HypetheSonics,
  kr0mka, Filk, freeryder05, Bakkwatan, Hi End Portable, Ted's Squig Hoard. The maintainer of the collection wrote in that issue (2026-11-11), as
  the summarising tool returned it, that he does not own the measurement data and cannot give permission to distribute them, and that in his view
  the owners of the data have no claim on results computed from them, while others may disagree; two later issues that ask about permission for
  commercial reuse had no answer from him in the copies read.
- **Still not found or not done:** the same unit measured on several rigs; the spread between units of one model; re-seating figures for on-ear models;
  responses measured on people for the five makers; a check of the group medians against published target curves.

## 17. Research run 3, stage 3 (2026-12-23), part 4: the model check of the tube parameter sets, extended

What was done: `data/tube_model_check.csv` now also evaluates the sets at the typical-operation rows of the data sheets (single-ended and
push-pull, currents per tube) and the sets for triode-connected power tubes at triode-connected rows: 80 comparisons instead of 53; the
53 earlier ones are unchanged. One new row was worked out step by step (`tools/verify.py`). Added the same day on the owner's word: twelve more
comparisons at rows that print a cathode resistor or a screen resistor instead of a voltage (92 in all; column `derived_from`).

- **Rows of these tube types that no set could be evaluated at** (41): 18 pentode connection where only a triode set exists; 7 ultralinear; 5 sheet of another type (6550C); 4 no usable voltage printed; 4 a resistor is printed, but not whether both tubes share it; 3 triode connection where only a pentode set exists.
- **Worked-out points.** At twelve rows the missing voltage was worked out from a printed resistor, the supply voltage and the printed currents; the
  recipe of each row stands in `tools/generate_tables.py` (`DERIVED_POINTS`) and in the column `derived_from`. What is assumed in them: the drop in the
  output transformer is ignored; for one row the cathode resistor is taken as shared by both tubes, because another maker prints twice its value per
  tube for the same point; for the resistance-coupled EF86 the printed 250 V are taken as the supply. A point near cut-off (deep class AB) answers one
  volt of grid voltage or a few volts of screen voltage with tens of percent of current, so these comparisons are coarser than those at printed
  voltages. The voltages of these points follow from the currents printed on the sheet, and the model is
  evaluated at them; the stage is not solved. Solved with the model's own currents (same recipes; `tools/verify.py`, and the own program of a second
  reader gave the same figures), the eight cathode-biased points settle at −4 to +18.5 % of the sheet's plate current instead of −47 to +32 %: the
  resistor corrects part of a model's error, because more current gives more bias. The three points with a printed grid voltage and a screen
  resistor that carries current move the other way, from +14…+20 % to +29…+31 %, because the model's screen current is too small and its screen
  voltage therefore too high. The +32 % of one row (supply 375 V, 355 V printed for the plate side) assumes that its screen is fed from the supply;
  fed from the plate side it would read +3 %. The text of the derivation of the two triode-connected rows said that 30.8 V is the difference of the
  two printed voltages; it is resistor times current (the difference is 30 V), and the text is corrected. Two rows of the triode-connected EL84 and two fixed-bias rows of the EL34 were left out
  because the row does not say whether the resistor is shared (for the EL84 the comparison would read −65 % or +200 %).
- **Most of the new points come from sheets with a remark in `doubt`**: the points of the 6550 from a tube database that does not name its sheet, nine
  of the eleven points of the 6L6GC from a sheet whose ratings are those of an older type, the points of the KT88 from a scan whose columns are
  uncertain. The deviations of DP-TUBE-016 for these types are therefore indications, not tolerances.
- **Screen currents.** Koren's pentode sets use nearly one KG2 for all types; against the sheets the screen current is off by −99 to +164 %. No set
  with a fitted screen current in Koren's form was found; the sets of other equation families (recorded, not evaluated) may do better.
- Still without any set: 5881, KT66, KT77, 7591; no set in Koren's pentode form for 6V6 and EL84 (only sets for the triode-connected tube).

## 18. Verification of run 3, stage 3 (2026-12-23)

One verification agent, read-only, with 42 searches and 45 pages read (each page through the summarising tool, so "confirmed" means: as returned).

- **Confirmed.** The checks pass and the generator leaves the tree clean. SP-019: derived a second time, equal to a second implementation in 780 cases,
  equal to printed figures. SP-036 and SP-075: both scripts reproduce their tables; figures worked out with own code agree. DP-TUBE-016: all rows of the
  check (state before the worked-out points) reproduced with own code; six rows by hand. HM-169: all coefficients. Thirteen entries on artefacts
  (AU-007, AU-008, AU-027, AU-048, AU-049, AU-064, AU-065, AU-124, AU-125, AU-152, AU-153, GD-027, GD-028) and 127 table rows compared with their sources.
- **Corrected after it.** SP-011 (the high-frequency limit was misquoted), six catalogue rows (thresholds of H1−H2 of a voice, not of spectral slope),
  HM-149, HM-150, HM-168, AU-150, NE-010, SP-002, SP-003, SP-074 (conditions and numbers of listeners), AU-064 and AU-125 (one clause each), AU-049
  (listeners), DP-TUBE-016 (three qualifications), SP-035 (the clause marked X is now read), SP-019 (grade), SP-036 and SP-075 (averaging, band means,
  wording; the tables were produced again), bibliographic details of eleven sources.
- **Not reached at the time (followed up the same day, section 19):** the table behind AU-081 (24 rows) and the fit behind HM-160 (their addresses were not returned by a search);
  MSU-DISPERS and Kuhn's paper of 1977; the sampling rate in KORHOLA2008; the entries AU-009, AU-026, AU-047, AU-050, AU-122, AU-123, AU-126, AU-154;
  every row of tier `weak` or `excerpt`; the three tables marked doubtful in section 15; the terms of the measurement sources other than the one named
  in section 16; the version number of the package that ships the manikin data.
- **What the checks can and cannot show.** Most checks added in this stage compare an entry with its table or a formula with a pinned value of itself:
  they keep text, table and code together and cannot find an error in a script or a coefficient. Independent references now exist for SP-019 (printed
  figures), GD-028 (the filter itself), DP-TUBE-016 (rows worked out step by step) and, when the measurements are at hand, for the two evaluations
  (`tools/verify.py` runs the scripts again if the environment variables PPK_KEMAR_FILE and PPK_HEADPHONE_DIR point to the data).
- **The worked-out tube points of part 5 were added while the verification ran** and were not seen by it; they were worked out a second time with
  another tool by the main session only. A second reader has recomputed them since (section 19).

## 19. Follow-up of the open check points of stage 3 (2026-12-23)

Requested by the owner. Three re-check agents on a smaller model, read-only, each with a fixed list: together 109 searches and 165 page reads
(every page through the summarising tool, so "confirmed" means: as returned). The main session read every proposed change before it was applied.

- **Confirmed.** All 24 rows of the table behind AU-081 and the fit behind HM-160 (against the abstract of the original); AU-026, AU-048, AU-050,
  AU-064 and AU-154 clause by clause, AU-065 but for one clause; the level-discrimination table of Schacknow & Raab (all 24 figures); the mistuned-harmonic table of
  Moore, Glasberg & Peters (all rows; harmonic 6 as printed); 17 of the 18 rows of tier `excerpt` against the abstracts of their works (they stay
  `excerpt`: no full text was read); the rows of ten Hoopen and others and one row of Ohlmann & Kollmeier; all twelve worked-out rows of the tube model
  check, with a program of the agent's own.
- **Corrected.** AU-009 (the note has no 6 dB for ADAA near the Nyquist frequency); AU-040 and AU-047 (one narrow group-delay peak at a time, not a
  peak over 500 Hz–4 kHz; negative peaks only slightly more audible); AU-081 (conditions, the exception of drums and keyboard, the air path of a
  wedge, which the paper gives too long); AU-122 (the units tested; a conference paper); AU-123 (the test signals); AU-126 (the patent does report a
  listening test); HM-160 (range of the fit; what the later figure rests on); the two listener groups of the thesis on frequency discrimination (eight
  rows: the labels of its table are exchanged; ten listeners per group, not twenty); the listeners of one row (line 122); conditions in the rows of
  Schacknow & Raab, of ten Hoopen and others and of Ohlmann & Kollmeier; authors, year and title for 20 of the 22 addresses that lacked them; the
  text of three derivations of the tube model check (section 17).
- **New.** What Kuhn's abstract says (SP-011); the currents at which the tube models settle in the printed circuits (DP-TUBE-016, section 17); what
  the measurement sources state on the use of their data (section 16); a second source for one historical distortion figure (catalogue line 61).
- **Still not reached.** The source MSU-DISPERS of SP-011 (a bot-protection page; authors and title still unknown) and the text of Kuhn's paper (only
  its abstract, which names no range of angles for its ratio); Miller's figure of 1947 in HM-160 (second-hand); the sampling rate and the number of
  headphone listeners of KORHOLA2008 (not found in the thesis); the head-position clause of AU-065; the table per signal of LISKI2021; the full texts
  behind the rows of tier `excerpt`; a better source for the 24 catalogue rows that remain in tier `weak` (for one, line 60, an article of 1957
  gives other figures for the same study; two, lines 114 and 142, are an author's own informal observations, not looked at again); the year of one conference paper and the authors of one
  poster; 7 of the 21 measurement sources, the scripted content of the pages of 11 others, and the terms of one publisher.
- **How far "confirmed" goes.** Long tables were transcribed by the summarising tool. Where a grade rose to A (AU-040, AU-081, AU-122, AU-123), the
  full paper was fetched and its figures came back the same in two or more passes.

## 20. Seeing and hearing, attention, interfaces of audio software, brain rhythms (collected 2026-12-23, worked in on 2026-12-24)

Two questions were researched: is there evidence that what is on a screen takes away from listening ("inattentional
deafness": tones were detected worse in laboratory trials when the eyes were busy), and what is known about brain rhythms and brain regions
under sound, light and touch, including the popular mappings of tempi and notes onto "brainwaves"? Three collecting agents and one verifying
agent on a smaller model, read-only: together 221 searches and 307 page reads, plus 6 searches and 3 page reads of the main session.
Every page was read through the summarising tool, so "confirmed" means: as returned twice.

- **What it adds.** `data/crossmodal_catalogue.csv` (366 rows, 129 addresses, 11 groups); 58 new entries in file 07
  (NE-030…035, NE-040…045, NE-050…056, NE-060, CM-020…033, CM-040…046, CM-050…055, CM-060…062, CM-070…073, CM-080…083); 15 entries of file 07
  rewritten from sources (NE-007…009, NE-020…023, CM-002…009); five proposals DR-015…019; two generated tables of plain arithmetic (NE-055).
- **The first question, answered from the sources.** Supported: the laboratory effect exists and was read at the source twice
  (CM-020, CM-021), and small differences have to be larger while a visual task is done (CM-029). Qualified: the thinking that a task demands
  mattered, not the amount on the screen (CM-023); a sound that belongs to the task is not filtered out (CM-028); whether early processing of
  sound is weakened is disputed (CM-022), as is the idea of one attention capacity for all senses (CM-027); closing the eyes did not help
  (CM-030). Not tested anywhere we found: mixing or sound design with clearly audible material. The main effects come from one research group
  with brief, faint tones; no meta-analysis of the behavioural effect and no preregistered replication was found. CM-033 states this in the base.
- **The second question.** The EEG shows the rate of a stimulus at every rate tested (NE-030, NE-040, NE-041, NE-042, NE-043); whether that is an
  oscillator in step or a series of evoked responses is contested (NE-031, NE-008); outside the hearing pathway, regions respond to features such as a regular beat or to pleasure (NE-035, NE-009, NE-060), while the hearing pathway itself is ordered by frequency (NE-001). For the popular mappings no supporting study was found (NE-050…054,
  NE-056); NE-055 gives the plain arithmetic between band limits, tempo and pitch and says that it implies nothing.
- **Second reading.** 39 headline items on two lists (66 single checks): no headline figure wrong; conditions, attributions and numbers of people were corrected: the conditions behind CM-029 (the
  lower figures are not listening alone), which interface the 76.9 % of CM-061 belongs to, the range of CM-081 (a single cell had been taken
  for a range), the number of people behind NE-034 (13, not 14), what Neher's paper of 1962 contains (NE-051), to whom a trade article
  attributes the end-to-end figure of CM-002, and the remark that the level of the tone of CM-020 has no stated reference. Read twice, with the same figures after these corrections: NE-007, NE-009, NE-020, NE-030 (first study), NE-032, NE-034, NE-035, NE-040, NE-044, NE-050…054, NE-060, CM-007, CM-009,
  CM-020, CM-021, CM-023, CM-024, CM-026 (first clause), CM-028 (first clause), CM-029, CM-030, CM-041, CM-044, CM-046, CM-051, CM-052
  (two of three studies), CM-060, CM-061, CM-070, CM-072, CM-073, CM-081, CM-082, and the three results of the thesis behind CM-062.
  Graded A after one reading: CM-040, CM-042, CM-043, CM-080 and single clauses of NE-030, NE-033, CM-025, CM-028, CM-052 (all read a second time on 2026-12-24, section 21).
- **Searched and not found** (no hit is not proof of absence; the first two items were searched again on 2026-12-24 and partly found, section 21): a study of how a spectrum analyser, a meter or a displayed number shifts
  mixing decisions; eye tracking during mixing; a controlled test of price or brand labels on headphones; a figure for the size of the
  sighted bias in loudspeaker tests; measured rates of missed warning sounds in cars or hospitals; a meta-analysis or a preregistered
  replication of behavioural inattentional deafness; studies of isochronic tones; a test of the claim that 60 beats per minute bring about
  alpha; a replication of the drumming work of 1961/62; a systematic review of 432 Hz or of "solfeggio" frequencies; any mapping of notes
  or tempi onto brain regions (mappings note by note were searched only for 432 and 528 Hz).
- **Not reached.** The originals of EBU R37 (read on 2026-12-24, section 21), of ATSC IS-191 (the old
  address no longer answers), of Dixon & Spitz 1980, of Simner et al. 2006, of Ernst & Banks 2002 and of Neher 1961; the full texts of
  Koreimann et al. 2014 and of the study of 2026 on closed eyes; a second reading of the figures of Tellinghuisen & Nowak 2003 (done on 2026-12-24, section 21); the peer-reviewed report of the 40 Hz trial (none seen); the titles of a few sources
  (marked in the table); the dependence of the 40 Hz response on the carrier; the laboratory rates and results of a dissertation on
  drumming of 1990.
- **Collected and not entered** (each read once, weak, or beside the point): where the rhythms are generated (two reviews); a short review
  that puts pitch and timbre on the right and rhythm on the left side of the brain; regions where the senses converge; an informal study
  with six engineers in which rapid changes of brightness and size drew unwanted attention; track labels as text (an abstract); a thesis on live loudness meters (entered on 2026-12-24 as CM-064); thresholds of touch with the eyes closed; studies of eye closure and memory in adults; a thesis on
  equalising with a control surface or a mouse (its one row stays in the table without an entry).
- **Limits of the evidence.** The interface studies come from one research group, with 9 to 24 students or beginners, artificial double
  tasks, tests not corrected for their number; the studies on tuning and on single frequencies are small and none controls for a plain
  preference for lower pitch; animal data are marked as such; the figures of several entries are means of small groups (3 to 14 people).
  Nothing in this section is a threshold for a product.

## 21. Follow-up of section 20: second reading, two broadcast standards, displays and labels (2026-12-24)

A follow-up of section 20 on 2026-12-24. Two agents on a smaller model, read-only: a re-check agent (32 searches,
45 page reads) and a collecting agent with a targeted search (39 searches, 36 page reads); every page through the summarising tool.

- **Second reading.** Confirmed without change: CM-043; CM-041 (both experiments); the mu rhythm of NE-021; the part of CM-025 on animal
  sounds; the Japanese study of CM-052; the thresholds of CM-003 (in two more secondary sources). Confirmed with corrections: CM-040 (18 and
  19 people in two of its conditions; the authors count sudden appearances among the things that capture attention although that difference
  of slopes was not significant); CM-042 (the figures hold for the search for an exactly given target); CM-080 (the group sizes that do not
  add up are those of the height task; the task of the second paper was not speeded); NE-030 (the second study used three speeds, and the
  shift appears at four times the speed); CM-028 (the cost of an odd tone is 13–55 ms averaged over the trials of an experiment; 50 and
  65 ms are trials without a target); NE-033 (the 14 % are the spread between the fastest and the slowest quarter of reactions, not a gain
  between phases; the quantity in the table was renamed accordingly).
- **EBU R37** was read in the EBU's own text (edition of February 2007): the figures of CM-002 hold, and that clause is grade A now.
  **ATSC IS-191** was not reached in three searches; a government technical memorandum cites it as a document of June 2003 with the same figures.
- **Targeted search** (CM-063…068; 64 rows): mixing with and without the screen has been studied three times, each time small and each time
  changing more than one display, with no consistent difference (CM-063); the kind of loudness meter shifts the level that is set (CM-064);
  a track whose name was given was found fastest by its text (CM-065), with general findings on labels, icons and colour (CM-066); no
  eye-tracking study of mixing (CM-067); for speech, a transcript beats the waveform as a map for cutting (CM-068).
- **Still not found.** A study that isolates a spectrum analyser, a gain-reduction meter, a waveform display or a displayed setting value;
  a study of finding one's own tracks, in a session one knows, by name, symbol or colour; eye movements during mixing; cutting music or
  editing drum notes by eye against by ear.
- **Still not reached.** A master's thesis of 2016 from Graz on auditory and visual cues in mixing (only its catalogue page); the original
  of Wiedenbeck 1999; the full text of the study on digits and judged loudness; the printed version of the banner study (read as the
  manuscript of 2004); a corrigendum to the EEG glossary that a search returned; ATSC IS-191 and Dixon & Spitz 1980 in full.
- **Bibliographic details** were completed in the table for ten sources; one year rests on a search label only and is marked.
- **Read once and graded A:** CM-065 and CM-068. The theses behind CM-063 and CM-064 were read in parts (grade B); the times of CM-065 are
  rounded values as the summarising tool returned them.
- **Critic** (an agent on the larger model without web access read the unpublished state): the table and its links to the entries were
  found sound; in the prose it named 2 blockers, 25 points to fix and 20 minor ones. Corrected through it: CM-046 (the exempt area of
  flashing is a quarter of the 10° field, not the rectangle that stands for the field: the first wording overstated it four times);
  CM-065 (every style showed the name, so the study does not test names against no names; statistics from a thesis now behind an inner
  B); CM-024 (which listeners the 55 % and the 35 % belong to); CM-033 and DR-015…018 (they leaned to one side); NE-056 and section 20
  (the hearing pathway is ordered by frequency, NE-001); NE-008 (the review cited argues for entrained oscillators); NE-035, CM-022,
  CM-055, CM-060, CM-063, CM-064 and CM-066 (brought into line with their rows); the openings of eight entries that stated a law where
  one small study stands behind them; four remarks that said more than their fact. Clauses that no row held got a note or a row in the
  table. New: DR-040 (a proposal on words about brain and health); starting points in two rows of INDEX; a sentence in README rule 2
  that the figures of the experiments in file 07 and the flash limits are not thresholds for a product; the two tables of arithmetic
  lost their 432 Hz columns and carry the disclaimer in every row.
- **Named by the critic as missing** (from its own knowledge, not researched; candidates for a later run): the help that a matching
  picture gives to hearing (seeing the talker; visual cues that lower detection thresholds) as the counterpart of distraction; visual
  dominance when a light and a tone come together; whether the look of a plugin changes how its sound is rated; colour as the only
  code, contrast and red-green weakness for meters and track colours; refresh rate, peak hold and the duration of warnings; whether a
  visible position pulls the heard position; further popular claims (the "Mozart effect", noise colours for focus and sleep,
  subliminal messages, other "solfeggio" frequencies); limits that advertising law sets for health wording (not researched; no
  advice here). NE-023 should be read again when the trial is published.
- **Left as it is, noted.** Thirteen sources of the table were read from copies (course pages, wiki attachments, a library proxy, file stores, a sharing
  platform); their 47 rows say so in the column `note`, and the addresses of record are still to be looked up. The checks
  of `tools/verify.py` compare the table with counts and with figures typed into the script; none reads the text of an entry (the
  changelog block of the topic itself said more). Grades in file 07 say how a source was read, not how strong the evidence is.

## 22. Research run 3, stage 4 (2026-12-24): check and measure

**Part B, first half: files 08 and 09 checked clause by clause.** Two research agents on a smaller model, read-only (80 searches, 110 page
reads; every page through the summarising tool). All 28 entries of file 08 and 24 of file 09 have a verdict; GD-003, GD-004, GD-027 and
GD-028 were sourced before and were left.
- **Wrong and corrected:** IN-100 (the 3:1 rule compares the distance between the two microphones with the distance of the first
  microphone to its source, not two distances to one source).
- **Corrected in part:** IN-008 (MIDI 2.0 has 16-bit velocity and 32-bit controllers; MPE shares channels once all are in use) · IN-080
  (the second formant reaches about 2.6 kHz in men and 2.8 kHz in young women, not 2 kHz) · IN-085 (sibilance from about 2 kHz, not
  5 kHz) · IN-041 (air resonance 88–109 Hz on ten guitars; tops 2.5–3 mm) · IN-020 (two body resonances in place of one "top-plate
  resonance") · IN-003 (the reference of the ladder-filter paper is a circuit simulation, not hardware) · GD-020 (Butterworth branches
  sum to +3 dB only for even orders) · GD-002 (what the anechoic measurements predict, in the author's own wording) · GD-005 (20–40 dB of
  active cancellation not found; sourced figures in its place) · GD-009 (the cable test of 1983: one test with 11 listeners; frequency
  response differed as well as level) · GD-025 (origin and limits of "a damping factor above 20 is enough") · GD-026 (the efficiency of
  class D depends on the output level) · GD-042, GD-045 (REAPER platforms and change-log items).
- **Looked for and not found** (the clause stays, tagged L or C inside its entry): the constant of the membrane formula in IN-060 (it
  follows from the first zero of the Bessel function: computed) · the Empa clause of IN-021 · the usual Fender scale beyond one model
  (IN-040) · the piano range in IN-022 · the length of the vocal tract (IN-080) · which formants make up the singer's formant (IN-082) ·
  the legacy figures of IN-083 (a laryngeal study puts the change of register at 250–300 Hz in two examples, the legacy line at
  350–370 Hz) · "established" in IN-004. Unchanged for lack of any usable source: IN-062 (spectral landmarks of drums; one teaching page
  gives other figures) and the unsourced ranges of IN-081. IN-042 stays grade L: its only close match is a private web page that may be
  where the legacy line came from.
- **Weak sources, named as such:** IN-085 (an encyclopaedia article with practical values), GD-010 (a retailer's overview), IN-007 (a
  passing remark for band-limited wavetables), GD-047 (help pages of two plug-in makers and a blog), GD-048 (the title of a course page).
- **Not reached:** the original papers of Thiele and of Small; the result tables of the cable test; independent measurements of the
  loudspeaker of GD-008 (one search); a listening test on damping factor; a measurement study of drum spectra; maker data or a
  metrological study of pickup inductance; Fritz et al. in the original (read in an encyclopaedia article).
- REAPER facts (GD-040…048) were read on the maker's pages on 2026-12-24 and age within weeks.

**Part B, second half: file 05 checked clause by clause.** Two research agents on a smaller model, read-only (71 searches, 110 page
reads; every page through the summarising tool). 34 entries without a source, 98 clauses: 46 confirmed, 31 confirmed in part, 21 not
found, none wrong as a whole. The file stays basic reference knowledge: nothing in it is medical advice or a limit to work by.
- **Figures corrected:** BC-064 (thorax and abdomen resonate at 3–6 Hz in the sources read, not 4–8 Hz) · BC-066 (vestibular potentials
  are evoked best at 500–1000 Hz, not 400–800 Hz; thresholds about 114 dB peak SPL) · BC-016 (the bone-conducted part of the own voice
  dominates at about 1–2 kHz, not 0.7–1.2 kHz) · BC-013 (no attenuation between the cochleae from 0.5 to 1.8 kHz) · BC-204 (fat 1.34
  MRayl, bone 5.7–7.8; the reflections recomputed) · BC-303 (muscle: about 2 between the two directions in the living body, 15 in excised
  muscle, not 2–5) · BC-211 (ranges of frequency and intensity as a review of 2024 gives them) · BC-200 (ranges by application;
  intravascular 20–60 MHz) · BC-110 (constants of the ceramics) · BC-111 (one maker's sheet in place of a range) · BC-100 (thresholds
  by age, with the ceiling of the equipment named) · BC-302 (four dispersions with their ranges).
- **Confirmed as it stood:** BC-060 (all six thresholds of the fingertip, now with probe size, surround and number of people).
- **Looked for and not found** (the clause stays, tagged C or L inside its entry): the chest-wall resonance of BC-065 (it was not in
  the article the legacy line named; a figure of that article may hold it) · the weighting statement of BC-064 · the infrasound clause
  of BC-066 · the simultaneity window and the cochlear-implant figures of BC-062 · consumer devices in BC-017 · the comb-filter clause
  of BC-016 · the band edges of BC-061 as a set · the equation of BC-303 as printed · the model of Gabriel in BC-302 · the lateral
  resolution of BC-201 · the focal intensities of BC-211 · single-sideband modulation and the level pairing in BC-120 · the usual
  modulation range of BC-121 · "low sensitivity" in BC-110 · the figures of BC-304, which keeps grade C.
- **Not reached** (no page reads left): BC-011, BC-063, BC-071.
- **Sources with gaps:** the author lists or titles of five sources did not come back from the reading tool; `SOURCES.md` says so in
  each row. Compilations of the attenuation of bone differ by a factor of two and more (BC-203), far more than the 5–10 % that BC-202
  names for speed of sound.
- **Slips, as the agents reported them:** one agent tried two page reads a second time after a rate limit; two agents wrote their
  report at the end instead of after every entry.

**Part B, last part: file 06 checked clause by clause.** One research agent on a smaller model, read-only (34 searches, 55 page reads;
every page through the summarising tool). 17 entries: 1 confirmed as it stood, 14 confirmed in part, 2 not found, none wrong as a
whole. The file stays reference knowledge: no entry says what is safe for a listener, and a limit must be taken from the current
text of the body that sets it.
- **Corrected:** LP-025 (both estimates of people at risk count personal devices and loud venues together, not personal listening
  alone; the newer one is for ages 12–34) · HH-040 (a higher ear-canal resonance is shown for infants: about 6 kHz at birth, the adult
  value by the second year; ages 3–13 average 2.8 kHz) · HH-009 (140 dB peak is a convention of regulation; one review calls the level
  that injures a human ear unknown) · LP-040 (crest factor depends on the source more than on the genre; the figures by genre were not
  found) · LP-006 (the accuracy of phone apps as one test found it) · HH-023 (one database of sounds relates annoyance to sharpness,
  not to roughness or tonality) · LP-022 (chosen levels in noise, with and without noise cancelling, with figures) · LP-020 (the
  difference between the level at the eardrum and the field level by frequency).
- **Looked for and not found** (the clause stays, tagged C inside its entry, or the entry keeps grade C): damage from distortion as
  such and its share in the dose (HH-011) · a measured drift of the monitoring level over a session (HH-021) · a validated measure of
  listening fatigue for reproduced sound (HH-022) · energy at 2–5 kHz, distortion and aliasing as factors of annoyance (HH-023) · most of
  the contributors to fatigue and the support for breaks (HH-025: studio custom) · a clinical consensus on narrow tones (HH-041) ·
  louder monitoring by older engineers or engineers with hearing loss (HH-042) · the subwoofer rule of LP-006 · the tiring effect of
  headphones without crossfeed (LP-023) · the bass shelf of LP-024 as a range · loudness range by genre and the often quoted crest
  factors (LP-040).
- **Weak sources, named as such in the entries:** tutorials of one maker of audio software (HH-021, HH-025, LP-040) and articles of a
  trade magazine (HH-025, LP-006, LP-023).
- **Re-read before use:** the table behind LP-020 (level at the eardrum minus field level) arrived through the summarising tool; it
  is a table of literature means, not the table of ISO 11904, which was not seen.
- **Not checked:** the "missing 6 dB" of LP-020 (contested); LP-024 was compared with other entries of the base only.
- **Slip, as the agent reported it:** one page was read after a redirect to another host; nothing from it is used.

**Part C: the remaining entries without a source in files 01, 02, 03, 04 and 07.** Two research agents on a smaller model, read-only
(82 searches, 111 page reads; every page through the summarising tool). 48 entries: 7 confirmed as they stood, 29 confirmed in part,
2 wrong, 1 contested, 7 not found, 2 not checked.
- **Wrong and corrected:** DP-ELEC-003 (the current data sheet of the TL07x gives 20 V/µs and 5.25 MHz, the revision of 2005 gave
  13 V/µs and 3 MHz; the falling treble of a "Tube Screamer"-type stage comes from the capacitor across its clipping diodes; that the
  gain-bandwidth product plays no part was added here first and is not in the source, see the second reading below) · DP-SPK-025 (the cone of a guitar loudspeaker breaks up from a few hundred hertz, not from 1–2 kHz;
  two magazine articles).
- **Figures or statements corrected:** DP-COMP-004 (3–5 periods of 100 Hz are 30–50 ms, not 20–50 ms; the rule itself was not found
  at a source) · NE-003 (about 11,000 outer hair cells in the source read, not 12,000) · DP-SPK-033 (inside the near field the level is
  not simply constant) · DP-SPK-032 (drivers couple when closer than about half a wavelength) · DP-SPK-020 (the high coercivity quoted
  for NdFeB is the intrinsic one) · DP-VA-006 (a grey-box model need not have fewer parameters) · HM-181 (the level of the cubic
  difference tone, not a threshold of audibility) · AU-150 (0.3 dB for a broad resonance, from a review that names no conditions;
  the earlier 0.25–0.5 dB "for trained listeners" was not found) · AU-022 (no general ranking of intermodulation against harmonic
  distortion was found, only an early finding on difference tones).
- **Now contested:** AU-023 (whether the level dependence of a distortion matters more than its amount: sources disagree).
- **New with figures:** AU-142 (a repeated step of a delay became audible from about 5–9 µs; 21 listeners) · HM-016 (median loss at
  8 kHz at age 60) · SP-052 (the two panning laws and the frequency range in which they hold) · AU-141 (spectra of rectangular and
  raised-cosine edges).
- **Looked for and not found** (the clause stays, tagged C or L inside its entry, or the entry keeps its grade): the comb-notch formula
  of DP-MIC-004 · the kick-back clause of DP-XFMR-005 · the wording of DP-BBD-004 · reflection density (DP-ROOM-002) · targets for
  clarity (DP-ROOM-020) · the 5–50 ms of RMS detectors (DP-COMP-020) · tolerances of old capacitors and of tubes (DP-ELEC-005) · the
  bracket of HM-062 in a sound copy · Terhardt as the author of the slope formula (HM-100) · DIN 45681 and spectral flatness (HM-126) ·
  the split image of alternating bands (SP-059) · a pre-delay of 10–30 ms (SP-101) · angles for broadband sounds and to the side
  (SP-111) · the 0.2–0.5 dB preference (AU-200) · the usual fade of 5–10 ms (AU-141) · cross-fades of 20–50 ms (AU-142) · gain ramps
  of 5–50 ms (AU-140) · the two cortical streams (NE-005).
- **Not checked:** NE-004 and NE-024 (the budget of page reads was used up); HM-087 and HM-088 (advice and pointers).
- **Weak sources:** magazines and trade sites (DP-SPK-025, DP-SPK-032, DP-MIC-002, DP-MIC-003, AU-200, SP-056), two flawed copies of
  a formula, one of them the source file of a program (HM-062), a review that gives figures without conditions (AU-150), a manual of
  an old version of one host program (AU-083).
- **Sources whose author, title or year the reading tool did not return:** they are entered in `SOURCES.md` as what they are, without a
  guessed name (for example TAN-MOORE-JAES, DATTORRO-EFFECT1, COCHAMP-REVIEW, CMJ-DPMUSIC, ISVR-TR338, KEELE-NEARFIELD).
- **Leftovers of the follow-up of section 21.** ITU-R BT.1702: title and the edition in force are recorded in `STANDARDS.md`. ATSC
  IS-191: looked for again, not found; the figures of CM-002 still rest on trade articles and a memorandum. Dixon & Spitz 1980: the
  review was read a second time with the same figures (CM-003); the original stays behind a paywall. Addresses of record for the
  sources that were read from copies: a search returned them for three of thirteen; they go into the table with part E.
- **Slip, as the agent reported it:** one page read more than the budget allowed.

**Part E: what the critic of section 21 found missing.** Two research agents on a smaller model, read-only (71 searches, 110 page
reads; every page through the summarising tool, each source read once). 31 new entries and 140 table rows.
- **Interfaces** (CM-056, CM-090…106): when a picture helps hearing (CM-090…094), when it takes over (answers to the picture only,
  CM-095…097; capture of the heard position, CM-098, CM-099), colour as a code (CM-100…102), meters and warnings as displays
  (CM-103…106), the look of plug-ins (CM-056).
- **Popular claims** (NE-070…082): the "Mozart effect", noise for sleep and attention, bursts of noise in sleep, subliminal and
  backward messages, "solfeggio" tones, music at 60 beats per minute for learning. NE-053 names a second text on 528 Hz.
- **Looked for and not found:** a study with a level meter or a spectrogram as the cue for detecting a sound · visual dominance with
  meters or warnings of software · panning with objects on the screen · peak-hold times in a standard · the refresh rate at which a
  meter looks continuous · how fast a changing number can be read when it is only watched · how long a warning light must be lit to
  be noticed (only the 150 ms of one Recommendation, CM-103) · how reliably colour-deficient people read colour codes · the share of
  people with a blue-yellow deficiency · a study that varies the look of a plug-in, a control that does nothing or a brand name
  (CM-056) · a study of listening and intelligence in infants (NE-073) · a study of brown noise and concentration (NE-078) · a
  controlled study of isochronic tones (NE-022, second attempt; the EEG study found in run 4 is in NE-112) · a test that isolates 60 beats per minute (NE-082).
- **Not reached (originals):** the early papers on seeing the talker, on visual dominance and on ventriloquism that reviews cite
  (CM-090, CM-096, CM-098) · IEC 60268-18 (CM-103) · the first study of the "Mozart effect", the abstract of the meta-analysis of 2010
  and the two sleep studies behind NE-074 and NE-075 · the publication that made the "solfeggio" series popular.
- **Weak or second-hand, said in the entries:** a magazine blog and a press release (NE-071), an editorial and a news release
  (NE-075), a fact-checking site and a broadcaster's article (NE-081), an encyclopaedia article (NE-070, NE-073, CM-103), a company's
  blog (CM-056), abstracts (CM-091, CM-100, NE-080).
- **A conflict between two rules, recorded:** a military design criterion asks for warnings that flash 3–5 times per second
  (CM-104); the accessibility criterion of CM-046 allows at most three (DR-010).
- **Re-read before use:** the figures of CM-101 come from informative texts of the W3C, not from the normative wording; ITU-R BS.1771
  exists in a later edition; MIL-STD-1472F is superseded (`STANDARDS.md`).
- **Addresses of record** for the sources read from copies (section 21): a search returned them for three of thirteen (two
  identifiers of the publishers and two open copies); they stand in the column `note` of the rows, not opened.
- **Slips, as the agents reported them:** one followed a redirect to another host once and tried one address again after a redirect
  notice; the other proposed 18 lines where 8 to 15 were asked for and used a reporting tool beside the two web tools once.

**Part A: formulas against printed values.** A research agent collected printed reference values from free sources (390 rows; kept in the
private notes); a coding agent on a larger model wrote the checks, and the main session read the code. `tools/verify.py` now marks every
comparison with a number that a source outside this repository prints as `[published]` (163 of its checks), and
`tools/formula_checks.csv` says for each of the 80 functions of `tools/ppk.py` how it is checked: 38 against a printed value, 11 against
an independent method, 4 only against another function of the file, 23 only against their own arithmetic, 4 not at all.
- **New: programme loudness.** Integrated loudness with both gates, momentary and short-term loudness and loudness range, for signals
  whose power is known in closed form; checked against the worked example of ITU-R BS.1770 and against the tests 1–6, 9 and 12 of EBU
  Tech 3341 and 1–4 of EBU Tech 3342 (HM-080, HM-084, HM-085). These are steady sines without filter transients: they test the formula
  and the gates, not a meter for real signals (the measurement on samples: part D).
- **Agreed with printed values:** A and C weighting (ten values per curve, at the exact third-octave frequencies; at the nominal labels
  the formula differs by up to 0.27 dB, HM-090) · air absorption (sample table of ISO 9613-1, DP-AIR-010) · the Slaney mel formula
  (HM-028) · ERB and ERB-number (a calculator site, weak; HM-020, HM-021) · the Bark formulas against the table of 1961 (HM-024…026) ·
  Greenwood (one worked example, HM-029) · the closed box (one worked example, DP-SPK-032) · the two ITD formulas (SP-010, SP-011).
- **Did not agree, left out:** C weighting at 12.5 Hz and at 20 kHz misses the tolerance of 0.05 dB by 0.001 dB (printed −11.2, formula
  −11.251); collected and unusable as a test: a variant of the mel formula, a filter-length example with another rule than AU-061,
  parameters of the 2003 edition of ISO 226.
- **Still without a printed value** (`tools/formula_checks.csv` has the list): the equal-loudness formula of HM-011 (the values of 2023
  are behind a paywall; kind `none`), the threshold formula of HM-015, speed of sound, shock distance and Gol'dberg number, impedance at
  resonance, the load imprint of an amplifier, the gain of a triode stage, the pentode equations, group delays of bell and Butterworth
  filters, the filter-length rule of AU-061, the level step of HM-160, the ECMA band formulas.
- **Weak among the published ones:** ERB (a site that evaluates the same formula), the operating points of preamp stages (within 9 %
  and 15 %), the recomputed driver data (median only), the frequency step of HM-169 (wide ranges).
- **New check of entry text against table rows** (`tools/check_text_tables.py`): for the three collected tables it lists the numbers
  of an entry that stand in none of the rows naming it and compares the list with `tools/text_table_baseline.csv`. The baseline records
  the state of 2026-12-24; it is not a claim that every listed number is right (96 lines, 179 numbers). It accepts 34 entries that rows name
  without the entry citing the table. Differences between studies that it shows and that the entries already state: SP-112 (optimum velocity,
  angles at high velocity), HM-160 and HM-161 (model against measured steps), IN-081 (ranges of the speaking voice against group means),
  IN-083 (two figures for the register transition), HM-183 (gain and frequency of the ear-canal resonance).

**Part D: four own computations.** Scripts in `tools/experiment_*.py`, tables in `data/`; every script checks itself against closed
forms before it writes its table, the tables are pinned in `tools/verify.py`, and the figures of the four entries are read from them.
Two scripts were written by a coding agent on a larger model and read and run again by the main session.
- **AU-010, aliasing by oversampling factor.** Ideal filters: a floor, not an implementation. A sine, not music; the audibility of
  the figures is not computed (AU-001, AU-007).
- **AU-066, pre-ringing of linear-phase filters.** Zero-phase versions of analogue prototypes and a tone switched on at the
  characteristic frequency; other signals and frequencies give other figures. Whether a given lead is heard is not computed (AU-060).
- **DP-COMP-023, time constants of level detectors.** Detectors on the level itself, not the smoothing of a gain reduction in dB as in
  DP-COMP-001; steady sines; the rule-of-thumb figures are printed by the script and are not rows of the table.
- **HM-089, loudness at equal LUFS.** One model (Zwicker, stationary, free field) through one open-source library, steady signals,
  no music and no speech. The library's own tests could not be run; the model corrects low frequencies in steps, so the two lowest
  tones are uncertain by about 2 phon at the lowest playback level; in the library the last range of its low-frequency correction is
  never applied (no row of the table is affected, two cells of one column are empty for that reason). The computation contradicts
  one half of what HM-086 said before (that the level measure under-reads bass-heavy material): HM-086 was reworded.

**Second reading of the stage.** Three verifying agents on a smaller model, read-only (107 searches, 121 page reads; every page through
the summarising tool) read 49 entries of parts B, C and E a second time at sources found by their own searches: 228 clauses, of which
202 confirmed, 14 confirmed in part, 5 wrong, 4 not found and 3 not reached.
- **Wrong and corrected:** DP-SPK-033 (the conventions for the end of the near field run from 1 to 2π times a²/λ on axis, not from
  0.75 to 4; the 0.75 was not found again and is dropped) · HM-016 (the report does say which editions of the standard it tabulates:
  1984 and 2000, not 2017; the 50 dB of less screened populations are for men in their sixties and in dB HL) · CM-097 (the lower
  accuracy with sound and picture together is significant, p = 0.007) · CM-095 (both signals were not reported "in most trials" in every
  condition: with attention biased towards seeing 55.5 % of the trials with two signals were errors) · HH-023 (the numbers of
  listeners are known: 30 in each of two experiments).
- **A condition was missing:** LP-025 (the two ends of the range are the figures for devices and for venues, not a sum) · LP-006
  (the ±1 dB with an external microphone come from a follow-up of 2016) · LP-022 (8.7 dB is the figure for the chest; on the head
  more) · CM-105 (the figures are the level of a fitted model below an age break point) · CM-099 (13.2 degrees belongs to objects
  41.2 degrees to the side and to one direction of the offset) · NE-082 (a third password scheme without a gain; the Russian course
  was taught for 10 weeks against 15) · CM-091 (the 0.5 dB for a written sentence come from 6 of the 10 people) · DP-VA-006 (against
  a small network with the same number of operations the grey-box model had the lower error) · HM-181 (the measurement used three
  harmonics, not two tones) · AU-142 (the noise was filtered with head-related transfer functions) · DP-SPK-020 (the two
  coercivities of NdFeB are minima) · DP-MIC-003, AU-150 (small additions).
- **Not found at the second reading and dropped from the entry:** that the three best apps of LP-006 were all for one phone system
  (the page as summarised does not say) · the 12 listeners of the student project in AU-023 (the part read gives nine for its first
  experiment; its second experiment was not reached) · in DP-ELEC-003 the words "not because of the gain-bandwidth product" (the
  article does not discuss it).
- **A lead followed by the main session:** the verifier of NE-079 named an unread paper whose title speaks against the clause "without
  an effect of its meaning". It was read (one page read, through the summarising tool, from a stored copy): with words that were only
  made quiet, an effect of meaning appeared in the slower half of 24 listeners. NE-079 now gives both findings.
- **Not reached:** the later edition of ITU-R BS.1771 (its file came back unreadable; CM-103 says that it was not read) · the number
  of people and the p value of one meta-analysis in NE-076 (seen only as a later paper quotes them) · the supplier comparison and the
  lower end of the temperature coefficient in DP-SPK-020 · the 3.7–9.6 dB of hearing-impaired listeners in AU-150 · whether the means of
  BC-100 at 18 and 20 kHz include the entries of 105 dB for missing responses (about four fifths of the page were read; the warning in the
  entry holds either way).
- **Grades:** CM-095 and CM-104 are B now, because their sources were read in part (the README asks for the full text for an A).
- Authors, titles and years that the first reading had not returned were added to 14 rows of `SOURCES.md`, each marked as coming from
  the second reading.
- **Slips, as the agents reported them:** each agent went over its limit of three page reads or searches for one entry once.

**Critique of the whole run.** One critic on a larger model, without web access, read the base as a coding session would (eight tasks from
the four fields the owner had named) and checked it against itself. What could be settled by computing or by reading the base was
corrected at once:
- **HM-082 could not be coded from its text.** It gave three figures of the shelf of K-weighting but not the form of the filter. The
  form and the fourth constant are in the entry now. The usual cookbook high shelf with the same three figures is up to 0.45 dB off
  near 1.6 kHz (computed; `tools/verify.py`). The rounded constants reproduce the coefficients of 48 kHz to about 2e-6, the full ones
  to 1e-9; `data/k_weighting.json` holds the fourth constant now.
- **DP-COMP-023 showed one attack time only.** With an attack of 10 ms the order of the two peak detectors reverses; the entry says
  so, and that these are not the detectors of DP-COMP-001. The table has two new columns: the third harmonic and the sum of all
  harmonics that the ripple adds to the tone in a 4:1 compressor (controls: a closed form for the RMS detector; a ratio of 1:1 adds
  none).
- **AU-010 said that a cubic soft clipper "lies between".** In 28 of the 120 combinations with drive it aliases more than the hard
  clipper, and the advantage of tanh is gone at 24 dB up to a factor of 4. The entry says so.
- **Older rules against today's figures:** AU-062 (linear phase "safe above 1 kHz") now gives the frequencies that follow from
  AU-066 for a limit of 5 ms; reminders 6, 7 and 8 of the index say no more than their entries; DR-005 names AU-124; DR-012 names
  HM-089; DR-016 and DR-018 point to the figures of CM-095…105; IN-007 points to AU-010.
- **Parameter sets of tubes:** DP-TUBE-002 and DP-TUBE-003 now say that the printed sets of 1996 are far from the data sheets
  (DP-TUBE-016).
- **Statements corrected from the base itself:** HM-001 (greatest sensitivity near 3–4 kHz, as HM-015 and HM-183 have it) ·
  DP-TUBE-006 (a cathode capacitor makes a step of about 6 dB over about an octave, not a slope of 6 dB per octave; computed) ·
  BC-102 (a clause that read as a safe level of ultrasound without a source) · HM-089 (the change of level that would match pink
  noise; the model follows the contours of 1987) · HM-086 · AU-066 (what the reference of its figures is) · HH-008 (wording).
- **One formula with two readings:** HM-050 gave N = (LN/40)^2.86 − 0.005 from one calculator page; the critic remembered 0.0005. A
  second page gives 0.005 as well, the open library used for HM-089 computes with 0.0005. Both are in the entry, graded X; the standard
  was not read.
- **Recall of the critic, entered as such (tag C):** another form of the pleasantness formula (HM-127) · interaural time differences
  below 80 Hz under headphones (SP-006). HM-063 now says that it lacks the constants needed for coding.
- **Checks:** one function of `tools/formula_checks.csv` was listed as compared with a printed value although its check compares a
  maker's data with itself (`driver_recomputed`: now `consistency`; 37 functions with a printed value, 162 such checks); two
  tolerances in `tools/verify.py` were wider than what the entries state (HM-024, HM-026). The lists of sections 4, 5, 7 and 8 above
  follow the present state.
- **Left for a decision of the owner or for the restructuring that follows:** the grade of own computations (B at present, the
  README has no rule for a computation published with its script) · the split of this file into state and log · the length of
  entries · the rows of the index for interfaces · entries in which a clause without a source still stands before the source list.

**Restructuring at the end of run 3 (decision of the owner).** The 69 entries on interfaces, attention, picture against sound,
simultaneity and correspondences moved from file 07 into the new file 12 (`knowledge/12-interfaces-seeing-hearing.md`), in a new order
of sections that begins with the summary CM-033; their IDs and texts are unchanged. File 07 keeps the 49 NE entries and CM-005, CM-006,
CM-010 and CM-011. Nine long entries were shortened: NE-010, CM-022, CM-033, CM-062, CM-063, CM-065, CM-066, DP-COMP-023, CM-064. Comparison of all numbers of all 706 entries before
and after: none was added; 65 were dropped, all of them from the nine shortened entries. Each was looked up:
51 stand literally in the rows of the table behind the entry; the other 14 stand there unrounded or in
another unit (72 for 72.4, 1.4 kHz for 1400 Hz), follow from a row by a step that the row states (the latencies of NE-010 before a
correction of 1.0 ms) or name a column (the fall by 20 dB of DP-COMP-023).
In 19 entries of files 03, 04 and 11 the source list now stands in front of the clause that has no source (same words, other order).
The index has four rows for interfaces instead of one, names the words that sessions search for (saturation, linear phase, wow and
flutter, loudness range, crossfeed, detector ripple) and says where to start in its longest rows. `tools/lint.py` prints how many
entries are longer than 900 characters (a note, not a failure). Not done, for a decision of the owner: the split of this file into
state and log, a length limit for the entries of the other files, and a column of review in `tools/text_table_baseline.csv`.

**Decisions of the owner after the critique (2026-12-24).** Own computations keep grade B; the README now says what that B covers (the
arithmetic, for the stated model and signals) and that such figures are regression values for tests, not thresholds of audibility.
This file stays one file. To follow as separate work: the long entries of the other files are shortened in the way of the
restructuring above (figures move into tables, with a comparison of all numbers), and the numbers recorded in
`tools/text_table_baseline.csv` are reviewed one by one.

**The longest entries shortened, their figures moved into tables (decision of the owner, 2026-12-24).** Of the sixteen entries over
1700 characters, fifteen were shortened (DP-TUBE-016, SP-036, DP-SPK-013, DP-SPK-034, SP-075, SP-019, SP-115, HM-149, AU-010, HM-089, SP-011, DP-SPK-010, SP-035, DP-TUBE-015, HM-168): together 33984 characters before and 26755 after. No number was
added to an entry. 188 numbers left the texts: 164 stand literally in the tables behind their entries; the other
24 were looked up one by one and are rounded forms of table values (33 µs for 32.8 µs), a count of rows, a band limit,
or figures that now stand in one entry instead of two (the figures printed by AARONSON2014 in SP-019, the comparison at 12 kHz in SP-011).
Three kinds of figures stood in no table and got one: the worked-out points of DP-TUBE-016 solved with the model's own currents (new
last column `ia_solved_deviation_pct` of `data/tube_model_check.csv`; until now only `tools/verify.py` worked them out), the series of
SP-019 for near sources (`data/sphere_near_field.csv`, 5 rows) and the figures of SP-036 over bands and
azimuths (`data/dummy_head_vs_sphere_summary.csv`, 35 rows, generated from the two tables of
the evaluation). The doubt about the lower limit of the tapping range moved from HM-149 into the row of the catalogue
(`synchronisation_ioi_range`, column `doubt`). DP-COMP-023, the sixteenth, followed in a second step: its figures for a release of 3 to 5 periods were printed by the script and
stood in no table; the experiment now writes them as `data/detector_release_in_periods.csv` (14 rows), and the entry went from 2343 to
2238 characters (9 numbers left it, each stands in a column of the two tables). What left the texts besides numbers:
lists that the tables hold (makes, tube types, flagged rows), second and third conditions of comparisons, and remarks on how an entry
was corrected earlier (the changelog has them).

**Review of the baseline of the check of text against tables (decision of the owner, 2026-12-24).** `tools/text_table_baseline.csv`
has a column `review`. Each of the 172 numbers that an entry carries without a row behind it was read in its clause and
has a mark: `rounded` 63 (a row holds the unrounded value), `other_source` 28 (the clause cites
another source than the table), `label` 20 (a date, a year, an edition, a count of rows, part of a name), `derived`
16 (follows from rows or by arithmetic that the entry states), `no_source` 14 (a clause that the entry
itself grades C or L, or a remark after the sources), `unit` 12 (the value of a row in another unit or inside a text of the
row), `condition` 7 (a condition or sample size of the study, read at the source but not carried by the row as a
number), `advice` 6 (the DSP remark), two reasons at once 5, `open` 1. The 34 lines of
entries that rows name without being cited by them are `related` (33): the rows compare themselves with the entry,
which has its own sources; 1 is open. The check prints the marks and names the open ones; a number that appears later
is recorded as `unreviewed` until it gets its mark. Open:
- NE-032: the row gives 190 ms for the minimum of the beta power after a tone, the entry 190–200 ms.
- AU-080: one row (a piano duo that could still play with a delay of 50–75 ms, quoted second-hand) lies above the 20–30 ms at which
  the entry sees timing disturbed; the entry does not mention it.
- Not read again: the notes in which rows of the catalogues compare themselves with an entry (about 40 say that they differ, about
  80 that they agree). They were written when the rows were collected, and some describe a wording that the entry no longer has (one
  row still says that SP-054 gives 10–15 dB, the entry now says 15–20 dB).

## 23. Research run 4, part 1 (2026-12-25): two websites read in full

### planetware.de (file 13)

- No search for independent tests of the claims of file 13 has been made yet. "Fringe" there means only that the teaching names no
  controlled test. Planned for the next part of this run (teachings, "healing" frequencies, chakras, cymatics, entrainment products).
- Support that the website names and that was not opened: a blind listening comparison of two recordings in Amsterdam, a report on the
  growth of a fungus under a tuning fork and light, pictures of water crystals, older animal experiments with coloured light, single
  reports of users (EF-021, EF-041).
- Spectra of the molecules (EF-041): no page names the measurement or its source; the footnotes of the book that might do so were not
  shown by the tool. Sourced infrared spectra, also for DMT and further substances, are still to be looked for; "not available" is a
  possible result.
- Hydrogen (EF-040): the lines were not recomputed from a line list; the two figures are the website's.
- Periods: NASA's fact sheets were read once through a summarising tool; the periods of the Moon's nodes and apsides and the present
  rate of precession come from search excerpts of encyclopaedia articles. Good enough for tones to 0.01 Hz, not for astronomy.
- Pictures not read: the website's overview tables of tones, its tables of molecule and hydrogen tones, its scores.
- Chakra tones of other teachings (EF-020) and the mapping of a wavelength to a colour on a screen (EF-030) are not collected.
- Not taken over although read: pendulum lengths for the tempi, tones of dwarf planets, of moons and of the planets of another star,
  tones of single stars and of longer cycles, "ellipse tones", the tone from Planck units. Listed in `tools/inventory/planetware.csv`.
- Contradictions inside the website: EF-061.
- IN-120 (history of the reference pitch) rests on search excerpts; the texts of 1859, 1885 and 1939 were not opened.

### sengpielaudio.com (lecture sheets of E. Sengpiel)

How it was read: 355 documents chosen by title, each read once by an agent through a summarising tool; three further agents wrote the
entries from the notes; the main session read every draft, dropped 15 and compared twelve sheets with the drafts again (all agreed).
Not read on purpose: about 550 exercise sheets, the calculators, the glossary of links. About 45 of the 355 are drawings without
readable values.

- Sheet against sheet: level difference between the ears at 90°, about 7 dB or 9 dB (SP-218); equivalence factor 73 µs/dB
  against 60 µs/dB quoted from another author (SP-204); axes of spaced omnis parallel or not (IN-143); capsule
  spacing of the 30 cm baffle disc 16.5 or 17.5 cm (IN-146); level of spot microphones (IN-149); height of a
  three-microphone tree (IN-144); rear rejection of the wide cardioid 10 or 11.7 dB (IN-141, DP-MIC-001); lower
  limit of a boundary microphone c/d or c/(2d) (DP-MIC-017); fusion and echo ranges (SP-051).
- Sheet against this repository (the existing entry stands, the sheet's figure is added with [X]): directional bands SP-008; trading
  ratios SP-054; pitch against level HM-163; speed of sound in water DP-AIR-003. Not a contradiction but another convention: the
  German broadcast alignment in DP-COMP-022.
- Numbers left out because the tool garbled them: the 101-row table of direction against level and time difference (the fitted
  curves of SP-203 give the same); a table of angles against percent of the base; several tables of recording angles; the
  absorption coefficients of a calculator page; formulas for the −3 dB angle of a pattern, for the tuning of gradient capsules and
  for the transition distance of the near field; the main formulas for speech intelligibility (pictures).
- Tables not taken over: data-sheet figures of 26 condenser microphones of 1996 (several cells do not add up as printed; makers'
  current sheets are the source to use) and a list of everyday sound levels without sources.
- Curves that exist only as drawings and were not read: localisation curves with their tolerance fields, recording angle over
  spacing and axis angle, lateral phantom sources, directional bands, echo threshold against delay, thresholds of a side
  reflection, level differences between the ears against frequency, equal-loudness curves.
- Advice of the author that is recorded as his ("according to Sengpiel") and not tested here: rules of thumb for spacings, panning of
  spaced pairs, spot microphones, loudness controls, equaliser regions (IN-190, IN-191).
- One drafting agent re-read no sheet and left doubtful numbers out instead; one re-read a table once, not twice.

## 24. Research run 4, part 2 (2026-12-25): brain rhythms, brain regions and their stimulation; teachings and products

### How this part was made

- Four research agents and one continuation collected with the PubMed tools and web search and wrote drafts; the main session read all
  174 drafts, dropped 5, moved 2 and edited 8. Two agents were stopped by a permission prompt for a web page that nobody could answer;
  their tasks were finished by a restart and by a continuation that fetched no pages. Consequence: almost everything rests on abstracts
  (grade B at most); three entries rest on full texts read by an agent (ST-281, ST-283, ST-286); pages of vendors and of teachings were
  not opened in this part.

### Open, by topic

- Sound (file 07): no source read in full; many abstracts give no number of participants; no behavioural meta-analysis of isochronic or
  of monaural beats was found; the waking EEG under pink or white noise is not covered; the very large pooled effects of one meta-analysis
  of gamma stimulation (NE-108) stand against the large trial in NE-023, and its single trials were not checked; the scan findings under
  infrasound (NE-183, NE-184) are unreplicated; loud low-frequency music and the balance organs were not researched.
- Light, current, magnetic field, ultrasound, vibration (file 14, A to C): contradictions kept with both figures: the field needed to
  change firing (ST-040); whether gamma follows flicker (ST-003 against NE-042); the best flicker rate for gamma (ST-004, ST-005);
  direct current and cognition (ST-046); the after-effect of alternating current on alpha (ST-042); slowly oscillating current in
  sleep (ST-057); blue light and alertness (ST-010). Not covered: how many people show photic driving; bright-light therapy;
  radio-frequency fields of phones and the sleep EEG; temporal-interference and deep stimulation; a Cochrane review on lenses that filter
  blue light, whose result part was cut off. No replication was searched for the weak pulsed fields (ST-053) and for the rotating field
  of Earth strength (ST-054).
- Breathing, meditation, hypnosis, senses, everyday substances, messengers (file 14, D to G): not found or not read: breath-holding;
  stimulants as a class in the resting EEG of healthy people; band definitions of the sleep stages; antihistamines and antidepressants as
  classes; glutamate beyond one null finding; oxytocin or endorphins in blood with music; taste beyond one study. Contradictions kept:
  GABA and gamma (ST-242); brain structure and meditation (ST-131); sugar (ST-204); lowered serotonin (ST-251). Eight citations
  were not rebuilt from the saved database records.
- Psychoactive substances (file 14, H and I): no human EEG or fMRI study of mescaline was found (ST-290).
- Infrared bands for the octave computation (EF-041, EF-042): looked for as text for fifteen substances; found for caffeine (an
  abstract), nicotine (approximate literature values) and, in the final check, DMT (six infrared bands and three ultraviolet maxima in
  the full text of one analytical study of crystals isolated from a plant; the earlier study that it quotes was not opened, and no second,
  independent spectrum was read). Not available as text: LSD, psilocybin, psilocin, mescaline, MDMA, THC, CBD, ketamine, ethanol,
  serotonin, dopamine, melatonin.
- Teachings and products (file 13, H to J): web search gave titles only, so pages of vendors were not read; no second complete table of
  chakra notes and no vowel or mantra system could be read (EF-100); 528 Hz beyond NE-053: 143 database hits not screened; cymatics: no
  critical review read; mind machines and apps: no sham-controlled trial of a named product found (EF-132); one sentence in the abstract of the second study on tuning and performance is ambiguous in direction, and its published
  correction was not read (EF-072); no test of planetary tones was found (EF-021).

### Final check (2026-12-25)

- One checking agent (PubMed records and web search, no web pages) ran the five checks and compared 52 entries of part 2
  with their PubMed records, some with the full text (42 of file 14, 7 of file 07, 3 of file 13; its own summary counts 49
  because it counts some rows together): no wrong number and no wrong direction. It recomputed about 15 figures of file 13 and 14 items
  of the entries from the lecture sheets with its own code: all agree. The main session then read the abstracts behind every change that
  followed (ST-048, ST-252, ST-330, NE-184, EF-072, EF-131, NE-022) and the sentences on alpha power in the full text behind ST-286.
- Not checked in the final check: the lecture sheets themselves (the main session compared twelve of them with the drafts in part 1b); the
  pages of the two websites; the entries of part 2 outside the sample, about two thirds of them.
- Left open from its critique: NE-022 lost the clause on isochronic tones (now NE-112) and is still long; the single trials behind the
  pooled analysis in NE-108 were not opened (see the follow-up below); several entries of grade B hold details that were read in a full text (the column Mode of
  `SOURCES.md` says how each source was read); the example and the slope of the trading curve do not agree (SP-205); the critique asked
  for a sentence that says outright whether 40 Hz sound was tested for attention in healthy adults: done in the follow-up below (NE-113). `data/stimulation_index.csv` is an index of words, not a table of results: a table with direction and size
  per stimulus would need every entry to be coded by hand.

### Follow-up of 2026-12-26 (one research agent with the PubMed tools and web search; the main session compared every number)

- NE-108: the meta-analysis with the very large effects is not free to read, and its abstract names none of its 8 trials, no risk of
  bias and no figure for the sensory trials alone; which trials carry the effects is therefore still unknown (two sham-controlled
  cross-over studies of alternating current with face-name scores were seen as candidates; their membership is not confirmed). Two
  narrower pooled analyses were added to the entry instead.
- 40 Hz and thinking in healthy adults (NE-113), PubMed queries of 2026-12-26 with their hit counts: "40 Hz auditory stimulation
  working memory healthy" 12 · "40 Hz auditory stimulation attention healthy adults" 16 · "gamma music 40 Hz cognition healthy" 7 ·
  "(40 Hz[Title/Abstract] OR 40-Hz[Title/Abstract]) AND (amplitude-modulated OR click trains OR binaural OR flicker) AND (memory OR
  attention OR vigilance) AND healthy" 28 · "(40 Hz[Title]) AND (sound OR auditory OR music OR audiovisual) AND (cognition OR cognitive OR
  memory OR attention)" 85 · seven further queries with 0 to 2 hits; four web searches. Mostly titles were screened, abstracts of the
  likely ones read. Open: whether the working-memory result of the study with 74 people holds for sound alone (full text not read); a
  systematic review of gamma sensory entrainment in healthy adults (2026) was not read in full, its abstract names no cognitive outcome;
  further 40 Hz binaural-beat studies exist and were not taken in; uncontrolled before-and-after studies were left out on purpose.
- EF-072: closed. The tables of the second study state the direction; the correction concerns an author's name and affiliations.
- Infrared bands of DMT (EF-042): the earlier study that the source quotes is probably one of 2013 in a journal of analytical
  chemistry by the same first author as the quoted name (seen in search results only; the attribution of the six quoted values to it is
  not confirmed, and no text with band positions could be read without opening its page). No second, independent list of infrared or
  Raman bands of DMT was found in PubMed Central. A monograph of a forensic working group may hold one; it was not opened.
- `data/stimulation_findings.csv` (408 rows) is coded from the entries, not from their sources: an error of an entry is repeated
  there. The words for the direction are a coarse scheme: `follows the stimulus` says that a recording shows the rate of the stimulus, not
  that a state changed, and `up` or `down` say nothing about size unless the entry gives one. Coded by two agents; every row was read
  once by the main session, which changed three rows, added one and coded NE-108 and NE-113 itself.

### Final check of the follow-up (2026-12-26; one checking agent; the main session compared each of its corrections with the source)

- Table of findings: the agent compared 103 of the 408 rows with their entries (all rows of 14 entries and 40 drawn at random): 88 right,
  9 wrong, 6 misleading; four findings of the 14 entries had no row. All of that is corrected, and 61 rows that said "healthy
  adults" without the entry saying healthy were recoded by rule. The other three quarters of the rows were read once by the main session
  only: at the rate of the sample, about one row in seven may still need a correction, most likely in `subjects`.
- Research: one statement of NE-113 was wrong (how many of five experiments added sound; written by the main session from the abstract, the
  full text says three) and is corrected; NE-108 now states the population and the methods as its sources do; EF-072 no longer says that
  432 Hz was better than no music on every test. All other figures were confirmed at the PubMed records.
- Found by the agent and not read: two systematic reviews of 2025 and 2026 on auditory and on sensory gamma stimulation that include
  healthy adults. Whether a controlled test of music modulated at 40 Hz exists was not searched again.
- HM-017: +12 dB instead of +13 dB for 100 Hz at 80 phon (12.46 from the table that the entry is computed from; found in a check of our own
  code).
- Table of findings, second round (2026-12-26): rows for NE-020…082 (151 rows for 39 entries; before that these entries had none,
  so that a question about binaural beats or about 40 Hz against Alzheimer's disease missed NE-022 and NE-023). Coded by one agent from the
  entries with the rules of the first round plus its lessons; the main session read every row against its entry, changed 19 rows
  and added 2. No second reader: by the rate of the first round's sample some rows may still need a correction. New in
  `tools/lint.py`: `subjects` may say `healthy adults` only if the entry says healthy; a sentence that a search found no study is coded
  `own search` with the direction `no finding`.

## 25. Gaps of the research of 2026-12-26 (filters, mixing, meters, low-frequency direction, spectra, gamma reviews)

Several agents searched; part of them saw search results with titles and addresses only and opened no page, others read pages through a
summarising tool. The entries from such readings (LP-048…052, SP-022…027, SP-064…066, SP-069, CM-109, CM-110, AU-227, AU-228,
AU-243, AU-244, DP-COMP-026) and the sourced clauses of SP-006 were read a second time on the same day in a browser: in the page text or,
for PDF files, as page images. Of 121 statements 109 agreed with the source, 11 were corrected (in SP-006, SP-022, SP-025, SP-064,
SP-069, LP-052, AU-227 and AU-244; each difference was read by a second reader) and one was not reached: the Orfanidis part of AU-227
(the library page timed out). Hove et al. and Massberg were again seen as abstracts only. No grade was changed.

- Contested (SP-006): an encyclopaedia article says that below 80 Hz a direction from ITD or ILD becomes difficult or impossible; a
  review counts six works against, six for and two mixed and reports about 20° down to the 63 Hz octave band (Griesinger); an anechoic
  study reports detectable changes from 31.5 Hz (one reader notes that the paper cited for it reports its authors' earlier study). The
  originals of the room studies in SP-022 and of Griesinger were not read.
- Interaural time differences below 80 Hz under headphones (the [C] clause of SP-006): searches found no study.
- Left out because no checker could confirm it: Rakerd and Hartmann 2010 on coherence in rooms and time-difference sensitivity (only one
  agent read the abstract, PMID 21110600).
- Left out, only titles seen or the page not reached: the Audio EQ Cookbook (W3C note) and its bandwidth correction; Laakso et al. 1996
  on fractional-delay design; Fink, Holters and Zölzer 2016 on signal-matched crossfades.
- How 80 Hz became the usual bass-management figure, and any Dolby document: nothing read. No manual of a disc-cutting system.
- Pan law: no maker manual of a desk or workstation reached. Peak meters: IEC 60268-10 and -18 not read, no broadcast guideline with a
  peak-hold time. Analyser tilt: origin of the 3 and 4.5 dB per octave settings not found.
- Long-term spectrum: no study of classical or non-Western music; per-decade slopes only in graphs that were not read.
- Filter design: Orfanidis and Massberg as abstracts only; their designs were not implemented. Interpolators: suppression of images and
  aliases not computed.
- Gamma reviews: Longo et al. 2026 as abstract only; supplements of Bolland et al. 2025 not read, single studies not opened.
- The computed figures of AU-143…145, AU-220…226, AU-240…242, SP-067, SP-068, CM-107, CM-108, DP-COMP-025 and HM-009 hold for the
  stated models; none is a threshold of audibility.
