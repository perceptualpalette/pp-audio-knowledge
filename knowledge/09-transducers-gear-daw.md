# 09 — Headphones, loudspeaker research, crossovers, amplifiers, REAPER

Last research run: 2026-10-30 (legacy digest, migrated 2026-12-22 without new research; GD-040 re-checked on 2026-12-22).
Grades: **L** (unrecorded source, 2026-10-30), **C** (textbook background), **X** (contested / vendor only).
Guitar loudspeakers and their nonlinear physics are in `03-device-physics.md` (DP-SPK-001 ff.). REAPER facts go stale quickly;
each carries its check date.

## Loudspeaker and headphone research

- **GD-001** [L] Thiele (1961) and Small (1972–73) established the lumped-parameter loudspeaker/box theory. Sealed box = 2nd-order high-pass (12 dB/oct); vented box = 4th-order high-pass (24 dB/oct).
- **GD-002** [L] Toole: five measurements predict listener preference: on-axis response, listening window, early reflections, sound power, directivity index.
- **GD-003** [B] Olive's loudspeaker preference model uses the terms NBD (narrow-band deviation), LFX (low-frequency extension), SM (smoothness), AAD (absolute average deviation). The 13-loudspeaker model of Part I explained 99% of the variance in its own sample but reached only r = 0.70 when applied to 70 loudspeakers; Part II therefore fitted a generalised model to those 70: `Pref = 12.69 − 2.49·NBD_ON − 2.99·NBD_PIR − 4.31·LFX + 2.32·SM_PIR` (commonly quoted r = 0.86, a value not seen in the sources opened). The two numbers are not conflicting reports, as the legacy note assumed. Src: OLIVE-PATENT, OLIVE2004.
- **GD-004** [L] Harman headphone target (AES convention 144 paper: 31 headphones, 130 listeners): ~64% of listeners fit the target; 15% prefer 3–6 dB more bass; 21% prefer 2–3 dB less. DSP: a single "correct" headphone curve does not exist; offer a bass-shelf trim.
- **GD-005** [L] Active noise cancellation typically achieves 20–40 dB; topologies feedforward / feedback / hybrid.
- **GD-006** [L] Wave field synthesis is alias-free only with driver spacing < 2 cm (legacy wording; by c/(2·Δx), 2 cm is alias-free only to ≈ 8.6 kHz, and 20 kHz needs ≈ 0.86 cm).
- **GD-007** [L] Parametric ultrasonic arrays are real physics (see BC-120 ff.).
- **GD-008** [X] xMEMS "Cypress" MEMS speaker: vendor claims only.
- **GD-009** [L] 1983 cable ABX tests: audible differences were explained by level differences. DSP/testing: level-match to ≤0.1 dB before any A/B (see AU-200).
- **GD-010** [C] Driver types: planar magnetic; electrostatic (needs bias voltage); balanced armature (BA) in in-ear monitors.

## Drivers, crossovers, amplifiers

- **GD-020** [L] Linkwitz-Riley 2nd order (LR2): each branch −6 dB at the crossover, flat summed magnitude, one driver polarity-inverted. Butterworth branches sum to +3 dB at the crossover.
- **GD-021** [C] LR4 (4th-order Linkwitz-Riley): outputs are in phase at all frequencies, flat sum.
- **GD-022** [C] Linear-phase FIR filters have latency ≈ N/2 samples and pre-ringing (see AU-060 for audibility).
- **GD-023** [L] Electrostatic headphones (STAX): diaphragm ~2 µm, 580 V bias, an energiser is required.
- **GD-024** [L] Balanced-armature receivers dominate in hearing aids.
- **GD-025** [C] Amplifier damping factor above ~20 (some sources: 20–50) is audibly negligible. Guitar tube amps are the opposite case (DP-SPK-030).
- **GD-026** [C] Class D amplifiers reach ~85–95% efficiency.

## REAPER (checked 2026-10-30; re-check before quoting)

- **GD-040** [L] Version 7.84 was released 2026-10-28. [B] On 2026-12-22 the download page offered 7.86: the version facts in GD-040…045 age within weeks. Src: REAPER-DL.
- **GD-041** [L] Licence: $60 discounted (personal use, businesses under $20k/yr revenue, education/non-profit); $225 commercial; includes upgrades through v8.99; 60-day full evaluation.
- **GD-042** [L] Platforms: Windows (x64, arm64ec beta), macOS 10.5–26 universal, Linux x86_64 / aarch64 / armv7l.
- **GD-043** [L] Portable install via an installer checkbox; hold Ctrl at start-up to skip the scan for new VSTs.
- **GD-044** [L] v7 features: 128 channels per track; up to 128 fixed item lanes with lane comping; FX containers with pin connector and parallel FX; master meter with LUFS-M/I/S and LRA; ARA.
- **GD-045** [L] 7.81: native VST3 preferred over bridged. 7.83: VST3 bus-size fix; CLAP gain-reduction reporting. 7.84: JSFX `-preserve-all`, DPI-aware JSFX UI.
- **GD-046** [L] Documentation: User Guide PDF by Geoffrey Francis; forum.cockos.com.
- **GD-047** [C] Testing our own VST3: install to `Common Files\VST3`; Preferences > Plug-ins > VST > Re-scan / Clear cache; cache file `reaper-vstplugins64.ini`; FX "Run as" separate/dedicated process isolates crashes.
- **GD-048** [C] Scripting and extensions: ReaScript (Lua / EEL2 / Python); ReaPack, SWS, ReaImGui; Kenny Gioia tutorials.
