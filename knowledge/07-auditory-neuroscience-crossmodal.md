# 07 — Auditory neuroscience and crossmodal perception

Last research run: 2026-10-30 (legacy digest, migrated 2026-12-22 without new research).
Grades here are therefore **L** (read in an unrecorded source on 2026-10-30), **C** (textbook background) or **X** (contested).
Nothing in this file is grade A/B, except one clause added to NE-004 in run 2 of 2026-12-22. Re-verify before a number enters a SPEC. Plugin relevance is low; this file mainly
protects us from building features on popular neuro-claims.

## Auditory pathway

- **NE-001** [C] Ascending pathway: cochlea → auditory nerve (~30k fibres) → cochlear nucleus → superior olive → lateral lemniscus → inferior colliculus (IC) → medial geniculate nucleus (MGN) → primary auditory cortex (A1). Tonotopy is kept at every stage.
- **NE-002** [C] Superior olive: medial superior olive (MSO) codes ITD, lateral superior olive (LSO) codes ILD. See SP-001 ff. for the psychophysics.
- **NE-003** [C] Hair cells: inner hair cells (IHC) ~3,500, outer hair cells (OHC) ~12,000 per cochlea; OHCs provide 40–60 dB of active, level-dependent gain (the cochlear amplifier; source of compression, see HM-180).
- **NE-004** [C] Neural phase locking is robust up to ~4–5 kHz in animals. [X] The upper limit in humans is contested. DSP: fine-structure (waveform) ITD and pitch cues lose weight above ~1.5–4 kHz; envelope cues take over. [B] One handbook chapter states plainly that phase locking does not occur above about 5 kHz. Src: MOORE-HB.
- **NE-005** [C] Cortical processing is described as a dual stream: "what" (ventral) and "where" (dorsal).
- **NE-006** [C] Event-related potentials: auditory brainstem response (ABR) waves I–V within <10 ms; N1 at ~100 ms; mismatch negativity (MMN) 100–250 ms; P300; N400.
- **NE-007** [L] Bellier et al. 2023 (PLoS Biology, intracranial EEG, 29 patients): a song could be reconstructed from cortical activity; superior temporal gyrus (STG) carried most information, right-hemisphere dominant, with a rhythm-sensitive subregion.
- **NE-008** [L] Cortical tracking of the speech envelope in the delta/theta range is a strong finding. [X] Interpreting it as entrainment of an intrinsic oscillator is contested.
- **NE-009** [L] Dopamine has a causal role in music-evoked pleasure (Ferreri et al. 2019, n=27, pharmacological manipulation).

## Brain rhythms ("brainwaves")

- **NE-020** [C] Conventional bands: delta 0.5–4 Hz, theta 4–8 Hz, alpha 8–12 Hz, beta 13–30 Hz, gamma 30–100+ Hz. Functional roles are mostly correlational.
- **NE-021** [C] Well-established examples: posterior alpha with eyes closed; sleep spindles 11–16 Hz; beta desynchronisation with movement.
- **NE-022** [X] Binaural beats: a 2019 meta-analysis (22 studies) reported a pooled effect of g=0.45 on cognition/anxiety/pain; evidence weak and contested. Popular claims that a given beat frequency "induces" a given brain state are unestablished. DSP: a binaural-beat feature may be built as a sound-design effect; do not write efficacy claims into manuals or marketing.
- **NE-023** [X] 40 Hz sensory stimulation: Soula et al. 2023 did not replicate the mouse amyloid effect (contested); a 2025 MIT human extension was open-label with n=5 (weak).
- **NE-024** [L] ACHIEVE trial (Lancet 2023, n=977): hearing aids showed no effect on the primary cognitive outcome; 48% less decline was seen only in a 238-person high-risk subgroup.
- **NE-025** [X] "Hidden hearing loss" (cochlear synaptopathy): strong in animals, contested in humans.

## Crossmodal perception

- **CM-001** [L] Lip-sync, ITU-R BT.1359-1 (read via a vendor page on 2026-10-30; verify against the Recommendation): detectability thresholds about +45 ms (audio early) to −125 ms (audio late); acceptability +90 ms / −185 ms.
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
