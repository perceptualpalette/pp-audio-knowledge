#!/usr/bin/env python3
"""Own computational experiment behind AU-010: how much aliasing a memoryless saturation curve leaves in the audible band
at 1x, 2x, 4x and 8x oversampling, when the resampling filters are ideal.

    python3 tools/experiment_aliasing.py [output folder, default: data]

Needs numpy. It is not run by the automatic checks (the stored table is pinned by its hash in tools/verify.py and is rebuilt
and compared there when the environment variable PPK_RUN_EXPERIMENTS is set).

What is computed. A sine of frequency f0 is driven into a curve y = g(drive * x) at the rate R = L * fs (fs = base rate of the
host, L = oversampling factor). The harmonics of the distorted tone lie at k * f0; those above R / 2 fold back to other
frequencies ("aliases"). The result is then brought back to fs by an ideal low-pass at fs / 2. The table gives the power of
the aliases that remain at or below 20 kHz, relative to the fundamental at the output (dBc):

    alias_dbc            all aliases from 20 Hz to 20 kHz
    alias_below_f0_dbc   only the aliases below the fundamental (nothing of the tone itself lies there, so they are the least masked)
    strongest_alias_dbc  the strongest single alias and its frequency
    harmonics_dbc        the components at multiples of f0 up to 20 kHz, for comparison

An alias that falls exactly on a multiple of f0 is not counted as an alias but in harmonics_dbc: it is harmonically related to
the tone. This happens in 7 of the 640 rows, all with f0 = 7040 Hz at 48 kHz and 1x, where the curve itself makes no harmonic below
20 kHz and the column shows such an alias (-63 dBc at most); everywhere else harmonics_dbc is the same for every L.
Levels below -200 dBc are written as -200.0 (numerical floor: nothing found).

"Ideal filters" means: the up-sampler adds no images and the down-sampler removes everything above fs / 2. Real resampling
filters leak, so real aliasing is never lower than these figures: the table is the floor that a given factor can reach.

Method and its control. The primary method is a direct simulation: one second of the driven sine at the rate R (all
frequencies are whole numbers of hertz, so every component falls exactly on one bin of the spectrum and there is no leakage).
The control is independent of the simulation: the Fourier series of one period of the distorted tone is computed on a fine
grid (about half a million harmonics) and each harmonic is folded by arithmetic. Both must agree within 0.05 dB for every row (above -150 dBc), otherwise the
script stops. Two further controls with known answers are checked: the harmonics of a square wave are 4 / (pi * k), and for
a small amplitude A the third harmonic of tanh is A * A / 12 below the fundamental.
"""
import csv
import os
import sys

import numpy as np

BASE_RATES = (44100, 48000)
FUNDAMENTALS = (110, 440, 1760, 4186, 7040)          # whole numbers of hertz: A2, A4, A6, the top key of the piano (rounded), A8
FACTORS = (1, 2, 4, 8)
DRIVES_DB = (0, 6, 12, 24)                           # peak of the sine relative to the level at which the hard clipper starts to clip
TOP = 20000                                          # upper edge of the band that is counted, Hz
FLOOR = -200.0


def hard(u):
    return np.clip(u, -1.0, 1.0)


def soft_tanh(u):
    return np.tanh(u)


def cubic(u):
    """The classic cubic soft clipper: 1.5 u - 0.5 u^3 up to |u| = 1, flat beyond."""
    c = np.clip(u, -1.0, 1.0)
    return 1.5 * c - 0.5 * c ** 3


def asymmetric(u):
    """tanh with an offset of 0.5 at its input (the offset at the output is removed): produces even harmonics as well."""
    return np.tanh(u + 0.5) - np.tanh(0.5)


CURVES = (("hard clip", hard), ("tanh", soft_tanh), ("cubic soft clip", cubic), ("tanh with offset 0.5", asymmetric))


def dbc(power, reference):
    if power <= 0.0 or reference <= 0.0:
        return FLOOR
    return max(FLOOR, 10.0 * np.log10(power / reference))


