#!/usr/bin/env python3
"""Own computational experiment: signals with the same LUFS, how far apart are they in loudness after the Zwicker model?

    python3 tools/experiment_loudness.py [output folder, default: data]

Needs numpy, scipy and two published libraries that are not part of this repository: mosqito 1.2.1 (loudness after ISO 532-1, Zwicker
method for stationary sounds) and pyloudnorm 0.2.0 (second measurement of LUFS). It is not run by the automatic checks.
Background: HM-080, HM-081, HM-086, HM-060, HM-052.

What is computed. Seventeen test signals of 20 s (mono, 48 kHz) are scaled to the same programme loudness of -23.0 LUFS after
ITU-R BS.1770 (own measurement below). LUFS says nothing about the playback level, so the playback gain is fixed by an anchor: the
pink noise of the set is reproduced at 60, 73 or 83 dB SPL (unweighted, rms), and every other signal with the same gain. The table
gives for every signal and anchor the sound pressure level, the A-weighted level, and loudness and loudness level after the model.

What the table is NOT. It is not a listening test. It compares one level measure with one model of hearing, for steady sounds
of one spectrum each, in a free field with sound from the front. Music and speech change with time and are not covered. The model has limits of its own:
  - it works on the 28 third-octave bands from 25 Hz to 12.5 kHz (edges about 22.4 Hz and 14.1 kHz); power outside is not counted,
    although LUFS counts it (column `note`);
  - in the bands up to 250 Hz it corrects the levels with a table that changes in steps of level and frequency, and all bands up to 80 Hz share one
    critical band; rows with most of their power there are marked, and the sine of 50 Hz is the farthest of them;
  - it follows the equal-loudness contours of ISO 226:1987, not those of 2003 or 2023 (stated in the documentation of the library).

Signals. All noises are made in the frequency domain (Gaussian spectrum with a fixed seed, 20 Hz to 20 kHz, 0.05 Hz per line, no power
outside). Every test signal is faded in and out over 0.25 s (raised cosine): a noise band or a low tone that starts abruptly begins with
a click, whose wide spectrum adds up to about 2 phon to the narrow low-frequency signals in this model. Pink: power density proportional to 1/f; bass-heavy: 1/f^2, which is pink noise with a
further -3 dB per octave; high-pass and low-pass: magnitude of a digital Butterworth filter of 4th order; bright: white noise
through such a high-pass at 500 Hz; third-octave noise: flat density between f / 10^0.05 and f * 10^0.05.

LUFS (own measurement, HM-080): K weighting with the coefficients of tools/ppk.py at 48 kHz; mean square in blocks of 400 ms with 75 %
overlap; blocks above -70 LKFS kept; of these, blocks above their own mean loudness less 10 LU kept; -0.691 + 10 log10 of the mean.
An incomplete block at the end is left out. All channel weights are 1.0.

Columns of the table:
    signal, anchor_db_spl, lufs
    spl_db, spl_dba           level in dB SPL and in dB(A); A weighting of tools/ppk.py applied to the power spectrum
    loudness_sone, loudness_level_phon     Zwicker model, stationary, free field
    phon_minus_pink           loudness level minus that of the pink noise at the same anchor (same LUFS). Positive: the model finds the
                              signal louder than pink noise, so LUFS under-reads it; negative: LUFS over-reads it
    sone_ratio_to_pink        the same as a ratio of loudness
    gain_to_match_pink_db     change of level in dB (= LU) that gives the signal the loudness of the pink noise in the model. Phons
                              and decibels differ at low frequencies, so this is the error of LUFS in its own unit: LUFS over-reads the
                              signal by this amount, compared with pink noise.
                              Empty: the match needs a band level above the range that the library evaluates correctly
    phon_change_over_1_db     loudness level at +0.5 dB minus loudness level at -0.5 dB around the level of the row. About 1 for most
                              sounds, more at low frequencies; a much larger value means that the row sits on a step of the model
                              and that its loudness level is uncertain by about that amount
    note                      limits of the model that bear on the row

Controls (the script stops if one is not met):
  1. a stereo sine of 1 kHz at -23 dBFS peak per channel, 20 s, reads -23.0 +- 0.1 LUFS (HM-084);
  2. a sine of 997 Hz at 0 dBFS in one channel reads -3.01 +- 0.02 LKFS;
  3. pyloudnorm agrees within 0.1 LU for every test signal, with its default filter and with the filter that its own README calls fully compliant;
  4. a sine of 1 kHz at 40 dB SPL has 1 sone and 40 phon within 5 % or 0.1 sone, and at 60 dB SPL the 4.019 sone that the test file of
     the library quotes from the standard, within the same limits (the tolerance used in that test file for compliance);
  5. a sine of 1 kHz has the same level in dB(A) and dB SPL (0.01 dB);
  6. the band levels are calculated once per signal and shifted by the playback gain; this gives the same sone as the public function
     of the library called with the scaled signal (three signals, 0.1 %);
  7. a second set of random numbers changes no loudness level by more than 0.5 phon.
"""
import csv
import os
import sys
import warnings

