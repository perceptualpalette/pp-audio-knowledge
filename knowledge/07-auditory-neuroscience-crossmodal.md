# 07 — Auditory neuroscience and crossmodal perception

Last research run: 2026-10-30 (legacy digest, migrated 2026-12-22 without new research); on 2026-12-23 (run 3, stage 3) NE-006 and CM-001 were rewritten from collected sources and NE-010 was added.
Grades here are therefore **L** (read in an unrecorded source on 2026-10-30), **C** (textbook background) or **X** (contested).
Nothing in this file is grade A/B, except NE-006, NE-010, CM-001 and one clause added to NE-004 in run 2 of 2026-12-22. Re-verify before a number enters a SPEC. Plugin relevance is low; this file mainly
protects us from building features on popular neuro-claims.

## Auditory pathway

- **NE-001** [C] Ascending pathway: cochlea → auditory nerve (~30k fibres) → cochlear nucleus → superior olive → lateral lemniscus → inferior colliculus (IC) → medial geniculate nucleus (MGN) → primary auditory cortex (A1). Tonotopy is kept at every stage.
- **NE-002** [C] Superior olive: medial superior olive (MSO) codes ITD, lateral superior olive (LSO) codes ILD. See SP-001 ff. for the psychophysics.
- **NE-003** [C] Hair cells: inner hair cells (IHC) ~3,500, outer hair cells (OHC) ~12,000 per cochlea; OHCs provide 40–60 dB of active, level-dependent gain (the cochlear amplifier; source of compression, see HM-180).
- **NE-004** [C] Neural phase locking is robust up to ~4–5 kHz in animals. [X] The upper limit in humans is contested. DSP: fine-structure (waveform) ITD and pitch cues lose weight above ~1.5–4 kHz; envelope cues take over. [B] One handbook chapter states plainly that phase locking does not occur above about 5 kHz. Src: MOORE-HB.
- **NE-005** [C] Cortical processing is described as a dual stream: "what" (ventral) and "where" (dorsal).
- **NE-006** [B] Event-related potentials: wave V of the auditory brainstem response 6.0–7.4 ms after the stimulus (80 down to 30 dB nHL, one control group; the stimulus is not stated on the page read); N1 at ≈ 108 ms on average in a systematic review (about 2400 controls; 124 ms at 6–20 years, 99–107 ms in adults); mismatch negativity 100–250 ms after the change, 200–300 ms for barely discriminable changes (review). Src: PERCEPTION-CATALOGUE (`abr_wave_v_latency`, `n1_latency`, `deviance_registration_latency_mmn`). [C] Waves I–V all lie within 10 ms; later components: P300, N400.
- **NE-007** [L] Bellier et al. 2023 (PLoS Biology, intracranial EEG, 29 patients): a song could be reconstructed from cortical activity; superior temporal gyrus (STG) carried most information, right-hemisphere dominant, with a rhythm-sensitive subregion.
- **NE-008** [L] Cortical tracking of the speech envelope in the delta/theta range is a strong finding. [X] Interpreting it as entrainment of an intrinsic oscillator is contested.
- **NE-009** [L] Dopamine has a causal role in music-evoked pleasure (Ferreri et al. 2019, n=27, pharmacological manipulation).
- **NE-010** [B] Figures of the body and of physiology that bear on audio, one row per figure and condition: `data/perception_catalogue.csv`, group `body` (122 rows, 54 quantities). Headline figures as read: brainstem responses to low frequency bands come later than to high ones, 4.6 ms at 0.7 kHz, 2.9 ms at 1.4 kHz, 1.9 ms at 2.8 kHz and 1.2 ms at 5.7 kHz (derived-band latencies at 60 dB nHL after subtraction of 4.1 ms for the path from wave I to wave V, of the earphone delay and of 1.0 ms for synapse and earphone; before that last step 5.6, 3.9, 2.9 and 2.2 ms; the authors warn that this is not a direct measure of travel time in the cochlea), i.e. ≈ 3 ms across that range; wave V, N1 and mismatch response: NE-006; simple reaction time to sound ≈ 140–160 ms against 180–200 ms to light (literature values), shorter by ≈ 0.7 ms per dB of level for a 1 kHz tone; acoustic reflex: HM-182; loudness discomfort ≈ 101–104 dB HL for 55 normal-hearing listeners and 109–128 dB SPL in two data sets of mostly hearing-impaired listeners, pain 115–140 dB SPL; the highest frequency heard in audiometry falls from 16 kHz at 21–30 years to 11.5 kHz at 51–70 years (limited by the audiometer's maximum level); threshold shift after music: HH-020, with time constants of hours for growth and recovery (second-hand); the voice rises with background noise by ≈ 0.65 dB per dB above ≈ 43 dB(A) in one study and by 0.2 dB per dB in another (Lombard effect); speaking pitch: IN-081; vertical vibration of a seat is felt from ≈ 0.014 m/s² (rms) at 2 Hz to 0.065 m/s² at 315 Hz (medians of 12 men; table read through a summarising tool). Whether musical tempo drives the heart rate is not supported: the studies read are small and disagree. Src: PERCEPTION-CATALOGUE. DSP: none of these figures defines a safe exposure (README, rules of use); "time-aligned" at the ear does not mean simultaneous in the nerve: low frequencies lag by a few milliseconds.

## Brain rhythms ("brainwaves")

- **NE-020** [C] Conventional bands: delta 0.5–4 Hz, theta 4–8 Hz, alpha 8–12 Hz, beta 13–30 Hz, gamma 30–100+ Hz. Functional roles are mostly correlational.
- **NE-021** [C] Well-established examples: posterior alpha with eyes closed; sleep spindles 11–16 Hz; beta desynchronisation with movement.
- **NE-022** [X] Binaural beats: a 2019 meta-analysis (22 studies) reported a pooled effect of g=0.45 on cognition/anxiety/pain; evidence weak and contested. Popular claims that a given beat frequency "induces" a given brain state are unestablished. DSP: a binaural-beat feature may be built as a sound-design effect; do not write efficacy claims into manuals or marketing.
- **NE-023** [X] 40 Hz sensory stimulation: Soula et al. 2023 did not replicate the mouse amyloid effect (contested); a 2025 MIT human extension was open-label with n=5 (weak).
- **NE-024** [L] ACHIEVE trial (Lancet 2023, n=977): hearing aids showed no effect on the primary cognitive outcome; 48% less decline was seen only in a 238-person high-risk subgroup.
- **NE-025** [X] "Hidden hearing loss" (cochlear synaptopathy): strong in animals, contested in humans.

## Crossmodal perception

- **CM-001** [B] Lip-sync, Recommendation ITU-R BT.1359-1 (1998), read by a research agent on 2026-12-23: sound that leads the picture is detected from about +45 ms and sound that lags from about −125 ms (mean thresholds of detectability; television pictures of a newsreader, expert and non-expert assessors); the thresholds of acceptability are +90 ms and −185 ms. Src: PERCEPTION-CATALOGUE (`av_detectability_sound_early` and the three quantities next to it).
- **CM-002** [L] EBU R37: per-stage tolerance +5 ms / −15 ms. ATSC IS-191: +15 ms / −45 ms.
- **CM-003** [L] Dixon & Spitz: for speech, asynchrony was noticed at about 131 ms (audio early) / 258 ms (audio late).
- **CM-004** [L] Sound-induced flash illusion (Shams et al. 2000, n=8): two beeps 57 ms apart make one flash look like two; the effect fades from ~70 ms separation; integration window ~100 ms.
- **CM-005** [L] Synaesthesia prevalence ~4.4% in a tested sample (Simner et al. 2006, derived). A 19% figure comes from unverified screening and must not be quoted.
- **CM-006** [L] "Sonic seasoning" (sound changing taste ratings): concept confirmed; no effect sizes were recorded.
- **CM-007** [C] McGurk effect: auditory /ba/ with visual /ga/ is heard as /da/.
- **CM-008** [C] Ventriloquism and cue combination follow Bayesian weighting; maximum-likelihood weights are proportional to inverse variance (Ernst & Banks 2002).
- **CM-009** [C] Bouba/kiki sound-shape mapping: ~95% agreement.
- **CM-010** [C] Sound travels ~3 ms per metre in air (see DP-AIR-001 for c(T)).
- **CM-011** [C] Unverified, no data recorded: sensory substitution, crossmodal plasticity, VR audio, music therapy.

## Tactile and audio-haptic (see also 05-body-conduction-ultrasound-tissue.md)

Vibrotactile thresholds, mechanoreceptor channels and audio-haptic simultaneity are filed as BC-060 ff. so that
all body-related conduction is in one file.
