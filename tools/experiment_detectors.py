#!/usr/bin/env python3
"""Own computational experiment: what the attack and release times of a level detector mean for a real tone.

    python3 tools/experiment_detectors.py [output folder, default: data]

Needs numpy and scipy. It is not run by the automatic checks. Background: DP-COMP-001, DP-COMP-002, DP-COMP-004, DP-COMP-020.

Detectors (definitions of this experiment). x = input, r = |x|, fs = 48000 Hz, a = exp(-1 / (tau * fs)); tau is the time constant,
i.e. the time in which a one-pole smoother covers 1 - 1/e of a step (DP-COMP-002):

    peak branching        y[n] = aA y[n-1] + (1 - aA) r[n]  if r[n] > y[n-1],  otherwise  y[n] = aR y[n-1] + (1 - aR) r[n]
    peak decoupled        y1[n] = max(r[n], aR y1[n-1]);  y[n] = aA y[n-1] + (1 - aA) y1[n]
                          (the release stage falls towards zero; the smooth-decoupled form of DP-COMP-001 falls towards the input)
    RMS one-pole          s[n] = a s[n-1] + (1 - a) x[n]^2;  y = sqrt(s)     (one time constant for rise and fall)
    RMS rectangular       y = sqrt(mean of x^2 over the last T)

They work on the level itself (not on a gain reduction in dB). The signal is a sine of amplitude 1 that begins at a zero crossing
after silence, stays on for 4 s and ends at a zero crossing.

Columns of the table:
    attack_ms, release_ms     time constants of the peak detectors (empty for the RMS detectors)
    rms_time_ms               time constant (one-pole) or window length (rectangular) of the RMS detectors (empty for the peak detectors)
    f_hz                      frequency of the sine
    steady_reading_db         mean of the settled output; 0 dB = the peak of the sine for the peak detectors, its RMS for the RMS detectors
    ripple_db                 20 log10(max / min) of the settled output (peak to peak)
    ripple_frequency_hz       strongest component of the settled output above 0 Hz (empty if the ripple is below 0.0005 dB)
    rise_to_minus_3db_ms      time after the onset from which the output STAYS within 3 dB of the settled mean, above and below ...
    rise_to_minus_1db_ms      ... and within 1 dB; empty if the ripple itself leaves that range, so that it never stays inside
    fall_10db_ms, fall_20db_ms   time after the end of the sine from which the output is 10 dB and 20 dB below the settled mean
    gain_ripple_db_at_4to1    ripple_db * (1 - 1/4): the ripple of the gain of a 4:1 compressor that stays above its threshold
    third_harmonic_percent_at_4to1, thd_percent_at_4to1
                              what that ripple does to the tone itself: the sine is multiplied by the gain of a 4:1 compressor that stays
                              above its threshold and takes its level from this detector (gain = level to the power -(1 - 1/4), hard knee,
                              feed-forward, no make-up needed for a ratio of amplitudes). Amplitude of the third harmonic, and root of the
                              summed squares of all harmonics up to 20 kHz, in percent of the fundamental at the output. The ripple has
                              twice the frequency of the tone, so only odd harmonics appear.

Second table, detector_release_in_periods.csv: the rule of DP-COMP-004 and the release that a given ripple needs, for 50 and 100 Hz.
One row per detector, attack and frequency (one-pole RMS: its time constant takes the place of the release).
    ripple_db_release_3_periods, ripple_db_release_5_periods
                              ripple_db with a release of 3 and of 5 periods of the sine
    release_ms_for_ripple_1_db, release_periods_for_ripple_1_db, release_ms_for_ripple_0.1_db, release_periods_for_ripple_0.1_db
                              the release that leaves a ripple of 1 dB and of 0.1 dB, in ms and in periods of the sine; empty if the
                              ripple is below that for every release from 1 ms (or 1.01 times the attack) on

All of 50, 100 and 1000 Hz have a whole number of half periods in 10, 50, 100 and 300 ms, so the rectangular window shows no ripple
there. That is a property of these round numbers: at other frequencies its ripple follows from m = |sin(wT)| / (wT) below.

Formulas used as controls (w = 2 pi f; the script stops if one is not met):
  1. One-pole RMS. x^2 = 1/2 - 1/2 cos(2wt). The one-pole low-pass has the gain 1 at 0 Hz and 1 / sqrt(1 + (2 w tau)^2) at 2f, so the
     mean square is 1/2 and the component at 2f, relative to that mean, is m = 1 / sqrt(1 + (2 w tau)^2). The square root turns this
     into a ripple of 10 log10((1 + m) / (1 - m)) dB. Checked: mean within 1e-5; m within 0.5 % (the formula is for continuous time; the
     exact gain of the sampled smoother is met within 1e-5); ripple in dB within 1 % or 0.002 dB.
  2. One-pole step response: 1 - 1/e after tau (within 1e-9), 10 % to 90 % in tau ln 9 (within one sample).
  3. Rectangular RMS: a window of a whole number of half periods has no ripple (below 1e-6 dB); any other window has
     m = |sin(wT)| / (wT), checked for 50 Hz with 5 ms and for 57 Hz with every window (within 1 % or 0.002 dB).
  4. Peak branching: the periodic solution in continuous time. The output rises from the instant t1 at which |sin| overtakes it
     until the instant t2 at which |sin| falls below it, with y' = (sin wt - y) / tauA, and then falls with y' = (|sin wt| - y) / tauR
     until t1 + half a period. Both parts have closed solutions; t1 is found as a root. Checked: smallest and largest output of every
     setting, against the same detector run at 8 times the sampling rate with 1 kHz, within 0.001 dB, and against the table
     rows at 48 kHz within 0.05 dB (at 48 kHz an attack of 0.1 ms is only 4.8 samples long; the print-out gives the largest difference).
  5. Peak decoupled: the first stage repeats from half period to half period, the second stage is a linear filter. Checked: the
     settled output of every row equals the periodic solution calculated through the Fourier series of one half period (1e-6), and the
     output after the end of the sine equals the sum of two exponentials
     y = (y0 - K) exp(-t/tauA) + K exp(-t/tauR), K = y1 tauR / (tauR - tauA) (sampled form, 1e-9).
  6. Every row is settled: the last two stretches of 0.2 s differ by less than 0.001 dB.
  7. Harmonics of the compressed tone. (a) One-pole RMS: the mean square is 1/2 - 1/2 |H| cos(2wt + arg H), H the response of the sampled
     smoother at 2f, so the output is known in closed form without running the detector; third harmonic and sum of harmonics of every
     row agree with it within 1e-4 of their value or 1e-7. (b) For a small ripple the third harmonic tends to half the depth of the gain
     modulation, i.e. to the gain ripple in dB divided by 40 / ln 10 * 2 = 34.74: met within 2 % by the one-pole RMS rows whose gain
     ripple is below 0.3 dB. The ripple of the peak detectors is not sinusoidal; their third harmonic lies above that estimate (the
     print-out gives the range). (c) A ratio of 1:1 leaves no harmonic (below 1e-9).
"""
import csv
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.signal import lfilter

