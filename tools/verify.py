#!/usr/bin/env python3
"""Numeric self-checks of the knowledge base. Must pass before every commit: python3 tools/verify.py

Each check names the entry it protects. A failing check means the entry or the formula in ppk.py is wrong.
"""
import cmath
import csv
import inspect
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppk  # noqa: E402

FAILS = []
PUBLISHED = set()          # functions of ppk.py whose result was compared with a printed number, see published()


def check(entry, what, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {entry:12s} {what}: got {got:.6g}, want {want:.6g} ±{tol:g}")
    if not ok:
        FAILS.append(entry)


def published(function, entry, what, got, want, tol):
    """Like check(), for a wanted number that a source outside this repository prints; records the function of ppk.py that it tests.
    function: one name, or several separated by spaces if the number is the direct output of the whole chain, or "" if the figure is
    worked out here without ppk.py. The kinds of checks per function are listed in formula_checks.csv, see check_inventory()."""
    PUBLISHED.update(function.split())
    check(entry, "[published] " + what, got, want, tol)


def exact_midband_hz(nominal_hz):      # exact third-octave (base 10) frequency 1000 * 10^(n/10) that belongs to a nominal label
    return 1000.0 * 10.0 ** (round(10.0 * math.log10(nominal_hz / 1000.0)) / 10.0)


def published_checks():
    """Formulas against numbers printed outside this repository (collected 2026-12-24, run 3, stage 4)."""
    # HM-090: the table of IEC 61672-1 as an open-source library prints it (PYFAR); ten values per curve, a sample over the range. The table holds
    # at the exact third-octave frequencies; at the nominal labels the formula differs by up to 0.27 dB (last line, 16 Hz)
    for nominal, want in ((10, -70.4), (16, -56.7), (31.5, -39.4), (100, -19.1), (250, -8.6), (500, -3.2), (1000, 0.0), (2500, 1.3), (10000, -2.5), (20000, -9.3)):
        published("a_weighting_db", "HM-090", f"A-weighting, third octave {nominal} Hz at its exact frequency (dB)", ppk.a_weighting_db(exact_midband_hz(nominal)), want, 0.05)
    for nominal, want in ((10, -14.3), (16, -8.5), (31.5, -3.0), (63, -0.8), (125, -0.2), (1000, 0.0), (4000, -0.8), (8000, -3.0), (12500, -6.2), (16000, -8.5)):
        published("c_weighting_db", "HM-090", f"C-weighting, third octave {nominal} Hz at its exact frequency (dB)", ppk.c_weighting_db(exact_midband_hz(nominal)), want, 0.05)
    check("HM-090", "A-weighting at the nominal 16.0 Hz minus the printed -56.7 dB, which belongs to 15.85 Hz (dB)", ppk.a_weighting_db(16.0) + 56.7, 0.27, 0.01)

    # DP-AIR-010: sample table of ISO 9613-1:1993, which is computed at the exact midband frequencies; dB/km, 101.325 kPa
    for t_c, rh, nominal, want in ((15, 30, 100, 0.441), (15, 50, 250, 1.22), (15, 70, 500, 2.36), (15, 30, 1000, 5.45), (10, 70, 1000, 3.66), (15, 70, 2000, 8.75),
                                   (15, 50, 4000, 36.2), (15, 30, 10000, 257.0)):
        published("air_absorption_db_per_m", "DP-AIR-010", f"ISO 9613-1 sample table, {t_c} C / {rh} % / {nominal} Hz (dB/km)",
                  1000.0 * ppk.air_absorption_db_per_m(exact_midband_hz(nominal), t_c, rh), want, 0.01 * want)

    # HM-028: outputs printed in the documentation of librosa (default, not HTK)
    for f, want in ((60, 0.9), (110, 1.65), (220, 3.3), (440, 6.6)):
        published("mel_slaney", "HM-028", f"Slaney mel of {f} Hz, librosa documentation", ppk.mel_slaney(f), want, 0.0005)

    def mel_slaney_inverse(mel):       # by bisection on the forward function
        lo, hi = 0.0, 20000.0
        for _ in range(60):
            mid = (lo + hi) / 2.0
            lo, hi = (mid, hi) if ppk.mel_slaney(mid) < mel else (lo, mid)
        return (lo + hi) / 2.0
    for band, want in ((3, 255.952), (8, 682.538), (12, 1024.856), (17, 1591.187), (22, 2470.470), (28, 4188.417), (34, 7101.009), (38, 10096.408)):
        published("mel_slaney", "HM-028", f"band {band} of 40 bands equally spaced in Slaney mel from 0 to 11025 Hz, librosa documentation (Hz)",
                  mel_slaney_inverse(band / 39.0 * ppk.mel_slaney(11025.0)), want, 0.0006)

    # HM-020, HM-021: a calculator site that evaluates the same formulas: guards the coding, says nothing about hearing
    for f, erb, cam in ((250, 51.68, 6.862), (1000, 132.64, 15.621), (4000, 456.46, 27.107)):
        published("erb_hz", "HM-020", f"ERB at {f} Hz, calculator site, weak source (Hz)", ppk.erb_hz(f), erb, 0.0051)
        published("erb_number", "HM-021", f"ERB number at {f} Hz, calculator site, weak source (Cam)", ppk.erb_number(f), cam, 0.00051)

    # HM-025: deviations of Traunmueller's formula from the table of 1961 (HM-023) as VOELK2015 states them: up to 0.05 Bark between 200 Hz and
    # 6.7 kHz, up to 0.73 Bark outside
    deviation = {f: abs(ppk.bark_traunmueller(f) - i) for i, f in enumerate(ppk.BARK_EDGES)}
    published("bark_traunmueller", "HM-025", "Traunmueller against the band edges between 200 Hz and 6.7 kHz, largest deviation (Bark)",
              max(d for f, d in deviation.items() if 200 < f < 6700), 0.05, 0.01)
    published("bark_traunmueller", "HM-025", "the same outside that range (Bark)", max(d for f, d in deviation.items() if not 200 < f < 6700), 0.73, 0.005)

    published("greenwood_hz", "HM-029", "electrode 10 mm from the apex of a 35 mm cochlea (Hz)", ppk.greenwood_hz(10.0 / 35.0), 513.0, 0.5)
    published("closed_box_qtc", "DP-SPK-032", "worked example: Qts 0.38, Vas 5 l in a 2 l box: Qtc", ppk.closed_box_qtc(0.38, 5.0, 2.0), 0.71, 0.005)
    published("closed_box_fc", "DP-SPK-032", "worked example: fs 60 Hz, Vas 5 l in a 2 l box: fc (Hz)", ppk.closed_box_fc(60.0, 5.0, 2.0), 112.0, 0.5)
    published("itd_woodworth", "SP-010", "largest ITD, at 90 deg, a = 87.5 mm, c = 344 m/s (us)", 1e6 * ppk.itd_woodworth(90.0, 0.0875, 344.0), 654.0, 0.5)
    # SP-011: the same paper: at 500 Hz the low-frequency formula is too low against the exact sphere by about 16 us at most, near 30 deg
    excess = {az: cmath.phase(ppk.sphere_interaural(500.0, az, 90.0, 0.0875, None, 344.0)) / (2 * math.pi * 500.0) - ppk.itd_low_frequency(az, 0.0875, 344.0)
              for az in range(5, 91, 5)}
    published("itd_low_frequency", "SP-011", "largest amount by which 3(a/c)sin is too low at 500 Hz (us)", 1e6 * max(excess.values()), 16.0, 1.0)

    # HM-080, HM-084, HM-085: loudness. The levels are peak levels of a 1 kHz sine per channel, the signals stereo unless stated otherwise
    published("k_weighted_sine_power power_to_lkfs", "HM-080", "997 Hz sine at 0 dB FS in one front channel, worked example of BS.1770 (LKFS)",
              ppk.power_to_lkfs(ppk.k_weighted_sine_power(0.0, (1.0,), 997.0)), -3.01, 0.005)

    def steps(*duration_and_level):    # sections of a stereo sine as input for window_powers
        return [(duration, ppk.k_weighted_sine_power(level)) for duration, level in duration_and_level]
    surround = [(20.0, ppk.k_weighted_sine_power((-28.0, -28.0, -24.0, -30.0, -30.0), (1.0, 1.0, 1.0, ppk.SURROUND_WEIGHT, ppk.SURROUND_WEIGHT)))]
    integrated = "k_weighted_sine_power power_to_lkfs window_powers gated_loudness_lkfs"
    for number, sections in ((1, steps((20, -23))), (2, steps((20, -33))), (3, steps((10, -36), (60, -23), (10, -36))),
                             (4, steps((10, -72), (10, -36), (60, -23), (10, -36), (10, -72))), (5, steps((20, -26), (20.1, -20), (20, -26))), (6, surround)):
        published(integrated, "HM-084", f"EBU Tech 3341 test {number}: integrated loudness (LUFS)", ppk.gated_loudness_lkfs(ppk.window_powers(sections)),
                  -33.0 if number == 2 else -23.0, 0.1)
    # tests 9 and 12: a pattern as long as the window (3 s, 0.4 s), so that the reading must not move once the first window is full
    for number, name, sections, window_s in ((9, "short-term", steps((1.34, -20), (1.66, -30)) * 5, 3.0), (12, "momentary", steps((0.18, -20), (0.22, -30)) * 25, 0.4)):
        readings = [ppk.power_to_lkfs(p) for p in ppk.window_powers(sections, window_s)]
        for which, reading in (("lowest", min(readings)), ("highest", max(readings))):
            published("k_weighted_sine_power power_to_lkfs window_powers", "HM-084", f"EBU Tech 3341 test {number}: {name} loudness, {which} reading (LUFS)", reading, -23.0, 0.1)
    for number, levels, want in ((1, (-20, -30), 10), (2, (-20, -15), 5), (3, (-40, -20), 20), (4, (-50, -35, -20, -35, -50), 15)):
        published("loudness_range_lu window_powers k_weighted_sine_power", "HM-085", f"EBU Tech 3342 test {number}: loudness range (LU)",
                  ppk.loudness_range_lu(ppk.window_powers(steps(*((20, level) for level in levels)), 3.0)), want, 1.0)

    # AU-101: true-peak tests 15 to 19 of EBU Tech 3341, tolerance +0.2/-0.4 dB; the narrower side is used here. A sine of amplitude a sampled at
    # fs = N * f has the samples a * sin(p + 2 pi n / N). Counting the phase p from a zero crossing is our reading: what was read of the document
    # does not state the convention. The largest sample is what a meter without oversampling shows.
    for number, n_per_period, amplitude, phase_deg, want in ((15, 4, 0.50, 0.0, -6.0), (16, 4, 0.50, 45.0, -6.0), (17, 6, 0.50, 60.0, -6.0), (18, 8, 0.50, 67.5, -6.0), (19, 4, 1.41, 45.0, 3.0)):
        sample_peak = max(abs(amplitude * math.sin(math.radians(phase_deg) + 2 * math.pi * n / n_per_period)) for n in range(n_per_period))
        published("", "AU-101", f"EBU Tech 3341 test {number}: sine at fs/{n_per_period}, {phase_deg:g} deg, amplitude {amplitude:.2f}, true peak (dBTP); "
                  f"the samples alone show {20 * math.log10(sample_peak):.2f}", 20 * math.log10(amplitude), want, 0.2)


def check_inventory():
    """formula_checks.csv names for every function of ppk.py how it is checked. Runs after all other checks, because it compares the rows of
    kind 'published' with the functions that went through published()."""
    kinds = ("published", "independent", "consistency", "arithmetic", "none")
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "formula_checks.csv")
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    functions = {name for name, f in inspect.getmembers(ppk, inspect.isfunction) if f.__module__ == ppk.__name__ and not name.startswith("_")}
    names = [r["function"] for r in rows]
    listed = {r["function"] for r in rows if r["check"] == "published"}
    problems = [f"function {n} has no row" for n in sorted(functions - set(names))]
    problems += [f"row {n} names no function of ppk.py" for n in sorted(set(names) - functions)]
    problems += [f"function {n} has more than one row" for n in sorted({n for n in names if names.count(n) > 1})]
    problems += [f"{r['function']}: unknown kind '{r['check']}'" for r in rows if r["check"] not in kinds]
    problems += [f"{n} is listed as published, but no check of it goes through published()" for n in sorted(listed - PUBLISHED)]
    problems += [f"{n} goes through published(), but is not listed as published" for n in sorted(PUBLISHED - listed)]
    print(f"formula_checks.csv: {len(rows)} functions: " + ", ".join(f"{k} {sum(1 for r in rows if r['check'] == k)}" for k in kinds))
    for p in problems:
        print("PROBLEM formula_checks.csv:", p)
    if problems:
        sys.exit(1)
    print("inventory of the formula checks passed")


def signal_checks():
    """Own computations of 2026-12-26: at least one printed figure of each entry that states one (analogue prototypes and textbook
    filters only; no function of ppk.py)."""
    def db(x):
        return 20.0 * math.log10(abs(x))

    def proto(kind, x, q=math.sqrt(0.5)):
        s, a = 1j * x, 10 ** (6 / 40)
        if kind == "lp":
            return 1 / (s * s + s / q + 1)
        if kind == "hp":
            return s * s / (s * s + s / q + 1)
        return (s * s + s * a / q + 1) / (s * s + s / (a * q) + 1)

    def blt_error(kind, f0, f, fs=48000.0, q=math.sqrt(0.5)):
        return db(proto(kind, math.tan(math.pi * f / fs) / math.tan(math.pi * f0 / fs), q)) - db(proto(kind, f / f0, q))

    grid = range(20, 20001, 10)
    fs = 48000.0
    z = cmath.exp(-2j * math.pi * 10000 / fs)
    k = math.tan(math.pi * 5000 / fs)
    biquad = k * k * (1 + z) ** 2 / ((1 - z) ** 2 + math.sqrt(2) * k * (1 - z) * (1 + z) + k * k * (1 + z) ** 2)
    check("AU-220", "bilinear biquad against the prototype at the warped frequency (dB)",
          db(biquad) - db(proto("lp", math.tan(math.pi * 10000 / fs) / k)), 0.0, 1e-9)
    check("AU-221", "Butterworth low-pass, corner 1 kHz, error at 10 kHz (dB)", blt_error("lp", 1000, 10000), -2.7, 0.05)
    check("AU-222", "Butterworth high-pass, corner 10 kHz, error at 5 kHz (dB)", blt_error("hp", 10000, 5000), -2.0, 0.05)
    check("AU-223", "bell Q 0.7, centre 10 kHz, largest error (dB)", max(abs(blt_error("bell", 10000, f, q=0.7)) for f in grid), 2.3, 0.05)
    check("AU-224", "low-pass at twice the rate, largest error over the corners (dB)",
          max(abs(blt_error("lp", f0, f, 96000.0)) for f0 in (1000, 5000, 10000, 15000, 18000) for f in grid), 2.8, 0.05)

    def poles(f0, q):
        w = 2 * math.pi * f0 / fs
        p = [w * complex(-1 / (2 * q), sign * math.sqrt(1 - 1 / (4 * q * q))) for sign in (1, -1)]
        r1, r2 = cmath.exp(p[0]), cmath.exp(p[1])
        return 1.0, -(r1 + r2).real, (r1 * r2).real

    def poly(a, f):
        z1 = cmath.exp(-2j * math.pi * f / fs)
        return a[0] + a[1] * z1 + a[2] * z1 * z1

    errors = []
    for f0 in (1000, 5000, 10000, 15000, 18000):
        a = poles(f0, math.sqrt(0.5))
        errors.append(db(sum(a) / poly(a, 20000)) - db(proto("lp", 20000 / f0)))
    check("AU-225", "matched-Z low-pass, smallest excess at 20 kHz over the corners (dB)", min(errors), 4.7, 0.05)
    check("AU-225", "matched-Z low-pass, largest excess at 20 kHz over the corners (dB)", max(errors), 5.3, 0.05)

    worst = 0.0
    for f0 in (1000, 5000, 10000, 15000, 18000):
        a = poles(f0, math.sqrt(0.5))
        points = (0.0, float(f0), fs / 2)
        x = [math.cos(2 * math.pi * f / fs) for f in points]
        y = [abs(proto("lp", f / f0)) ** 2 * abs(poly(a, f)) ** 2 for f in points]
        for f in grid:
            c = math.cos(2 * math.pi * f / fs)
            num = sum(y[i] * math.prod((c - x[j]) / (x[i] - x[j]) for j in range(3) if j != i) for i in range(3))
            worst = max(worst, abs(10 * math.log10(num / abs(poly(a, f)) ** 2) - db(proto("lp", f / f0))))
    check("AU-226", "three-point matched low-pass, largest error (dB)", worst, 1.1, 0.05)

    def response(weights, position, f):
        return abs(sum(h * cmath.exp(1j * 2 * math.pi * f / fs * (n - position)) for n, h in weights))

    nodes = (-1, 0, 1, 2)
    cubic = [(n, math.prod((0.5 - m) / (n - m) for m in nodes if m != n)) for n in nodes]
    check("AU-240", "4-point Lagrange, half sample, 10 kHz (dB)", db(response(cubic, 0.5, 10000)), -0.53, 0.006)

    def bessel_i0(v):
        return sum((v / 2) ** (2 * n) / math.factorial(n) ** 2 for n in range(30))

    sinc = []
    for n in range(-3, 5):
        t = n - 0.5
        sinc.append((n, math.sin(math.pi * t) / (math.pi * t) * bessel_i0(6 * math.sqrt(1 - (t / 4) ** 2))))
    total = sum(h for _, h in sinc)
    check("AU-241", "8-tap Kaiser sinc, beta 6, half sample, 15 kHz (dB)", db(response([(n, h / total) for n, h in sinc], 0.5, 15000)), -0.34, 0.006)
    top = 100
    while all(abs(db(response([(0, 1 - d / 20), (1, d / 20)], d / 20, top + 10))) < 0.1 for d in range(1, 20)):
        top += 10
    check("AU-242", "linear interpolation, 0.1 dB limit over positions 0.05 to 0.95 (kHz)", top / 1000, 2.3, 0.05)

    def butterworth(order, x):
        value = 1 + 0j
        for n in range(order):
            value /= 1j * x - cmath.exp(1j * math.pi * (2 * n + order + 1) / (2 * order))
        return value

    check("AU-143", "1st and 2nd order, linear midpoint at the corner (dB re pass band)", db((butterworth(1, 1) + butterworth(2, 1)) / 2), -3.7, 0.05)
    check("AU-144", "sine/cosine law at m = 0.25, identical signals (dB)", db(math.cos(math.pi / 8) + math.sin(math.pi / 8)), 2.3, 0.05)
    check("AU-145", "linear 50:50 mix, r = -0.5 (dB)", 10 * math.log10(0.25 + 0.25 - 0.25), -6.0, 0.05)
    check("AU-151", "dry plus 4th-order low-pass at the corner (dB)", db((1 + butterworth(4, 1)) / 2), -16.7, 0.05)
    check("HM-009", "level per octave band of white noise, change per octave (dB)", 10 * math.log10(2), 3.01, 0.005)
    side = butterworth(2, 1) ** 2 * 1j ** 4
    mid = side + (butterworth(2, 1) ** 2)
    check("SP-067", "LR4 side high-pass with matched mid, separation at the corner (dB)", db((mid + side) / (mid - side)), 9.5, 0.05)
    check("SP-068", "-4.5 dB pan law at p = 0.25, near channel (dB)", db(math.sqrt(0.75 * math.cos(math.pi / 8))), -1.6, 0.05)
    check("CM-107", "fall rate of 20 dB in 1.7 s (dB/s)", 20 / 1.7, 11.8, 0.05)
    check("CM-107", "time constant of that fall (s)", 1.7 / math.log(10 ** (20 / 20)), 0.74, 0.005)
    check("CM-108", "tilt 4.5 dB per octave, change per octave band (dB)", 10 * math.log10(2) - 4.5, -1.49, 0.005)

    def reading(tau, burst, f=5000, rate=192000):
        keep = math.exp(-1 / (tau * rate))

        def peak(count):
            y = 0.0
            for n in range(count):
                v = abs(math.sin(2 * math.pi * f * n / rate))
                if v > y:
                    y = keep * y + (1 - keep) * v
            return y
        return db(peak(round(burst * rate)) / peak(round(0.3 * rate)))

    check("DP-COMP-025", "attack 1.28 ms, 5 ms burst, reading (dB)", reading(1.28e-3, 0.005), -2.0, 0.02)
    check("DP-COMP-025", "envelope step: time constant for -2 dB at 5 ms (ms)", -5 / math.log(1 - 10 ** (-2 / 20)), 3.16, 0.005)


