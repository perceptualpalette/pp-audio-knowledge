# 08 — Instruments, voice and synthesis methods

Last research run: 2026-12-24 (run 3, stage 4: every entry checked clause by clause at sources by a research agent; before that the legacy
digest of 2026-10-30, migrated 2026-12-22, and two sourced clauses of 2026-12-23).
Grades: **A** and **B** as checked on 2026-12-24 (every page through a summarising tool: open the source before a number becomes a
constant); a clause tagged **L** or **C** inside an entry was looked for and not found; **X** = contested. IN-042, IN-062 and the
unsourced part of IN-081 are still unverified (`GAPS.md` section 22).
Known thin spot: wind/brass physics (see GAPS.md).

## Synthesis and virtual-analogue oscillators/filters

- **IN-001** [A] PolyBLEP (polynomial band-limited step) reduces aliasing by adding a polynomial correction (band-limited step minus ideal step) to the few samples around each waveform discontinuity (a fourth-order version changes four); it needs neither a lookup table nor oversampling. Src: VALIMAKI2012-BLEP. [B] As that paper computes it, a sawtooth made this way at 44.1 kHz stays free of audible aliasing up to a fundamental of about 2.1 kHz with the simplest correction and of about 5.1 to 7.8 kHz with four-point versions (its table VIII as returned by the reading tool: check the table before use).
- **IN-002** [A] Huovilainen 2004 Moog ladder model: Euler integration with a tanh nonlinearity in each of the four stages, run at 2× oversampling, with a half-sample delay in the feedback path to correct its phase; five tanh evaluations per sample. Src: HUOVILAINEN2004.
- **IN-003** [A] Oyama (DAFx26), five digital Moog ladders against one SPICE simulation (not hardware): a close linear response can hide large nonlinear differences; where the nonlinearities sit matters, and keeping them in the earlier stages preserves harmonic behaviour better than keeping the later ones. The JUCE 8.0.13 `dsp::LadderFilter` (saturation only at input and feedback) was the outlier: large-signal cutoff off by 427 cents (others within about 20). Static and quasi-static tests; no audibility judgement. Src: OYAMA2026. DSP: validate nonlinear models with level sweeps and harmonic spectra, not with small-signal responses only.
- **IN-004** [B] DDSP (Engel, Hantrakul, Gu, Roberts 2020): classic signal-processing elements made differentiable and combined with deep learning; the authors report high-fidelity synthesis without large autoregressive or adversarial models and independent control of pitch and loudness. Src: DDSP2020. [C] It is an established approach for neural synthesis.
- **IN-005** [A] FM synthesis: sidebands at fc ± n·fm with amplitudes J_n(I) (Bessel functions of the first kind; I = peak frequency deviation / fm; odd-order lower sidebands are sign-inverted); the Yamaha DX7 has 6 operators and 32 algorithms. Src: CHOWNING1973, YAMAHA-DX-HISTORY.
- **IN-006** [B] Ideal spectra: sawtooth has all harmonics, falling as 1/n; triangle has odd harmonics only, falling as 1/n² (alternating sign in the sine series). Src: CMU-15322-BOOK, MATHWORLD-TRIANGLE.
- **IN-007** [B] Common practice: wavetables band-limited per octave (mipmapped); oversampling around nonlinearities, typically 2–8× (8× is generally enough even for hard distortion, lower factors may do for mild curves; AU-007); TPT/ZDF (topology-preserving, zero-delay-feedback) filters, which behave far better under fast modulation than biquads derived from the transfer function alone. See AU-001 ff. for how much aliasing suppression is audible. Src: ARXIV-WAVETABLE2025, KAHLES2019, ZAVALISHIN2008.
- **IN-008** [B] Control standards: MIDI 1.0 velocity is 7-bit and controllers usually 7-bit (14-bit possible; pitch bend is 14-bit); MPE gives each new note its own member channel while one is free, after that notes share channels; MIDI 2.0 has 16-bit velocity and 32-bit controllers, pressure and pitch bend; analogue pitch control is mostly 1 V/octave, some instruments (many Korg and Yamaha) use Hz/V. Src: MIDI-ORG-MIDI2, MPE-PROFILE, WIKI-CVGATE.

