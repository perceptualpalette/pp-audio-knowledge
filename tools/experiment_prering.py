#!/usr/bin/env python3
"""Own computational experiment behind AU-066: how early and how loud a linear-phase filter answers before a tone begins.

    python3 tools/experiment_prering.py [output folder, default: data]

Needs numpy. It is not run by the automatic checks (the stored table is pinned by its hash in tools/verify.py and is rebuilt
and compared there when the environment variable PPK_RUN_EXPERIMENTS is set).

What is computed. A linear-phase (zero-phase) filter has the magnitude response of a familiar filter and no phase shift; its
impulse response is symmetric, so part of its answer comes BEFORE the event that causes it. The test signal is a sine that is
switched on at time zero (at a zero crossing) and then stays on. Its frequency is the characteristic frequency of the filter:
the cut-off of a high-pass or low-pass (where a Butterworth response is 3 dB down), the centre of a bell, the middle of the
transition band of a steep low-pass. Everything scales with that frequency, so time is counted in PERIODS of it: one period
is 33 ms at 30 Hz, 10 ms at 100 Hz, 1 ms at 1 kHz and 0.05 ms at 20 kHz.

Columns of the table (levels in dB relative to the level that the tone has at the output of the filter once it is steady):

    steady_state_db               gain of the filter at the test frequency
    pre_db_at_<n>_periods         the largest excursion of the output at any time earlier than n periods before the tone begins
    lead_periods_at_<m>_db        how many periods before the tone begins the output first exceeds -m dB (0 = it never does)

Filters. Magnitudes of the analogue prototypes, used with zero phase:
    Butterworth high-pass and low-pass of order 2, 4 and 8 (12, 24 and 48 dB per octave);
    low-pass with a raised-cosine transition band of 5, 10, 20 and 50 % of the cut-off frequency (the kind of response a long
    FIR low-pass has, for example an oversampling filter);
    bell (peaking equaliser) with the transfer function (s^2 + s A/Q + 1) / (s^2 + s/(A Q) + 1), A = 10^(gain/40), for Q of 1, 2,
    4 and 8 and gains of +6, +12 and -12 dB.
A minimum-phase filter with the same magnitude has no output before the tone begins; it delays instead (AU-043).

Method and its controls. The signal is filtered in the frequency domain (128 samples per period, 4096 periods, the tone begins
after 1024 periods of silence and is faded out long after the part that is measured). Three controls with known answers are
checked before the table is written, and the script stops if one fails:
  1. zero-phase filter with the magnitude 1/(1 + f^2) (a first-order low-pass run forwards and backwards), input: a step.
     The output before the step is exactly 0.5 exp(2 pi t), t in periods of the cut-off: -33.3 dB half a period before.
  2. the same filter, input: the tone at the cut-off frequency. The output before the tone is exactly 0.25 exp(2 pi t).
  3. every filter of the table: the kernel must be symmetric in time, i.e. the response to the time-reversed input is the
     time-reversed response.
"""
import csv
import os
import sys

import numpy as np

PER = 128                    # samples per period of the test frequency
N = PER * 4096               # length of the buffer
ONSET = PER * 1024           # the tone begins here
LEADS = (0.5, 1, 2, 5, 10, 20, 50)
THRESHOLDS = (20, 40, 60, 80)
F = np.fft.rfftfreq(N, d=1.0 / PER)          # frequency axis in units of the test frequency


def tone():
    """Sine of frequency 1 that begins at ONSET at a zero crossing, stays on for 1024 periods and fades out over 256 periods."""
    n = np.arange(N)
    x = np.where(n >= ONSET, np.sin(2.0 * np.pi * (n - ONSET) / PER), 0.0)
    end, fade = ONSET + PER * 1024, PER * 256
    gain = np.ones(N)
    ramp = (n >= end) & (n < end + fade)
    gain[ramp] = 0.5 * (1.0 + np.cos(np.pi * (n[ramp] - end) / fade))
    gain[n >= end + fade] = 0.0
    return x * gain


def step():
    n = np.arange(N)
    x = np.where(n >= ONSET, 1.0, 0.0)
    x[ONSET] = 0.5                                                  # half the height at the instant of the step: the step sits exactly on this sample
    end, fade = ONSET + PER * 1024, PER * 256
    ramp = (n >= end) & (n < end + fade)
    x[ramp] = 0.5 * (1.0 + np.cos(np.pi * (n[ramp] - end) / fade))
    x[n >= end + fade] = 0.0
    return x


def zero_phase(x, magnitude):
    return np.fft.irfft(np.fft.rfft(x) * magnitude, n=N)


