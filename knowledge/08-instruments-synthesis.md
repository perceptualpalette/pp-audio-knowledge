# 08 — Instruments, voice and synthesis methods

Last research run: 2026-10-30 (legacy digest, migrated 2026-12-22 without new research); sourced clauses were added to IN-081 and IN-083 on 2026-12-23 (run 3, stage 3).
Grades: **L** (unrecorded source, 2026-10-30), **C** (textbook background), **X** (contested). Nothing here is A/B except those two clauses.
Known thin spot: wind/brass physics (see GAPS.md).

## Synthesis and virtual-analogue oscillators/filters

- **IN-001** [L] PolyBLEP (polynomial band-limited step) reduces aliasing by correcting the samples around each waveform discontinuity.
- **IN-002** [L] Huovilainen 2004 Moog ladder model: Euler integration with a nonlinearity (tanh) in every stage.
- **IN-003** [L] Oyama (DAFx26): matching the linear response of a ladder filter does not give nonlinear fidelity; the nonlinearity must sit per stage (the early stages matter most); the stock JUCE ladder filter deviates from the analogue behaviour. DSP: validate nonlinear models with level sweeps and harmonic spectra, not with small-signal responses only.
- **IN-004** [L] DDSP (Engel et al. 2020): differentiable DSP is a strong, established approach for neural synthesis.
- **IN-005** [C] FM synthesis: sidebands at fc ± n·fm with Bessel-function amplitudes; the DX7 has 6 operators and 32 algorithms.
- **IN-006** [C] Ideal spectra: sawtooth harmonics fall as 1/n; triangle has odd harmonics falling as 1/n².
- **IN-007** [C] Common practice: mipmapped wavetables; 2–8× oversampling around nonlinearities; TPT/ZDF (topology-preserving, zero-delay-feedback) filters for modulation stability. See AU-001 ff. for how much aliasing suppression is audible.
- **IN-008** [C] Control standards: MIDI 1.0 uses 7-bit values; MPE gives each note its own channel; MIDI 2.0 offers 32-bit resolution; analogue pitch control is 1 V/octave.

## Bowed strings, piano, winds

- **IN-020** [C] Violin open strings 196 / 293.7 / 440 / 659 Hz; main air resonance ~270–290 Hz; top-plate resonance 400–480 Hz; "bridge hill" 2–3 kHz.
- **IN-021** [X] Stradivari varnish/wood explanations are contested (Empa: flat spruce data, n=1 violins). Fritz et al. (PNAS) blind tests: players often cannot tell Stradivari from new violins.
- **IN-022** [C] Piano string inharmonicity: f_n = n·f0·sqrt(1 + B·n²); range 27.5–4186 Hz.
- **IN-023** [C] Closed-open pipe: odd harmonics only, f = (2n−1)·c/(4L) (the clarinet overblows a twelfth). Conical bores support all harmonics. c ≈ 343 m/s, +0.6 m/s per °C (see DP-AIR-001).

## Guitar and bass

- **IN-040** [L] Guitar open E2 ≈ 82.4 Hz, A2 = 110 Hz; bass E1 = 41 Hz. Fender scale length 25.5" (647.7 mm).
- **IN-041** [L] Acoustic guitar: air (Helmholtz) resonance ~92–110 Hz, first top mode ~200 Hz, spruce top ~2.5 mm thick.
- **IN-042** [L] Pickup inductance (DC resistance): Stratocaster single coil 1.8–2.5 H (5.5–6.5 kΩ); PAF humbucker 2.8–4.6 H; P-90 4.9–6.8 H; "hot" pickups 6–9+ H.
- **IN-043** [C] Pickup inductance with cable capacitance forms a resonance peak at 2–5 kHz; cable length and load (volume pot, amp input impedance) move and damp it. DSP: an input-stage "pickup + cable" model is a 2nd-order low-pass with adjustable resonance.
- **IN-044** [X] Electric "tonewood": contested. Jasinski 2021 (planks): up to 5 dB differences in harmonics and 91.7% discrimination, but no link to a wood property.

## Drums

- **IN-060** [L] Ideal circular membrane mode ratios 1.00 / 1.59 / 2.14 / 2.30; f01 = 0.766·sqrt(T/σ)/D (T = tension per unit length, σ = areal density, D = diameter).
- **IN-061** [L] Timpani: air loading pulls the modes toward a near-harmonic ~2:3:4:5 series; struck at 1/2–3/4 of the radius.
- **IN-062** [C] Typical spectral landmarks: kick body ~50–100 Hz; snare body ~200 Hz and "crack" ~5 kHz.

## Voice

- **IN-080** [L] Vocal tract length 15–20 cm; F1 200–800 Hz, F2 800–2000 Hz.
- **IN-081** [L] Speaking fundamental: men ~120 Hz (50–250), women ~220 Hz (120–480), children ~330 Hz. [B] Measured group means over five kinds of speech recording: men 116–125 Hz (71 talkers, individual means 78–182 Hz), women 200–213 Hz (83 talkers); older figures for women range from 181 to 229 Hz depending on study and year (quoted second-hand). Notated singing ranges by voice type, 82–880 Hz from bass to soprano, are in the same table. Src: PERCEPTION-CATALOGUE (`speech_f0_men`, `speech_f0_women`).
- **IN-082** [L] Singer's formant: clustering of F3–F5 around ~3 kHz (2–4 kHz).
- **IN-083** [L] Vibrato 5–7 Hz, extent < ±1 semitone. Register transition M1/M2 around ~350–370 Hz. [B] Read since (secondary sources): rate 5.5–8 Hz for singers and string players; extent 0.6–2 semitones for singers and 0.2–0.35 semitone for strings (whether peak-to-peak is not stated); a study of the violin gives ≈ 30 cents at 5–6 per second as typical. Src: PERCEPTION-CATALOGUE (`vibrato_rate`, `vibrato_extent`), MODULATION-TABLE.
- **IN-084** [L] ~10–15% of people are poor-pitch singers.
- **IN-085** [C] Sibilance energy sits at 5–10 kHz.

## Microphone technique

- **IN-100** [L] 3:1 rule: a second microphone should be at least three times as far from a source as the first to keep comb filtering low.
- **IN-101** [C] Proximity effect: bass boost when a directional (pressure-gradient) microphone is close to the source. See DP-MIC-002.