FS = 48000
FREQUENCIES = (50, 100, 1000)
ATTACKS_MS = (0.1, 1, 10)
RELEASES_MS = (10, 50, 100, 500)
RMS_MS = (5, 10, 50, 100, 300)
HOLD = 4 * FS                            # the sine is on for 4 s ...
TAIL = 3 * FS // 2                       # ... and is followed by 1.5 s of silence
STRETCH = FS // 5                        # 0.2 s: a whole number of periods of every frequency of the table
PAIRS = [(a, r) for a in ATTACKS_MS for r in RELEASES_MS if a < r]


def coefficient(tau_ms, fs=FS):
    return np.exp(-1.0 / (np.asarray(tau_ms, dtype=float) * 1e-3 * fs))


def tone_burst(f, fs=FS, hold=HOLD, tail=TAIL):
    """Sine that starts at sample 0 at a zero crossing and is replaced by silence after `hold` samples."""
    n = np.arange(hold + tail)
    return np.where(n < hold, np.sin(2.0 * np.pi * ((n * f) % fs) / fs), 0.0)       # the modulo keeps every period identical


def branching(r, attack_ms, release_ms, fs=FS):
    """r: samples x channels; the time constants are vectors with one value per channel. The branch depends on the output, so the
    recursion runs sample by sample, but over all settings at once."""
    a_attack, a_release = coefficient(attack_ms, fs), coefficient(release_ms, fs)
    y, out = np.zeros(r.shape[1]), np.empty_like(r)
    for n in range(len(r)):
        d = y - r[n]
        y = r[n] + np.where(d < 0.0, a_attack, a_release) * d                       # the same as a y + (1 - a) r
        out[n] = y
    return out