def butterworth_lowpass(order):
    return 1.0 / np.sqrt(1.0 + F ** (2 * order))


def butterworth_highpass(order):
    out = np.zeros_like(F)
    out[1:] = 1.0 / np.sqrt(1.0 + (1.0 / F[1:]) ** (2 * order))      # the lowest bin is 1/4096 of the test frequency: no overflow
    return out


def raised_cosine_lowpass(width):
    """1 below 1 - width/2, 0 above 1 + width/2, half a cosine in between (width as a fraction of the cut-off)."""
    lo, hi = 1.0 - width / 2.0, 1.0 + width / 2.0
    m = np.where(F <= lo, 1.0, 0.0)
    band = (F > lo) & (F < hi)
    m[band] = 0.5 * (1.0 + np.cos(np.pi * (F[band] - lo) / (hi - lo)))
    return m


def bell(gain_db, q):
    a = 10.0 ** (gain_db / 40.0)
    s = 1j * F
    return np.abs((s * s + s * a / q + 1.0) / (s * s + s / (a * q) + 1.0))


def gain_at_one(magnitude):
    return float(magnitude[N // PER])          # the bin of frequency 1


def measures(y, reference):
    """Largest excursion earlier than each lead, and the lead at which each threshold is first exceeded; in dB re the reference."""
    before = np.abs(y[:ONSET])
    running = np.maximum.accumulate(before)                         # largest excursion up to each instant
    out_levels = []
    for lead in LEADS:
        peak = running[ONSET - int(round(lead * PER)) - 1]
        out_levels.append(20.0 * np.log10(max(peak, 1e-300) / reference))
    out_leads = []
    for th in THRESHOLDS:
        over = np.nonzero(before >= reference * 10.0 ** (-th / 20.0))[0]
        out_leads.append((ONSET - over[0]) / PER if over.size else 0.0)
    return out_levels, out_leads


def controls(filters):
    two_sided = 1.0 / (1.0 + F ** 2)
    t = (np.arange(ONSET) - ONSET) / PER                            # time before the onset, in periods (negative)
    near = (t > -1.5) & (t < -0.05)
    y = zero_phase(step(), two_sided)[:ONSET]
    assert np.max(np.abs(y[near] / (0.5 * np.exp(2.0 * np.pi * t[near])) - 1.0)) < 5e-4, "control 1 (step)"
    half = ONSET - PER // 2
    assert abs(20.0 * np.log10(y[half]) - (-33.31)) < 0.01, ("control 1 at half a period", 20.0 * np.log10(y[half]))
    y = zero_phase(tone(), two_sided)[:ONSET]
    assert np.max(np.abs(y[near] / (0.25 * np.exp(2.0 * np.pi * t[near])) - 1.0)) < 1e-3, "control 2 (tone)"
    x = tone()
    for name, parameter, gain_db, magnitude in filters:
        forward = zero_phase(x, magnitude)
        backward = zero_phase(x[::-1], magnitude)[::-1]
        assert np.max(np.abs(forward - backward)) < 1e-9, ("control 3 (symmetry)", name, parameter)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    filters = []
    for order in (2, 4, 8):
        filters.append(("Butterworth high-pass", f"order {order}", "", butterworth_highpass(order)))
    for order in (2, 4, 8):
        filters.append(("Butterworth low-pass", f"order {order}", "", butterworth_lowpass(order)))
    for width in (0.05, 0.10, 0.20, 0.50):
        filters.append(("low-pass with raised-cosine transition", f"transition {int(round(width * 100))} % of the cut-off", "", raised_cosine_lowpass(width)))
    for gain_db in (6, 12, -12):
        for q in (1, 2, 4, 8):
            filters.append(("bell", f"Q {q}", f"{gain_db:+d}", bell(gain_db, q)))
    controls(filters)
    x = tone()
    rows = []
    for name, parameter, gain_db, magnitude in filters:
        reference = gain_at_one(magnitude)
        levels, leads = measures(zero_phase(x, magnitude), reference)
        rows.append([name, parameter, gain_db, f"{20.0 * np.log10(reference):.2f}"] + [f"{max(v, -200.0):.1f}" for v in levels]
                    + [f"{v:.2f}" for v in leads])
    path = os.path.join(out, "prering_linear_phase.csv")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["filter", "parameter", "gain_db", "steady_state_db"] + [f"pre_db_at_{lead:g}_periods" for lead in LEADS]
                   + [f"lead_periods_at_{th}_db" for th in THRESHOLDS])
        w.writerows(rows)
    print(f"{len(rows)} rows written to {path}; three controls passed")


if __name__ == "__main__":
    main()