## Bowed strings, piano, winds

- **IN-020** [B] Violin open strings 196 / 293.7 / 440 / 659.3 Hz (A4 = 440 Hz); main air resonance ≈ 275–280 Hz; strong body resonances B1− ≈ 460 Hz and B1+ ≈ 520–530 Hz; "bridge hill" around 2.5 kHz (broad region about 2–4 kHz). Src: HYPERPHYSICS-VIOLIN, MCLENNAN-VIOLIN.
- **IN-021** [X] Stradivari varnish/wood explanations are contested. Fritz et al. (PNAS 2012; 21 violinists, three old violins including two Stradivari and three new ones): players could not reliably tell old from new and 13 of 21 preferred a new one. Src: WIKI-VIOLIN-PREFERENCES. [L] Empa: flat spruce data, n=1 violins (not found: the page of Empa that was read is about new wood treated with a fungus).
- **IN-022** [B] Piano string inharmonicity: f_n = n·f0·sqrt(1 + B·n²), where f0 is the fundamental of the same string without stiffness (so the sounding first partial is f0·sqrt(1 + B)); B ≈ 0.00005–0.0005 in the bass and 0.0007–0.015 in the treble (after Conklin 1999). Src: INHARMONICITY-AUDIBILITY, WIKI-INHARMONICITY. [C] Range 27.5–4186 Hz.
- **IN-023** [B] Closed-open pipe: odd harmonics only, f = (2n−1)·c/(4L) (the clarinet overblows a twelfth, the third harmonic). Conical bores support all harmonics, f = n·c/(2L). c ≈ 343 m/s, +0.6 m/s per °C (see DP-AIR-001). Src: UNSW-PIPES.

## Guitar and bass

- **IN-040** [B] Guitar open E2 ≈ 82.4 Hz, A2 = 110 Hz; bass E1 ≈ 41.2 Hz (equal temperament, A4 = 440 Hz). Scale length of the Fender Telecaster Standard: 25.5" (647.7 mm). Src: SEVENTHSTRING-NOTES, FENDER-TELE-STD. [L] It is the usual Fender guitar scale.
- **IN-041** [B] Acoustic guitar (10 instruments measured): lowest coupled "air" (Helmholtz-type) mode 88–109 Hz (mean ≈ 102), main top-plate mode 172–248 Hz (mean ≈ 207), upper coupled mode 212–289 Hz (mean ≈ 249). Spruce tops are about 2.5–3 mm thick. Src: RICHARDSON-MODES, UNSW-GUITAR, RAU-HOOVER2019.
- **IN-042** [L] Pickup inductance (DC resistance), typical ranges of one hobby-level source, sample sizes not given: Stratocaster-type single coil 1.8–2.5 H (5.5–6.5 kΩ); PAF-type humbucker 2.8–4.6 H; P-90 4.9–6.8 H; blade-type ("hot") pickups 6 to over 9 H. Measured values depend on method and frequency. Src: PLANETZ-INDUCTANCE, SOUND-AU-PICKUPS.
- **IN-043** [B] Pickup inductance with winding (≈ 80–200 pF) and cable capacitance (≈ 300–1000 pF) forms a resonance peak, for most pickups and normal cables at 2–5 kHz; cable length and load (volume and tone pots, amp input impedance) move and damp it; cables have about 50–150 pF per metre depending on their type, and a load of 1 MΩ leaves the peak pronounced while 100 kΩ nearly removes it (a second technical article). DSP: an input-stage "pickup + cable" model is a 2nd-order low-pass with adjustable resonance. Src: LEMME-PICKUPS, SOUND-AU-PICKUPS.
- **IN-044** [X] Electric "tonewood": contested. Jasiński et al. 2021 (one plank each of sapele, rosewood, plywood and pine on a simplified test guitar): harmonics differed by up to about 5 dB and 67 listeners told pairs apart in 91.7% of forced-choice trials, but no clear correlation with any wood property; the authors note that the simple rig may exaggerate the effect. Src: JASINSKI2021.