def release_stage(r, release_ms):
    """y1[n] = max(r[n], aR y1[n-1]) = the largest of r[k] aR^(n-k) over all k <= n: a running maximum on a logarithmic scale."""
    slope = np.arange(len(r)) / (release_ms * 1e-3 * FS)
    with np.errstate(divide="ignore"):
        return np.exp(np.maximum.accumulate(np.log(r) + slope) - slope)


def decoupled(r, attack_ms, release_ms):
    a = coefficient(attack_ms)
    return lfilter([1.0 - a], [1.0, -a], release_stage(r, release_ms))


def rms_one_pole(x, tau_ms):
    a = coefficient(tau_ms)
    return np.sqrt(lfilter([1.0 - a], [1.0, -a], x * x))


def rms_window(x, window_ms):
    length = int(round(window_ms * 1e-3 * FS))
    total = np.concatenate([np.zeros(length), np.cumsum(x * x)])                    # silence before the onset
    return np.sqrt(np.maximum(total[length:] - total[:-length], 0.0) / length)


def ripple_db(y):
    return 20.0 * np.log10(y.max() / y.min())


def ripple_from_depth(m):
    """Ripple in dB of sqrt(1 + m cos)."""
    return 10.0 * np.log10((1.0 + m) / (1.0 - m))


RATIO = 4.0                              # the compressor of the last three columns