def main():
    published_checks()
    signal_checks()

    # --- HM: scales
    check("HM-020", "ERB at 1 kHz (Hz)", ppk.erb_hz(1000), 132.6, 0.05)
    check("HM-020", "ERB at 4 kHz (Hz)", ppk.erb_hz(4000), 456.5, 0.1)
    check("HM-021", "ERB number at 20 Hz", ppk.erb_number(20), 0.78, 0.01)
    check("HM-021", "ERB number at 20 kHz", ppk.erb_number(20000), 41.6, 0.1)
    check("HM-021", "ERB number round trip 1 kHz", ppk.erb_number_to_hz(ppk.erb_number(1000)), 1000, 1e-6)
    worst_zt = max(abs(ppk.bark_zwicker_terhardt(f) - i) for i, f in enumerate(ppk.BARK_EDGES) if i > 0)
    worst_v = max(abs(ppk.bark_voelk(f) - i) for i, f in enumerate(ppk.BARK_EDGES) if i > 0)
    published("bark_zwicker_terhardt", "HM-024", "Zwicker-Terhardt max error at table edges (Bark)", worst_zt, 0.0, 0.20)
    published("bark_voelk", "HM-026", "Voelk max error at table edges (Bark)", worst_v, 0.0, 0.08)
    published("bark_zwicker_terhardt", "HM-024", "Zwicker-Terhardt at 20 kHz", ppk.bark_zwicker_terhardt(20000), 24.58, 0.01)
    published("bark_voelk", "HM-026", "Voelk at 20 kHz", ppk.bark_voelk(20000), 24.86, 0.01)
    check("HM-026", "Voelk round trip 3 kHz", ppk.bark_voelk_inv(ppk.bark_voelk(3000)), 3000, 1e-6)
    check("HM-025", "Traunmueller round trip 1 kHz", ppk.bark_traunmueller_inv(ppk.bark_traunmueller(1000)), 1000, 1e-6)
    check("HM-025", "Traunmueller at 1 kHz (Bark)", ppk.bark_traunmueller(1000), 8.5, 0.1)
    published("cbw_zwicker_terhardt", "HM-024", "critical bandwidth at 1 kHz (Hz)", ppk.cbw_zwicker_terhardt(1000), 160, 5)
    check("HM-026", "Voelk CBW factor at 100 Hz", ppk.cbw_voelk(100) / ppk.cbw_zwicker_terhardt(100), 0.94, 0.01)
    check("HM-028", "mel (HTK) at 1 kHz", ppk.mel_htk(1000), 1000, 0.1)
    check("HM-029", "Greenwood at apex (Hz)", ppk.greenwood_hz(0.0), 19.8, 0.1)
    check("HM-029", "Greenwood at base (Hz)", ppk.greenwood_hz(1.0), 20677, 5)
    check("HM-030", "ECMA band 53 centre (Hz)", ppk.ecma_centre_hz(26.5), 18.4e3, 300)
    check("HM-030", "ECMA bandwidth at z=0 (Hz)", ppk.ecma_bandwidth_hz(0.0), 81.9289, 1e-6)
    fmin = min(range(1000, 6000, 10), key=ppk.threshold_quiet_terhardt)
    check("HM-015", "threshold-in-quiet minimum frequency (Hz)", fmin, 3300, 150)
    check("HM-015", "threshold in quiet at 1 kHz (dB SPL)", ppk.threshold_quiet_terhardt(1000), 3.4, 0.3)

    # --- HM: weightings
    published("a_weighting_db", "HM-090", "A-weighting at 1 kHz (dB)", ppk.a_weighting_db(1000), 0.0, 0.01)
    published("a_weighting_db", "HM-090", "A-weighting at 100 Hz (dB)", ppk.a_weighting_db(100), -19.1, 0.1)
    published("a_weighting_db", "HM-090", "A-weighting at 10 kHz (dB)", ppk.a_weighting_db(10000), -2.5, 0.1)
    published("c_weighting_db", "HM-090", "C-weighting at 1 kHz (dB)", ppk.c_weighting_db(1000), 0.0, 0.01)
    published("c_weighting_db", "HM-090", "C-weighting at 31.5 Hz (dB)", ppk.c_weighting_db(31.5), -3.0, 0.1)
    s1, s2 = ppk.k_weighting_coeffs(48000.0)
    for name, got, want in (("stage1 b", s1[0], ppk.K48_STAGE1[0]), ("stage1 a", s1[1], ppk.K48_STAGE1[1]),
                            ("stage2 a", s2[1], ppk.K48_STAGE2[1])):
        published("k_weighting_coeffs", "HM-082", f"K prototype reproduces BS.1770 48 kHz {name}", max(abs(g - w) for g, w in zip(got, want)), 0.0, 1e-9)
    published("k_weighting_db biquad_mag_db", "HM-080", "K-weighting gain at 997 Hz (dB)", ppk.k_weighting_db(997.0), 0.691, 0.002)
    check("HM-082", "K-weighting at 96 kHz vs 48 kHz at 1 kHz (dB)", ppk.k_weighting_db(1000.0, 96000.0) - ppk.k_weighting_db(1000.0), 0.0, 0.03)

    # --- DP-AIR: ISO 9613-1 against the octave-band table of ISO 9613-2 (dB/km)
    check("DP-AIR-001", "speed of sound at 20 C (m/s)", ppk.speed_of_sound(20.0), 343.2, 0.1)
    table_10c_70 = {63: 0.1, 125: 0.4, 250: 1.0, 500: 1.9, 1000: 3.7, 2000: 9.7, 4000: 32.8, 8000: 117.0}
    for f, want in table_10c_70.items():
        published("air_absorption_db_per_m", "DP-AIR-010", f"absorption 10 C / 70 % at {f} Hz (dB/km)", 1000 * ppk.air_absorption_db_per_m(f, 10, 70), want, max(0.06, 0.02 * want))
    table_20c_70 = {63: 0.1, 125: 0.3, 250: 1.1, 500: 2.8, 1000: 5.0, 2000: 9.0, 4000: 22.9, 8000: 76.6}
    for f, want in table_20c_70.items():
        published("air_absorption_db_per_m", "DP-AIR-010", f"absorption 20 C / 70 % at {f} Hz (dB/km)", 1000 * ppk.air_absorption_db_per_m(f, 20, 70), want, max(0.06, 0.02 * want))

    # --- DP: Fubini solution and tape equalisation corners
    def bessel_j(n, x):
        return sum((-1) ** k / (math.factorial(k) * math.factorial(k + n)) * (x / 2.0) ** (2 * k + n) for k in range(25))
    sigma = 0.2
    b1, b2 = 2 * bessel_j(1, sigma) / sigma, 2 * bessel_j(2, 2 * sigma) / (2 * sigma)
    check("DP-AIR-022", "Fubini 2nd harmonic at sigma 0.2 (dB re fundamental)", 20 * math.log10(b2 / b1), -20.1, 0.05)
    check("DP-AIR-021", "shock distance, 1 kHz at 140 dB SPL (m)", 1.204 * 343.0 ** 3 / (1.2 * 2 * math.pi * 1000 * 200 * math.sqrt(2)), 23, 1)
    for tau_us, f_khz in ((17.5, 9.09), (35, 4.55), (50, 3.18), (70, 2.27)):
        check("DP-TAPE-002", f"corner of {tau_us} us (kHz)", 1e3 / (2 * math.pi * tau_us), f_khz, 0.01)
    check("DP-TAPE-004", "370 vs 185 nWb/m (dB)", 20 * math.log10(370 / 185), 6.0, 0.03)
    check("DP-MIC-002", "figure-8 proximity +3 dB frequency at 5 cm (Hz)", 343.0 / (2 * math.pi * 0.05), 1092, 2)
    check("DP-BBD-001", "MN3007 delay at 100 kHz clock (ms)", 1e3 * 1024 / (2 * 100e3), 5.12, 1e-9)

    # --- AU: derived numbers
    check("AU-044", "1-sample comb at fs/4 (dB)", 20 * math.log10(math.cos(math.pi / 4)), -3.01, 0.01)
    check("AU-044", "1-sample comb at fs/8 (dB)", 20 * math.log10(math.cos(math.pi / 8)), -0.69, 0.01)
    check("AU-043", "2nd-order all-pass peak group delay, 1 kHz, Q = 1 (ms)", 1e3 * 2 * 1.0 / (math.pi * 1000), 0.64, 0.01)
    check("AU-061", "Kaiser taps, 100 dB, 20 Hz transition, 48 kHz", (100 - 8) / (2.285 * 2 * math.pi * 20 / 48000), 15400, 100)
    check("AU-061", "Kaiser taps, 100 dB, 2 kHz transition, 48 kHz", (100 - 8) / (2.285 * 2 * math.pi * 2000 / 48000), 154, 1)
    check("AU-102", "inter-sample over-shoot of fs/4 sine at 45 deg (dB)", -20 * math.log10(math.sin(math.pi / 4)), 3.01, 0.01)
    check("AU-110", "16-bit sine SNR (dB)", 6.02 * 16 + 1.76, 98.1, 0.05)
    check("AU-110", "TPDF dither penalty (dB)", 10 * math.log10(3.0), 4.77, 0.01)
    check("AU-151", "comb ripple for a -20 dB copy (dB)", 20 * math.log10(1.1 / 0.9), 1.74, 0.01)
    check("AU-151", "comb ripple for a -30 dB copy (dB)", 20 * math.log10((1 + 10 ** -1.5) / (1 - 10 ** -1.5)), 0.55, 0.01)
    check("AU-200", "binomial p for 12 of 16", sum(math.comb(16, k) for k in range(12, 17)) / 2 ** 16, 0.038, 0.001)
    check("AU-200", "binomial p for 9 of 10", sum(math.comb(10, k) for k in range(9, 11)) / 2 ** 10, 0.011, 0.001)
    check("AU-083", "64 samples at 48 kHz (ms)", 64 / 48.0, 1.33, 0.01)

    check("AU-103", "Gibbs overshoot of a band-limited square wave (dB)", 20 * math.log10(1 + 2 * 0.0895), 1.43, 0.01)
    x = 1.4303 * math.pi
    check("AU-006", "first image lobe of linear interpolation, sinc^2 (dB)", 20 * math.log10((math.sin(x) / x) ** 2), -26.5, 0.1)
    # figures computed for the entries that were checked at sources in run 3, stage 3
    check("AU-006", "half-sample linear interpolation at fs/4 (dB)", 20 * math.log10(math.cos(math.pi / 4)), -3.01, 0.01)
    check("AU-043", "all-pass group delay at f0, 1 kHz, Q = 1, from poles and zeros (ms)", 1e3 * ppk.allpass2_group_delay_s(1000, 1000, 1.0), 0.6366, 1e-3)
    check("AU-043", "its exact peak, slightly off f0 (ms)", 1e3 * ppk.peak_on_log_grid(lambda f: ppk.allpass2_group_delay_s(f, 1000, 1.0), 100, 10000), 0.69, 0.005)
    for f0, gain, q, want, tol in ((1000, 6, 1, 0.2, 0.03), (100, 12, 4, 19, 0.1)):
        peak = 1e3 * ppk.peak_on_log_grid(lambda f: ppk.bell_group_delay_s(f, f0, gain, q), f0 / 10, f0 * 10)
        check("AU-043", f"peak group delay of a bell, {gain:+d} dB, Q {q}, {f0} Hz (ms)", peak, want, tol)
    check("AU-043", "peak group delay of a 4th-order Butterworth high-pass at 40 Hz (ms)", 1e3 * ppk.peak_on_log_grid(lambda f: ppk.butterworth_highpass_group_delay_s(f, 40, 4), 4, 400), 15.6, 0.1)
    check("AU-103", "peak of a square wave reduced to its fundamental (dB)", 20 * math.log10(4 / math.pi), 2.10, 0.005)
    check("AU-113", "corner of the DC blocker with R = 0.995 at 44.1 kHz (Hz)", (1 - 0.995) * 44100 / (2 * math.pi), 35, 0.5)
    for f, erb_pct, cb_pct in ((1000, 13.3, 16.2), (2000, 12.0, 15.0), (4000, 11.4, 17.1), (10000, 11.0, 23.1)):
        check("HM-027", f"ERB at {f} Hz (% of f)", 100 * ppk.erb_hz(f) / f, erb_pct, 0.05)
        check("HM-027", f"critical bandwidth at {f} Hz (% of f)", 100 * ppk.cbw_zwicker_terhardt(f) / f, cb_pct, 0.05)
    check("HM-027", "ERB at 400 Hz (% of f)", 100 * ppk.erb_hz(400) / 400, 17.0, 0.05)
    check("HM-027", "critical bandwidth at 400 Hz (Hz)", ppk.cbw_zwicker_terhardt(400), 111, 0.5)
    check("HM-091", "A-weighting at 50 Hz (dB)", ppk.a_weighting_db(50), -30.3, 0.05)
    published("c_weighting_db", "HM-091", "C-weighting at 8 kHz (dB)", ppk.c_weighting_db(8000), -3.0, 0.06)
    check("HM-091", "A under-weights 50 Hz against the 80-phon contour of HM-017 (+22 dB) by (dB)", -ppk.a_weighting_db(50) - 22, 8.3, 0.05)
    check("HM-091", "A under-weights 100 Hz against the 80-phon contour of HM-017 (+13 dB) by (dB)", -ppk.a_weighting_db(100) - 13, 6.1, 0.05)
    check("HM-105", "CD bit rate over 192 kbit/s", 1411.2 / 192, 7.35, 0.01)
    check("HM-105", "CD bit rate over 128 kbit/s", 1411.2 / 128, 11.0, 0.05)
    for alpha, want in ((0.045, 21.7), (0.02, 49.5), (0.01, 99.5), (0.0005, 1999.5)):   # the entry rounds them to 22, 50, 100 ms and 2 s
        check("HM-144", f"time constant for a coefficient of {alpha} per 1 ms frame (ms)", -1 / math.log(1 - alpha), want, 0.05)
    check("SP-017", "largest difference between the half- and full-dimension coefficients", max(abs(0.51 / 2 - 0.26), abs(0.019 / 2 - 0.01), abs(0.18 / 2 - 0.09)), 0.0, 0.0051)
    check("SP-055", "first notch for 656 us between the channels (Hz)", 1 / (2 * 656e-6), 762, 0.5)

    # --- BC: derived numbers
    check("BC-202", "Np/(m MHz) to dB/(cm MHz) factor", 8.686 / 100, 0.0869, 0.0001)
    check("BC-204", "fat/muscle intensity reflection (%), impedances 1.34 and 1.70 as read at the sources", 100 * ((1.70 - 1.34) / (1.70 + 1.34)) ** 2, 1.4, 0.01)
    for bone, want in ((5.7, 30.8), (7.8, 42.8)):
        check("BC-204", f"soft tissue (1.63) against bone ({bone}): intensity reflection (%)", 100 * ((bone - 1.63) / (bone + 1.63)) ** 2, want, 0.05)
    check("BC-204", "tissue (1.63) against air (0.0004): intensity reflection (%)", 100 * ((1.63 - 0.0004) / (1.63 + 0.0004)) ** 2, 99.9, 0.01)
    check("BC-205", "Doppler shift 5 MHz, 1 m/s, 60 deg (Hz)", 2 * 5e6 * 1.0 * 0.5 / 1540, 3247, 2)
    check("BC-201", "round-trip time per cm at 1540 m/s (us)", 2 * 0.01 / 1540 * 1e6, 13.0, 0.05)
    check("BC-121", "half wavelength at 40 kHz in air (mm)", 343.0 / 40000 / 2 * 1e3, 4.29, 0.01)

    # --- SP
    check("SP-010", "Woodworth ITD at 90 deg, a = 8.75 cm (us)", 1e6 * ppk.itd_woodworth(90), 656, 1)
    check("SP-011", "low-frequency ITD at 90 deg, a = 8.75 cm (us)", 1e6 * ppk.itd_low_frequency(90), 765, 1)
    for az, want in ((1, 1.5), (90, 1.17)):       # 3 sin / (angle + sin): the ratio of the low-frequency limit to Woodworth's formula
        check("SP-011", f"low-frequency limit over Woodworth at {az} deg", 3 * math.sin(math.radians(az)) / (math.radians(az) + math.sin(math.radians(az))), want, 0.005)


    # --- run 2 (2026-12-22): dose, monitoring level, thresholds.
    # Independent reference values (published figures): the three peak conversions (directive footnotes), 88 dB(A)/4 h and
    # 100 dB(A)/15 min (NIOSH table), the OSHA 2 h example, 1.6 and 0.51 Pa2h (WHO-ITU), 82 dB(A) (EBU), 17.8 kHz (band edge).
    # The other checks only guard the arithmetic that the entries print.
    published("pa_to_db", "HH-005", "200 Pa peak re 20 uPa (dB), directive footnote 140", ppk.pa_to_db(200), 140.0, 0.05)
    published("pa_to_db", "HH-005", "140 Pa peak (dB), directive footnote 137", ppk.pa_to_db(140), 137.0, 0.15)
    published("pa_to_db", "HH-005", "112 Pa peak (dB), directive footnote 135", ppk.pa_to_db(112), 135.0, 0.05)
    published("dose_percent", "HH-005", "dose of 88 dB(A) for 4 h, 3 dB rule (%)", ppk.dose_percent(88, 4), 100.0, 0.5)
    check("HH-005", "dose of 85 dB(A) for 10 h (%)", ppk.dose_percent(85, 10), 125.0, 0.01)
    check("HH-005", "dose of 79 dB(A) for 8 h (%)", ppk.dose_percent(79, 8), 25.0, 0.2)
    check("HH-005", "dose of 79 dB(A) for 10 h (%)", ppk.dose_percent(79, 10), 31.0, 0.5)
    published("permitted_hours", "HH-005", "time to 100% at 100 dB(A), 3 dB rule (min)", 60 * ppk.permitted_hours(100), 15.0, 0.3)
    published("permitted_hours", "HH-005", "OSHA 5 dB rule: hours at 100 dB(A), published example 2 h", ppk.permitted_hours(100, criterion=90, exchange=5), 2.0, 1e-9)
    published("sound_exposure_pa2h", "HH-006", "80 dB(A) for 40 h (Pa2h), WHO-ITU figure 1.6", ppk.sound_exposure_pa2h(80, 40), 1.6, 0.001)
    published("sound_exposure_pa2h", "HH-006", "75 dB(A) for 40 h (Pa2h), WHO-ITU figure 0.51", ppk.sound_exposure_pa2h(75, 40), 0.51, 0.005)
    published("ebu_listening_level", "LP-004", "EBU listening level, 2 channels (dB(A)), published 82", ppk.ebu_listening_level(2), 82.0, 0.02)
    check("LP-004", "EBU listening level, 5 channels (dB(A))", ppk.ebu_listening_level(5), 78.0, 0.02)
    check("LP-046", "8 dB as an energy ratio", 10 ** 0.8, 6.3, 0.02)
    check("LP-046", "8 dB under the 5 dB rule (ratio of permitted time)", 2 ** (8 / 5), 3.0, 0.05)
    check("HM-054", "ERB at 1420 Hz (Hz)", ppk.erb_hz(1420), 178, 0.5)
    check("HM-054", "Zwicker-Terhardt critical bandwidth at 1420 Hz (Hz)", ppk.cbw_zwicker_terhardt(1420), 214, 0.5)
    check("SP-114", "Woodworth ITD slope at 0 deg, a = 8.75 cm (us per degree)", 1e6 * ppk.itd_slope_per_degree(0), 8.9, 0.02)
    check("SP-114", "ITD slope at 90 deg relative to 0 deg", ppk.itd_slope_per_degree(90) / ppk.itd_slope_per_degree(0), 0.5, 1e-9)
    check("SP-114", "low-frequency ITD slope at 0 deg, a = 8.75 cm (us per degree)", 1e6 * ppk.itd_lf_slope_per_degree(0), 13.4, 0.05)
    check("SP-114", "low-frequency ITD slope at 90 deg (us per degree)", 1e6 * ppk.itd_lf_slope_per_degree(90), 0.0, 1e-9)
    check("SP-114", "low-frequency slope equals a finite difference of SP-011 at 30 deg (us per degree)",
          1e6 * (ppk.itd_low_frequency(30.5) - ppk.itd_low_frequency(29.5)), 1e6 * ppk.itd_lf_slope_per_degree(30), 0.001)
    check("HH-005", "exact equal energy for 88 dB(A) over 4 h (%)", 100 * 0.5 * 10 ** 0.3, 99.8, 0.05)
    check("SP-114", "one sample at 48 kHz (us)", 1e6 / 48000, 20.8, 0.05)
    check("SP-114", "one sample at 44.1 kHz (us)", 1e6 / 44100, 22.7, 0.05)
    check("BC-102", "lower edge of the 20 kHz third-octave band (kHz)", 20.0 / 2 ** (1 / 6), 17.8, 0.05)
    check("LP-042", "Spotify example: -20 LUFS with -5 dBFS peak, 1 dB kept free (LUFS)", -20 + (5 - 1), -16, 1e-9)

    # --- run 3, stage 1 (2026-12-22): numbers that follow by arithmetic from statements the research agents confirmed at sources
    mu, ra, ral, rk = 100.0, 62.5e3, 100e3, 1.5e3                                           # 12AX7 data-sheet values, DP-TUBE-006
    check("DP-TUBE-006", "12AX7 stage gain, bypassed cathode, 100 k load", mu * ral / (ral + ra), 61.5, 0.1)
    check("DP-TUBE-006", "12AX7 stage gain, unbypassed (Rk 1.5 k)", mu * ral / (ral + ra + rk * (mu + 1)), 31.8, 0.1)
    check("DP-TUBE-006", "Miller input capacitance (pF)", 1.6 + 1.7 * 61, 105, 0.5)
    check("DP-TUBE-006", "cathode-bypass corner, 0.68 uF with 1.5 k (Hz)", 1 / (2 * math.pi * 1.5e3 * 0.68e-6), 156, 0.5)
    rsrc = (360.0 - 328.0) / (0.138 - 0.084)
    check("DP-TUBE-011", "effective source resistance of the 5E3 supply example (ohm)", rsrc, 590, 5)
    check("DP-TUBE-011", "its time constant with 16 uF (ms)", 590 * 16e-6 * 1e3, 10, 1)
    check("DP-XFMR-004", "bass corner, 10 H with 610 ohm (Hz)", 610 / (2 * math.pi * 10), 10, 0.5)
    check("DP-XFMR-004", "leakage corner, 20 mH with 6.6 k (kHz)", 6600 / (2 * math.pi * 0.020) / 1e3, 52.5, 0.1)
    published("", "DP-TAPE-021", "spacing loss, 100 uin at 0.5 mil wavelength (dB), published 10.92", 54.6 * 2.54 / 12.7, 10.92, 0.01)
    check("DP-TAPE-021", "20 log10 of exp(2 pi) (dB per wavelength of spacing)", 20 * math.log10(math.exp(2 * math.pi)), 54.6, 0.05)
    check("DP-TAPE-031", "print-through peak for 50 um layer distance at 15 ips (kHz)", 381.0 / (2 * math.pi * 0.050) / 1e3, 1.2, 0.02)
    check("DP-TAPE-032", "16-track against 24-track width, 70 vs 37 mil (dB)", 10 * math.log10(70 / 37), 2.8, 0.05)
    check("DP-TAPE-001", "wavelength at 15 ips, 20 kHz (um)", 381.0 / 20e3 * 1e3, 19, 0.1)
    check("DP-COMP-002", "10-90 % rise time in time constants (ln 9)", math.log(9), 2.2, 0.01)
    check("DP-ELEC-002", "diode-clipper corner, 2.2 k with 10 nF (kHz)", 1 / (2 * math.pi * 2.2e3 * 10e-9) / 1e3, 7.2, 0.05)
    check("DP-AIR-002", "characteristic impedance at 20 C (rayl)", 1.2041 * 343.21, 413, 0.5)
    a1k, a10k, a16k = (100 * ppk.air_absorption_db_per_m(f, 20, 50) for f in (1000, 10000, 16000))
    check("DP-AIR-011", "absorption at 1 kHz, 20 C / 50 % (dB/100 m)", a1k, 0.47, 0.01)
    check("DP-AIR-011", "absorption at 10 kHz, 20 C / 50 % (dB/100 m)", a10k, 15.9, 0.1)
    check("DP-AIR-011", "absorption at 16 kHz over 10 m (dB)", a16k / 10, 3.6, 0.1)
    check("DP-AIR-011", "exponent of the rise between 1 and 10 kHz", math.log10(a10k / a1k), 1.5, 0.05)
    for f, rh in ((1000, 4), (4000, 10), (10000, 19)):
        check("DP-AIR-011", f"humidity of maximum absorption at {f} Hz, 20 C (% RH)", ppk.rh_of_max_absorption(f), rh, 1.0)
    check("DP-AIR-021", "shock distance, 1 kHz at 120 dB SPL (m)", ppk.shock_distance_m(120, 1000), 230, 3)
    check("DP-AIR-021", "shock distance, 10 kPa amplitude at 500 Hz (m)", 1.204 * 343.0 ** 3 / (1.2 * 2 * math.pi * 500 * 1e4), 1.3, 0.02)
    check("DP-AIR-022", "Fubini fundamental at sigma 1", 2 * bessel_j(1, 1.0), 0.88, 0.005)
    for spl, f, want, tol in ((80, 1000, 0.08, 0.005), (90, 1000, 0.26, 0.01), (100, 1000, 0.8, 0.02), (110, 1000, 2.6, 0.05),
                              (100, 100, 1.3, 0.1), (100, 10000, 0.24, 0.01)):
        check("DP-AIR-023", f"Gol'dberg number at {spl} dB SPL, {f} Hz", ppk.goldberg_number(spl, f), want, tol)
    sig = 10.0 / ppk.shock_distance_m(100, 1000)
    check("DP-AIR-023", "sigma for 10 m at 100 dB SPL, 1 kHz", sig, 0.004, 0.0005)
    check("DP-AIR-023", "2nd harmonic there (dB re fundamental)", 20 * math.log10(sig / 2), -53, 0.5)
    fs_, qes_, qts_ = ppk.ts_small_signal(0.030, 0.14e-3, 13.2, 15.4, 9.86)                 # third-party data set of DP-SPK-011
    check("DP-SPK-001", "fs from Mms and Cms (Hz), database lists 77", fs_, 77.7, 0.1)
    check("DP-SPK-001", "Qes from the lumped parameters, database lists 0.80", qes_, 0.81, 0.01)
    check("DP-SPK-001", "Qts, database lists 0.74", qts_, 0.75, 0.01)
    check("DP-SPK-002", "impedance at resonance, 13.2 ohm, Qms 9.86, Qes 0.80 (ohm)", ppk.impedance_peak_ohm(13.2, 9.86, 0.80), 176, 1)
    check("DP-SPK-003", "ka = 1 for a nominal 12 inch diameter (Hz)", 343.0 / (2 * math.pi * 0.15), 360, 5)
    check("DP-SPK-003", "ka = 1 for Sd 507 cm2 (Hz)", 343.0 / (2 * math.pi * math.sqrt(507e-4 / math.pi)), 430, 2)
    check("DP-SPK-012", "sensitivity spread of DP-SPK-010 (dB)", 102 - 92.3, 9.7, 1e-9)
    check("DP-SPK-022", "copper resistance rise 20 to 200 C at 0.393 %/C (%)", 0.393 * 180, 72, 2)
    check("DP-SPK-022", "sensitivity loss for +72 % resistance (dB)", 20 * math.log10(1.72), 4.7, 0.02)
    check("DP-SPK-030", "load imprint at fs, Rout 8 ohm (dB)", ppk.amp_load_imprint_db(60, 7, 8), 5.5, 0.05)
    check("DP-SPK-030", "load imprint in the treble, Rout 8 ohm (dB)", ppk.amp_load_imprint_db(30, 7, 8), 4.6, 0.05)
    check("DP-SPK-030", "load imprint at fs, Rout 100 ohm (dB)", ppk.amp_load_imprint_db(60, 7, 100), 15, 0.3)
    check("DP-SPK-030", "load imprint in the treble, Rout 100 ohm (dB)", ppk.amp_load_imprint_db(30, 7, 100), 11, 0.1)
    w82 = 2 * math.pi * 82.0
    rms_ = 2 * math.pi * fs_ * 0.030 / 9.86
    x_per_volt = (15.4 / 13.2) / math.hypot(1 / 0.14e-3 - w82 ** 2 * 0.030, w82 * (rms_ + 15.4 ** 2 / 13.2))
    check("DP-SPK-011", "power into 16 ohm nominal for 0.8 mm peak excursion at 82 Hz (W)", (0.8e-3 / x_per_volt / math.sqrt(2)) ** 2 / 16, 1.5, 0.05)
    check("DP-SPK-022", "copper resistance rise for +100 C (%)", 0.393 * 100, 39, 0.5)
    check("DP-SPK-022", "current loss for +39 % resistance (dB)", 20 * math.log10(1.39), 2.9, 0.05)
    check("DP-SPK-026", "fall of fs for 5 % more compliance (%)", 100 * (1 - 1 / math.sqrt(1.05)), 2.4, 0.05)
    check("DP-ROOM-001", "Sabine constant 24 ln 10 / c (s/m)", 24 * math.log(10) / 343.0, 0.161, 0.0005)
    check("DP-ROOM-006", "baffle step for a 0.61 m baffle (Hz)", 115 / 0.61, 190, 2)
    check("DP-ROOM-031", "delay length for 0.15 modes per Hz, fs 50 kHz, T60 1 s (samples)", 0.15 * 1.0 * 50000, 7500, 1e-9)

    # --- collected driver table (DP-SPK-013) and its agreement with the small table of DP-SPK-010
    import csv, re, statistics
    data = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    drv = list(csv.DictReader(open(os.path.join(data, "speaker_drivers.csv"), encoding="utf-8", newline="")))
    der = list(csv.DictReader(open(os.path.join(data, "speaker_drivers_derived.csv"), encoding="utf-8", newline="")))
    small = list(csv.DictReader(open(os.path.join(data, "guitar_speakers.csv"), encoding="utf-8", newline="")))
    check("DP-SPK-013", "rows of the driver table", len(drv), 349, 0)
    check("DP-SPK-013", "makes in the driver table", len(set(d["brand"] for d in drv)), 13, 0)
    keys = ("fs_hz", "re_ohm", "qms", "qes", "qts", "vas_l", "mms_g", "cms_mm_per_n", "bl_tm", "sd_cm2")
    check("DP-SPK-013", "rows with a complete small-signal set", sum(1 for d in drv if all(d[k] for k in keys)), 144, 0)
    check("DP-SPK-013", "rows flagged as inconsistent", sum(1 for d in der if d["flag"]), 7, 0)
    devs = [abs(v) for d in drv for v in ppk.driver_recomputed(d)[1].values()]
    check("DP-SPK-013", "median disagreement inside the published driver sets, the data against itself (%)", 100 * statistics.median(devs), 0.5, 0.5)
    matched = 0
    for srow in small:
        brand, model = srow["model"].split(" ", 1)
        for imp in srow["impedance_ohm"].split(" or "):
            hit = [d for d in drv if d["brand"] == brand and re.sub(r"-(4|8|16)$", "", d["model"]) == model
                   and d["impedance_ohm"] == imp and d["nominal_diameter_in"] == "12"]
            if len(hit) == 1 and abs(float(hit[0]["fs_hz"]) - float(srow["fs_hz"])) <= 0.1 \
                    and abs(float(hit[0]["sensitivity_db_1w_1m"]) - float(srow["sensitivity_db_1w_1m"])) <= 0.35 \
                    and float(hit[0]["rated_power_w"]) == float(srow["power_w"]) and float(hit[0]["voice_coil_in"]) == float(srow["voice_coil_in"]):
                matched += 1
    check("DP-SPK-010", "impedance versions of guitar_speakers.csv found with equal figures in speaker_drivers.csv", matched, 15, 0)

    # --- collected cabinet table (DP-SPK-034)
    cab = list(csv.DictReader(open(os.path.join(data, "cabinets.csv"), encoding="utf-8", newline="")))
    cder = {(d["brand"], d["model"]): d for d in csv.DictReader(open(os.path.join(data, "cabinets_derived.csv"), encoding="utf-8", newline=""))}
    check("DP-SPK-034", "rows of the cabinet table", len(cab), 139, 0)
    check("DP-SPK-034", "makes in the cabinet table", len(set(d["brand"] for d in cab)), 26, 0)
    check("DP-SPK-034", "rows with outer dimensions", sum(1 for d in cab if d["height_mm"] and d["width_mm"] and d["depth_mm"]), 133, 0)
    check("DP-SPK-034", "rows with a wall thickness", sum(1 for d in cab if d["wall_thickness_mm"]), 31, 0)
    check("DP-SPK-034", "rows with an internal volume", sum(1 for d in cab if d["internal_volume_l"]), 0, 0)
    check("DP-SPK-034", "rows read on the maker's own page", sum(1 for d in cab if d["source_kind"] == "maker"), 123, 0)
    check("DP-SPK-034", "rows with assumed axes", sum(1 for d in cab if d["axes"] == "assumed"), 29, 0)
    check("DP-SPK-034", "rows with doubtful axis labels", sum(1 for d in cab if d["axes"] == "doubtful"), 2, 0)
    for cfg, want in (("1x12", (445, 521, 279, 13, 64)), ("2x12", (559, 740, 305, 26, 127)), ("4x12", (762, 760, 358, 43, 206))):
        g = [d for d in cab if d["application"] == "guitar" and d["type"] == "cabinet" and d["configuration"] == cfg and (d["brand"], d["model"]) in cder]
        for k, w in zip(("height_mm", "width_mm", "depth_mm", "weight_kg"), want):
            check("DP-SPK-034", f"median {k} of guitar {cfg} cabinets", statistics.median(float(d[k]) for d in g if d[k]), w, 0.5)
        check("DP-SPK-034", f"median outer volume of guitar {cfg} cabinets (l)", statistics.median(float(cder[(d["brand"], d["model"])]["outer_volume_l"]) for d in g), want[4], 0.5)
    wpl = [float(d["weight_per_litre_kg"]) for d in cder.values() if d["weight_per_litre_kg"]]
    check("DP-SPK-034", "median weight per litre of outer volume (kg/l)", statistics.median(wpl), 0.20, 0.006)

    # --- estimated internal cabinet dimensions (DP-SPK-035)
    est = list(csv.DictReader(open(os.path.join(data, "cabinets_estimated.csv"), encoding="utf-8", newline="")))
    check("DP-SPK-035", "rows with an estimate", len(est), 30, 0)
    shares = [float(d["est_inner_to_outer_volume"]) for d in est]
    check("DP-SPK-035", "median share of the gross internal in the outer volume (%)", 100 * statistics.median(shares), 80, 0.6)
    check("DP-SPK-035", "smallest share (%)", 100 * min(shares), 70, 0.6)
    check("DP-SPK-035", "largest share (%)", 100 * max(shares), 85, 0.6)
    check("DP-SPK-035", "rows with a matched driver", sum(1 for d in est if d["driver_matched"]), 0, 0)
    ppc = [d for d in cab if d["brand"] == "Orange" and d["model"] == "PPC412"][0]
    inner = [float(ppc[k]) - 2 * float(ppc["wall_thickness_mm"]) for k in ("height_mm", "width_mm", "depth_mm")]
    row = [d for d in est if d["brand"] == "Orange" and d["model"] == "PPC412"][0]
    check("DP-SPK-035", "gross internal volume of one 4x12 recomputed here (l)", inner[0] * inner[1] * inner[2] / 1e6, float(row["est_gross_inner_volume_l"]), 0.06)
    check("DP-SPK-035", "its lowest axial mode recomputed here (Hz)", 343.0 / (2 * max(inner) / 1000), min(float(row[k]) for k in ("est_first_mode_height_hz", "est_first_mode_width_hz", "est_first_mode_depth_hz")), 0.6)

    # --- run 3, stage 2: collected device tables
    def table(name):
        return list(csv.DictReader(open(os.path.join(data, name), encoding="utf-8", newline="")))
    tapes, mach, pts, sets, chk = table("tapes.csv"), table("tape_machines.csv"), table("tube_datasheet_points.csv"), table("tube_model_sets.csv"), table("tube_model_check.csv")
    check("DP-TAPE-034", "rows of the tape table", len(tapes), 594, 0)
    check("DP-TAPE-034", "figures read twice that agree", len({(d["tape"], d["sheet"], d["speed_ips"], d["quantity"], d["frequency_hz"], d["unit"]) for d in tapes if d["readings"] == "two readings agree"}), 169, 0)
    check("DP-TAPE-034", "figures read twice that differ", sum(1 for d in tapes if d["readings"].startswith("readings differ")), 0, 0)
    for tape, sheet, want in (("SM 900", "EMTEC/BASF data sheet", (14.0, 14.0, 11.5)), ("SM 911", "EMTEC/BASF data sheet", (13.0, 12.5, 10.0)), ("SM 468", "RMGI data sheet", (12.0, 12.0, 7.5))):
        for speed, w in zip(("30", "15", "7.5"), want):
            got = [float(d["value"]) for d in tapes if d["tape"] == tape and d["sheet"] == sheet and d["speed_ips"] == speed and d["quantity"] == "mol" and d["frequency_hz"] == "1000" and d["unit"] == "dB"]
            check("DP-TAPE-034", f"MOL of {tape} at {speed} ips (dB re 320 nWb/m)", got[0] if len(got) == 1 else float("nan"), w, 1e-9)
    sm911 = [float(d["value"]) for d in tapes if d["tape"] == "SM 911" and d["sheet"] == "EMTEC/BASF data sheet" and d["speed_ips"] == "15" and d["quantity"] == "sol" and d["frequency_hz"] == "10000"]
    check("DP-TAPE-011", "SOL of SM 911 at 10 kHz, 15 ips, as read again in stage 2 (dB)", sm911[0], 10.5, 1e-9)
    check("DP-TAPE-035", "rows of the machine table", len(mach), 172, 0)
    check("DP-TUBE-015", "rows of the tube table", len(pts), 233, 0)
    ef86 = [d for d in pts if d["family"] == "EF86" and d["operation"].startswith("characteristics") and d["vg2_v"]]
    for d in ef86:   # the printed cathode resistor must give the printed grid bias: (Ia + Ig2) * Rk = -Vg1
        check("DP-TUBE-015", f"EF86 at {d['vg1_v']} V: bias from the printed cathode resistor (V)", (float(d["ia_ma"]) + float(d["ig2_ma"])) * float(d["rk_ohm"]) / 1000, -float(d["vg1_v"]), 0.01)
    check("DP-TUBE-015", "EF86 characteristics rows with screen voltage", len(ef86), 2, 0)
    c6550 = {d["vg1_v"] for d in pts if d["tube"] == "6550C" and d["vg1_v"] and d["va_v"] == "600"}
    a6550 = {d["vg1_v"] for d in pts if d["tube"] == "6550A" and d["va_v"] == "600"}
    check("DP-TUBE-015", "bias of the 6550C minus bias of the 6550A at 600 V plate, 300 V screen (V)", float(min(c6550)) - float(min(a6550)), -22.5, 1e-9)
    check("DP-TUBE-015", "6550A at 600 V: idle plate dissipation if the 100 mA were one tube (W); the limit is 42 W", 600 * 0.100, 60, 1e-9)
    check("DP-TUBE-015", "tube types", len({d["family"] for d in pts}), 28, 0)
    check("DP-TUBE-016", "published sets", len(sets), 36, 0)
    check("DP-TUBE-016", "comparisons of model and data sheet", len(chk), 92, 0)
    check("DP-TUBE-016", "of these at rows 'characteristics' (53 of the first version and one triode-connected EL34)", sum(1 for d in chk if d["sheet_operation"].startswith("characteristics")), 54, 0)
    check("DP-TUBE-016", "comparisons at push-pull rows, currents halved", sum(1 for d in chk if d["tubes_in_sheet_row"] == "2"), 22, 0)
    check("DP-TUBE-016", "comparisons at rows of the 6550C (left out, DP-TUBE-015)", sum(1 for d in chk if d["sheet_tube"] == "6550C"), 0, 0)
    check("DP-TUBE-016", "comparisons at points with worked-out voltages", sum(1 for d in chk if d["derived_from"]), 12, 0)
    check("DP-TUBE-016", "of these with a cathode resistor instead of a grid voltage", sum(1 for d in chk if d["derived_from"].startswith("cathode bias")), 8, 0)

    def deviation_range(column, family, author, year, model_family, worked_out=False):
        values = [float(d[column]) for d in chk if d[column] and bool(d["derived_from"]) == worked_out
                  and (d["family"], d["set_author"], d["set_year"], d["model_family"]) == (family, author, year, model_family)]
        return min(values), max(values)

    koren, reefman = "Norman L. Koren", "Derk Reefman"
    for key, lo, hi in ((("6L6GC", koren, "1996", "koren_pentode"), -2, 13), (("6550", koren, "1996", "koren_pentode"), -6, 15),
                        (("6550", koren, "2001", "koren_pentode"), -12, 4), (("EL34", koren, "1996", "koren_pentode"), -9, 13),
                        (("KT88", koren, "1996", "koren_pentode"), -11, 24), (("6L6GC", reefman, "2013", "koren_triode_half_scale"), 1, 1),
                        (("EL34", reefman, "2013", "koren_triode_half_scale"), -14, -14), (("6SL7", reefman, "2014", "koren_triode_half_scale"), -23, 21)):
        got = deviation_range("ia_deviation_pct", *key)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}: smallest plus largest deviation of the plate current, printed voltages (%)", got[0] + got[1], lo + hi, 0)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}: span of the deviations (%)", got[1] - got[0], hi - lo, 0)
    for key, lo, hi in ((("6L6GC", koren, "1996", "koren_pentode"), 36, 119), (("EL34", koren, "1996", "koren_pentode"), -70, -62),
                        (("6550", koren, "1996", "koren_pentode"), -5, 70), (("6550", koren, "2001", "koren_pentode"), -65, 0),
                        (("KT88", koren, "1996", "koren_pentode"), -99, 164)):
        got = deviation_range("ig2_deviation_pct", *key)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}: smallest plus largest deviation of the screen current, printed voltages (%)", got[0] + got[1], lo + hi, 0)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}: span of these deviations (%)", got[1] - got[0], hi - lo, 0)
    for column, key, lo, hi, n in (("ia_deviation_pct", ("EL34", koren, "1996", "koren_pentode"), 0, 32, 9),
                                   ("ig2_deviation_pct", ("EL34", koren, "1996", "koren_pentode"), -100, -61, 9),
                                   ("ia_deviation_pct", ("EL34", reefman, "2013", "koren_triode_half_scale"), -16, -16, 2),
                                   ("ia_deviation_pct", ("EF86", reefman, "2014", "koren_triode_half_scale"), -47, -47, 1)):
        got = deviation_range(column, *key, worked_out=True)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}, worked-out voltages: smallest plus largest of {column}", got[0] + got[1], lo + hi, 0)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}, worked-out voltages: span of {column}", got[1] - got[0], hi - lo, 0)
        check("DP-TUBE-016", f"{key[0]}, {key[1]} {key[2]}, worked-out voltages: comparisons with {column}",
              sum(1 for d in chk if d[column] and d["derived_from"] and (d["family"], d["set_author"], d["set_year"], d["model_family"]) == key), n, 0)
    kg2 = {ppk.model_parameters(d["parameters"])["KG2"] for d in sets if d["model_family"] == "koren_pentode"}
    check("DP-TUBE-016", "KG2 values of Koren's pentode sets other than 4200 and 4500", len(kg2 - {4200.0, 4500.0}), 0, 0)
    # two rows of the first version step by step: Koren's 12AX7 set of 1996 (MU 100, EX 1.4, KG1 1060, KP 600, KVB 300) and Reefman's 12AU7
    # set (MU 20.73, EX 1.350, KG1 751.3, KP 85.3, KVB 992; his form of the equation has no factor 2)
    e1 = (250.0 / 600.0) * math.log(1.0 + math.exp(600.0 * (1.0 / 100.0 - 2.0 / math.sqrt(300.0 + 250.0 ** 2))))
    check("DP-TUBE-016", "12AX7, Koren 1996, 250 V / -2 V step by step (mA)", 1000.0 * 2.0 * e1 ** 1.4 / 1060.0, 0.952, 0.0005)
    e1 = (250.0 / 85.3) * math.log(1.0 + math.exp(85.3 * (1.0 / 20.73 - 8.5 / math.sqrt(992.0 + 250.0 ** 2))))
    check("DP-TUBE-016", "12AU7, Reefman, 250 V / -8.5 V step by step, without the factor 2 (mA)", 1000.0 * e1 ** 1.35 / 751.3, 9.76, 0.005)
    rows_12au7 = [d for d in chk if d["family"] == "12AU7" and d["set_author"] == reefman and d["va_v"] == "250" and d["vg1_v"] == "-8.5"]
    check("DP-TUBE-016", "the same point in the table, summed over the sheets that print it (mA)", sum(float(d["ia_model_ma"]) for d in rows_12au7), 9.76 * len(rows_12au7), 0.02)
    check("DP-TUBE-016", "sheets that print that point", len(rows_12au7), 3, 0)
    kt88 = ppk.model_parameters([d for d in sets if d["family"] == "KT88" and d["model_family"] == "koren_pentode"][0]["parameters"])
    check("DP-TUBE-016", "KT88 cathode-bias row with its screen at 270 V against the cathode: deviation of the plate current (%)",
          100 * (ppk.koren_point(kt88, 521.0, -30.0, 270.0, 1.0)["ia_ma"] / 64.0 - 1), -23, 0.5)
    # one row with printed voltages worked out step by step: Koren's 6L6GC set (MU 8.7, EX 1.35, KG1 1460, KG2 4500, KP 48, KVB 12) at
    # 360 V plate, 270 V screen and -22.5 V grid, a push-pull row that prints 88 mA for two tubes
    e1 = (270.0 / 48.0) * math.log(1.0 + math.exp(48.0 * (1.0 / 8.7 - 22.5 / 270.0)))
    ia_by_hand = 1000.0 * e1 ** 1.35 / 1460.0 * 2.0 * math.atan(360.0 / 12.0)
    ig2_by_hand = 1000.0 * (270.0 / 8.7 - 22.5) ** 1.35 / 4500.0
    check("DP-TUBE-016", "6L6GC at 360/270/-22.5 V step by step: effective voltage E1 (V)", e1, 9.65, 0.005)
    check("DP-TUBE-016", "the same: plate current (mA)", ia_by_hand, 44.9, 0.05)
    check("DP-TUBE-016", "the same: screen current (mA)", ig2_by_hand, 4.02, 0.005)
    by_hand = [d for d in chk if (d["family"], d["va_v"], d["vg2_v"], d["vg1_v"], d["sheet_operation"]) == ("6L6GC", "360", "270", "-22.5", "push-pull class AB1, two tubes")]
    check("DP-TUBE-016", "rows of the table for that point (the sheet has two columns with it)", len(by_hand), 2, 0)
    check("DP-TUBE-016", "plate current of the model in the table (mA)", float(by_hand[0]["ia_model_ma"]), ia_by_hand, 0.05)
    check("DP-TUBE-016", "screen current of the model in the table (mA)", float(by_hand[0]["ig2_model_ma"]), ig2_by_hand, 0.005)
    check("DP-TUBE-016", "plate current of the sheet per tube in the table (mA)", float(by_hand[0]["ia_sheet_ma"]), 88 / 2, 0)
    # one row with worked-out voltages, step by step: EL34 in push-pull with cathode bias; the sheet prints a supply of 375 V, 260 ohm per
    # tube, a shared screen resistor of 470 ohm, and for two tubes 150 mA plate and 25 mA screen current. Koren's EL34 set: MU 11, EX 1.35,
    # KG1 650, KP 60, KVB 24
    cathode_v = 260.0 * (150.0 + 25.0) / 2.0 / 1000.0
    screen_v = 375.0 - 470.0 * 25.0 / 1000.0 - cathode_v
    plate_v = 375.0 - cathode_v
    e1 = (screen_v / 60.0) * math.log(1.0 + math.exp(60.0 * (1.0 / 11.0 - cathode_v / screen_v)))
    ia_by_hand = 1000.0 * e1 ** 1.35 / 650.0 * 2.0 * math.atan(plate_v / 24.0)
    check("DP-TUBE-016", "EL34, cathode bias, 375 V supply: voltage across the cathode resistor (V)", cathode_v, 22.75, 1e-9)
    check("DP-TUBE-016", "the same: screen and plate voltage against the cathode, summed (V)", screen_v + plate_v, 340.5 + 352.25, 1e-9)
    check("DP-TUBE-016", "the same: plate current of Koren's set (mA)", ia_by_hand, 95.3, 0.05)
    worked = [d for d in chk if d["derived_from"].startswith("cathode bias, resistor per tube as printed") and d["vg1_v"] == "-22.75"]
    check("DP-TUBE-016", "rows of the table for that point", len(worked), 1, 0)
    check("DP-TUBE-016", "its voltages in the table: plate, screen, grid, summed (V)", float(worked[0]["va_v"]) + float(worked[0]["vg2_v"]) + float(worked[0]["vg1_v"]), 352.2 + 340.5 - 22.75, 1e-6)
    check("DP-TUBE-016", "plate current of the model in the table (mA)", float(worked[0]["ia_model_ma"]), ia_by_hand, 0.05)
    check("DP-TUBE-016", "plate current of the sheet per tube in the table (mA)", float(worked[0]["ia_sheet_ma"]), 150 / 2, 0)
    same_point = [d for d in chk if (d["family"], d["sheet_maker"], d["va_v"], d["vg2_v"]) == ("EL34", "Mullard", "250", "250") and d["model_family"] == "koren_pentode"]
    check("DP-TUBE-016", "EL34 at 250/250 V: the grid voltage worked out from 106 ohm against the one printed on the same sheet (V)",
          max(float(d["vg1_v"]) for d in same_point) - min(float(d["vg1_v"]) for d in same_point), 0.0, 0.02)
    check("DP-TUBE-016", "rows of the table at that point (one printed, one worked out)", len(same_point), 2, 0)
    k96 = ppk.koren_point(ppk.model_parameters("MU=100;EX=1.4;KG1=1060;KP=600;KVB=300"), 250.0, -2.0)
    check("DP-TUBE-016", "Koren 1996 12AX7 set at 250 V, -2 V (mA); the sheets print 1.2", k96["ia_ma"], 0.95, 0.005)
    k7025 = ppk.koren_point(ppk.model_parameters("MU=103.44;EX=1.245;KG1=1515.4;KP=903.23;KVB=99.2;VCT=0.50"), 250.0, -2.0)
    published("koren_point koren_triode_ia", "DP-TUBE-016", "Koren 2001 7025 set at 250 V, -2 V (mA); the sheets print 1.2", k7025["ia_ma"], 1.2, 0.01)
    published("koren_point koren_triode_ia", "DP-TUBE-016", "its amplification factor there; the sheets print 100", k7025["mu"], 100, 3)
    # DP-TUBE-016: the twelve circuits with worked-out voltages, solved with the model's own currents (the recipes of the table; a damped fixed
    # point: the voltages follow from the currents through the printed resistors, the currents from the model at these voltages)
    import generate_tables as recipes
    settled = {"cathode bias": [], "screen resistor": []}
    for s in table("tube_model_sets.csv"):
        if s["model_family"] not in ("koren_triode", "koren_triode_half_scale", "koren_pentode"):
            continue
        p, as_pentode = ppk.model_parameters(s["parameters"]), s["model_family"] == "koren_pentode"
        scale = 0.5 if s["model_family"] == "koren_triode_half_scale" else 1.0
        for d in table("tube_datasheet_points.csv"):
            key = (d["family"], d["sheet_maker"], d["operation"], d["va_v"], d["vg1_v"], d["rk_ohm"])
            triode_row = d["element"] == "triode" or d["connection"].lower() in ("triode", "triode connected")
            if d["family"] != s["family"] or key not in recipes.DERIVED_POINTS or as_pentode == triode_row:
                continue
            tubes = 2 if "two tubes" in d["operation"] or "currents are for two tubes" in d["note"] else 1
            ia, ig2 = float(d["ia_ma"]), float(d["ig2_ma"] or 0.0)        # of all tubes of the row; the start is the sheet
            for _ in range(3000):
                va, vg2, vg1, _text = recipes.derived_point(dict(d, ia_ma=repr(ia), ig2_ma=repr(ig2) if as_pentode else ""), tubes)
                m = ppk.koren_point(p, va, vg1, vg2 if as_pentode else None, scale)
                ia, ig2 = ia + 0.05 * (m["ia_ma"] * tubes - ia), ig2 + 0.05 * (m.get("ig2_ma", 0.0) * tubes - ig2)
            settled["cathode bias" if d["rk_ohm"] else "screen resistor"].append(100.0 * (ia / float(d["ia_ma"]) - 1.0))
    check("DP-TUBE-016", "worked-out points with a cathode resistor, solved with the model's own currents", len(settled["cathode bias"]), 8, 0)
    check("DP-TUBE-016", "their plate current against the sheet: smallest deviation (%)", min(settled["cathode bias"]), -4.4, 0.1)
    check("DP-TUBE-016", "the same: largest deviation (%)", max(settled["cathode bias"]), 18.5, 0.1)
    with_screen_resistor = sorted(settled["screen resistor"])
    check("DP-TUBE-016", "worked-out points with a printed grid voltage and a screen resistor, solved likewise", len(with_screen_resistor), 4, 0)
    check("DP-TUBE-016", "the one with a screen resistor of 0 ohm stays where the table has it (%)", with_screen_resistor[0], 15.2, 0.1)
    check("DP-TUBE-016", "the three whose resistor carries current: smallest deviation (%)", with_screen_resistor[1], 28.8, 0.1)
    check("DP-TUBE-016", "the same: largest deviation (%)", with_screen_resistor[3], 31.4, 0.1)
    solved_column, solved_here = sorted(float(d["ia_solved_deviation_pct"]) for d in chk if d["ia_solved_deviation_pct"]), sorted(settled["cathode bias"] + settled["screen resistor"])
    check("DP-TUBE-016", "column ia_solved_deviation_pct: rows with a value", len(solved_column), len(solved_here), 0)
    check("DP-TUBE-016", "the same column against the values solved here: largest difference (%)", max(abs(x - y) for x, y in zip(solved_column, solved_here)), 0.0, 0.051)
    check("DP-TUBE-016", "rows with a worked-out point that carry no solved value, or the reverse", sum(1 for d in chk if bool(d["derived_from"]) != bool(d["ia_solved_deviation_pct"])), 0, 0)
    el34 = ppk.model_parameters([x for x in table("tube_model_sets.csv") if x["family"] == "EL34" and x["model_family"] == "koren_pentode"][0]["parameters"])
    shared_v = 130.0 * (150.0 + 23.0) / 1000.0            # one cathode resistor of 130 ohm for both tubes of that row
    plate_side = ppk.koren_point(el34, 355.0 - shared_v, -shared_v, 355.0 - 470.0 * 23.0 / 1000.0 - shared_v)["ia_ma"]
    check("DP-TUBE-016", "EL34 row with a supply of 375 V and 355 V at the plate side: plate current if the screen were fed from the plate side (%)",
          100.0 * (plate_side / 75.0 - 1.0), 3.5, 0.1)
    check("DP-TUBE-002", "spice_number reads the suffixes of a model file", ppk.spice_number("2K") + ppk.spice_number("0.9P") * 1e12, 2000.9, 1e-6)
    check("DP-XFMR-007", "models in the output-transformer table", len(table("output_transformers.csv")), 97, 0)
    check("DP-XFMR-008", "rows with load and power", len(table("tube_loads.csv")), 71, 0)
    check("DP-XFMR-009", "models in the studio-transformer table", len(table("studio_transformers.csv")), 43, 0)

    # --- DP-AMP: modelling guide (file 11)
    amp = {d["designator"]: d for d in table("amp_circuit_values.csv") if d["model"] == "2204"}
    val = lambda k: float(amp[k]["value_si"])  # noqa: E731
    check("DP-AMP-040", "rows of the 2204", len(amp), 61, 0)
    db = lambda x: 20 * math.log10(x)  # noqa: E731
    check("DP-AMP-042", "V1a gain in the bass (dB)", db(ppk.triode_stage_gain(100, 62.5e3, val("R4"), val("R1"))), 27.2, 0.05)
    check("DP-AMP-042", "V1a gain, cathode bypassed (dB)", db(ppk.triode_stage_gain(100, 62.5e3, val("R4"))), 35.8, 0.05)
    check("DP-AMP-042", "V1a lower corner (Hz)", ppk.rc_hz(val("R1"), val("C1")), 87, 0.5)
    check("DP-AMP-042", "V1a upper corner (Hz)", ppk.rc_hz(val("R1"), val("C1")) * ppk.triode_stage_gain(100, 62.5e3, val("R4")) / ppk.triode_stage_gain(100, 62.5e3, val("R4"), val("R1")), 232, 0.5)
    check("DP-AMP-042", "V1b gain (dB)", db(ppk.triode_stage_gain(100, 62.5e3, val("R7"), val("R6"))), 18.6, 0.05)
    check("DP-AMP-042", "V2a gain (dB)", db(ppk.triode_stage_gain(100, 62.5e3, val("R12"), val("R9"))), 32.2, 0.05)
    check("DP-AMP-042", "C8 lower corner (Hz)", ppk.rc_hz(val("R10"), val("C8")), 720, 1)
    check("DP-AMP-042", "C8 upper corner (Hz)", ppk.rc_hz(val("R10") / 2, val("C8")), 1441, 1)
    row2204 = next(r for r in table("amp_tone_stacks.csv") if r["id"] == "marshall_2204")
    stack = lambda f, t, b, m: ppk.tone_stack_db(f, row2204, t, b, m, r_source=0.0)  # noqa: E731
    check("DP-AMP-043", "tone stack at 100 Hz (dB)", stack(100, .5, .1, .5), -4.5, 0.05)
    check("DP-AMP-043", "tone stack at the notch, 710 Hz (dB)", stack(710, .5, .1, .5), -9.5, 0.05)
    check("DP-AMP-043", "tone stack at 5 kHz (dB)", stack(5000, .5, .1, .5), -4.8, 0.05)
    check("DP-AMP-043", "notch with middle at zero, 850 Hz (dB)", stack(850, .5, .1, 0), -15.7, 0.05)
    check("DP-AMP-043", "very high frequency: C10 passes the source to the top of the treble control (dB)", stack(5e7, 1, .1, .5), 0.0, 0.05)
    curves = {r["id"]: r for r in table("amp_tone_stack_curves.csv")}
    for key, hz, level in (("marshall_1959", 632, -8.9), ("marshall_2204", 702, -9.6), ("mesa_rectifier_2ch_red", 778, -15.2), ("mesa_rectifier_3ch_ch3", 580, -10.2), ("soldano_slo100", 601, -10.4),
                           ("peavey_5150", 523, -39.6), ("fender_5f6a", 765, -12.9), ("mesa_mark_iic_plus", 418, -24.6), ("hiwatt_dr103", 291, -26.4)):
        check("DP-AMP-061", f"{key}: notch (Hz)", float(curves[key]["notch_hz"]), hz, 1)
        check("DP-AMP-061", f"{key}: notch level (dB)", float(curves[key]["notch_db"]), level, 0.06)
    for f, follower, plate in ((100, -4.6, -7.7), (710, -9.6, -14.9), (5000, -4.9, -10.9)):
        check("DP-AMP-064", f"2204 stack from 600 ohm at {f} Hz (dB)", ppk.tone_stack_db(f, row2204, .5, .1, .5, r_source=600.0), follower, 0.06)
        check("DP-AMP-064", f"2204 stack from 40 kohm at {f} Hz (dB)", ppk.tone_stack_db(f, row2204, .5, .1, .5, r_source=40e3), plate, 0.06)
    check("DP-AMP-066", "5150 divider in front of the stack (dB)", db(33e3 / (33e3 + 477.5e3)), -24, 0.3)
    svt = dict(next(r for r in table("amp_tone_stacks.csv") if r["id"] == "ampeg_svt"), r_load_ohm="1e9")
    for f, t, b, level in ((20, .1, .1, -20.2), (100, .1, .1, -20.7), (1000, .1, .1, -20.4), (10000, .1, .1, -20.3), (50, .1, 1, -4.9), (50, .1, 0, -30.3), (10000, 1, .1, -0.3), (10000, 0, .1, -45.1)):
        check("DP-AMP-067", f"Ampeg network at {f} Hz, treble {t}, bass {b} (dB)", ppk.tone_stack_db(f, svt, t, b, .5, r_source=0.0), level, 0.06)
    for f, c, henry in ((220, .68e-6, 0.77), (800, .15e-6, 0.26), (3000, .033e-6, 0.085)):
        check("DP-AMP-068", f"coil for {f} Hz (H)", 1 / ((2 * math.pi * f) ** 2 * c), henry, 0.005)
    check("DP-AMP-068", "current into the first cathode: through 56k and the tube against 20 V over 8.06k (mA)", 1e3 * ((135 - 20) / 56e3 + (300 - 180) / 220e3), 1e3 * 20 / 8060, 0.15)
    check("DP-AMP-077", "SVT power from the printed output voltage (W)", 34.6 ** 2 / 4, 300, 1.5)
    check("DP-AMP-077", "SVT load plate to plate (ohm)", (2 * 372 / 34.6) ** 2 * 4, 1850, 5)
    # external reference: voltages printed by the makers against the tube models
    for r in table("amp_stage_check.csv"):
        published("triode_operating_point", "DP-AMP-056", f"{r['stage']}: plate voltage against the drawing (%)", float(r["plate_dev_pct"]), 0, 9)
        if "cold" not in r["stage"]:
            published("triode_operating_point", "DP-AMP-056", f"{r['stage']}: cathode voltage against the drawing (%)", float(r["cathode_dev_pct"]), 0, 15)
    worst = 0.0                                   # the table above is generated: the function itself must still give its voltages
    for r, printed in zip(table("amp_stage_check.csv"), table("amp_stage_voltages.csv")):
        point = ppk.triode_operating_point(*recipes.preamp_set(printed["tube"]), *(float(printed[k]) for k in ("supply_v", "ra_ohm", "rk_ohm", "triodes_on_rk")))
        worst = max(worst, abs(point["plate_v"] - float(r["plate_v_computed"])) / 0.5, abs(point["cathode_v"] - float(r["cathode_v_computed"])) / 0.005)
    check("DP-AMP-056", "computed voltages of that table worked out again, largest difference (half steps of the last digit)", worst, 0.0, 1.001)
    blocks = {n: {r["id"] for r in table(f"amp_{n}.csv")} for n in ("tone_stacks", "phase_inverters", "power_stages")}
    dangling = [i for r in table("amp_recipes.csv") for n, c in (("tone_stacks", "tone_stack_id"), ("phase_inverters", "phase_inverter_id"), ("power_stages", "power_stage_id"))
                for i in r[c].split(" or ") if i and i not in blocks[n]]
    check("DP-AMP-080", "block ids in the recipes that exist in no block table", len(dangling), 0, 0)
    check("DP-AMP-044", "C7 time constant (ms)", val("C7") * (val("R10") + val("R11")) * 1e3, 21, 0.4)
    check("DP-AMP-044", "power-tube coupling time constant (ms)", val("C14") * val("R24") * 1e3, 4.8, 0.05)
    check("DP-AMP-044", "power-tube coupling corner (Hz)", ppk.rc_hz(val("R24"), val("C14")), 33, 0.2)
    check("DP-AMP-044", "feedback divider (dB)", db(val("R23") / (val("R22") + val("R23"))), -27, 0.05)
    check("DP-AMP-044", "presence corner (Hz)", ppk.rc_hz(val("R22") * val("R23") / (val("R22") + val("R23")), val("C17")), 355, 1)
    gd = ppk.kaiser_group_delay_s(100, 8000, 384000)
    check("DP-AMP-021", "taps of one linear-phase filter", 2 * gd * 384000, 308, 1)
    check("DP-AMP-021", "linear phase, both filters (ms)", 2 * gd * 1e3, 0.80, 0.005)
    check("DP-AMP-021", "linear phase, both filters (samples at 48 kHz)", 2 * gd * 48000, 38, 0.5)
    # elliptic low-pass, order 10, 0.1 dB to 20 kHz, 100 dB from 28 kHz (analogue prototype designed with SciPy, roots in rad/s)
    half = [complex(-39324.7, 25718.2), complex(-31044.1, 70757.7), complex(-20023.0, 101890.1), complex(-10531.9, 119651.1), complex(-3217.7, 127402.2)]
    poles = half + [p.conjugate() for p in half]
    zeros = [1j * w * sg for w in (880355.5, 315447.2, 215035.5, 180518.2, 168321.2) for sg in (1, -1)]

    def ell_db(f):
        s, h = 2j * math.pi * f, 1.0
        for z, p in zip(zeros, poles):
            h *= abs((s - z) / z) / abs((s - p) / p)
        return db(h)
    ripple = [ell_db(f) for f in range(20, 20001, 20)]
    check("DP-AMP-021", "elliptic filter: ripple to 20 kHz (dB)", max(ripple) - min(ripple), 0.1, 0.005)
    check("DP-AMP-021", "elliptic filter: worst rejection from 28 kHz (dB) is at least 100", min(-ell_db(f) for f in range(28000, 400000, 50)) >= 99.85, 1, 0)   # relative to DC, which lies 0.1 dB below the pass-band peaks
    for f, ms in ((1000, 0.10), (10000, 0.13), (20000, 0.69)):
        check("DP-AMP-021", f"minimum phase, both filters at {f} Hz (ms)", 2e3 * ppk.analog_group_delay_s(zeros, poles, 2 * math.pi * f), ms, 0.006)
    check("DP-AMP-022", "half a sample at 384 kHz (us)", 0.5 / 384000 * 1e6, 1.3, 0.01)
    check("DP-AMP-023", "one sample at 20 kHz, 48 kHz rate (degrees)", 360 * 20 / 48, 150, 1e-9)
    check("DP-AMP-023", "one sample at 20 kHz, 384 kHz rate (degrees)", 360 * 20 / 384, 19, 0.3)
    check("DP-AMP-023", "one sample at 50 kHz, 384 kHz rate (degrees)", 360 * 50 / 384, 47, 0.2)

    # --- run 3, stage 3, part 2: tables of the hearing stage and facts on artefacts
    cat, mod, tim, fdl = table("perception_catalogue.csv"), table("modulation_thresholds.csv"), table("timbre_words.csv"), table("frequency_dl_model.csv")
    check("HM-168", "rows of the catalogue", len(cat), 649, 0)
    for group, entry, want in (("sound", "HM-168", 141), ("space", "SP-115", 145), ("time_rhythm", "HM-149", 153), ("body", "NE-010", 122),
                               ("head", "SP-035", 36), ("headphones", "SP-074", 52)):
        check(entry, f"catalogue rows of group {group}", sum(1 for d in cat if d["group"] == group), want, 0)
    check("HM-150", "rows of the modulation table", len(mod), 34, 0)
    check("HM-128", "rows of the table of sound words", len(tim), 154, 0)
    check("HM-128", "distinct words in it", len({d["word"] for d in tim}), 69, 0)
    tiers = ("primary", "secondary", "excerpt", "computed", "weak")
    check("HM-168", "rows with a tier outside the five defined ones", sum(1 for d in cat + mod + tim if d["tier"] not in tiers), 0, 0)
    check("HM-168", "rows from abstracts or search excerpts that are not marked excerpt or weak", sum(1 for d in cat + mod + tim if d["mode"] == "snippet" and d["tier"] not in ("excerpt", "weak")), 0, 0)
    check("HM-168", "catalogue rows without figure, address, mode or date", sum(1 for d in cat if not (d["value"] or d["value_low"] or d["value_high"]) or not d["source_url"].startswith("http") or d["mode"] not in ("fetched", "snippet") or not d["accessed"]), 0, 0)
    check("HM-168", "catalogue rows of tier weak (never for a constant)", sum(1 for d in cat if d["tier"] == "weak"), 24, 0)
    known = set()
    kdir = os.path.join(data, "..", "knowledge")
    for name in os.listdir(kdir):
        known |= set(re.findall(r"^- \*\*([A-Z]{2}(?:-[A-Z]{2,5})?-\d{3})\*\*", open(os.path.join(kdir, name), encoding="utf-8").read(), flags=re.M))
    named = {i for d in cat + mod + tim for i in re.findall(r"[A-Z]{2}(?:-[A-Z]{2,5})?-\d{3}", d["related_entry"])}
    check("HM-168", "entries named in the three tables that do not exist", len(named - known), 0, 0)

    def one(quantity, **where):   # the single catalogue value that matches
        hit = [float(d["value"]) for d in cat if d["quantity"] == quantity and all(v in d[k] for k, v in where.items())]
        return hit[0] if len(hit) == 1 else float("nan")

    # HM-169: the model as a regression value, against the generated table and against literature ranges quoted in another source
    check("HM-169", "frequency DL at 1 kHz, 200 ms, 40 dB SL (Hz)", ppk.frequency_dl_hz(1000, 200, 40), 2.50, 0.01)
    check("HM-169", "the same in cents", 1200 * math.log2(1 + ppk.frequency_dl_hz(1000, 200, 40) / 1000), 4.3, 0.05)
    for f, want in ((250, 9.5), (500, 5.9), (2000, 4.2), (4000, 6.9)):
        check("HM-169", f"frequency DL at {f} Hz, 200 ms, 40 dB SL (cents)", 1200 * math.log2(1 + ppk.frequency_dl_hz(f, 200, 40) / f), want, 0.1)
    check("HM-169", "frequency DL at 1 kHz, 10 ms, 40 dB SL (Hz)", ppk.frequency_dl_hz(1000, 10, 40), 14.4, 0.05)
    check("HM-169", "rows of the generated table", len(fdl), 168, 0)
    row = [d for d in fdl if (d["f_hz"], d["duration_ms"], d["level_db_sl"]) == ("1000", "200", "40")][0]
    check("HM-169", "generated table at 1 kHz, 200 ms, 40 dB SL (Hz)", float(row["dl_hz"]), ppk.frequency_dl_hz(1000, 200, 40), 0.005)
    quoted = [d for d in cat if d["quantity"] == "frequency_jnd" and d["source_author_year"] == "Powner 2014" and d["tier"] == "secondary" and d["unit"] == "Hz"]
    check("HM-169", "literature ranges quoted in a thesis (0.5, 1, 2 and 4 kHz at 40 dB SL)", len(quoted), 4, 0)
    missed = [d for d in quoted if not 0.95 * float(d["value_low"]) <= ppk.frequency_dl_hz(float(d["frequency_hz"]), 500, 40) <= 1.05 * float(d["value_high"])]
    published("frequency_dl_hz", "HM-169", "of these, ranges the model misses at 500 ms by more than 5 %", len(missed), 0, 0)
    for sl, dur, want in ((20, 100, 0.38), (80, 500, 0.19), (10, 100, 0.60)):
        check("HM-161", f"frequency DL at 1 kHz, {dur} ms, {sl} dB SL (% of the frequency)", ppk.frequency_dl_hz(1000, dur, sl) / 10, want, 0.005)
    check("HM-161", "frequency DL at 1 kHz, 10 ms, 40 dB SL (%)", ppk.frequency_dl_hz(1000, 10, 40) / 10, 1.44, 0.005)
    check("HM-161", "frequency DL at 4 kHz, 200 ms, 40 dB SL (%)", ppk.frequency_dl_hz(4000, 200, 40) / 40, 0.40, 0.005)
    check("HM-161", "frequency DL at 8 kHz, 200 ms, 40 dB SL (%)", ppk.frequency_dl_hz(8000, 200, 40) / 80, 1.61, 0.01)
    # HM-160: the quoted fit turned into level steps
    for sl, want in ((20, 1.25), (40, 0.93), (60, 0.69), (80, 0.50)):
        check("HM-160", f"level step from dI/I = 0.463*(I/I0)^-0.072 at {sl} dB SL (dB)", ppk.level_dl_db_jesteadt(sl), want, 0.005)
    check("HM-160", "level step for dI/I = 0.1 (dB)", 10 * math.log10(1.1), 0.41, 0.005)
    for weber_db, want in ((-1.5, 2.3), (-11.6, 0.29)):      # the extremes of a table that prints 10 log(dI/I)
        check("HM-160", f"level step for 10 log(dI/I) = {weber_db} dB (dB)", 10 * math.log10(1 + 10 ** (weber_db / 10)), want, 0.03 if want > 1 else 0.005)
    check("HM-160", "coefficient of the quoted fit as it stands in the catalogue", one("level_jnd", unit="coefficient a"), 0.463, 1e-9)
    # HM-149: headline figures as they stand in the catalogue
    check("HM-149", "tempo change noticed with six intervals (%)", one("tempo_jnd", other_condition="6 intervals per sequence", unit="%"), 3, 1e-9)
    check("HM-149", "displaced kick and snare in a groove (ms)", one("onset_asynchrony_threshold", stimulus="kick and snare"), 19, 1e-9)
    check("HM-149", "mean asynchrony between the hands of a pianist (ms)", one("between_hand_asynchrony"), 4.4, 1e-9)
    # HM-150: depths and deviations converted
    check("HM-150", "peak deviation of 0.3 % in cents", 1200 * math.log2(1.003), 5.2, 0.05)
    check("HM-150", "peak deviation of 0.4 % in cents", 1200 * math.log2(1.004), 6.9, 0.05)
    for db, want in ((-17.6, 13.2), (-25.0, 5.6), (-19.0, 11.2), (-20.3, 9.7)):
        check("HM-150", f"modulation index for 20 log m = {db} dB (%)", 100 * 10 ** (db / 20), want, 0.05)
    check("HM-150", "level swing upwards for m = 5.6 % (dB)", 20 * math.log10(1.056), 0.47, 0.01)
    check("HM-150", "level swing upwards for m = 11 % (dB)", 20 * math.log10(1.11), 0.91, 0.01)
    am = sorted(float(d["threshold"]) for d in mod if d["source_author_year"].startswith("Whiteford") and d["tier"] == "primary" and d["modulation"] == "AM")
    check("HM-150", "amplitude-modulation thresholds of the 100-listener study, lowest and highest summed (dB)", am[0] + am[-1], -42.6, 1e-9)
    # SP-035, SP-115: headline figures as they stand in the catalogue
    check("SP-035", "ITD error of the sphere against the manikin (us rms)", one("itd_rms_error_sphere"), 29, 1e-9)
    best_itd = min(float(d["value"]) for d in cat if d["quantity"] == "itd_jnd" and d["source_author_year"].startswith("Brughera") and d["value"])
    check("SP-002", "best ITD threshold in the catalogue (us)", best_itd, 10.8, 1e-9)
    check("SP-035", "sphere error in units of that threshold", one("itd_rms_error_sphere") / best_itd, 2.7, 0.05)
    check("SP-115", "level change of one lateral reflection plus that of both (dB)", sum(float(d["value"]) for d in cat if d["quantity"] == "early_reflection_level_jnd"), 3.63 + 6.23, 1e-9)
    check("SP-115", "level differences of the panning data for 10, 20 and 30 degrees, summed (dB)", sum(float(d["value"]) for d in cat if d["quantity"] == "phantom_shift_level_difference" and "Lee" in d["source_author_year"]), 4.25 + 8.5 + 17, 1e-9)
    # NE-010 and the rows of tier 'computed': the printed fits evaluated again
    for quantity, a, ex in (("cochlear_delay_abr_estimate", 2.37, -0.39), ("cochlear_delay_oae_estimate", 3.19, -0.34)):
        worst = max(abs(ppk.power_law_delay_ms(float(d["frequency_hz"]), a, ex) - float(d["value"])) for d in cat if d["quantity"] == quantity)
        check("NE-010", f"{quantity}: largest difference between the table and the fit evaluated here (ms)", worst, 0.0, 0.006)
    worst = 0.0
    singing = [d for d in cat if d["quantity"].startswith("singing_range_")]
    for d in singing:                 # "notated range C4-A5": the two note names turned into Hz again
        low, high = d["statistic"].replace("notated range ", "").split("-")
        worst = max(worst, abs(ppk.note_hz(low) - float(d["value_low"])), abs(ppk.note_hz(high) - float(d["value_high"])))
    check("NE-010", "singing ranges in the catalogue", len(singing), 6, 0)
    check("NE-010", "singing ranges: largest difference between the table and the note names converted here (Hz)", worst, 0.0, 0.6)
    check("NE-010", "A4 and middle C in equal temperament (Hz), summed", ppk.note_hz("A4") + ppk.note_hz("C4"), 440 + 261.63, 0.005)
    check("HM-168", "catalogue rows of tier computed", sum(1 for d in cat if d["tier"] == "computed"), 18, 0)
    band = {d["frequency_hz"]: float(d["value"]) for d in cat if d["quantity"] == "cochlear_delay_derived_band"}
    check("NE-010", "derived-band latency at 710 Hz minus that at 5700 Hz (ms)", band["710"] - band["5700"], 3.4, 1e-6)
    # AU-081: the table per instrument
    good = [float(d["value"]) for d in cat if d["quantity"] == "monitoring_latency_tolerance" and "rated good" in d["statistic"]]
    fair = [float(d["value"]) for d in cat if d["quantity"] == "monitoring_latency_tolerance" and "rated fair" in d["statistic"]]
    check("AU-081", "rows 'still rated good' (six instruments, two kinds of monitor)", len(good), 12, 0)
    check("AU-081", "largest delay still rated good (ms)", max(good), 27, 1e-9)
    for feet, want in ((4, 3.6), (6, 5.3)):                  # the paper prints 4.5 and 6.75 ms for these distances
        check("AU-081", f"air path of {feet} ft at 343 m/s (ms)", 1000 * feet * 0.3048 / 343.0, want, 0.06)
    check("AU-081", "smallest and largest delay still rated fair, summed (ms)", min(fair) + max(fair), 46, 1e-9)
    # AU-044: low-frequency group delay of a second-order all-pass, and the 35 us of the listening test
    check("AU-044", "all-pass 1 kHz, Q 1: group delay near 0 Hz against 2/(w0*Q) (us)", 1e6 * ppk.allpass2_group_delay_s(1.0, 1000, 1.0), 1e6 * 2 / (2 * math.pi * 1000), 0.01)
    check("AU-044", "f0*Q at which that delay is 35 us (Hz)", 1 / (math.pi * 35e-6), 9095, 1)
    # AU-124: square wave after a first-order high-pass, formula and sample-by-sample simulation
    check("AU-124", "peak rise, corner far above the fundamental (dB)", 20 * math.log10(ppk.square_wave_peak_after_highpass(50.0)), 6.02, 0.005)
    check("AU-124", "peak rise of a clipped 100 Hz tone after a 20 Hz DC blocker (dB)", 20 * math.log10(ppk.square_wave_peak_after_highpass(math.pi * 20 / 100)), 2.3, 0.05)
    check("AU-124", "the same for a clipped 50 Hz tone (dB)", 20 * math.log10(ppk.square_wave_peak_after_highpass(math.pi * 20 / 50)), 3.8, 0.05)
    fs, fc, f0 = 48000.0, 20.0, 100.0
    k = math.exp(-2 * math.pi * fc / fs)
    y = xp = peak = 0.0
    for i in range(int(fs)):          # one-pole high-pass y[n] = k*(y[n-1] + x[n] - x[n-1]) on a square wave; peak of the second half second
        x = 1.0 if (i * f0 / fs) % 1.0 < 0.5 else -1.0
        y = k * (y + x - xp)
        xp = x
        if i > fs / 2:
            peak = max(peak, abs(y))
    check("AU-124", "the 100 Hz case simulated sample by sample at 48 kHz (dB)", 20 * math.log10(peak), 2.3, 0.05)
    check("AU-125", "threshold of -12 dBFS under peaks at -4 dBFS (dB of limiting)", -4 - (-12), 8, 0)
    # AU-049, GD-028
    check("AU-049", "a sixth of the period at 100 Hz (ms)", 1000 / 100 / 6, 1.67, 0.005)
    for order, lo, hi, octaves in ((4, 591, 1691, 1.52), (8, 769, 1301, 0.76)):
        x = ppk.linkwitz_riley_edge(order, 1.0)
        published("linkwitz_riley_edge", "GD-028", f"Linkwitz-Riley order {order} at 1 kHz: low-pass branch 1 dB down (Hz)", 1000 * x, lo, 1.0)
        published("linkwitz_riley_edge", "GD-028", f"order {order}: high-pass branch 1 dB down (Hz)", 1000 / x, hi, 1.5)
        check("GD-028", f"order {order}: width between the two points (octaves)", 2 * math.log2(1 / x), octaves, 0.005)

    # --- run 3, stage 3, part 3: the exact sphere (SP-019) and two own evaluations (SP-036, SP-075)
    a_head, two_pi = 0.0875, 2 * math.pi
    check("SP-013", "head-shadow filter near 0 Hz (linear gain)", abs(ppk.head_shadow_filter(1e-6, 0.0)), 1.0, 1e-9)
    check("SP-013", "head-shadow filter, high-frequency gain facing the ear (dB)", 20 * math.log10(abs(ppk.head_shadow_filter(1e7, 0.0))), 6.02, 0.01)
    check("SP-013", "head-shadow filter, high-frequency gain at 150 deg (dB)", 20 * math.log10(abs(ppk.head_shadow_filter(1e7, 150.0))), -20.0, 0.01)
    check("SP-019", "frequency at which mu = 1 for a = 8.75 cm (Hz)", 343.0 / (two_pi * a_head), 624, 0.5)
    check("SP-019", "sphere, distant source: level facing the source at 20 Hz (dB)", 20 * math.log10(abs(ppk.sphere_pressure(20.0, 0.0))), 0.0, 0.01)
    check("SP-019", "the same at 20 kHz (dB)", 20 * math.log10(abs(ppk.sphere_pressure(20000.0, 0.0))), 6.0, 0.05)
    check("SP-019", "terms of the series at 1 kHz (distant source)", len(ppk.sphere_terms(1000.0)), 19, 2)
    for az in (15, 30, 60, 90):       # low-frequency limit (SP-011)
        delay = cmath.phase(ppk.sphere_interaural(50.0, az)) / (two_pi * 50.0)
        check("SP-011", f"series at 50 Hz, {az} deg: interaural delay over 3(a/c)sin", delay / ppk.itd_low_frequency(az), 1.0, 0.003)
    for az, want, simple in ((30, 268.8, 255.1), (60, 503.8, 441.9), (90, 667.5, 510.2)):   # high frequencies: Woodworth, not 2(a/c)sin
        f, wood = 12000.0, ppk.itd_woodworth(az)
        phase = cmath.phase(ppk.sphere_interaural(f, az))
        phase += two_pi * round((two_pi * f * wood - phase) / two_pi)      # the whole cycles, taken from the ray formula
        check("SP-011", f"series at 12 kHz, {az} deg, distant source: phase delay (us)", 1e6 * phase / (two_pi * f), want, 0.1)
        check("SP-010", f"the same over Woodworth's formula at {az} deg", phase / (two_pi * f) / wood, 1.025, 0.008)
        check("SP-011", f"2(a/c)sin at {az} deg (us)", 2e6 * a_head / 343.0 * math.sin(math.radians(az)), simple, 0.1)
    # SP-019 against printed figures (AARONSON2014: largest excess of the exact ITD over Woodworth's formula, a = 87.5 mm, c = 344 m/s)
    for f, printed, tolerance in ((500.0, 180.0, 2.0), (2000.0, 86.0, 1.0), (5000.0, 51.0, 1.0), (10000.0, 32.0, 1.0)):
        worst = 0.0
        for az in range(5, 91, 5):
            wood = ppk.itd_woodworth(az, 0.0875, 344.0)
            phase = cmath.phase(ppk.sphere_interaural(f, az, 90.0, 0.0875, None, 344.0))
            phase += two_pi * round((two_pi * f * wood - phase) / two_pi)
            worst = max(worst, 1e6 * (phase / (two_pi * f) - wood))
        published("sphere_interaural sphere_pressure sphere_terms", "SP-019", f"largest excess over Woodworth at {f:.0f} Hz against the printed figure (us)", worst, printed, tolerance)

    def sphere_ild(radii, az, f=62.4, ear=100.0):    # level difference of the two ears, source at the given number of radii
        return 20 * math.log10(abs(ppk.sphere_interaural(f, az, ear, a_head, radii * a_head)))

    for radii, want in ((100, 0.26), (5, 5.19), (2, 13.80)):   # the paper that evaluated the series: below about 3 dB, changing, above 10 dB
        check("SP-019", f"largest low-frequency ILD, source {radii} radii away (dB)", max(sphere_ild(radii, az) for az in range(0, 181, 5)), want, 0.01)
    near = cmath.phase(ppk.sphere_interaural(62.4, 90, 100.0, a_head, 1.5 * a_head))
    far = cmath.phase(ppk.sphere_interaural(62.4, 90, 100.0, a_head, None))
    check("SP-019", "low-frequency phase delay at 90 deg: source at 1.5 radii over distant source", near / far, 1.032, 0.001)
    near_rows = {d["distance_radii"]: d for d in table("sphere_near_field.csv")}
    check("SP-019", "table of near sources: rows", len(near_rows), 5, 0)
    for radii, want in ((100, 0.26), (5, 5.19), (2, 13.80)):
        check("SP-019", f"the same table, {radii} radii: largest low-frequency ILD (dB)", float(near_rows[str(radii)]["ild_lf_max_db"]), want, 0.006)
    check("SP-019", "the same table: delay at 90 deg, source at 1.5 radii over distant source", float(near_rows["1.5"]["itd_lf_90deg_re_distant"]), 1.032, 0.001)
    check("SP-019", "the same table: that ratio from its two delays", float(near_rows["1.5"]["itd_lf_90deg_us"]) / float(near_rows["distant"]["itd_lf_90deg_us"]), 1.032, 0.001)

    # SP-036: the two tables of the evaluation; every figure quoted in the entry is worked out again from them
    dh, dhe = table("dummy_head_vs_sphere.csv"), table("dummy_head_vs_sphere_errors.csv")
    check("SP-036", "rows of the table per azimuth (0 to 180 deg in steps of 5)", len(dh), 37, 0)
    check("SP-036", "rows of the table of errors (2 quadrants, 15 third-octave bands)", len(dhe), 30, 0)
    check("SP-036", "Woodworth column against ppk, largest difference (us)",
          max(abs(float(d["itd_woodworth_us"]) - 1e6 * ppk.itd_woodworth(min(int(d["azimuth_deg"]), 180 - int(d["azimuth_deg"])))) for d in dh), 0.0, 0.051)
    check("SP-036", "column of 3(a/c)sin against ppk, largest difference (us)",
          max(abs(float(d["itd_lf_formula_us"]) - 1e6 * ppk.itd_low_frequency(int(d["azimuth_deg"]))) for d in dh), 0.0, 0.051)
    for az in (30, 60, 90):           # sphere column: mean phase delay from 200 to 500 Hz in steps of 25 Hz, source at 1.4 m as in the measurement
        grid = [200.0 + 25.0 * i for i in range(13)]
        mean = sum(cmath.phase(ppk.sphere_interaural(f, az, 90.0, a_head, 1.4)) / (two_pi * f) for f in grid) / len(grid)
        check("SP-036", f"sphere column at {az} deg worked out again (us)", 1e6 * mean, float(dh[az // 5]["itd_lf_sphere_us"]), 0.051)

    def octave_ild(response, az, ear, centre):   # energy average over 13 frequencies of one octave, as in the evaluation
        freqs = [centre * 2 ** (-0.5 + i / 12.0) for i in range(13)]
        left = sum(abs(response(f, abs((az - ear + 180.0) % 360.0 - 180.0))) ** 2 for f in freqs)
        right = sum(abs(response(f, abs((az + ear + 180.0) % 360.0 - 180.0))) ** 2 for f in freqs)
        return 10 * math.log10(left / right)

    check("SP-036", "ILD of the sphere at 60 deg, octave at 1 kHz, worked out again (dB)",
          octave_ild(lambda f, inc: ppk.sphere_pressure(f, inc, a_head, 1.4), 60, 90.0, 1000), float(dh[12]["ild_sphere_1000hz_db"]), 0.006)
    check("SP-036", "ILD of the filter model at 60 deg, octave at 2 kHz, worked out again (dB)",
          octave_ild(lambda f, inc: ppk.head_shadow_filter(f, inc), 60, 100.0, 2000), float(dh[12]["ild_filter_model_2000hz_db"]), 0.006)
    summary_want = []      # (unit, value) of every figure that data/dummy_head_vs_sphere_summary.csv must hold
    def band_rms(quadrant, column, lo, hi):      # rms over the third-octave bands lo..hi of one column of the table of errors
        values = [float(d[column]) for d in dhe if d["quadrant"] == quadrant and lo <= int(d["band_hz"]) <= hi]
        return math.sqrt(sum(v * v for v in values) / len(values))

    for quadrant, column, lo, hi, want in (
            ("front", "sphere90_itd_rms_us", 315, 2500, 19.8), ("front", "sphere90_ild_rms_db", 315, 2500, 2.08),
            ("front", "sphere100_itd_rms_us", 315, 2500, 32.8), ("front", "sphere100_ild_rms_db", 315, 2500, 2.94),
            ("rear", "sphere90_itd_rms_us", 315, 2500, 39.4), ("rear", "sphere90_ild_rms_db", 315, 2500, 2.76),
            ("rear", "sphere100_itd_rms_us", 315, 2500, 41.3), ("rear", "sphere100_ild_rms_db", 315, 2500, 2.26),
            ("front", "sphere90_ild_rms_db", 3150, 8000, 5.31), ("front", "sphere100_ild_rms_db", 3150, 8000, 5.95),
            ("rear", "sphere90_ild_rms_db", 3150, 8000, 5.49), ("rear", "sphere100_ild_rms_db", 3150, 8000, 4.64),
            ("front", "filter90_itd_rms_us", 315, 2500, 38.5), ("front", "rays90_itd_rms_us", 315, 2500, 104.9),
            ("front", "filter90_itd_rms_us", 315, 500, 24.6), ("front", "rays90_itd_rms_us", 315, 500, 148.3),
            ("front", "filter90_ild_rms_db", 315, 2500, 2.68), ("front", "filter90_ild_rms_db", 3150, 8000, 3.00),
            ("front", "filter100_itd_rms_us", 315, 2500, 42.4), ("front", "rays100_itd_rms_us", 315, 2500, 96.9),
            ("front", "filter100_ild_rms_db", 315, 2500, 2.97), ("front", "filter100_ild_rms_db", 3150, 8000, 3.48)):
        check("SP-036", f"{quadrant}, {column}, bands {lo}-{hi} Hz (rms)", band_rms(quadrant, column, lo, hi), want, 0.05 if column.endswith("_us") else 0.005)
        summary_want.append(("us" if column.endswith("_us") else "dB", want))
    check("SP-036", "sphere against manikin here over the published ITD error (SP-035)", band_rms("front", "sphere90_itd_rms_us", 315, 2500) / one("itd_rms_error_sphere"), 0.68, 0.01)
    check("SP-036", "ILD error here minus the published one (dB)", band_rms("front", "sphere90_ild_rms_db", 315, 2500) - one("ild_rms_error_sphere"), 0.15, 0.01)
    at90 = dh[18]
    check("SP-036", "manikin at 90 deg: low-frequency, cross-correlation and onset ITD, summed (us)",
          float(at90["itd_lf_head_us"]) + float(at90["itd_xcorr_head_us"]) + float(at90["itd_onset_head_us"]), 803.5 + 702.9 + 619.3, 1e-6)
    check("SP-036", "manikin at 90 deg: onset ITD at thresholds of -10 dB and -30 dB, summed (us)",
          float(at90["itd_onset_10db_head_us"]) + float(at90["itd_onset_30db_head_us"]), 851.8 + 608.0, 1e-6)
    for az, want in ((15, 1.53), (30, 1.51), (90, 1.23)):
        check("SP-036", f"low-frequency ITD of the manikin over Woodworth at {az} deg", float(dh[az // 5]["itd_lf_head_us"]) / float(dh[az // 5]["itd_woodworth_us"]), want, 0.006)
        summary_want.append(("ratio", want))
    front = [d for d in dh if 0 < int(d["azimuth_deg"]) <= 90]

    def woodworth_front(az, a):
        return ppk.itd_woodworth(az, a)

    def fit_cm(formula, column):      # radius for which the formula fits the column best (least squares; the formulas are proportional to a)
        unit = [formula(int(d["azimuth_deg"]), 1.0) for d in front]
        return 100 * sum(u * 1e-6 * float(d[column]) for u, d in zip(unit, front)) / sum(u * u for u in unit)

    def rms_us(formula, column):      # rms of formula minus column over the front quadrant, a = 8.75 cm
        diffs = [1e6 * formula(int(d["azimuth_deg"]), a_head) - float(d[column]) for d in front]
        return math.sqrt(sum(v * v for v in diffs) / len(diffs))

    for formula, column, want in ((woodworth_front, "itd_onset_head_us", 8.48), (woodworth_front, "itd_xcorr_head_us", 10.02),
                                  (woodworth_front, "itd_lf_head_us", 11.87), (ppk.itd_low_frequency, "itd_lf_head_us", 9.10)):
        check("SP-036", f"best-fitting radius, {formula.__name__} to {column} (cm)", fit_cm(formula, column), want, 0.006)
        summary_want.append(("cm", want))
    for formula, column, want in ((ppk.itd_low_frequency, "itd_lf_head_us", 22.8), (woodworth_front, "itd_lf_head_us", 156.6),
                                  (woodworth_front, "itd_xcorr_head_us", 65.5), (woodworth_front, "itd_onset_head_us", 16.8)):
        check("SP-036", f"{formula.__name__} minus {column}, front quadrant (us rms)", rms_us(formula, column), want, 0.06)
        summary_want.append(("us", want))
    diffs = [float(d["itd_lf_sphere_us"]) - float(d["itd_lf_head_us"]) for d in front]
    check("SP-036", "exact sphere minus low-frequency ITD of the manikin, front quadrant (us rms)", math.sqrt(sum(v * v for v in diffs) / len(diffs)), 13.7, 0.06)
    target = 1e6 * ppk.itd_woodworth(90)
    below = max(i for i in range(19) if float(dh[i]["itd_lf_head_us"]) <= target)   # the two rows that bracket Woodworth's value for 90 deg
    lo, hi = float(dh[below]["itd_lf_head_us"]), float(dh[below + 1]["itd_lf_head_us"])
    check("SP-036", "azimuth at which the manikin's low-frequency ITD equals Woodworth's value for 90 deg", 5 * below + 5 * (target - lo) / (hi - lo), 55.8, 0.06)
    summary_want += [("us", 13.7), ("deg", 55.8)]
    summary = table("dummy_head_vs_sphere_summary.csv")
    check("SP-036", "rows of the summary table", len(summary), len(summary_want), 0)
    for unit, tolerance in (("us", 0.06), ("dB", 0.006), ("cm", 0.006), ("ratio", 0.006), ("deg", 0.06)):
        in_table, wanted = sorted(float(d["value"]) for d in summary if d["unit"] == unit), sorted(w for u, w in summary_want if u == unit)
        worst = max(abs(x - y) for x, y in zip(in_table, wanted)) if len(in_table) == len(wanted) else float("nan")
        check("SP-036", f"summary table, its {len(wanted)} figures in {unit}: largest difference from the values worked out above", worst, 0.0, tolerance)

    # SP-075: the two tables of the evaluation
    hs, hm = table("headphone_spread.csv"), table("headphone_models.csv")
    pooled_scope, names_scope = "all groups pooled, distance from the group median", "all groups pooled, one value per model name, distance from the group median"
    pair_scope, within_scope = "same model in two groups, absolute difference of the distances", "two curves of one group, absolute difference"
    share_scope, variant_scope = "share of curves within the limit of the group median", "curves whose file name carries a variant in brackets"
    counts = [d for d in hs if d["scope"] == "curves read"]
    check("SP-075", "curves read", sum(int(d["n"]) for d in counts), 6815, 0)
    check("SP-075", "measurement sources", len({d["source"] for d in counts}), 22, 0)
    check("SP-075", "groups (source, rig, form)", len(counts), 46, 0)
    medians = {(d["form"], d["source"], d["rig"], d["band"]): float(d["median_db"]) for d in hs if d["scope"] == "group, level re mids"}
    check("SP-075", "groups of 15 or more curves", len(medians) / 3, 40, 0)
    check("SP-075", "rows of the table per curve of the five makers", len(hm), 646, 0)
    for maker, want in (("Shure", 62), ("beyerdynamic", 133), ("Sony", 235), ("AKG", 129), ("Audio-Technica", 87)):
        check("SP-075", f"curves of {maker}", sum(1 for d in hm if d["maker"] == maker), want, 0)
    worst = 0.0
    for d in hm:                      # value per curve = group median + distance from the group median
        if d["bass_vs_group_db"]:
            for name in ("bass", "upper_mid", "treble"):
                worst = max(worst, abs(float(d[name + "_db"]) - float(d[name + "_vs_group_db"]) - medians[(d["form"], d["source"], d["rig"], name)]))
    check("SP-075", "values per curve against the group medians, largest inconsistency (dB)", worst, 0.0, 0.016)

    def spread_row(scope, form, name, maker="all"):
        hit = [d for d in hs if d["scope"] == scope and d["form"] == form and d["band"] == name and d["maker"] == maker and d["source"] == "all"]
        return hit[0] if len(hit) == 1 else {}

    for form, n, figures in (("over-ear", 2509, (("bass", -3.98, 4.96), ("upper_mid", -4.32, 4.04), ("treble", -4.69, 4.53))), 
                             ("in-ear", 4149, (("bass", -3.7, 3.22), ("upper_mid", -3.62, 2.96), ("treble", -3.9, 3.57))), 
                             ("earbud", 104, (("bass", -9.43, 7.74),))):
        check("SP-075", f"{form}: curves in the pooled figures", int(spread_row(pooled_scope, form, "bass")["n"]), n, 0)
        for name, p10, p90 in figures:
            row = spread_row(pooled_scope, form, name)
            check("SP-075", f"{form}, {name}: 10th plus 90th percentile of the distance from the group median (dB)", float(row["p10_db"]) + float(row["p90_db"]), p10 + p90, 1e-6)
            check("SP-075", f"{form}, {name}: width between the two percentiles (dB)", float(row["p90_db"]) - float(row["p10_db"]), p90 - p10, 1e-6)
    for scope, form, figures in ((pair_scope, "in-ear", (("bass", 0.71, 2.16), ("upper_mid", 0.81, 2.3), ("treble", 1.01, 2.67))), 
                                 (pair_scope, "over-ear", (("bass", 1.69, 4.73), ("upper_mid", 1.03, 3.16), ("treble", 1.61, 4.28))), 
                                 (within_scope, "in-ear", (("bass", 2.26, 6.43), ("upper_mid", 2.39, 6.24), ("treble", 2.63, 7.08))), 
                                 (within_scope, "over-ear", (("bass", 3.35, 8.54), ("upper_mid", 3.06, 8.01), ("treble", 3.55, 9.18)))):
        for name, median, p90 in figures:
            row = spread_row(scope, form, name)
            check("SP-075", f"{form}, {name}, {scope[:24]}: median (dB)", float(row["median_db"]), median, 1e-6)
            check("SP-075", f"{form}, {name}, {scope[:24]}: 90th percentile (dB)", float(row["p90_db"]), p90, 1e-6)
    for form in ("over-ear", "in-ear"):   # like for like: two curves of one group differ more than one model at two sources
        for name in ("bass", "upper_mid", "treble"):
            check("SP-075", f"{form}, {name}: median difference of two curves of a group over that of one model at two sources, at least 1.5",
                  min(float(spread_row(within_scope, form, name)["median_db"]) / float(spread_row(pair_scope, form, name)["median_db"]), 1.5), 1.5, 1e-9)
    for maker, name, want in (("Shure", "upper_mid", 2.37), ("Shure", "treble", 1.91), ("beyerdynamic", "treble", 2.79), ("Sony", "bass", 2.0), ("AKG", "treble", 1.7), ):
        check("SP-075", f"over-ear, {maker}, {name}: median distance from the group median (dB)", float(spread_row(pooled_scope, "over-ear", name, maker)["median_db"]), want, 1e-6)
    widths = [float(d["p90_db"]) - float(d["p10_db"]) for d in hs if d["scope"] == pooled_scope and d["form"] == "over-ear" and d["maker"] != "all"]
    check("SP-075", "over-ear: narrowest spread inside one maker, 10th to 90th percentile (dB)", min(widths), 5.82, 0.006)
    check("SP-075", "over-ear: widest spread inside one maker (dB)", max(widths), 12.11, 0.006)
    shift = max(abs(float(spread_row(pooled_scope, form, name)[col]) - float(spread_row(names_scope, form, name)[col]))
                for form in ("over-ear", "in-ear") for name in ("bass", "upper_mid", "treble") for col in ("p10_db", "p90_db"))
    check("SP-075", "largest move of a percentile with one value per model name (dB)", shift, 0.28, 0.006)
    check("SP-075", "file names with a variant in brackets (%)", float([d for d in hs if d["scope"] == variant_scope][0]["share_pct"]), 29.9, 1e-6)
    for form, lowest, highest, all_three in (("over-ear", 73.8, 78.2, 49.7), ("in-ear", 77.8, 82.4, 59.0)):
        per_band = [float(spread_row(share_scope, form, name)["share_pct"]) for name in ("bass", "upper_mid", "treble")]
        check("SP-075", f"{form}: smallest plus largest share of curves inside the limit, per band (%)", min(per_band) + max(per_band), lowest + highest, 1e-6)
        check("SP-075", f"{form}: share inside the limit in all three bands (%)", float(spread_row(share_scope, form, "all three")["share_pct"]), all_three, 1e-6)
        check("SP-075", f"{form}: the share in all three bands is not above the smallest share of one band", min(float(spread_row(share_scope, form, "all three")["share_pct"]), min(per_band)), all_three, 1e-6)
    by_hand = [d for d in hm if d["model"] == "AKG K240 Studio" and d["source"] == "oratory1990"]
    for column, want in (("bass_db", -4.66), ("upper_mid_db", 4.43), ("treble_db", 2.16)):   # plain means of the rows of the raw file, by another tool
        check("SP-075", f"one model worked out by hand from its raw curve: {column}", float(by_hand[0][column]) if len(by_hand) == 1 else float("nan"), want, 0.04)

    # the four tables of the two evaluations are pinned by the first 12 hex digits of their SHA-256, so that an edit by hand is noticed;
    # and when the measurements are at hand (environment variables PPK_KEMAR_FILE and PPK_HEADPHONE_DIR), the two scripts are run again
    # and must reproduce the tables byte for byte (needs numpy and scipy; skipped otherwise)
    import hashlib, subprocess, tempfile
    for name, entry, want in (
            ("dummy_head_vs_sphere.csv", "SP-036", 0xcd15b1522d3b),
            ("dummy_head_vs_sphere_errors.csv", "SP-036", 0xd8a026b836c4),
            ("headphone_spread.csv", "SP-075", 0x01a07b2d6ef6),
            ("headphone_models.csv", "SP-075", 0x803f5ad7163e)):
        check(entry, f"{name}: first 12 hex digits of its SHA-256", int(hashlib.sha256(open(os.path.join(data, name), "rb").read()).hexdigest()[:12], 16), want, 0)
    tools = os.path.dirname(os.path.abspath(__file__))
    for entry, script, source, options, names in (
            ("SP-036", "evaluate_dummy_head.py", os.environ.get("PPK_KEMAR_FILE", ""), [], ("dummy_head_vs_sphere.csv", "dummy_head_vs_sphere_errors.csv")),
            ("SP-075", "evaluate_headphones.py", os.environ.get("PPK_HEADPHONE_DIR", ""), [], ("headphone_spread.csv", "headphone_models.csv"))):
        if source and os.path.exists(source):
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, "-I", os.path.join(tools, script), source, tmp] + options, check=True, stdout=subprocess.DEVNULL)
                differing = sum(1 for n in names if open(os.path.join(tmp, n), "rb").read() != open(os.path.join(data, n), "rb").read())
            check(entry, f"{script} run again on the measurements: tables that differ from the stored ones", differing, 0, 0)
        else:
            print(f"skip {entry:12s} {script} not run again: the measurements are not at hand")

    # GD-028 once more without the closed form: the filter itself (two Butterworth low-passes of half the order in series, from their poles),
    # searched for the frequency at which it is 1 dB down
    def linkwitz_riley_db(order, x):
        half = order // 2
        h = 1.0 + 0j
        for k in range(1, half + 1):
            h /= 1j * x - cmath.exp(1j * math.pi * (2 * k + half - 1) / (2 * half))
        return 20 * math.log10(abs(h) ** 2)

    for order, want in ((4, 591), (8, 769)):
        lo, hi = 0.1, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if linkwitz_riley_db(order, mid) > -1.0 else (lo, mid)
        check("GD-028", f"Linkwitz-Riley order {order} from its poles: low-pass branch 1 dB down for a crossover at 1 kHz (Hz)", 1000 * lo, want, 1.0)

    # --- seeing and hearing, attention, interfaces, brain rhythms (collected 2026-12-23): the second catalogue and two tables of plain arithmetic
    xcat, tempo_tab, pitch_tab = table("crossmodal_catalogue.csv"), table("eeg_band_tempo_rates.csv"), table("eeg_band_low_pitches.csv")
    check("CM-033", "rows of the catalogue on seeing, hearing and the brain", len(xcat), 581, 0)
    for group, entry, want in (("attention", "CM-033", 122), ("capture", "CM-040", 27), ("flashing", "CM-044", 15), ("vision_bias", "CM-050", 30),
                               ("interface", "CM-060", 66), ("labels", "CM-065", 32), ("av_timing", "CM-070", 41), ("correspondence", "CM-080", 27), ("beat_rhythm", "NE-030", 17),
                               ("steady_state", "NE-040", 16), ("popular_claims", "NE-056", 77), ("bands_regions", "NE-020", 23),
                               ("av_benefit", "CM-090", 21), ("visual_dominance", "CM-095", 20), ("spatial_capture", "CM-098", 10), ("colour_coding", "CM-100", 19),
                               ("meter_behaviour", "CM-103", 15), ("plugin_look", "CM-056", 3)):
        check(entry, f"its rows of group {group}", sum(1 for d in xcat if d["group"] == group), want, 0)
    check("CM-033", "its rows with a tier outside the four used there", sum(1 for d in xcat if d["tier"] not in ("primary", "secondary", "excerpt", "weak")), 0, 0)
    check("CM-033", "its rows from abstracts or search excerpts that are not marked excerpt or weak", sum(1 for d in xcat if d["mode"] == "snippet" and d["tier"] not in ("excerpt", "weak")), 0, 0)
    check("CM-033", "its rows without address, mode or date", sum(1 for d in xcat if not d["source_url"].startswith("http") or " " in d["source_url"] or d["mode"] not in ("fetched", "snippet") or not d["accessed"]), 0, 0)
    check("CM-033", "its rows with neither a figure nor a statement", sum(1 for d in xcat if not (d["value"] or d["value_low"] or d["value_high"] or d["statistic"] or d["note"])), 0, 0)
    check("CM-033", "its rows without a figure (a finding in words only)", sum(1 for d in xcat if not (d["value"] or d["value_low"] or d["value_high"])), 23, 0)
    check("CM-033", "its rows of tier weak (never for a constant)", sum(1 for d in xcat if d["tier"] == "weak"), 12, 0)
    xnamed = {i for d in xcat for i in re.findall(r"[A-Z]{2}(?:-[A-Z]{2,5})?-\d{3}", d["related_entry"])}
    check("CM-033", "entries named in it that do not exist", len(xnamed - known), 0, 0)
    citing = {}
    for name in ("07-auditory-neuroscience-crossmodal.md", "12-interfaces-seeing-hearing.md"):
        for line in open(os.path.join(kdir, name), encoding="utf-8"):
            m = re.match(r"- \*\*([A-Z]{2}-\d{3})\*\* ", line)
            if m and "CROSSMODAL-CATALOGUE" in line:
                citing[m.group(1)] = set(re.findall(r"`([a-z0-9_]+)`", line.split("CROSSMODAL-CATALOGUE", 1)[1]))
    quantities = {d["quantity"] for d in xcat}
    check("CM-033", "entries that cite the table", len(citing), 107, 0)
    check("CM-033", "quantities named in those entries that the table does not hold", sum(len(q - quantities) for q in citing.values()), 0, 0)
    check("CM-033", "entries that cite the table without a row that names them", len(set(citing) - xnamed), 0, 0)
    check("CM-033", "rows that name an entry which does not cite the table", len(xnamed - set(citing)), 0, 0)
    loose = [d for d in xcat if d["related_entry"] and not any(d["quantity"] in citing.get(e, ()) for e in d["related_entry"].split())]
    check("CM-033", "rows linked to an entry that does not name their quantity", len(loose), 0, 0)
    check("CM-033", "rows linked to no entry", sum(1 for d in xcat if not d["related_entry"]), 1, 0)

    def xvals(quantity, **where):   # sorted figures of one quantity of the second catalogue
        return sorted(float(d["value"]) for d in xcat if d["quantity"] == quantity and d["value"] and all(v in d[k] for k, v in where.items()))

    def xone(quantity, **where):
        hit = xvals(quantity, **where)
        return hit[0] if len(hit) == 1 else float("nan")

    # CM-020: three experiments, counts as read three times
    for got, want in zip(xvals("tone_missed_unexpected"), (100 * 3 / 24, 100 * 4 / 32, 100 * 7 / 28, 100 * 14 / 32, 100 * 21 / 28, 100 * 19 / 24)):
        check("CM-020", "share that missed the tone, from the counts of the paper (%)", got, want, 0.2)
    raveh = "Raveh"
    check("CM-021", "d' with the hard search in noise, highest of three experiments", xvals("tone_sensitivity", source_author_year=raveh, other_condition="high visual load", stimulus="expected")[2], 1.79, 0)
    check("CM-021", "d' with the easy search in noise, lowest of three experiments", xvals("tone_sensitivity", source_author_year=raveh, other_condition="low visual load")[0], 3.22, 0)
    check("CM-021", "d' without noise, hard search", xone("tone_sensitivity", source_author_year=raveh, other_condition="high visual load, exp 4"), 2.66, 0)
    check("CM-022", "pooled reduction of the mismatch response (microvolt)", abs(xone("mmn_reduction_visual_load_meta")), 0.46, 0)
    check("CM-023", "missed tones, low and high thinking load (%)", sum(xvals("alarm_missed")), 28.76 + 46.21, 0.001)
    check("CM-024", "13 of 20 reported the voice: share that did not (%)", 100 * (20 - 13) / 20, xvals("unexpected_voice_not_noticed")[1], 0)
    check("CM-025", "conference report: 1 of 29 non-musicians noticed the solo while counting (% missed)", 100 * 28 / 29, 97, 0.5)
    check("CM-025", "conference report: 15 of 29 non-musicians noticed it without a task (% missed)", 100 * 14 / 29, 48, 0.5)
    check("CM-025", "conference report: 11 of 29 musicians, counting (% missed)", 100 * 18 / 29, 62, 0.5)
    check("CM-025", "conference report: 19 of 28 musicians, no task (% missed)", 100 * 9 / 28, 32, 0.5)
    check("CM-025", "animal sounds missed: 101 of 320 excerpts (%); the count and the share printed in the paper do not fit exactly", 100 * 101 / 320, xone("inserted_animal_sound_missed"), 0.4)
    check("CM-026", "pilots: 100 minus the hit rate (%)", 100 - 61.9, xone("flight_tone_missed"), 0.001)
    check("CM-026", "8 of 14 pilots (%)", 100 * 8 / 14, xone("cockpit_alarm_missed"), 0.2)
    for q, want in (("duration_jnd_divided_attention", (89, 131)), ("intensity_jnd_divided_attention", (1.55, 2.72)), ("f0_jnd_divided_attention", (0.88, 1.10)),
                    ("duration_jnd_visual_nback", (117, 144)), ("intensity_jnd_visual_nback", (2.43, 3.01)), ("f0_jnd_visual_nback", (1.03, 1.16))):
        check("CM-029", f"{q}: sum of the two figures of the entry", sum(xvals(q)), sum(want), 0.001)
    check("CM-029", "the n-back figure of the entry is the mean of the easier and the harder task (ms)", (117 + 144) / 2, 131, 0.6)
    check("CM-029", "the same for level (dB)", (2.43 + 3.01) / 2, 2.72, 0.005)
    check("CM-044", "Michelson contrast 1/17", 1 / 17, xone("itu_hdr_michelson_contrast"), 0.0001)
    check("CM-045", "1 in 4000 as a percentage", 100 / 4000, xone("photosensitive_epilepsy_prevalence"), 0)
    check("CM-046", "area of 341 x 256 pixels", 341 * 256, xone("wcag_reference_area"), 0)
    check("CM-046", "a quarter of a cone of 10 degrees (steradian): the exempt area", 0.25 * 2 * math.pi * (1 - math.cos(math.radians(5))), xone("wcag_flash_area"), 0.0001)
    check("CM-046", "a quarter of the rectangle that stands for that field (pixels)", 341 * 256 / 4, 21800, 30)
    check("CM-051", "52 of 69 students (%)", 100 * 52 / 69, xone("identical_recordings_heard_as_different"), 0.01)
    check("CM-052", "video only, novices and experts and three replications (sum of five figures, %)", sum(xvals("competition_winner_identified_video_only")), 52.5 + 46.6 + 38.7 + 51.1 + 45.2, 0.001)
    check("CM-052", "sound only (sum of five figures, %)", sum(xvals("competition_winner_identified_audio_only")), 25.5 + 20.5 + 29.7 + 44.6 + 68.4, 0.001)
    check("CM-060", "slowest of the twelve times is the tambourine in the scrolling layout", xvals("pan_change_detection_time")[-1], 66.41, 0)
    for k, want in ((10, 76.9), (5, 38.4), (4, 30.7), (3, 23.0), (1, 7.6)):
        check("CM-061", f"{k} of 13 people (%): the percentages of the six interfaces are multiples of 1/13", 100 * k / 13, want, 0.1)
    check("CM-061", "stage view with filters (%)", xone("attenuation_6db_instrument_identified"), 76.9, 0)
    check("CM-062", "errors with dials, the largest of four (%)", xvals("visual_comparison_error_rate")[-1], 20.2, 0)
    check("CM-062", "7, 4 and 2 of 8 people (%), summed", 100 * (7 + 4 + 2) / 8, 87.5 + 50 + 25, 0)
    check("CM-070", "narrowest and widest window (ms), summed", xvals("synchrony_window_width")[0] + xvals("synchrony_window_width")[-1], 222 + 271, 0)
    check("CM-070", "smallest and largest point of simultaneity (ms), summed", xvals("point_of_subjective_simultaneity")[0] + xvals("point_of_subjective_simultaneity")[-1], 7 + 41, 0)
    # follow-up of 2026-12-24: second reading, EBU R37 in its own text, targeted search on displays and labels
    check("CM-002", "rows of the EBU recommendation that now rest on its own text", sum(1 for d in xcat if d["quantity"].startswith("ebu_r37_") and d["tier"] == "primary" and d["source_kind"] == "standard"), 4, 0)
    check("CM-002", "sources for the ATSC limit at the encoder input (rows per direction)", sum(1 for d in xcat if d["quantity"] == "atsc_is191_encoder_input_sound_early"), 3, 0)
    check("CM-028", "smallest and largest mean cost of an odd tone in eight experiments (ms), summed", min(xvals("auditory_singleton_capture_cost", statistic="mean over")) + max(xvals("auditory_singleton_capture_cost", statistic="mean over") + xvals("auditory_singleton_capture_cost", other_condition="exp 4")), 13 + 55, 0)
    check("CM-028", "largest cost on trials without a target (ms)", max(xvals("auditory_singleton_capture_cost")), 65, 0)
    check("CM-040", "people in the looming and the receding condition, summed", sum(float(d["listeners"]) for d in xcat if d["quantity"] in ("search_slope_looming", "search_slope_receding")) / 2, 18 + 19, 0)
    check("NE-033", "spread between the fastest and the slowest quarter of reactions (%)", xone("reaction_time_fast_against_slow_quarter"), 14.3, 0)
    check("CM-063", "pairs of mixes rated differently: for the monitor plus against it", xone("mix_pairs_rated_higher_screen_on") + xone("mix_pairs_rated_higher_screen_off"), xone("mix_pairs_with_significant_rating_difference"), 0)
    check("CM-063", "shares of the ratings of the experienced half add up (%)", sum(xvals("blind_preference_share_eq_mixes", other_condition="by experienced")), 100, 0.01)
    check("CM-063", "shares of the ratings of the less experienced half add up (%)", sum(xvals("blind_preference_share_eq_mixes", other_condition="less experienced")), 100, 0.01)
    check("CM-064", "fader level with the three meters (dB), summed", sum(xvals("mean_fader_level_by_meter_type")), -1.3 - 1.9 - 2.1, 0.001)
    check("CM-065", "fastest and slowest style with 32 tracks (s), summed", min(xvals("track_selection_time", other_condition="32 tracks")) + max(xvals("track_selection_time", other_condition="32 tracks")), 4.3 + 6.4, 0.001)
    check("CM-066", "label added to an icon, gain in the older group (percentage points)", xvals("icon_identification_accuracy", listeners="65")[1] - xvals("icon_identification_accuracy", listeners="65")[0], 16, 0)
    check("CM-068", "waveform against transcript editing, ratio of the times", xvals("speech_edit_time")[1] / xvals("speech_edit_time")[0], 1.47, 0.005)
    check("CM-073", "window before and after training with feedback (ms), summed", xone("audiovisual_window_before", stimulus="feedback") + xone("audiovisual_window_after_5_days", stimulus="feedback"), 294.6 + 194.9, 0.001)
    check("CM-007", "mean rate of the fused percept (%)", xone("mcgurk_fusion_rate_mean"), 36.8, 0)
    check("CM-009", "expected choices (%)", xone("bouba_kiki_congruent_choices"), 72, 0)
    check("NE-007", "6.66 Hz as sixteenth notes: tempo (beats per minute)", 6.66 * 60 / 4, 99.9, 0.05)
    check("NE-030", "2.4 Hz as beats per minute", 2.4 * 60, 144, 1e-9)
    check("NE-030", "groups of two and of three at that tempo (Hz), summed", 2.4 / 2 + 2.4 / 3, 1.2 + 0.8, 1e-9)
    for ms, want in ((390, 154), (585, 103), (780, 77)):
        check("NE-032", f"onset interval {ms} ms as events per minute", 60000 / ms, want, 0.5)
    for s, want in ((0.298, 201), (1.41, 43), (0.463, 130), (1.87, 32), (1.8, 33)):
        check("NE-034", f"{s} s per event as events per minute", 60 / s, want, 0.5)
    check("NE-040", "largest of the three amplitude peaks (nV)", xvals("assr_amplitude_by_modulation_rate")[-1], 441, 0)
    check("NE-051", "254.7 beats per minute in Hz", 254.7 / 60, 4.2, 0.05)
    # NE-055: the limits of NE-020 as plain arithmetic, the function and the two generated tables
    for rate, want in ((0.05, "below delta"), (0.1, "delta"), (3.99, "delta"), (4.0, "theta"), (7.99, "theta"), (8.0, "alpha"), (13.0, "alpha"), (13.5, "between alpha and beta"),
                       (14.0, "beta"), (30.0, "beta"), (30.01, "gamma"), (80.0, "gamma"), (80.01, "above gamma")):
        check("NE-055", f"band of {rate} Hz is '{want}'", float(ppk.eeg_band(rate) == want), 1, 0)
    for band, lo, hi in (("delta", 6, 240), ("theta", 240, 480), ("alpha", 480, 780), ("beta", 840, 1800), ("gamma", 1800, 4800)):
        got = [d for d in xcat if d["quantity"] == "band_" + band][0]
        check("NE-055", f"{band}: limits of the glossary as events per minute, summed", 60 * (float(got["value_low"]) + float(got["value_high"])), lo + hi, 1e-6)
    check("NE-055", "rows of the tempo table (21 tempi, 8 note values)", len(tempo_tab), 168, 0)
    check("NE-055", "rows of the pitch table (MIDI notes 0 to 40)", len(pitch_tab), 41, 0)

    def tempo_row(bpm, note):
        return [d for d in tempo_tab if d["tempo_bpm"] == str(bpm) and d["note_value"].startswith(note)][0]
    for bpm, note, hz, band in ((120, "eighth note", 4, "theta"), (120, "sixteenth note", 8, "alpha"), (120, "thirty-second", 16, "beta"), (60, "quarter", 1, "delta"),
                                (200, "quarter", 3.333, "delta"), (40, "quarter", 0.6667, "delta"), (240, "quarter", 4, "theta")):
        check("NE-055", f"{note} at {bpm} per minute (Hz)", float(tempo_row(bpm, note)["rate_hz"]), hz, 0.001)
        check("NE-055", f"its band by number is {band}", float(tempo_row(bpm, note)["band_by_number"] == band), 1, 0)
    check("NE-055", "tempo table agrees with the function in every row", sum(1 for d in tempo_tab if ppk.eeg_band(round(float(d["events_per_beat"]) * float(d["tempo_bpm"]) / 60, 6)) != d["band_by_number"]), 0, 0)
    for pitch, hz, band in (("C-1", 8.18, "alpha"), ("G#-1", 12.98, "alpha"), ("A-1", 13.75, "between alpha and beta"), ("A#-1", 14.57, "beta"), ("C0", 16.35, "beta"),
                            ("A0", 27.50, "beta"), ("A#0", 29.14, "beta"), ("B0", 30.87, "gamma"), ("E1", 41.20, "gamma"), ("D#2", 77.78, "gamma"), ("E2", 82.41, "above gamma")):
        got = [d for d in pitch_tab if d["pitch"] == pitch][0]
        check("NE-055", f"{pitch} for A4 = 440 Hz (Hz)", float(got["hz_a440"]), hz, 0.005)
        check("NE-055", f"its band by number is '{band}'", float(got["band_by_number"] == band), 1, 0)
    check("NE-055", "A4 itself from the note function (Hz)", ppk.note_hz("A4"), 440, 1e-9)
    check("NE-055", "rows of the two tables that do not carry the disclaimer", sum(1 for d in tempo_tab + pitch_tab if "no effect" not in d["meaning"]), 0, 0)
    check("NE-052", "432 Hz against 440 Hz in cents", 1200 * math.log2(440 / 432), 31.8, 0.05)
    check("NE-052", "432 Hz against 443 Hz in cents", 1200 * math.log2(443 / 432), 43.5, 0.05)

    # --- run 3, stage 4, part B (2026-12-24): figures that follow by arithmetic from statements checked at sources (files 08 and 09)
    def bessel_zero(order, lo, hi):          # zero of the Bessel function J_order between lo and hi, by bisection on its power series
        def f(x):
            return sum((-1) ** k / (math.factorial(k) * math.factorial(k + order)) * (x / 2.0) ** (2 * k + order) for k in range(40))
        for _ in range(60):
            mid = (lo + hi) / 2.0
            lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
        return (lo + hi) / 2.0

    j01, j11, j21, j02 = bessel_zero(0, 2.0, 3.0), bessel_zero(1, 3.0, 4.5), bessel_zero(2, 4.5, 5.4), bessel_zero(0, 5.0, 6.0)
    for name, got, want in (("(1,1)", j11 / j01, 1.593), ("(2,1)", j21 / j01, 2.135), ("(0,2)", j02 / j01, 2.295)):
        published("", "IN-060", f"membrane mode {name} over (0,1), from the zeros of the Bessel functions, against the ratio printed by the source", got, want, 0.0006)
    check("IN-060", "constant of the fundamental: first zero of J0 over pi", j01 / math.pi, 0.766, 0.0006)
    for name, want in (("E1", 41.20), ("E2", 82.41), ("A2", 110.0), ("G3", 196.0), ("D4", 293.7), ("E5", 659.3)):
        published("note_hz", "IN-040" if name[1] in "12" else "IN-020", f"{name} in equal temperament against the figure printed by the source (Hz)", ppk.note_hz(name), want, 0.05)
    check("GD-006", "highest alias-free frequency for a spacing of 2 cm, worst case (kHz)", 343.0 / (2 * 0.02) / 1e3, 8.6, 0.03)
    check("GD-006", "spacing for 20 kHz, worst case (cm)", 343.0 / (2 * 20000.0) * 100, 0.86, 0.005)

    def spread_db(damping_factor, z_low, z_high, nominal=8.0):   # level difference between two loads fed from a source resistance nominal / damping factor
        rs = nominal / damping_factor
        return 20 * math.log10(z_high / (z_high + rs)) - 20 * math.log10(z_low / (z_low + rs))

    check("GD-025", "damping factor 20, loads of 6 and 40 ohm: level spread (dB)", spread_db(20, 6, 40), 0.47, 0.01)
    check("GD-025", "damping factor 20, loads of 2.6 and 30 ohm: level spread (dB)", spread_db(20, 2.6, 30), 1.13, 0.01)

    # --- run 3, stage 4, part B (2026-12-24): figures that follow by arithmetic from statements checked at sources (file 05)
    finger = (0.04, 0.06, 0.17, 0.22, 0.24, 0.47)                    # m/s2 rms at 8 ... 250 Hz, 6 mm probe (BC-060)
    forearm = (0.56, 0.92, 1.86, 3.77, 5.13, 13.05)                  # volar forearm, same probe, from the same table
    ratios = [b / a for a, b in zip(finger, forearm)]
    check("BC-060", "forearm over fingertip threshold, smallest ratio", min(ratios), 11, 0.1)
    check("BC-060", "forearm over fingertip threshold, largest ratio", max(ratios), 28, 0.3)
    check("BC-111", "2585 Pa rms as a level re 20 uPa (dB)", 20 * math.log10(2585 / 20e-6), 162, 0.3)
    for c, want in ((4000.0, 2.0), (4600.0, 2.3)):
        check("BC-110", f"plate thickness for 1 MHz at {c:.0f} m/s (mm)", c / (2 * 1e6) * 1e3, want, 1e-9)
    check("BC-201", "half the length of a 2-cycle pulse at 5 MHz, 1540 m/s (mm)", 2 * 1540.0 / 5e6 / 2 * 1e3, 0.3, 0.01)
    check("BC-203", "water: 0.025 Np/(m MHz) in dB/(cm MHz)", 0.025 * 8.686 / 100, 0.0022, 0.00003)
    check("BC-121", "wavelength at 40 kHz in air (mm)", 343.0 / 40000 * 1e3, 8.6, 0.03)


    # --- run 3, stage 4, part C: arithmetic of the entries that were checked at sources
    kt = 4 * 1.380649e-23 * 300.0
    check("DP-ELEC-001", "thermal noise of 1 kohm at 300 K (nV per root Hz)", 1e9 * math.sqrt(kt * 1000.0), 4.07, 0.005)
    check("DP-ELEC-001", "200 ohm over 20 kHz at 300 K (dBu)", 20 * math.log10(math.sqrt(kt * 200.0 * 20000.0) / 0.7746), -129.6, 0.05)
    check("DP-ELEC-001", "150 ohm over 20 kHz at 300 K (dBu)", 20 * math.log10(math.sqrt(kt * 150.0 * 20000.0) / 0.7746), -131, 0.2)
    check("DP-ELEC-003", "frequency at which 0.5 V/us limits a 10 V peak sine (kHz)", 0.5e6 / (2 * math.pi * 10.0) / 1e3, 8.0, 0.05)
    check("DP-COMP-004", "three and five periods of 100 Hz (ms), summed", 3 * 10.0 + 5 * 10.0, 30 + 50, 1e-9)
    check("DP-SPK-032", "first standing wave of a 0.7 m dimension (Hz)", 343.0 / (2 * 0.7), 245, 0.5)
    check("DP-VA-006", "operations per sample of the grey-box model over the baseline", 1352 / 19872, 0.068, 0.001)
    krinv = 343.0 / (2 * math.pi * 100.0 * 0.05)      # 1/(k r) at 100 Hz and 5 cm
    check("DP-MIC-002", "figure-of-eight boost at 100 Hz, 5 cm (dB)", 10 * math.log10(1 + krinv ** 2), 20.8, 0.05)
    check("DP-MIC-002", "cardioid boost at 100 Hz, 5 cm (dB)", 10 * math.log10(1 + (0.5 * krinv) ** 2), 14.9, 0.05)
    check("DP-MIC-002", "figure-of-eight boost at c/(2 pi r) (dB)", 10 * math.log10(2.0), 3.01, 0.005)
    check("HM-062", "specific loudness at the threshold excitation", 0.08 * ((0.5 + 0.5 * 1.0) ** 0.23 - 1.0), 0.0, 1e-12)
    check("HM-015", "minimum of the threshold formula (dB SPL)", min(ppk.threshold_quiet_terhardt(f) for f in range(2500, 4500, 5)), -5.0, 0.05)
    check("AU-142", "5 us in sample periods at 48 kHz", 5e-6 * 48000, 0.24, 0.005)
    check("AU-142", "9.4 us in sample periods at 48 kHz", 9.4e-6 * 48000, 0.45, 0.005)
    check("AU-111", "24 bits as a level range (dB)", 20 * math.log10(2 ** 24), 144.5, 0.05)
    check("AU-111", "53 bits as a level range (dB)", 20 * math.log10(2 ** 53), 319.1, 0.05)
    for samples, ms in ((64, 1.33), (256, 5.33), (960, 20.0)):
        check("AU-083", f"{samples} samples at 48 kHz (ms)", samples / 48.0, ms, 0.005)
    mid, side = 1.0, 0.4                              # SP-056: a side signal at angle phi to the mid
    for phi, equal in ((90.0, 1.0), (0.0, 0.0), (45.0, 0.0)):
        s_ = side * cmath.exp(1j * math.radians(phi))
        check("SP-056", f"side signal at {phi:.0f} deg: mono sum unchanged", abs((mid + s_) + (mid - s_)), 2 * mid, 1e-12)
        check("SP-056", f"side signal at {phi:.0f} deg: left and right equally loud (1 = yes)", float(abs(abs(mid + s_) - abs(mid - s_)) < 1e-12), equal, 0)
    check("SP-052", "tangent law over sine law at 15 deg between loudspeakers at 30 deg",
          (math.tan(math.radians(15)) / math.tan(math.radians(30))) / (math.sin(math.radians(15)) / math.sin(math.radians(30))), 0.897, 0.001)


    # --- run 3, stage 4, part E: figures of the new entries against their rows, and arithmetic
    check("CM-100", "one man in twelve as a share (%), against the 8 % of the row", 100 / 12 - xone("red_green_deficiency_european_men"), 0.0, 0.4)
    check("CM-095", "picture-only answers over sound-only answers, first experiment", xone("vision_only_response_share_exp1") / xone("auditory_only_response_share_exp1"), 2.9, 0.05)
    check("CM-097", "both signals faster than the sound alone at high load (ms)", xone("warning_rt_sound_high_load") - xone("warning_rt_both_high_load"), 21, 0)
    check("CM-103", "overload lamp: shortest time lit (ms)", xone("overload_lamp_min_on_time"), 150, 0)
    check("CM-104", "upper flash rate of the military criterion over the three per second of DR-010",
          max(float(d["value_high"]) for d in xcat if d["quantity"] == "warning_flash_rate") / 3.0, 5 / 3, 1e-9)
    check("NE-074", "studies with better sleep, from the share and the number of studies", xone("sleep_improved_all") / 100 * xone("sleep_review_studies_capezuti"), 19, 0.1)
    check("NE-076", "word pairs gained with stimulation over sham", xone("ngo_words_stimulation") / xone("ngo_words_sham"), 1.71, 0.005)
    check("NE-082", "recall with music over silence, first password scheme", xone("baroque_passpoints_recall_music") / xone("baroque_passpoints_recall_silence"), 2.6, 0.01)


    # --- run 3, stage 4, part D: four own computations (tools/experiment_*.py). Their tables are pinned by the first 12 hex digits of their SHA-256,
    # so that an edit by hand is noticed; the figures quoted in the entries are read from the tables; and when PPK_RUN_EXPERIMENTS is set, the
    # scripts are run again and must reproduce the tables byte for byte (they need numpy and scipy, the last one also two libraries)
    experiments = (("aliasing_by_oversampling.csv", "experiment_aliasing.py", "AU-010", 0x0482c45806bf), ("prering_linear_phase.csv", "experiment_prering.py", "AU-066", 0xcc680d0cf465),
                   ("detector_time_constants.csv", "experiment_detectors.py", "DP-COMP-023", 0x5d2297b74d8d),
                   ("detector_release_in_periods.csv", "experiment_detectors.py", "DP-COMP-023", 0xcce4f9308c13), ("loudness_equal_lufs.csv", "experiment_loudness.py", "HM-089", 0xd1fc1827321c))
    for name, script, entry, want in experiments:
        check(entry, f"{name}: first 12 hex digits of its SHA-256", int(hashlib.sha256(open(os.path.join(data, name), "rb").read()).hexdigest()[:12], 16), want, 0)
        if os.environ.get("PPK_RUN_EXPERIMENTS"):
            with tempfile.TemporaryDirectory() as tmp:
                run = subprocess.run([sys.executable, os.path.join(tools, script), tmp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                same = run.returncode == 0 and open(os.path.join(tmp, name), "rb").read() == open(os.path.join(data, name), "rb").read()
            check(entry, f"{script} run again writes the stored table (1 = yes)", float(same), 1, 0)
        else:
            print(f"skip {entry:12s} {script} not run again (set PPK_RUN_EXPERIMENTS to run it)")
    alias = table("aliasing_by_oversampling.csv")

    def alias_dbc(curve, drive, f0):
        return [float(d["alias_dbc"]) for d in alias if (d["base_rate_hz"], d["curve"], d["drive_db"], d["f0_hz"]) == ("48000", curve, str(drive), str(f0))]
    for curve, drive, f0, want in (("hard clip", 12, 1760, (-33.9, -49.8, -62.1, -73.4)), ("hard clip", 12, 4186, (-20.8, -37.0, -50.3, -61.9)), ("tanh", 12, 4186, (-24.7, -64.9, -145.2, -200.0)),
                                   ("cubic soft clip", 12, 4186, (-17.7, -43.9, -64.6, -80.6)), ("hard clip", 12, 440, (-53.1, -67.0, -79.4, -91.8)), ("hard clip", 24, 4186, (-12.9, -23.0, -45.4, -51.8))):
        got = alias_dbc(curve, drive, f0)
        check("AU-010", f"{curve}, {drive} dB over, {f0} Hz: aliases at 1x, 2x, 4x and 8x as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, want)) + abs(len(got) - 4), 0.0, 1e-9)
    steps = [a - b for f0 in (1760, 4186) for a, b in zip(alias_dbc("hard clip", 12, f0), alias_dbc("hard clip", 12, f0)[1:])]
    check("AU-010", "hard clipper, 12 dB over: smallest gain per doubling of the rate (dB)", min(steps), 11, 0.5)
    check("AU-010", "the same: largest gain per doubling (dB)", max(steps), 16, 0.5)
    ring = {(d["filter"], d["parameter"], d["gain_db"]): d for d in table("prering_linear_phase.csv")}
    for key, column, want in ((("Butterworth high-pass", "order 2", ""), "lead_periods_at_40_db", 0.52), (("Butterworth high-pass", "order 4", ""), "lead_periods_at_40_db", 1.29),
                              (("Butterworth high-pass", "order 8", ""), "lead_periods_at_40_db", 2.29), (("Butterworth high-pass", "order 2", ""), "lead_periods_at_60_db", 1.12),
                              (("Butterworth high-pass", "order 4", ""), "lead_periods_at_60_db", 1.95), (("Butterworth high-pass", "order 8", ""), "lead_periods_at_60_db", 4.24),
                              (("bell", "Q 1", "+6"), "lead_periods_at_40_db", 1.00), (("bell", "Q 2", "+6"), "lead_periods_at_40_db", 2.38), (("bell", "Q 4", "+6"), "lead_periods_at_40_db", 4.84),
                              (("bell", "Q 8", "+6"), "lead_periods_at_40_db", 9.82), (("bell", "Q 8", "+12"), "lead_periods_at_40_db", 14.80), (("bell", "Q 8", "-12"), "lead_periods_at_40_db", 11.31),
                              (("low-pass with raised-cosine transition", "transition 5 % of the cut-off", ""), "lead_periods_at_40_db", 20.58),
                              (("low-pass with raised-cosine transition", "transition 50 % of the cut-off", ""), "lead_periods_at_40_db", 2.09)):
        check("AU-066", f"{key[0]}, {key[1]}{' ' + key[2] + ' dB' if key[2] else ''}: {column}", float(ring[key][column]), want, 1e-9)
    det = table("detector_time_constants.csv")
    per = table("detector_release_in_periods.csv")       # the rule "a release of 3 to 5 periods" and the release for a given ripple

    def per_values(detector, *columns):
        return [float(d[c]) for d in per if d["detector"] == detector for c in columns if d[c]]
    for detector, low, high in (("peak branching", 0.24, 0.50), ("peak decoupled", None, 1.18), ("RMS one-pole", 0.14, 0.23)):
        got = per_values(detector, "ripple_db_release_3_periods", "ripple_db_release_5_periods")
        if low is not None:
            check("DP-COMP-023", f"{detector}, release of 3 to 5 periods: smallest ripple in the table (dB)", min(got), low, 1e-9)
        check("DP-COMP-023", f"{detector}, release of 3 to 5 periods: largest ripple in the table (dB)", max(got), high, 1e-9)
    got = per_values("peak branching", "release_periods_for_ripple_0.1_db")
    check("DP-COMP-023", "branching detector, rows with a release for 0.1 dB", len(got), 6, 0)
    check("DP-COMP-023", "the same: fewest periods", min(got), 14, 0.5)
    check("DP-COMP-023", "the same: most periods", max(got), 16, 0.5)
    for f, tau_periods, column in ((50, 3, "ripple_db_release_3_periods"), (100, 5, "ripple_db_release_5_periods")):     # closed form, as above
        m = 1 / math.sqrt(1 + (2 * 2 * math.pi * tau_periods) ** 2)
        got = [float(d[column]) for d in per if d["detector"] == "RMS one-pole" and d["f_hz"] == str(f)]
        check("DP-COMP-023", f"one-pole RMS with a time constant of {tau_periods} periods, row of {f} Hz, against the closed form (dB)", got[0] if len(got) == 1 else float("nan"), 10 * math.log10((1 + m) / (1 - m)), 0.006)

    def det_rows(detector, **where):
        return [d for d in det if d["detector"] == detector and all(d[k] == v for k, v in where.items())]
    for detector, want in (("peak branching", (2.512, 0.582, 0.300, 0.062)), ("peak decoupled", (4.280, 1.044, 0.541, 0.113))):
        got = [float(d["ripple_db"]) for d in det_rows(detector, attack_ms="1", f_hz="50")]
        check("DP-COMP-023", f"{detector}, attack 1 ms, 50 Hz: ripple for releases of 10, 50, 100 and 500 ms as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, want)) + abs(len(got) - 4), 0.0, 1e-9)
    got = [float(d["ripple_db"]) for d in det_rows("RMS one-pole", f_hz="50") if d["rms_time_ms"] in ("10", "50", "100")]
    check("DP-COMP-023", "one-pole RMS at 50 Hz: ripple for 10, 50 and 100 ms as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, (1.377, 0.276, 0.138))) + abs(len(got) - 3), 0.0, 1e-9)
    for tau_ms, f, want in ((10, 50, 1.377), (50, 50, 0.276), (100, 1000, 0.007)):      # the closed form of the script's control 1, here without numpy
        m = 1 / math.sqrt(1 + (2 * 2 * math.pi * f * tau_ms / 1000) ** 2)
        check("DP-COMP-023", f"one-pole RMS, {tau_ms} ms at {f} Hz: ripple from 10 log10((1 + m)/(1 - m)), m = 1/sqrt(1 + (2 w tau)^2) (dB)", 10 * math.log10((1 + m) / (1 - m)), want, 0.003)
    check("DP-COMP-023", "branching detector, 10 ms and 50 ms: steady reading at 50, 100 and 1000 Hz, summed (dB)", sum(float(d["steady_reading_db"]) for d in det_rows("peak branching", attack_ms="10", release_ms="50")), 3 * -1.72, 1e-9)
    check("DP-COMP-023", "decoupled detector, 10 ms and 50 ms: steady reading at 50 Hz (dB)", float(det_rows("peak decoupled", attack_ms="10", release_ms="50", f_hz="50")[0]["steady_reading_db"]), -0.65, 1e-9)
    check("DP-COMP-023", "the same at 1 kHz (dB)", float(det_rows("peak decoupled", attack_ms="10", release_ms="50", f_hz="1000")[0]["steady_reading_db"]), -0.04, 1e-9)
    check("DP-COMP-023", "peak detector, release 50 ms: fall of 10 dB (ms)", float(det_rows("peak branching", attack_ms="1", release_ms="50", f_hz="100")[0]["fall_10db_ms"]), 57.5, 1e-9)
    check("DP-COMP-023", "the same from the exponential: 50 ms times ln 10 / 2 (ms)", 50 * math.log(10) / 2, 57.5, 0.1)
    check("DP-COMP-023", "one-pole RMS, 50 ms: fall of 10 dB (ms), and 50 ms times ln 10", float(det_rows("RMS one-pole", rms_time_ms="50", f_hz="100")[0]["fall_10db_ms"]) - 50 * math.log(10), 0.0, 0.05)
    loud = table("loudness_equal_lufs.csv")
    for anchor, want in (("60", 35.3), ("73", 30.0), ("83", 24.9)):
        phon = [float(d["loudness_level_phon"]) for d in loud if d["anchor_db_spl"] == anchor]
        check("HM-089", f"span of loudness level among the 17 signals, pink noise at {anchor} dB SPL (phon)", max(phon) - min(phon), want, 0.051)
        check("HM-089", f"loudest signal at {anchor} dB SPL is the pink noise (1 = yes)", float(max(loud, key=lambda d: float(d["loudness_level_phon"]) if d["anchor_db_spl"] == anchor else -1e9)["signal"] == "pink noise"), 1, 0)
    for signal, want in (("sine 1000 Hz", (-15.3, -14.5, -13.1)), ("pink noise, low-pass 200 Hz", (-19.5, -18.2, -16.4)), ("pink noise, high-pass 4 kHz", (-10.9, -10.8, -10.7)),
                         ("white noise", (-4.3, -4.0, -3.9)), ("bass-heavy noise (pink with a further -3 dB per octave)", (-4.0, -3.6, -3.3))):
        got = [float(d["phon_minus_pink"]) for d in loud if d["signal"] == signal]
        check("HM-089", f"{signal}: loudness level against pink noise at the three playback levels as in the table, largest difference (phon)", max(abs(g - w) for g, w in zip(got, want)) + abs(len(got) - 3), 0.0, 1e-9)
    check("HM-089", "every signal at -23.0 LUFS", max(abs(float(d["lufs"]) + 23.0) for d in loud), 0.0, 1e-9)
    dba = [float(d["spl_dba"]) for d in loud if d["anchor_db_spl"] == "73"]
    check("HM-089", "span of the A-weighted levels (dB)", max(dba) - min(dba), 26, 0.5)


    # --- run 3, stage 4, second reading and critique: what the corrected entries state
    def shelf_cookbook(fs, f0, gain_db, q):           # the usual second-order high shelf of the audio-EQ cookbook, for comparison only
        amp, w = 10 ** (gain_db / 40), 2 * math.pi * f0 / fs
        alpha, cw = math.sin(w) / (2 * q), math.cos(w)
        s = 2 * math.sqrt(amp) * alpha
        a0 = (amp + 1) - (amp - 1) * cw + s
        return ([amp * ((amp + 1) + (amp - 1) * cw + s) / a0, -2 * amp * ((amp - 1) + (amp + 1) * cw) / a0, amp * ((amp + 1) + (amp - 1) * cw - s) / a0],
                [1.0, 2 * ((amp - 1) - (amp + 1) * cw) / a0, ((amp + 1) - (amp - 1) * cw - s) / a0])
    kp = ppk.K_PROTO
    cook = shelf_cookbook(48000.0, kp["shelf_f0"], kp["shelf_gain_db"], kp["shelf_q"])
    diff = {f: ppk.biquad_mag_db(*cook, f, 48000.0) - ppk.biquad_mag_db(*ppk.K48_STAGE1, f, 48000.0) for f in range(200, 8001, 4)}
    worst_f = max(diff, key=lambda f: abs(diff[f]))
    check("HM-082", "cookbook high shelf with the same f0, gain and Q against the shelf of BS.1770: largest difference (dB)", diff[worst_f], -0.45, 0.005)
    check("HM-082", "frequency of that largest difference (Hz)", worst_f, 1590, 30)
    check("HM-082", "the same difference at 1 kHz (dB)", diff[1000], -0.22, 0.005)
    kr = math.tan(math.pi * 1681.974 / 48000.0)
    vh = 10 ** (3.99984 / 20)
    vb, a0 = vh ** 0.49966677, 1 + kr / 0.70718 + kr * kr
    rounded = [(vh + vb * kr / 0.70718 + kr * kr) / a0, 2 * (kr * kr - vh) / a0, (vh - vb * kr / 0.70718 + kr * kr) / a0, 1.0, 2 * (kr * kr - 1) / a0, (1 - kr / 0.70718 + kr * kr) / a0]
    check("HM-082", "error of the 48 kHz shelf coefficients with the rounded constants of the entry", max(abs(g - w) for g, w in zip(rounded, ppk.K48_STAGE1[0] + ppk.K48_STAGE1[1])), 2e-6, 1e-6)
    check("HM-082", "exponent of the band gain in the code", kp["shelf_vb_exponent"], 0.49966677, 5e-9)
    for attack, want in (("10", {"peak decoupled": (0.183, 0.096), "peak branching": (0.486, 0.263)}),):
        for detector, values in want.items():
            got = [float(d["ripple_db"]) for d in det_rows(detector, attack_ms=attack, f_hz="50") if d["release_ms"] in ("50", "100")]
            check("DP-COMP-023", f"{detector}, attack 10 ms, 50 Hz: ripple for releases of 50 and 100 ms as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, values)) + abs(len(got) - 2), 0.0, 1e-9)
    third = {}
    for label, detector, where, want50, want100 in (("branching 1/100", "peak branching", dict(attack_ms="1", release_ms="100"), 0.812, 0.408), ("branching 10/100", "peak branching", dict(attack_ms="10", release_ms="100"), 0.659, 0.330),
                                                     ("decoupled 10/100", "peak decoupled", dict(attack_ms="10", release_ms="100"), 0.224, 0.058), ("one-pole RMS 100", "RMS one-pole", dict(rms_time_ms="100"), 0.298, 0.149)):
        for f, want in (("50", want50), ("100", want100)):
            row = det_rows(detector, f_hz=f, **where)[0]
            third[(label, f)] = float(row["third_harmonic_percent_at_4to1"]) / (100 * float(row["gain_ripple_db_at_4to1"]) * math.log(10) / 80)
            check("DP-COMP-023", f"{label} ms at {f} Hz: third harmonic of the compressed tone as in the table (%)", float(row["third_harmonic_percent_at_4to1"]), want, 1e-9)
    check("DP-COMP-023", "gain ripple in dB per unit of third harmonic for a small sinusoidal ripple: 80 / ln 10", 80 / math.log(10), 34.7, 0.05)
    check("DP-COMP-023", "one-pole RMS, 100 ms, 50 Hz: third harmonic over that estimate", third[("one-pole RMS 100", "50")], 1.0, 0.01)
    ratios = [float(d["third_harmonic_percent_at_4to1"]) / (100 * float(d["gain_ripple_db_at_4to1"]) * math.log(10) / 80) for d in det
              if d["detector"].startswith("peak") and float(d["third_harmonic_percent_at_4to1"]) > 1e-4 and float(d["gain_ripple_db_at_4to1"]) >= 0.01]
    check("DP-COMP-023", "peak detectors: smallest third harmonic over the estimate (rows with a gain ripple of 0.01 dB or more)", min(ratios), 0.97, 0.03)
    check("DP-COMP-023", "peak detectors: largest third harmonic over the estimate", max(ratios), 1.30, 0.03)
    got = alias_dbc("tanh", 24, 4186)
    check("AU-010", "tanh, 24 dB over, 4186 Hz: aliases at 1x, 2x, 4x and 8x as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, (-13.9, -26.0, -47.2, -84.6))) + abs(len(got) - 4), 0.0, 1e-9)
    by_setting = {}
    for d in alias:
        by_setting.setdefault((d["base_rate_hz"], d["drive_db"], d["f0_hz"], d["oversampling"]), {})[d["curve"]] = float(d["alias_dbc"])
    driven = {k: v for k, v in by_setting.items() if k[1] in ("6", "12", "24")}
    check("AU-010", "combinations of rate, note and factor at 6, 12 and 24 dB", len(driven), 120, 0)
    check("AU-010", "of these, the cubic soft clipper aliases more than the hard clipper in", sum(1 for v in driven.values() if v["cubic soft clip"] > v["hard clip"]), 28, 0)
    check("AU-010", "of those 28, at 24 dB", sum(1 for k, v in driven.items() if v["cubic soft clip"] > v["hard clip"] and k[1] == "24"), 19, 0)
    for periods, want in ((0.52, 105), (1.29, 260), (2.29, 460), (1.00, 200), (2.38, 480), (4.84, 970), (9.82, 1960), (20.58, 4100)):
        check("AU-062", f"frequency above which a lead of {periods} periods is shorter than 5 ms (Hz)", periods / 0.005, want, 0.012 * want)
    step = (100e3 + 62.5e3 + 1.5e3 * 101) / (100e3 + 62.5e3)           # DP-TUBE-006: gain with over gain without the cathode capacitor
    check("DP-TUBE-006", "gain with a bypassed cathode over the gain without (100 kohm, 62.5 kohm, 1.5 kohm, mu 100)", step, 1.93, 0.005)
    check("DP-TUBE-006", "that step in dB", 20 * math.log10(step), 6, 0.3)
    check("DP-TUBE-006", "upper end of the shelf of 0.68 uF and 1.5 kohm (Hz)", step / (2 * math.pi * 1.5e3 * 0.68e-6), 300, 3)
    check("HM-050", "loudness at 8 phon from N = (LN/40)^2.86 - 0.005 (sone)", (8 / 40) ** 2.86 - 0.005, 0.005, 0.0005)
    check("HM-050", "loudness at 8 phon from LN = 40 (N + 0.0005)^0.35 (sone)", (8 / 40) ** (1 / 0.35) - 0.0005, 0.010, 0.0005)
    check("LP-025", "lower over upper end of the range, against the ratio of the two prevalences (23.81 % and 48.20 %)", 0.67 / 1.35 - 23.81 / 48.20, 0.0, 0.005)
    check("IN-100", "a source three times as far away, in dB", 20 * math.log10(3), 9.5, 0.05)
    check("DP-VA-006", "parameters of the grey-box model over those of the small baseline (10126 and 369)", 10126 / 369, 27, 0.5)
    check("HM-181", "ratio of the 8th to the 7th harmonic", 8 / 7, 1.14, 0.005)
    for signal, want in (("sine 1000 Hz", (15.3, 14.3, 13.1)), ("pink noise, low-pass 200 Hz", (18.9, 17.5, 16.5)), ("pink noise, high-pass 4 kHz", (11.6, 12.2, 12.3))):
        got = [float(d["gain_to_match_pink_db"]) for d in loud if d["signal"] == signal]
        check("HM-089", f"{signal}: change of level that matches pink noise at the three playback levels as in the table, largest difference (dB)", max(abs(g - w) for g, w in zip(got, want)) + abs(len(got) - 3), 0.0, 1e-9)
    for a, b, errors in (("vision_only_response_share_exp1", "auditory_only_response_share_exp1", 13.0), ("vision_only_response_share_exp4", "auditory_only_response_share_exp4", 37.8),
                         ("vision_only_response_share_aud_bias", "auditory_only_response_share_aud_bias", 41.9), ("vision_only_response_share_vis_bias", "auditory_only_response_share_vis_bias", 55.5)):
        check("CM-095", f"{a}: answers to one signal only, not more than the errors on the trials with two signals (1 = yes)", float(xone(a) + xone(b) <= errors), 1, 0)
    check("CM-095", "trials with both signals reported when attention was biased towards seeing (%)", 100 - 55.5, 44.5, 1e-9)
    check("NE-079", "effect of meaning in the later study, from its two response times (ms)", 1153 - 1105, xone("quiet_prime_semantic_effect"), 1e-9)

    # EF-001...050 (file 13): octave arithmetic of an esoteric teaching. The wanted figures are those that the website of the teaching prints: a weak
    # reference, the same doubling evaluated by others. It guards the coding and says nothing about a meaning of the numbers.
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "cosmic_octave_tones.csv"), encoding="utf-8", newline="") as fh:
        cosmic_rows = list(csv.DictReader(fh))

    def cosmic(body, cycle_starts):
        hit = [row for row in cosmic_rows if row["body"] == body and row["cycle"].startswith(cycle_starts)]
        assert len(hit) == 1, (body, cycle_starts)
        return hit[0]
    for body, cycle, entry, want in (("Earth", "mean solar day", "EF-010", 194.18), ("Earth", "sidereal rotation", "EF-010", 194.71), ("Earth", "tropical year", "EF-010", 136.10),
                                     ("Earth", "precession as the teaching", "EF-010", 172.06), ("Moon", "synodic month", "EF-011", 210.42), ("Moon", "sidereal month", "EF-011", 227.43),
                                     ("Moon", "Saros", "EF-011", 241.56), ("Moon", "interval between two culminations", "EF-011", 187.61), ("Moon", "Metonic", "EF-011", 229.22),
                                     ("Moon", "regression of the nodes", "EF-011", 234.16), ("Moon", "rotation of the line of apsides", "EF-011", 246.04),
                                     ("Mercury", "sidereal orbit", "EF-012", 141.27), ("Venus", "sidereal orbit", "EF-012", 221.23), ("Mars", "sidereal orbit", "EF-012", 144.72),
                                     ("Jupiter", "sidereal orbit", "EF-012", 183.58), ("Uranus", "sidereal orbit", "EF-012", 207.36), ("Sun", "construction", "EF-012", 126.22)):
        row = cosmic(body, cycle)
        tone = ppk.cycle_tone(float(row["period_s"]))[0]
        published("octave_shift cycle_tone", entry, f"{body}, {cycle}: tone from the period of the table (Hz)", tone, want, 0.011)
        check(entry, f"{body}, {cycle}: the row of the table holds that tone (Hz)", float(row["tone_hz"]), tone, 0.005)
    for body, cycle, entry, ours in (("Earth", "precession of the equinoxes", "EF-010", 173.04), ("Moon", "anomalistic", "EF-011", 225.51), ("Moon", "draconic", "EF-011", 228.35),
                                     ("Saturn", "sidereal orbit", "EF-012", 147.90), ("Neptune", "sidereal orbit", "EF-012", 211.43), ("Pluto", "sidereal orbit", "EF-012", 140.52),
                                     ("Sun", "sidereal rotation", "EF-012", 244.83)):
        check(entry, f"{body}, {cycle}: tone stated in the entry (Hz)", ppk.cycle_tone(float(cosmic(body, cycle)["period_s"]))[0], ours, 0.005)
    check("EF-001", "number of rows of the table of cycles", len(cosmic_rows), 41, 0)
    day, year = float(cosmic("Earth", "mean solar day")["period_s"]), float(cosmic("Earth", "tropical year")["period_s"])
    check("EF-001", "octaves from the day to its tone, to its tempo and to its colour, summed", ppk.cycle_tone(day)[1] + ppk.tone_tempo_bpm(1 / day)[1] + ppk.tone_colour_nm(1 / day)[1], 24 + 17 + 65, 0)
    check("EF-001", "the day 65 octaves up (10^14 Hz)", 2.0 ** 65 / day / 1e14, 4.27, 0.005)
    published("tone_tempo_bpm", "EF-010", "tempo of the year (beats per minute)", ppk.tone_tempo_bpm(1 / year)[0], 63.80, 0.005)
    published("tone_tempo_bpm", "EF-001", "tempo of the day (beats per minute)", ppk.tone_tempo_bpm(1 / day)[0], 91.02, 0.005)
    published("tone_colour_nm", "EF-010", "colour of the year (nm)", ppk.tone_colour_nm(1 / year)[0], 501, 0.5)
    published("tone_colour_nm", "EF-001", "colour of the day (nm)", ppk.tone_colour_nm(1 / day)[0], 702, 0.5)
    published("nearest_note", "EF-002", "year tone against the nearest note at A4 = 440 Hz (cents)", ppk.nearest_note(ppk.cycle_tone(year)[0])[1], -31.38, 0.05)
    published("concert_pitch_for", "EF-002", "A4 for which the year tone is a note (Hz)", ppk.concert_pitch_for(ppk.cycle_tone(year)[0]), 432.10, 0.005)
    check("EF-002", "A4 for which the day tone is a note (Hz)", ppk.concert_pitch_for(ppk.cycle_tone(day)[0]), 435.92, 0.005)
    check("EF-010", "tone of the precession at the present rate above the teaching's (cents)", 1200 * math.log2(173.04 / 172.06), 10, 0.5)
    published("", "EF-012", "frequency of the teaching's construction for the Sun (Hz)", 1 / float(cosmic("Sun", "construction")["period_s"]), 32312.52, 0.2)
    check("EF-012", "the same, as stated in the entry (Hz)", ppk.C_LIGHT_M_S ** 3 / (2 * math.pi * 1.32712e20), 32312.6, 0.05)
    check("EF-012", "GM/c^2 for the Sun (km)", 1.32712e20 / ppk.C_LIGHT_M_S ** 2 / 1000, 1.48, 0.005)
    for (name, octaves_up), want_nm in zip((("C4", 41), ("C#4", 41), ("D4", 41), ("D#4", 41), ("E4", 41), ("F4", 41), ("F#4", 40), ("G4", 40), ("G#4", 40), ("A4", 40), ("A#4", 40), ("B4", 40)),
                                           (521, 492, 464, 438, 414, 390, 737, 696, 657, 620, 585, 552)):
        nm, n = ppk.tone_colour_nm(ppk.note_hz(name))
        check("EF-030", f"{name}: wavelength of its octave in the visible range (nm) and the count of octaves", nm + 1000 * n, want_nm + 1000 * octaves_up, 0.5)
    published("", "EF-030", "A4 = 440 Hz, 40 octaves up (10^14 Hz)", 440 * 2.0 ** 40 / 1e14, 4.84, 0.005)
    check("EF-040", "H-alpha tone of the website against our Uranus tone (cents)", 1200 * math.log2(207.67 / 207.36), 3, 0.5)
    check("EF-040", "our Pluto tone against the H-beta tone of the website (cents)", 1200 * math.log2(140.52 / 140.18), 4, 0.5)
    check("EF-040", "pairs expected within 4 cents among 41 x 5 pairs spread at random over an octave", 41 * 5 * 8 / 1200, 1.4, 0.05)
    published("wavenumber_hz", "EF-041", "750 per cm as a frequency (10^13 Hz)", ppk.wavenumber_hz(750.0) / 1e13, 2.248, 0.001)
    for per_cm, want in ((750, 163.6), (776, 169.3), (850, 185.4), (937, 204.4), (996, 217.3)):
        published("wavenumber_hz octave_shift", "EF-041", f"{per_cm} per cm, lowered by octaves (Hz)", ppk.octave_shift(ppk.wavenumber_hz(per_cm), 125.0)[0], want, 0.06)
    for per_cm, want in ((752, 164.03), (789, 172.10), (806, 175.81), (858, 187.15), (925, 201.77), (1580, 172.32), (1620, 176.68), (1180, 128.70)):
        published("wavenumber_hz octave_shift", "EF-041", f"{per_cm} per cm, lowered by octaves (Hz)", ppk.octave_shift(ppk.wavenumber_hz(per_cm), 125.0)[0], want, 0.006)
    published("tone_colour_nm wavenumber_hz", "EF-041", "750 per cm: its octave in the visible range (nm)", ppk.tone_colour_nm(ppk.wavenumber_hz(750.0))[0], 417, 0.5)
    for nm, want in ((234, 145.7), (285, 239.2), (274, 248.8)):
        published("octave_shift", "EF-041", f"ultraviolet maximum at {nm} nm, lowered by octaves (Hz)", ppk.octave_shift(ppk.C_LIGHT_M_S / (nm * 1e-9), 125.0)[0], want, 0.06)
    published("", "EF-050", "7.83 Hz five octaves up (Hz)", 7.83 * 32, 250.56, 1e-9)
    check("EF-050", "9.36 Hz four octaves up (Hz)", 9.36 * 16, 149.76, 1e-9)
    published("", "EF-050", "A4 in equal temperament when C4 = 256 Hz (Hz)", 256 * 2 ** (9 / 12), 430.54, 0.005)
    check("EF-050", "that A4 below 440 Hz (cents)", -1200 * math.log2(256 * 2 ** (9 / 12) / 440), 38, 0.5)
    for arc, ratio in ((180, 2 / 1), (240, 3 / 2), (270, 4 / 3), (288, 5 / 4), (300, 6 / 5), (216, 5 / 3), (225, 8 / 5), (320, 9 / 8), (200, 9 / 5)):
        check("EF-051", f"arc of {arc} degrees as a frequency ratio", 360 / arc, ratio, 1e-12)

    # Entries from lecture sheets of E. Sengpiel (run 4): the formulas of the entries against the values that the sheets print
    for d_l, want in ((3, 25), (6.5, 50), (11, 75), (18, 100)):
        check("SP-203", f"direction from a level difference of {d_l} dB (% of the half base)", 1.729350e-4 * d_l ** 4 - 4.932668e-3 * d_l ** 3 - 0.148525 * d_l ** 2 + 8.818633 * d_l, want, 0.05)
        check("SP-203", f"level difference for {want} % (dB)", 1.066667e-7 * want ** 4 - 1.066667e-5 * want ** 3 + 7.333333e-4 * want ** 2 + 0.106667 * want, d_l, 0.01)
    for d_t, want in ((0.23, 25), (0.48, 50), (0.81, 75), (1.5, 100)):
        check("SP-203", f"direction from a time difference of {d_t} ms (% of the half base)", 21.090084 * d_t ** 4 - 61.293151 * d_t ** 3 + 17.099029 * d_t ** 2 + 107.748680 * d_t, want, 0.05)
        check("SP-203", f"time difference for {want} % (ms)", 2.346667e-8 * want ** 4 - 2.88e-6 * want ** 3 + 1.293333e-4 * want ** 2 + 7.4e-3 * want, d_t, 0.001)
    check("SP-206", "50 % of the half base of loudspeakers at 30 degrees, as an angle (degrees)", math.degrees(math.atan(0.5 * math.tan(math.radians(30)))), 16.1, 0.05)
    check("SP-212", "side signal below the mid for a level ratio of 6.5 dB (dB)", -20 * math.log10((10 ** (6.5 / 20) - 1) / (10 ** (6.5 / 20) + 1)), 8.9, 0.05)
    for spacing_cm, want in ((60, 118), (80, 80), (90, 70), (100, 62)):
        check("IN-137", f"recording angle of parallel omnis {spacing_cm} cm apart (degrees)", 2 * math.degrees(math.asin(343 * 0.0015 / (spacing_cm / 100))), want, 0.6)
    for distance_m, want_cm in ((2, 53), (8, 73), (14, 104)):
        check("IN-140", f"spacing for 1.5 ms at the edge of a stage 16 m wide, {distance_m} m away (cm)", 100 * 343 * 0.0015 / math.sin(math.atan(8 / distance_m)), want_cm, 0.6)
    check("IN-147", "first notch of a pair 17 cm apart for sound from 60 degrees, with the rounded delay of 0.4 ms (Hz)", 1 / (2 * 0.0004), 1250, 1e-6)
    for b, want_gamma in ((0.0, 1), (0.5, 3), (0.633975, 3.73), (0.75, 4), (1.0, 3)):
        check("DP-MIC-007", f"directivity factor of the pattern with gradient part {b}", 1 / (1 - 2 * b + 4 / 3 * b * b), want_gamma, 0.005)
    check("DP-MIC-018", "corner frequency of 50 pF and 1 gigaohm (Hz)", 1 / (2 * math.pi * 1e9 * 50e-12), 3.18, 0.005)
    for kelvin, want in ((5, 14.65), (10, 29.05), (20, 57.16)):
        check("IN-028", f"pitch of a flue pipe {kelvin} K above 20 degrees Celsius (cents)", 1200 * math.log2(math.sqrt((293.15 + kelvin) / 293.15)), want, 0.05)
    for octaves, want_q in ((1 / 3, 4.318), (1, 1.414), (2, 0.667), (3, 0.404)):
        check("DP-ELEC-006", f"Q of a band {octaves:.3g} octaves wide", math.sqrt(2 ** octaves) / (2 ** octaves - 1), want_q, 0.0006)
    for micro_s, want_hz in ((3183, 50), (318, 500.5), (75, 2122), (50, 3183), (15, 10610)):
        check("DP-ELEC-008", f"corner frequency of a time constant of {micro_s} microseconds (Hz)", 159155 / micro_s, want_hz, 0.6)
    for percent, want_db in ((10, 20), (2, 34), (1, 40), (0.5, 46), (0.1, 60)):
        check("AU-028", f"distortion of {percent} % as an attenuation (dB)", -20 * math.log10(percent / 100), want_db, 0.05)
    check("DP-COMP-021", "514 against 250 nWb/m (dB)", 20 * math.log10(514 / 250), 6.3, 0.05)
    check("DP-COMP-022", "+6 dBu at -9 dBFS: full scale (dBu)", 6 + 9, 15, 0)

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "molecule_octave_tones.csv"), encoding="utf-8", newline="") as fh:
        molecule_rows = list(csv.DictReader(fh))
    check("EF-041", "rows of the table of molecule bands (24 printed by a website, 17 collected infrared, 3 collected ultraviolet)", len(molecule_rows), 44, 0)
    dmt_rows = [row for row in molecule_rows if row["substance"] == "DMT"]
    check("EF-042", "rows of DMT in the table of molecule bands (6 infrared, 3 ultraviolet)", len(dmt_rows), 9, 0)
    dmt_738 = [row for row in dmt_rows if row["band"] == "738.27"][0]
    check("EF-042", "DMT band at 738.27 per cm, 37 octaves lower, straight from the speed of light (Hz)", float(dmt_738["tone_hz"]), 299792458.0 * 73827.0 / 2 ** 37, 0.005)
    dmt_275 = [row for row in dmt_rows if row["band"] == "275"][0]
    check("EF-042", "DMT ultraviolet band at 275 nm, one octave lower in frequency (nm)", float(dmt_275["colour_nm"]), 550.0, 0.5)
    caffeine = [row for row in molecule_rows if row["substance"] == "caffeine" and row["band"] == "1698"][0]
    check("EF-041", "caffeine band at 1698 per cm lowered by octaves: the row of the table (Hz)", float(caffeine["tone_hz"]), ppk.octave_shift(ppk.wavenumber_hz(1698.0), 125.0)[0], 0.005)

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "stimulation_index.csv"), encoding="utf-8", newline="") as fh:
        index_rows = list(csv.DictReader(fh))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "knowledge", "14-stimulation-other-routes-substances.md"), encoding="utf-8") as fh:
        st_entries = sum(1 for line in fh if line.startswith("- **ST-"))
    check("ST-001", "index of the stimulation entries: every entry stands in it once", len({row["id"] for row in index_rows}), len(index_rows), 0)
    check("ST-001", "index of the stimulation entries: one row for every entry of file 14", len([row for row in index_rows if row["id"].startswith("ST-")]), st_entries, 0)
    index_dmt = [row for row in index_rows if row["id"] == "ST-281"][0]
    check("ST-281", "index row of the entry: alpha, delta and gamma are named", sum(word in index_dmt["rhythms_named"].split("; ") for word in ("alpha", "delta", "gamma")), 3, 0)

    print()
    if FAILS:
        print("FAILED:", sorted(set(FAILS)))
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
    check_inventory()