## Drums

- **IN-060** [B] Ideal circular membrane mode ratios 1.00 / 1.59 / 2.14 / 2.30, modes (0,1), (1,1), (2,1), (0,2). Src: RUSSELL-MEMBRANE, HYPERPHYSICS-MEMBRANE. [L] f01 = 0.766·sqrt(T/σ)/D (T = tension per unit length, σ = areal density, D = diameter): not read at a source (the page prints the formula as an image), but 0.766 is 2.405/π, 2.405 being the first zero of the Bessel function J0, and the ratios above are those of the zeros of J1, J2 and J0 to it (computed, `tools/verify.py`).
- **IN-061** [B] Timpani: the air (loading and enclosed cavity) pulls the preferred modes toward a near-harmonic series of about 2:3:4:5 (one drum tuned to C3: 1.00 / 1.50 / 2.00 / 2.49 of the principal, after Benade); struck about 1/2–3/4 of the radius from the centre. Src: HYPERPHYSICS-TIMPANI.
- **IN-062** [C] Typical spectral landmarks: kick body ~50–100 Hz; snare body ~200 Hz and "crack" ~5 kHz.

## Voice

- **IN-080** [B] Vowel formants (English, two sources): adult men F1 ≈ 270–800 Hz, F2 ≈ 760–2600 Hz; young women (18 years) F1 ≈ 350–900 Hz, F2 ≈ 1300–2800 Hz. Src: UCL-ACOUSTICS-HANDOUT, PMC6002811-VOWELS. [L] Vocal tract length 15–20 cm.
- **IN-081** [L] Speaking fundamental: men ~120 Hz (50–250), women ~220 Hz (120–480), children ~330 Hz. [B] Measured group means over five kinds of speech recording: men 116–125 Hz (71 talkers, individual means 78–182 Hz), women 200–213 Hz (83 talkers); older figures for women range from 181 to 229 Hz depending on study and year (quoted second-hand). Notated singing ranges by voice type, 82–880 Hz from bass to soprano, are in the same table. Src: PERCEPTION-CATALOGUE (`speech_f0_men`, `speech_f0_women`).
- **IN-082** [B] Singer's formant: a strong spectral peak of trained singing at about 2–3 kHz. Src: HYPERPHYSICS-SINGFOR. [L] It arises from a clustering of F3–F5 and can lie up to about 4 kHz.
- **IN-083** [B] Vibrato rate 5.5–8 Hz for singers and string players; extent 0.6–2 semitones for singers and 0.2–0.35 semitone for strings (whether peak-to-peak is not stated); a study of the violin gives ≈ 30 cents at 5–6 per second as typical. Register transition M1/M2: in two examples of a laryngeal study the jump fell around 250–300 Hz, independent of sex and voice type. Src: PERCEPTION-CATALOGUE (`vibrato_rate`, `vibrato_extent`), MODULATION-TABLE, VOICE-MECHANISMS2003. [L] Vibrato 5–7 Hz, extent < ±1 semitone; transition around 350–370 Hz.
- **IN-084** [B] About 10–15% of people are poor-pitch singers by accuracy (pitch off target by a semitone or more); counted by precision (scatter over repetitions above 1 semitone) the share is far higher, about 55%. Src: POOR-PITCH-REVIEW2011.
- **IN-085** [B] Sibilance energy lies between about 2 and 10 kHz depending on the voice (often quoted: male about 3–6 kHz, female 6–8 kHz; excess often 4–10 kHz). DSP: let a de-esser's band be set from about 2 kHz up. Src: WIKI-DEESSING.

## Microphone technique

- **IN-100** [B] 3:1 rule: the distance between two microphones should be at least three times the distance from the first microphone to its source, to keep comb filtering low; a rule of thumb, some cancellation remains (DP-MIC-004). Src: SHURE-31.
- **IN-101** [B] Proximity effect: bass boost, most noticeable below 200 Hz, when a directional (pressure-gradient) microphone is close to the source; strongest for figure-of-eight, less for cardioid, none for omni. See DP-MIC-002. Src: NEUMANN-PROXIMITY.
