#!/usr/bin/env python3
"""Numeric self-checks of the knowledge base. Must pass before every commit: python3 tools/verify.py

Each check names the entry it protects. A failing check means the entry or the formula in ppk.py is wrong.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppk  # noqa: E402

FAILS = []


def check(entry, what, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'ok  ' if ok else 'FAIL'} {entry:12s} {what}: got {got:.6g}, want {want:.6g} ±{tol:g}")
    if not ok:
        FAILS.append(entry)


def main():
    # --- HM: scales
    check("HM-020", "ERB at 1 kHz (Hz)", ppk.erb_hz(1000), 132.6, 0.05)
    check("HM-020", "ERB at 4 kHz (Hz)", ppk.erb_hz(4000), 456.5, 0.1)
    check("HM-021", "ERB number at 20 Hz", ppk.erb_number(20), 0.78, 0.01)
    check("HM-021", "ERB number at 20 kHz", ppk.erb_number(20000), 41.6, 0.1)
    check("HM-021", "ERB number round trip 1 kHz", ppk.erb_number_to_hz(ppk.erb_number(1000)), 1000, 1e-6)
    worst_zt = max(abs(ppk.bark_zwicker_terhardt(f) - i) for i, f in enumerate(ppk.BARK_EDGES) if i > 0)
    worst_v = max(abs(ppk.bark_voelk(f) - i) for i, f in enumerate(ppk.BARK_EDGES) if i > 0)
    check("HM-024", "Zwicker-Terhardt max error at table edges (Bark)", worst_zt, 0.0, 0.25)
    check("HM-026", "Voelk max error at table edges (Bark)", worst_v, 0.0, 0.10)
    check("HM-024", "Zwicker-Terhardt at 20 kHz", ppk.bark_zwicker_terhardt(20000), 24.58, 0.01)
    check("HM-026", "Voelk at 20 kHz", ppk.bark_voelk(20000), 24.86, 0.01)
    check("HM-026", "Voelk round trip 3 kHz", ppk.bark_voelk_inv(ppk.bark_voelk(3000)), 3000, 1e-6)
    check("HM-025", "Traunmueller round trip 1 kHz", ppk.bark_traunmueller_inv(ppk.bark_traunmueller(1000)), 1000, 1e-6)
    check("HM-025", "Traunmueller at 1 kHz (Bark)", ppk.bark_traunmueller(1000), 8.5, 0.1)
    check("HM-024", "critical bandwidth at 1 kHz (Hz)", ppk.cbw_zwicker_terhardt(1000), 160, 5)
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
    check("HM-090", "A-weighting at 1 kHz (dB)", ppk.a_weighting_db(1000), 0.0, 0.01)
    check("HM-090", "A-weighting at 100 Hz (dB)", ppk.a_weighting_db(100), -19.1, 0.1)
    check("HM-090", "A-weighting at 10 kHz (dB)", ppk.a_weighting_db(10000), -2.5, 0.1)
    check("HM-090", "C-weighting at 1 kHz (dB)", ppk.c_weighting_db(1000), 0.0, 0.01)
    check("HM-090", "C-weighting at 31.5 Hz (dB)", ppk.c_weighting_db(31.5), -3.0, 0.1)
    s1, s2 = ppk.k_weighting_coeffs(48000.0)
    for name, got, want in (("stage1 b", s1[0], ppk.K48_STAGE1[0]), ("stage1 a", s1[1], ppk.K48_STAGE1[1]),
                            ("stage2 a", s2[1], ppk.K48_STAGE2[1])):
        check("HM-082", f"K prototype reproduces BS.1770 48 kHz {name}", max(abs(g - w) for g, w in zip(got, want)), 0.0, 1e-9)
    check("HM-080", "K-weighting gain at 997 Hz (dB)", ppk.k_weighting_db(997.0), 0.691, 0.002)
    check("HM-082", "K-weighting at 96 kHz vs 48 kHz at 1 kHz (dB)", ppk.k_weighting_db(1000.0, 96000.0) - ppk.k_weighting_db(1000.0), 0.0, 0.03)

    # --- DP-AIR: ISO 9613-1 against the octave-band table of ISO 9613-2 (dB/km)
    check("DP-AIR-001", "speed of sound at 20 C (m/s)", ppk.speed_of_sound(20.0), 343.2, 0.1)
    table_10c_70 = {63: 0.1, 125: 0.4, 250: 1.0, 500: 1.9, 1000: 3.7, 2000: 9.7, 4000: 32.8, 8000: 117.0}
    for f, want in table_10c_70.items():
        check("DP-AIR-010", f"absorption 10 C / 70 % at {f} Hz (dB/km)", 1000 * ppk.air_absorption_db_per_m(f, 10, 70), want, max(0.06, 0.02 * want))
    table_20c_70 = {63: 0.1, 125: 0.3, 250: 1.1, 500: 2.8, 1000: 5.0, 2000: 9.0, 4000: 22.9, 8000: 76.6}
    for f, want in table_20c_70.items():
        check("DP-AIR-010", f"absorption 20 C / 70 % at {f} Hz (dB/km)", 1000 * ppk.air_absorption_db_per_m(f, 20, 70), want, max(0.06, 0.02 * want))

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

    # --- BC: derived numbers
    check("BC-202", "Np/(m MHz) to dB/(cm MHz) factor", 8.686 / 100, 0.0869, 0.0001)
    check("BC-204", "fat/muscle intensity reflection (%)", 100 * ((1.70 - 1.38) / (1.70 + 1.38)) ** 2, 1.08, 0.05)
    check("BC-205", "Doppler shift 5 MHz, 1 m/s, 60 deg (Hz)", 2 * 5e6 * 1.0 * 0.5 / 1540, 3247, 2)
    check("BC-201", "round-trip time per cm at 1540 m/s (us)", 2 * 0.01 / 1540 * 1e6, 13.0, 0.05)
    check("BC-121", "half wavelength at 40 kHz in air (mm)", 343.0 / 40000 / 2 * 1e3, 4.29, 0.01)

    # --- SP
    check("SP-010", "Woodworth ITD at 90 deg, a = 8.75 cm (us)", 1e6 * ppk.itd_woodworth(90), 656, 1)
    check("SP-011", "low-frequency ITD at 90 deg, a = 8.75 cm (us)", 1e6 * ppk.itd_low_frequency(90), 765, 1)


    # --- run 2 (2026-12-22): dose, monitoring level, thresholds.
    # Independent reference values (published figures): the three peak conversions (directive footnotes), 88 dB(A)/4 h and
    # 100 dB(A)/15 min (NIOSH table), the OSHA 2 h example, 1.6 and 0.51 Pa2h (WHO-ITU), 82 dB(A) (EBU), 17.8 kHz (band edge).
    # The other checks only guard the arithmetic that the entries print.
    check("HH-005", "200 Pa peak re 20 uPa (dB), directive footnote 140", ppk.pa_to_db(200), 140.0, 0.05)
    check("HH-005", "140 Pa peak (dB), directive footnote 137", ppk.pa_to_db(140), 137.0, 0.15)
    check("HH-005", "112 Pa peak (dB), directive footnote 135", ppk.pa_to_db(112), 135.0, 0.05)
    check("HH-005", "dose of 88 dB(A) for 4 h, 3 dB rule (%)", ppk.dose_percent(88, 4), 100.0, 0.5)
    check("HH-005", "dose of 85 dB(A) for 10 h (%)", ppk.dose_percent(85, 10), 125.0, 0.01)
    check("HH-005", "dose of 79 dB(A) for 8 h (%)", ppk.dose_percent(79, 8), 25.0, 0.2)
    check("HH-005", "dose of 79 dB(A) for 10 h (%)", ppk.dose_percent(79, 10), 31.0, 0.5)
    check("HH-005", "time to 100% at 100 dB(A), 3 dB rule (min)", 60 * ppk.permitted_hours(100), 15.0, 0.3)
    check("HH-005", "OSHA 5 dB rule: hours at 100 dB(A), published example 2 h", ppk.permitted_hours(100, criterion=90, exchange=5), 2.0, 1e-9)
    check("HH-006", "80 dB(A) for 40 h (Pa2h), WHO-ITU figure 1.6", ppk.sound_exposure_pa2h(80, 40), 1.6, 0.001)
    check("HH-006", "75 dB(A) for 40 h (Pa2h), WHO-ITU figure 0.51", ppk.sound_exposure_pa2h(75, 40), 0.51, 0.005)
    check("LP-004", "EBU listening level, 2 channels (dB(A)), published 82", ppk.ebu_listening_level(2), 82.0, 0.02)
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

    print()
    if FAILS:
        print("FAILED:", sorted(set(FAILS)))
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