def simulate(curve, gain, f0, fs, factor):
    """Direct simulation. Returns {frequency in Hz: power} for 1 Hz bins up to fs / 2, after the ideal decimation."""
    rate = fs * factor
    n = np.arange(rate)
    y = curve(gain * np.sin(2.0 * np.pi * f0 * n / rate))
    spectrum = np.fft.rfft(y) / rate
    power = 2.0 * np.abs(spectrum) ** 2                 # power of the component at each whole hertz (bin 0 is the offset, unused)
    return power[: fs // 2 + 1]


SERIES = {}


def fourier_series(name, curve, gain, points=1 << 20):
    """Complex amplitudes of the harmonics of one period of the distorted tone (index k = harmonic number), computed once per curve and drive."""
    if (name, gain) not in SERIES:
        theta = 2.0 * np.pi * np.arange(points) / points
        SERIES[(name, gain)] = np.fft.rfft(curve(gain * np.sin(theta)))[: points // 2] / points
    return SERIES[(name, gain)]


def fold(coeff, f0, fs, factor):
    """Control: every harmonic of the Fourier series folded by arithmetic at the rate fs * factor (half a million harmonics)."""
    rate = fs * factor
    k = np.arange(1, len(coeff), dtype=np.int64)
    nu = (k * f0) % rate
    mirrored = 2 * nu > rate
    f = np.where(mirrored, rate - nu, nu)
    c = np.where(mirrored, np.conj(coeff[1:]), coeff[1:])
    keep = (f > 0) & (f <= fs // 2)                      # what the ideal decimation lets through
    re, im = np.zeros(fs // 2 + 1), np.zeros(fs // 2 + 1)
    np.add.at(re, f[keep], c[keep].real)                 # harmonics that fold onto the same frequency add with their phases
    np.add.at(im, f[keep], c[keep].imag)
    return 2.0 * (re ** 2 + im ** 2)


def measures(power, f0):
    """alias sum, alias sum below f0, strongest alias (level, frequency), harmonic sum: all relative to the fundamental."""
    ref = power[f0]
    freq = np.arange(len(power))
    in_band = (freq >= 20) & (freq <= TOP)
    harmonic = (freq % f0 == 0) & (freq > 0)
    alias = in_band & ~harmonic
    a = power[alias]
    below = power[alias & (freq < f0)]
    strongest = int(freq[alias][np.argmax(a)]) if a.size else 0
    wanted = power[in_band & harmonic & (freq > f0)]
    return (dbc(a.sum(), ref), dbc(below.sum(), ref), dbc(a.max() if a.size else 0.0, ref), strongest, dbc(wanted.sum(), ref))


def controls():
    """Two known answers; the script stops if they are not met."""
    points = 1 << 16
    theta = 2.0 * np.pi * np.arange(points) / points
    square = np.abs(np.fft.rfft(np.sign(np.sin(theta + np.pi / points)))) * 2.0 / points
    for k in (1, 3, 5, 7):
        assert abs(square[k] - 4.0 / (np.pi * k)) < 1e-4 * (4.0 / (np.pi * k)), ("square wave", k, square[k])
    amplitude = 0.01
    small = np.abs(np.fft.rfft(np.tanh(amplitude * np.sin(theta)))) * 2.0 / points
    assert abs(small[3] / small[1] - amplitude ** 2 / 12.0) < 1e-3 * amplitude ** 2 / 12.0, ("tanh, third harmonic", small[3] / small[1])


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    controls()
    rows, worst = [], 0.0
    for fs in BASE_RATES:
        for name, curve in CURVES:
            for drive_db in DRIVES_DB:
                gain = 10.0 ** (drive_db / 20.0)
                for f0 in FUNDAMENTALS:
                    for factor in FACTORS:
                        got = measures(simulate(curve, gain, f0, fs, factor), f0)
                        want = measures(fold(fourier_series(name, curve, gain), f0, fs, factor), f0)
                        for g, w in zip((got[0], got[1], got[2], got[4]), (want[0], want[1], want[2], want[4])):
                            if max(g, w) > -150.0:
                                worst = max(worst, abs(g - w))
                        assert got[3] == want[3] or max(got[2], want[2]) < -150.0, ("strongest alias differs", fs, name, drive_db, f0, factor)
                        rows.append([fs, name, drive_db, f0, factor, f"{got[0]:.1f}", f"{got[1]:.1f}", f"{got[2]:.1f}",
                                     got[3] if got[2] > FLOOR else "", f"{got[4]:.1f}"])
    assert worst < 0.05, f"simulation and folded Fourier series differ by {worst:.3f} dB"
    path = os.path.join(out, "aliasing_by_oversampling.csv")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["base_rate_hz", "curve", "drive_db", "f0_hz", "oversampling", "alias_dbc", "alias_below_f0_dbc", "strongest_alias_dbc",
                    "strongest_alias_hz", "harmonics_dbc"])
        w.writerows(rows)
    print(f"{len(rows)} rows written to {path}; simulation against folded Fourier series: largest difference {worst:.4f} dB")


if __name__ == "__main__":
    main()