import numpy as np
from scipy.signal import butter, lfilter, sosfreqz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppk                                                                          # noqa: E402

import pyloudnorm                                                                   # noqa: E402
from mosqito.sound_level_meter import noct_spectrum                                 # noqa: E402
from mosqito.sq_metrics import loudness_zwst                                        # noqa: E402
from mosqito.sq_metrics.loudness.loudness_zwst._calc_slopes import _calc_slopes     # noqa: E402
from mosqito.sq_metrics.loudness.loudness_zwst._main_loudness import _main_loudness # noqa: E402
from mosqito.sq_metrics.loudness.utils.sone_to_phon import sone_to_phon             # noqa: E402

FS = 48000
N = 20 * FS
TARGET = -23.0
ANCHORS = (60, 73, 83)
P0 = 2e-5
FREQ = np.fft.rfftfreq(N, 1.0 / FS)
IN_BAND = (FREQ >= 20.0) & (FREQ <= 20000.0)
BLOCK, HOP = FS * 4 // 10, FS // 10
SEEDS = (532, 1770)
RAMP = 0.5 - 0.5 * np.cos(np.pi * (np.arange(FS // 4) + 0.5) / (FS // 4))
FADE = np.concatenate([RAMP, np.ones(N - 2 * len(RAMP)), RAMP[::-1]])               # fade-in and fade-out of 0.25 s for every test signal
# Highest level up to which the library corrects the bands from 25 to 250 Hz as its own table says: 100 dB less the correction of the
# seventh of eight level ranges. Above it, version 1.2.1 applies no correction (the eighth range is never reached) and the loudness jumps.
LOW_BAND_LIMIT = np.array([118, 112, 109, 106, 102, 100, 103, 101, 100, 101, 100], dtype=float)


# ---------------------------------------------------------------- signals

def density(exponent):
    """Amplitude of the spectrum for a power density proportional to 1 / f^exponent."""
    out = np.zeros_like(FREQ)
    out[IN_BAND] = FREQ[IN_BAND] ** (-exponent / 2.0)
    return out


def butterworth(kind, cutoff):
    return np.abs(sosfreqz(butter(4, cutoff, kind, fs=FS, output="sos"), worN=FREQ, fs=FS)[1])


def third_octave(f):
    return np.where((FREQ >= f / 10.0 ** 0.05) & (FREQ <= f * 10.0 ** 0.05), 1.0, 0.0)


def noise(shape, rng):
    line = rng.standard_normal(len(FREQ)) + 1j * rng.standard_normal(len(FREQ))
    x = np.fft.irfft(line * shape, n=N)
    return x / np.sqrt(np.mean(x * x))


def sine(f, amplitude=1.0):
    return amplitude * np.sin(2.0 * np.pi * f * np.arange(N) / FS)


def shapes():
    pink = density(1.0)
    out = [("pink noise", pink), ("white noise", density(0.0)),
           ("pink noise, low-pass 200 Hz", pink * butterworth("lowpass", 200)), ("pink noise, low-pass 1 kHz", pink * butterworth("lowpass", 1000)),
           ("pink noise, high-pass 1 kHz", pink * butterworth("highpass", 1000)), ("pink noise, high-pass 4 kHz", pink * butterworth("highpass", 4000)),
           ("bass-heavy noise (pink with a further -3 dB per octave)", density(2.0)),
           ("bright noise (white, high-pass 500 Hz)", density(0.0) * butterworth("highpass", 500))]
    out += [(f"third-octave noise {name}", third_octave(f)) for name, f in (("63 Hz", 63), ("250 Hz", 250), ("1 kHz", 1000), ("4 kHz", 4000), ("10 kHz", 10000))]
    return out


def make_signals(seed):
    rng = np.random.default_rng(seed)
    out = {name: noise(shape, rng) * FADE for name, shape in shapes()}
    if seed == SEEDS[0]:
        out.update({f"sine {f} Hz": sine(f) * FADE for f in (50, 100, 1000, 3150)})
    return out


# ---------------------------------------------------------------- levels and loudness

def lufs(x):
    """Integrated loudness after BS.1770 (HM-080). x: samples, or samples x channels; every channel has the weight 1.0."""
    y = x.reshape(len(x), -1)
    for b, a in ppk.k_weighting_coeffs(FS):
        y = lfilter(b, a, y, axis=0)
    total = np.concatenate([[0.0], np.cumsum(np.sum(y * y, axis=1))])
    start = np.arange(0, len(x) - BLOCK + 1, HOP)
    power = (total[start + BLOCK] - total[start]) / BLOCK
    power = power[power > 10.0 ** ((-70.0 + 0.691) / 10.0)]
    power = power[power > 0.1 * power.mean()]                                       # 10 LU below the loudness of the blocks kept so far
    return -0.691 + 10.0 * np.log10(power.mean())


def level(x):
    return 10.0 * np.log10(np.mean(x * x))


A_POWER = np.zeros_like(FREQ)
A_POWER[1:] = [10.0 ** (ppk.a_weighting_db(f) / 10.0) for f in FREQ[1:]]


def spectrum_power(x):
    return np.abs(np.fft.rfft(x)) ** 2


def a_correction(power):
    """dB(A) minus dB SPL."""
    return 10.0 * np.log10(np.sum(power * A_POWER) / np.sum(power))


def band_levels(x):
    """Third-octave levels in dB re 1 (28 bands, 25 Hz to 12.5 kHz) with the filters of the library."""
    return 20.0 * np.log10(noct_spectrum(x, FS, fmin=24, fmax=12600)[0])


def sone(bands_spl):
    """Zwicker loudness from third-octave levels in dB SPL: 28 bands, or 28 bands x cases."""
    assert np.all(np.asarray(bands_spl)[:11].T <= LOW_BAND_LIMIT), "a low band is above the range that the library evaluates correctly"
    return _calc_slopes(_main_loudness(np.array(bands_spl), "free"))[0]


def matching_gain(bands_spl, wanted):
    """Change of level that gives the loudness `wanted`; the model is evaluated every 0.05 dB and interpolated. None: out of range."""
    top = min(40.0, np.min(LOW_BAND_LIMIT - bands_spl[:11]) - 0.05)
    gain = np.arange(-40.0, top, 0.05)
    curve = sone(bands_spl[:, None] + gain[None, :])
    if curve[-1] <= wanted:
        return None
    assert curve[0] < wanted, ("no matching gain in the range", curve[0], wanted)
    k = np.nonzero(curve >= wanted)[0][0]
    last = np.nonzero(curve < wanted)[0][-1]                                        # the calculated loudness can fall by a hair where the level rises
    assert last - k < 2, ("the matching gain is not unique", gain[k], gain[last])
    return gain[k - 1] + 0.05 * (wanted - curve[k - 1]) / (curve[k] - curve[k - 1])


def note(power):
    share = lambda keep: np.sum(power[keep]) / np.sum(power)
    outside = share((FREQ < 22.4) | (FREQ > 14125.0))
    lowest, low = share(FREQ < 90.0), share(FREQ < 282.0)
    out = []
    if outside > 0.01:
        out.append(f"{100.0 * outside:.0f} % of the power lies outside the bands of the model")
    if lowest > 0.5:
        out.append("most of the power lies below 90 Hz, in the lowest critical band of the model; levels corrected in steps")
    elif low > 0.5:
        out.append("most of the power lies below 280 Hz, where the model corrects levels in steps")
    return "; ".join(out)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    warnings.simplefilter("error")                                                  # a warning of the model must not pass unseen

    # controls 1, 2, 4, 5
    x = sine(1000, 10.0 ** (-23.0 / 20.0))
    stereo, single = lufs(np.stack([x, x], axis=1)), lufs(sine(997))
    print(f"control 1: stereo sine 1 kHz at -23 dBFS peak per channel: {stereo:.3f} LUFS (wanted -23.0 +- 0.1)")
    assert abs(stereo + 23.0) <= 0.1, "control 1"
    print(f"control 2: sine 997 Hz at 0 dBFS in one channel: {single:.3f} LKFS (wanted -3.01 +- 0.02)")
    assert abs(single + 3.01) <= 0.02, "control 2"
    tone = sine(1000, np.sqrt(2.0) * P0)                                            # 0 dB SPL
    for spl, want in ((40, 1.0), (60, 4.019)):
        got = float(loudness_zwst(tone * 10.0 ** (spl / 20.0), FS, field_type="free")[0])
        print(f"control 4: sine 1 kHz at {spl} dB SPL: {got:.3f} sone (wanted {want}), {sone_to_phon(got):.2f} phon")
        assert abs(got - want) <= max(0.05 * want, 0.1), ("control 4", spl, got)
    difference = a_correction(spectrum_power(tone))
    print(f"control 5: sine 1 kHz, dB(A) minus dB SPL: {difference:.4f} dB")
    assert abs(difference) < 0.01, "control 5"

    # test signals at -23.0 LUFS
    meters = {"default filter": pyloudnorm.Meter(FS), "filter 'DeMan'": pyloudnorm.Meter(FS, filter_class="DeMan")}
    worst = dict.fromkeys(meters, (0.0, ""))
    data = {}
    for seed in SEEDS:
        for name, x in make_signals(seed).items():
            for _ in range(2):                                                      # the second pass only removes rounding errors
                x = x * 10.0 ** ((TARGET - lufs(x)) / 20.0)
            reading = lufs(x)
            assert abs(reading - TARGET) < 1e-6, (name, reading)
            power = spectrum_power(x)
            data[seed, name] = dict(lufs=reading, level=level(x), a=a_correction(power), bands=band_levels(x), note=note(power))
            if seed == SEEDS[0]:
                for key, meter in meters.items():
                    d = meter.integrated_loudness(x) - reading
                    worst[key] = max(worst[key], (abs(d), name))
                if name in ("pink noise", "sine 50 Hz", "third-octave noise 4 kHz"):
                    data[seed, name]["signal"] = x
    for key, (d, name) in worst.items():
        print(f"control 3: pyloudnorm, {key}: largest difference {d:.4f} LU ({name})")
        assert d <= 0.1, "control 3"

    def evaluate(seed, name, anchor):
        d = data[seed, name]
        gain = anchor - data[seed, "pink noise"]["level"]                           # dB SPL of a signal of 0 dB re 1
        bands = d["bands"] + gain
        value = float(sone(bands))
        return gain, bands, value, sone_to_phon(value)

    rows, summary = [], {}
    names = [name for seed, name in data if seed == SEEDS[0]]
    seed_change = (0.0, "")
    for anchor in ANCHORS:
        pink_sone, pink_phon = evaluate(SEEDS[0], "pink noise", anchor)[2:]
        for name in names:
            d = data[SEEDS[0], name]
            gain, bands, value, phon = evaluate(SEEDS[0], name, anchor)
            if "signal" in d and anchor == 73:
                public = float(loudness_zwst(d["signal"] * P0 * 10.0 ** (gain / 20.0), FS, field_type="free")[0])
                print(f"control 6: {name} at the anchor of 73 dB: {value} sone from shifted band levels, {public} sone from the public function")
                assert abs(value / public - 1.0) < 1e-3, "control 6"
            if (SEEDS[1], name) in data:
                seed_change = max(seed_change, (abs(evaluate(SEEDS[1], name, anchor)[3] - phon), f"{name}, anchor {anchor} dB"))
            match = 0.0 if name == "pink noise" else matching_gain(bands, pink_sone)
            slope = sone_to_phon(float(sone(bands + 0.5))) - sone_to_phon(float(sone(bands - 0.5)))
            spl, dba = d["level"] + gain, d["level"] + gain + d["a"]
            summary[anchor, name] = (spl, dba, value, phon, phon - pink_phon, match)
            rows.append([name, anchor, f"{d['lufs']:.1f}", f"{spl:.1f}", f"{dba:.1f}", f"{value:.2f}", f"{phon:.1f}", f"{phon - pink_phon:.1f}",
                         f"{value / pink_sone:.2f}", "" if match is None else f"{match:.1f}", f"{slope:.1f}", d["note"]])
    print(f"control 7: another set of random numbers changes the loudness level by at most {seed_change[0]:.2f} phon ({seed_change[1]})")
    assert seed_change[0] < 0.5, "control 7"
    for row in rows:
        row[:] = ["0.0" if v == "-0.0" else v for v in row]

    path = os.path.join(out, "loudness_equal_lufs.csv")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["signal", "anchor_db_spl", "lufs", "spl_db", "spl_dba", "loudness_sone", "loudness_level_phon", "phon_minus_pink",
                         "sone_ratio_to_pink", "gain_to_match_pink_db", "phon_change_over_1_db", "note"])
        writer.writerows(rows)
    print(f"{len(rows)} rows written to {path}\n")

    for label, group in (("all signals", names), ("without the rows that carry a note", [n for n in names if not data[SEEDS[0], n]["note"]]),
                         ("noises of more than a third octave", [n for n in names if "third" not in n and "sine" not in n])):
        for anchor in ANCHORS:
            spread = lambda k: [pick((summary[anchor, n][k], n) for n in group if summary[anchor, n][k] is not None) for pick in (min, max)]
            text = []
            for k, unit in ((3, "phon"), (1, "dB(A)"), (0, "dB SPL"), (5, "dB gain to match")):
                (low, low_name), (high, high_name) = spread(k)
                text.append(f"{high - low:.1f} {unit} ({low:.1f} {low_name} ... {high:.1f} {high_name})")
            print(f"{label}, anchor {anchor} dB: " + "; ".join(text))


if __name__ == "__main__":
    main()