def harmonics(settled, f, ratio=RATIO):
    """Third harmonic and sum of all harmonics up to 20 kHz, relative to the fundamental, of the tone compressed with this level.
    `settled` holds a whole number of periods, so every harmonic falls on one bin of the transform."""
    n = np.arange(HOLD - STRETCH, HOLD)
    tone = np.sin(2.0 * np.pi * ((n * f) % FS) / FS)
    spectrum = np.abs(np.fft.rfft(tone * (settled / settled.mean()) ** -(1.0 - 1.0 / ratio)))
    step = f * STRETCH // FS
    orders = np.arange(2, int(20000 // f) + 1)
    return spectrum[3 * step] / spectrum[step], np.sqrt(np.sum(spectrum[orders * step] ** 2)) / spectrum[step]


def measure(y, reference, f):
    settled = y[HOLD - STRETCH:HOLD]
    drift = 20.0 * np.log10(settled.mean() / y[HOLD - 2 * STRETCH:HOLD - STRETCH].mean())
    assert abs(drift) < 1e-3, ("control 6: not settled", drift)
    mean, ripple = settled.mean(), ripple_db(settled)
    spectrum = np.abs(np.fft.rfft(settled - mean))
    frequency = np.argmax(spectrum) * FS / STRETCH if ripple >= 5e-4 else None
    rises = []
    for db in (3.0, 1.0):
        outside = (y[:HOLD] < mean * 10.0 ** (-db / 20.0)) | (y[:HOLD] > mean * 10.0 ** (db / 20.0))
        last = np.nonzero(outside)[0][-1]
        rises.append(None if last >= HOLD - STRETCH else (last + 1) * 1e3 / FS)     # None: the ripple leaves the range again and again
    falls = []
    for db in (10.0, 20.0):
        above = np.nonzero(y[HOLD:] > mean * 10.0 ** (-db / 20.0))[0]
        assert above.size and above[-1] < TAIL - 1, "the silence after the sine is too short"
        falls.append((above[-1] + 1) * 1e3 / FS)
    third, total = harmonics(settled, f)
    assert harmonics(settled, f, 1.0)[1] < 1e-9, "control 7c: a ratio of 1:1 must leave no harmonic"
    return dict(steady=20.0 * np.log10(mean / reference), ripple=ripple, frequency=frequency, rise3=rises[0], rise1=rises[1],
                fall10=falls[0], fall20=falls[1], third=third, total=total)


# ---------------------------------------------------------------- independent solutions for the controls

def branching_extremes(f, attack_ms, release_ms):
    """Smallest and largest settled output of the branching detector in continuous time (control 4). Phase p = w t."""
    def follow(p0, y0, p, wt):                                                      # solution of y' = (sin p - y) / (w tau)
        particular = lambda q: (np.sin(q) - wt * np.cos(q)) / (1.0 + wt * wt)
        return particular(p) + (y0 - particular(p0)) * np.exp(-(p - p0) / wt)
    w = 2.0 * np.pi * f
    wa, wr = w * attack_ms * 1e-3, w * release_ms * 1e-3

    def cycle(p1):
        """Starts on the curve at p1 (output = sin p1); returns the mismatch at p1 + half a period, and the largest output."""
        y1 = np.sin(p1)
        grid = np.linspace(p1, np.pi, 4001)[1:]
        gap = np.sin(grid) - follow(p1, y1, grid, wa)
        k = np.nonzero(gap <= 0.0)[0][0]
        p2 = brentq(lambda p: np.sin(p) - follow(p1, y1, p, wa), grid[k - 1], grid[k], xtol=1e-14) if k else p1     # k = 0: |sin| turns at once
        top = np.sin(p2)
        at_zero = follow(p2, top, np.pi, wr)                                        # |sin| starts a new arch at pi
        return follow(0.0, at_zero, p1, wr) - y1, top
    p1 = brentq(lambda p: cycle(p)[0], 1e-9, np.pi / 2.0 - 1e-6, xtol=1e-14)
    return np.sin(p1), cycle(p1)[1]


def decoupled_period(f, attack_ms, release_ms):
    """Settled output of the decoupled detector over one half period, through the Fourier series (control 5)."""
    half = FS // (2 * f)
    r = np.abs(np.sin(np.pi * np.arange(half) / half))
    stage1 = release_stage(np.tile(r, 3), release_ms)[-half:]                       # it repeats as soon as one maximum has passed
    a = coefficient(attack_ms)
    z = np.exp(-2j * np.pi * np.arange(half // 2 + 1) / half)
    return np.fft.irfft(np.fft.rfft(stage1) * (1.0 - a) / (1.0 - a * z), n=half)


def branching_ripple(f, attack_ms, release_ms):
    low, high = branching_extremes(f, attack_ms, release_ms)
    return 20.0 * np.log10(high / low)


def decoupled_ripple(f, attack_ms, release_ms):
    return ripple_db(decoupled_period(f, attack_ms, release_ms))


def one_pole_ripple(f, tau_ms):
    return ripple_from_depth(1.0 / np.sqrt(1.0 + (4.0 * np.pi * f * tau_ms * 1e-3) ** 2))


def close(got, want, relative, absolute):
    return abs(got - want) <= max(relative * abs(want), absolute)


def controls_without_table():
    # 2: step response of the one-pole smoother
    for tau in (1.0, 10.0, 100.0):
        a, n = coefficient(tau), int(round(tau * 1e-3 * FS))
        y = lfilter([1.0 - a], [1.0, -a], np.ones(12 * n))
        assert abs(y[n - 1] - (1.0 - np.exp(-1.0))) < 1e-9, ("control 2: tau", tau, y[n - 1])
        crossing = [np.interp(level, y, np.arange(1, len(y) + 1)) for level in (0.1, 0.9)]
        assert abs(crossing[1] - crossing[0] - n * np.log(9.0)) < 1.0, ("control 2: 10-90 %", tau)
    print("control 2: one-pole step 1 - 1/e at tau, 10-90 % in tau ln 9: passed")
    # 3, second part: windows that are not a whole number of half periods
    worst = 0.0
    x = tone_burst(57)
    for window in RMS_MS:
        wt = 2.0 * np.pi * 57 * window * 1e-3
        got, want = ripple_db(rms_window(x, window)[HOLD - STRETCH:HOLD]), ripple_from_depth(abs(np.sin(wt)) / wt)
        assert close(got, want, 0.01, 0.002), ("control 3: 57 Hz", window, got, want)
        worst = max(worst, abs(got - want))
        print(f"    rectangular window {window} ms at 57 Hz: ripple {got:.3f} dB (formula {want:.3f} dB)")
    print(f"control 3b: window ripple at 57 Hz follows |sin wT| / wT, largest difference {worst:.4f} dB: passed")
    # 4, first part: the branching detector against its continuous-time solution, at 8 x 48 kHz (1 s: with an attack
    # of 10 ms and a release of 500 ms 0.125 s is not enough to settle)
    fast = 8 * FS
    attack, release = np.array(PAIRS, dtype=float).T
    r = np.abs(tone_burst(1000, fast, fast, 0))
    y = branching(np.repeat(r[:, None], len(PAIRS), axis=1), attack, release, fast)[-fast // 1000:]
    worst = 0.0
    for k, (a, rel) in enumerate(PAIRS):
        for got, want in zip((y[:, k].min(), y[:, k].max()), branching_extremes(1000, a, rel)):
            worst = max(worst, abs(20.0 * np.log10(got / want)))
    assert worst < 0.001, ("control 4: 8 x 48 kHz", worst)
    print(f"control 4a: branching detector at 8 x 48 kHz against the continuous-time solution, largest difference {worst:.4f} dB: passed")


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    controls_without_table()
    signals = {f: tone_burst(f) for f in FREQUENCIES}
    rows, ripples, estimates = [], {}, {}

    def add(detector, attack, release, rms, f, m):
        ripples[(detector, attack, release, rms, f)] = m["ripple"]
        text = lambda v, digits: "" if v is None else f"{v:.{digits}f}"
        zero = lambda s: s[1:] if s.startswith("-") and float(s) == 0.0 else s
        rows.append([detector, attack, release, rms, f, zero(text(m["steady"], 2)), text(m["ripple"], 3), text(m["frequency"], 0),
                     text(m["rise3"], 2), text(m["rise1"], 2), text(m["fall10"], 1), text(m["fall20"], 1), text(0.75 * m["ripple"], 3),
                     text(100.0 * m["third"], 3), text(100.0 * m["total"], 3)])
        estimates[(detector, attack, release, rms, f)] = (0.75 * m["ripple"] * np.log(10.0) / 80.0, m["third"])

    # peak branching: all settings and frequencies in one run
    settings = [(a, r, f) for a, r in PAIRS for f in FREQUENCIES]
    rectified = np.stack([np.abs(signals[f]) for _, _, f in settings], axis=1)
    y = branching(rectified, [s[0] for s in settings], [s[1] for s in settings])
    worst = 0.0
    for k, (a, r, f) in enumerate(settings):
        settled = y[HOLD - STRETCH:HOLD, k]
        for got, want in zip((settled.min(), settled.max()), branching_extremes(f, a, r)):
            worst = max(worst, abs(20.0 * np.log10(got / want)))
        add("peak branching", a, r, "", f, measure(y[:, k], 1.0, f))
    assert worst < 0.05, ("control 4: table rows", worst)
    print(f"control 4b: branching detector at 48 kHz against the continuous-time solution, largest difference {worst:.4f} dB: passed")

    # peak decoupled
    worst = worst_tail = 0.0
    for a, r in PAIRS:
        for f in FREQUENCIES:
            rect = np.abs(signals[f])
            stage1, z = release_stage(rect, r), decoupled(rect, a, r)
            half = FS // (2 * f)
            worst = max(worst, np.max(np.abs(z[HOLD - half:HOLD] - decoupled_period(f, a, r))))
            ca, cr, n = coefficient(a), coefficient(r), np.arange(1, TAIL + 1)
            k = stage1[HOLD - 1] * (1.0 - ca) * cr / (cr - ca)                      # sampled form of y1 tauR / (tauR - tauA)
            worst_tail = max(worst_tail, np.max(np.abs(z[HOLD:] - ((z[HOLD - 1] - k) * ca ** n + k * cr ** n))))
            add("peak decoupled", a, r, "", f, measure(z, 1.0, f))
    assert worst < 1e-6 and worst_tail < 1e-9, ("control 5", worst, worst_tail)
    print(f"control 5: decoupled detector against its Fourier series ({worst:.1e}) and its two exponentials ({worst_tail:.1e}): passed")

    # RMS one-pole
    worst_mean = worst_m = worst_exact = worst_db = worst_closed = 0.0
    for tau in RMS_MS:
        for f in FREQUENCIES:
            z = rms_one_pole(signals[f], tau)
            square = z[HOLD - STRETCH:HOLD] ** 2
            component = 2.0 * abs(np.mean(square * np.exp(-4j * np.pi * f * np.arange(STRETCH) / FS))) / square.mean()
            want = 1.0 / np.sqrt(1.0 + (4.0 * np.pi * f * tau * 1e-3) ** 2)
            a = coefficient(tau)
            exact = (1.0 - a) / abs(1.0 - a * np.exp(-4j * np.pi * f / FS))
            worst_mean = max(worst_mean, abs(square.mean() / 0.5 - 1.0))
            worst_m, worst_exact = max(worst_m, abs(component / want - 1.0)), max(worst_exact, abs(component / exact - 1.0))
            m = measure(z, np.sqrt(0.5), f)
            assert close(m["ripple"], one_pole_ripple(f, tau), 0.01, 0.002), ("control 1: ripple in dB", tau, f, m["ripple"])
            response = (1.0 - a) / (1.0 - a * np.exp(-4j * np.pi * f / FS))         # of the smoother at 2f
            phase = 4.0 * np.pi * ((np.arange(HOLD - STRETCH, HOLD) * f) % FS) / FS
            closed = harmonics(np.sqrt(0.5 - 0.5 * np.abs(response) * np.cos(phase + np.angle(response))), f)
            for got, want in zip((m["third"], m["total"]), closed):
                assert close(got, want, 1e-4, 1e-7), ("control 7a", tau, f, got, want)
            worst_closed = max(worst_closed, abs(m["third"] - closed[0]))
            worst_db = max(worst_db, abs(m["ripple"] - one_pole_ripple(f, tau)))
            add("RMS one-pole", "", "", tau, f, m)
    assert worst_mean < 1e-5 and worst_m < 5e-3 and worst_exact < 1e-5, ("control 1", worst_mean, worst_m, worst_exact)
    print(f"control 1: one-pole RMS, mean square 1/2 ({worst_mean:.1e}), component at 2f against 1/sqrt(1 + (2 w tau)^2) ({worst_m:.1e}), "
          f"against the sampled filter ({worst_exact:.1e}), ripple {worst_db:.4f} dB: passed")

    # RMS rectangular window
    for window in RMS_MS:
        for f in FREQUENCIES:
            m = measure(rms_window(signals[f], window), np.sqrt(0.5), f)
            if (2 * f * window) % 1000 == 0:
                assert m["ripple"] < 1e-6, ("control 3: whole number of half periods", window, f, m["ripple"])
            else:
                wt = 2.0 * np.pi * f * window * 1e-3
                want = ripple_from_depth(abs(np.sin(wt)) / wt)
                assert close(m["ripple"], want, 0.01, 0.002), ("control 3", window, f, m["ripple"], want)
            add("RMS rectangular", "", "", window, f, m)
    print("control 3a: rectangular RMS has no ripple over whole numbers of half periods: passed")
    print("control 6: every row settled within 0.001 dB: passed")
    small = [got / want for key, (want, got) in estimates.items() if key[0] == "RMS one-pole" and 0.0 < 80.0 * want / np.log(10.0) < 0.3]
    assert small and max(abs(q - 1.0) for q in small) < 0.02, ("control 7b", small)
    peaks = {name: [got / want for key, (want, got) in estimates.items() if key[0] == name and got > 1e-6] for name in ("peak branching", "peak decoupled")}
    print(f"control 7: harmonics of the compressed tone. One-pole RMS against the closed form ({worst_closed:.1e}); third harmonic over "
          f"gain ripple / 34.74 for {len(small)} one-pole RMS rows with a gain ripple below 0.3 dB: {min(small):.3f} to {max(small):.3f}; "
          + "; ".join(f"{name}: {min(q):.2f} to {max(q):.2f}" for name, q in peaks.items()) + "; a ratio of 1:1 leaves none: passed")

    path = os.path.join(out, "detector_time_constants.csv")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["detector", "attack_ms", "release_ms", "rms_time_ms", "f_hz", "steady_reading_db", "ripple_db", "ripple_frequency_hz",
                         "rise_to_minus_3db_ms", "rise_to_minus_1db_ms", "fall_10db_ms", "fall_20db_ms", "gain_ripple_db_at_4to1",
                         "third_harmonic_percent_at_4to1", "thd_percent_at_4to1"])
        writer.writerows(rows)
    print(f"{len(rows)} rows written to {path}")

    # Second table: the rule of DP-COMP-004 (a release of 3 to 5 periods) and the release that a given ripple needs (from the solutions checked above)
    by_periods = []
    for f in (50, 100):
        three, five = 3e3 / f, 5e3 / f
        cases = [(name, a, (lambda t, function=function, a=a: function(f, a, t)), max(1.01 * a, 1.0))
                 for name, function in (("peak branching", branching_ripple), ("peak decoupled", decoupled_ripple)) for a in ATTACKS_MS]
        cases.append(("RMS one-pole", "", (lambda t: one_pole_ripple(f, t)), 0.01))         # its "release" is its time constant
        for name, a, ripple, shortest in cases:
            need = [brentq(lambda t: ripple(t) - limit, shortest, 20000.0, rtol=1e-6) if ripple(shortest) > limit else None for limit in (1.0, 0.1)]
            by_periods.append([name, a, f, f"{ripple(three):.2f}", f"{ripple(five):.2f}"]
                              + [cell for t in need for cell in (("", "") if t is None else (f"{t:.0f}", f"{t * f / 1e3:.1f}"))])
    path = os.path.join(out, "detector_release_in_periods.csv")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["detector", "attack_ms", "f_hz", "ripple_db_release_3_periods", "ripple_db_release_5_periods", "release_ms_for_ripple_1_db",
                         "release_periods_for_ripple_1_db", "release_ms_for_ripple_0.1_db", "release_periods_for_ripple_0.1_db"])
        writer.writerows(by_periods)
    print(f"{len(by_periods)} rows written to {path}")

if __name__ == "__main__":
    main()
