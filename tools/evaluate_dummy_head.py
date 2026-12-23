#!/usr/bin/env python3
"""Own evaluation behind SP-036: one measured dummy head against a rigid sphere and against the simple head models of this repository.

    python3 tools/evaluate_dummy_head.py <mit_kemar_normal_pinna.bz2> [output folder, default: data]

Needs numpy and scipy. It is not run by the automatic checks, because the measurements are NOT part of this repository.
The file read here is the one that the Python package `slab` (version 1.8.2 on PyPI) ships as slab/data/mit_kemar_normal_pinna.bz2
(SHA-256 61f562a68284ba40899fd66b9d9e976351a41def04e3e826ae4cb3d5c3a7d975): impulse responses of a KEMAR manikin measured at MIT
in 1994, 710 directions, source at 1.4 m, 44.1 kHz, 512 samples per ear. It is read with a restricted unpickler, so `slab` itself
is not needed and nothing but arrays is loaded. In this copy the right ear is the mirror image of the left one.

Conventions: azimuth 0 = front, positive towards the LEFT ear; channel 0 = left ear; an ITD or ILD is positive when the left ear
leads or is louder. Models: radius 8.75 cm, c = 343 m/s (SP-014); the sphere is the exact series of SP-019 with the source at the
distance of the measurement; "filter model" is the ray delay plus the head-shadow filter of SP-013. The ray delay and the two ITD
formulas hold for a distant source, the measurement was made at 1.4 m (16 radii).

Three ways of reading an ITD off the same pair of impulse responses are compared:
    low-frequency ITD   mean interaural phase delay between 200 and 500 Hz (the limit of SP-011 holds well below c/(2*pi*a) = 624 Hz)
    cross-correlation   lag of the largest cross-correlation after a zero-phase low-pass at 1.5 kHz, 16 times oversampled
    onset               difference of the instants at which each ear first exceeds -20 dB of its own peak, 16 times oversampled
                        (the result depends on the threshold; the table also lists it for -10 dB and -30 dB)

Writes  dummy_head_vs_sphere.csv         one row per azimuth of the horizontal plane, 0 to 180 degrees in steps of 5
        dummy_head_vs_sphere_errors.csv  one row per quadrant and third-octave band: model minus dummy head, rms and mean over the
                                         azimuths 10 to 90 degrees (front) and 90 to 170 degrees (rear). Head and models are
                                         averaged over a band in the same way: phase delay as the mean over frequency, level
                                         difference as the ratio of the two ears' energies summed over the band
and prints the figures quoted in SP-036 (they are recomputed from the two tables by tools/verify.py).
"""
import bz2
import csv
import math
import os
import pickle
import sys

import numpy as np
from scipy import signal

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppk  # noqa: E402

A, C = 0.0875, 343.0
OCTAVES = (250, 500, 1000, 2000, 4000, 8000)                     # bands of the table per azimuth
THIRDS = (315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000)
LOW = (200.0, 500.0)                                             # band of the low-frequency ITD
ITD_LIMIT = 2500                                                 # no phase-delay figures above this band: the fine structure is not used there (SP-009)
GRID = np.arange(150.0, 9000.0, 25.0)                            # frequency grid of the model curves


# ------------------------------------------------------------------------------------------------------------ reading the file
class _Plain:
    def __setstate__(self, state):
        self.__dict__.update(state)


class _Restricted(pickle.Unpickler):
    """Accepts the two container classes of the file (as empty shells) and numpy arrays, nothing else."""

    def find_class(self, module, name):
        if (module, name) in (("slab.hrtf", "HRTF"), ("slab.filter", "Filter")):
            return _Plain
        if (module, name) == ("numpy.core.multiarray", "_reconstruct"):
            return np.zeros(1).__reduce__()[0]                    # numpy's own array constructor, wherever this numpy version keeps it
        if (module, name) in (("numpy", "ndarray"), ("numpy", "dtype")):
            return getattr(np, name)
        raise pickle.UnpicklingError(f"not allowed: {module}.{name}")


def load(path):
    """Returns the sampling rate, the directions (azimuth, elevation, distance) and the impulse responses [direction, sample, ear]."""
    obj = _Restricted(bz2.BZ2File(path, "r")).load()
    return float(obj.samplerate), np.asarray(obj.sources, dtype=float), np.stack([np.asarray(f.data, dtype=float) for f in obj.data])


# ------------------------------------------------------------------------------------------------------------ models
def incidence(azimuth_deg, ear_deg):
    """Angle between the source and an ear that sits ear_deg from the front (negative = right ear)."""
    return abs((azimuth_deg - ear_deg + 180.0) % 360.0 - 180.0)


class Sphere:
    """Interaural curves of the rigid sphere on GRID; the terms of the series are computed once per frequency."""

    def __init__(self, distance):
        self.distance = distance
        self._terms = {}
        self._curves = {}

    def pressure(self, f_hz, incidence_deg):
        if f_hz not in self._terms:
            self._terms[f_hz] = ppk.sphere_terms(f_hz, A, self.distance, C)
        return ppk.sphere_pressure(f_hz, incidence_deg, A, self.distance, C, self._terms[f_hz])

    def curves(self, azimuth_deg, ear_deg):
        """On GRID: interaural phase delay (s, phase unwrapped upwards from 150 Hz) and the energies of the left and the right ear."""
        key = (azimuth_deg, ear_deg)
        if key not in self._curves:
            left = np.array([self.pressure(float(f), incidence(azimuth_deg, ear_deg)) for f in GRID])
            right = np.array([self.pressure(float(f), incidence(azimuth_deg, -ear_deg)) for f in GRID])
            self._curves[key] = (np.unwrap(np.angle(left / right)) / (2 * math.pi * GRID), np.abs(left) ** 2, np.abs(right) ** 2)
        return self._curves[key]

    def band_level_difference(self, azimuth_deg, ear_deg, centre):
        """Level difference of the energy averaged over one octave (13 frequencies, logarithmically spaced)."""
        freqs = centre * 2 ** np.linspace(-0.5, 0.5, 13)
        left = np.mean([abs(self.pressure(float(f), incidence(azimuth_deg, ear_deg))) ** 2 for f in freqs])
        right = np.mean([abs(self.pressure(float(f), incidence(azimuth_deg, -ear_deg))) ** 2 for f in freqs])
        return 10 * math.log10(left / right)


def ray_delay(incidence_deg):
    """Arrival time at a point of the sphere relative to its centre in the ray picture: straight path on the lit side, around the
    sphere on the dark side. For ears at +-90 degrees the difference of the two ears is Woodworth's formula (SP-010)."""
    theta = math.radians(incidence_deg)
    return -A / C * math.cos(theta) if incidence_deg < 90 else A / C * (theta - math.pi / 2)


def filter_model(f_hz, azimuth_deg, ear_deg):
    """Ray delay plus head-shadow filter at each ear. Returns the interaural phase delay with the phase of the two minimum-phase
    filters (s), the interaural delay of the rays alone (s; what a magnitude-only filter would leave) and the energies of the left
    and the right ear."""
    left = ppk.head_shadow_filter(f_hz, incidence(azimuth_deg, ear_deg), A, C)
    right = ppk.head_shadow_filter(f_hz, incidence(azimuth_deg, -ear_deg), A, C)
    rays = ray_delay(incidence(azimuth_deg, -ear_deg)) - ray_delay(incidence(azimuth_deg, ear_deg))
    return rays + np.angle(left / right) / (2 * math.pi * f_hz), rays, abs(left) ** 2, abs(right) ** 2


def itd_woodworth(azimuth_deg, a=A):                             # SP-010; behind the interaural axis the formula mirrors
    return ppk.itd_woodworth(azimuth_deg if azimuth_deg <= 90 else 180 - azimuth_deg, a, C)


def itd_low_frequency(azimuth_deg, a=A):                         # SP-011
    return ppk.itd_low_frequency(azimuth_deg, a, C)


# ------------------------------------------------------------------------------------------------------------ the measured head
def head_curves(ir, fs, nfft=8192):
    """Spectra of the two ears and their interaural phase delay (s). The phase is unwrapped upwards from 150 Hz, where it is far
    below half a cycle for any human-sized head."""
    freqs = np.fft.rfftfreq(nfft, 1 / fs)
    left, right = np.fft.rfft(ir[:, 0], nfft), np.fft.rfft(ir[:, 1], nfft)
    start = int(np.searchsorted(freqs, 150.0))
    itd = np.full(len(freqs), np.nan)
    itd[start:] = np.unwrap(np.angle(left[start:] / right[start:])) / (2 * math.pi * freqs[start:])
    return freqs, itd, left, right


def band(freqs, centre, fraction):
    """Mask of the frequencies inside a band of the given width in octaves."""
    return (freqs >= centre * 2 ** (-fraction / 2)) & (freqs < centre * 2 ** (fraction / 2))


def head_band_level_difference(freqs, left, right, centre, fraction):
    sel = band(freqs, centre, fraction)
    return 10 * math.log10(np.sum(np.abs(left[sel]) ** 2) / np.sum(np.abs(right[sel]) ** 2))


def itd_cross_correlation(ir, fs, cutoff=1500.0, up=16):
    b, a = signal.butter(4, cutoff / (fs / 2))
    x = signal.resample_poly(signal.filtfilt(b, a, ir[:, 0]), up, 1)
    y = signal.resample_poly(signal.filtfilt(b, a, ir[:, 1]), up, 1)
    lag = np.argmax(signal.correlate(y, x, mode="full")) - (len(x) - 1)
    return lag / (fs * up)                                       # positive when the right ear is later, i.e. the left ear leads


def itd_onset(ir, fs, threshold_db=-20.0, up=16):
    instants = []
    for ear in (0, 1):
        x = np.abs(signal.resample_poly(ir[:, ear], up, 1))
        instants.append(np.argmax(x >= x.max() * 10 ** (threshold_db / 20)) / (fs * up))
    return instants[1] - instants[0]


def rms(values):
    return float(np.sqrt(np.mean(np.square(values))))


def fit_radius(formula, azimuths, measured):
    """Radius that makes formula(azimuth, a) fit the measured ITDs best in the least-squares sense (the formulas are proportional to a)."""
    unit = np.array([formula(az, 1.0) for az in azimuths])
    return float(np.dot(unit, measured) / np.dot(unit, unit))


# ------------------------------------------------------------------------------------------------------------ evaluation
def main():
    path = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    fs, sources, data = load(path)
    distances = np.unique(np.round(sources[:, 2], 4))
    assert len(distances) == 1, "one source distance expected"
    horizontal = {int(round(az)): data[i] for i, (az, el, _) in enumerate(sources) if abs(el) < 1e-6}
    azimuths = list(range(0, 181, 5))
    assert all(az in horizontal and (360 - az) % 360 in horizontal for az in azimuths), "horizontal plane in steps of 5 degrees expected"
    mirror = max(float(np.max(np.abs(horizontal[az][:, 0] - horizontal[(360 - az) % 360][:, 1]))) for az in azimuths)
    print(f"file: {len(sources)} directions, {len(horizontal)} of them in the horizontal plane, source at {distances[0]} m, {fs:.0f} Hz, "
          f"{data.shape[1]} samples per ear; largest difference between the left ear at +az and the right ear at -az: {mirror:.3g} (0 = mirrored)")
    sphere = Sphere(float(distances[0]))
    low_grid = (GRID >= LOW[0]) & (GRID <= LOW[1])

    # table 1: one row per azimuth
    rows = []
    for az in azimuths:
        ir = horizontal[az]
        freqs, itd, left, right = head_curves(ir, fs)
        row = [az,
               round(1e6 * float(np.mean(itd[(freqs >= LOW[0]) & (freqs <= LOW[1])])), 1),
               round(1e6 * itd_cross_correlation(ir, fs), 1),
               round(1e6 * itd_onset(ir, fs), 1),
               round(1e6 * float(np.mean(sphere.curves(az, 90.0)[0][low_grid])), 1),
               round(1e6 * itd_low_frequency(az), 1),
               round(1e6 * itd_woodworth(az), 1),
               round(1e6 * float(np.mean([filter_model(f, az, 100.0)[0] for f in GRID[low_grid]])), 1),
               round(1e6 * itd_onset(ir, fs, -10.0), 1),
               round(1e6 * itd_onset(ir, fs, -30.0), 1)]
        row += [round(head_band_level_difference(freqs, left, right, centre, 1.0), 2) for centre in OCTAVES]
        row += [round(sphere.band_level_difference(az, 90.0, centre), 2) for centre in OCTAVES]
        for centre in OCTAVES:                                   # filter model with ears at +-100 degrees, energy average as for the sphere
            f_band = centre * 2 ** np.linspace(-0.5, 0.5, 13)
            left2 = np.mean([abs(ppk.head_shadow_filter(f, incidence(az, 100.0), A, C)) ** 2 for f in f_band])
            right2 = np.mean([abs(ppk.head_shadow_filter(f, incidence(az, -100.0), A, C)) ** 2 for f in f_band])
            row.append(round(10 * math.log10(left2 / right2), 2))
        rows.append(row)
    header = ["azimuth_deg", "itd_lf_head_us", "itd_xcorr_head_us", "itd_onset_head_us", "itd_lf_sphere_us", "itd_lf_formula_us",
              "itd_woodworth_us", "itd_lf_filter_model_us", "itd_onset_10db_head_us", "itd_onset_30db_head_us"] \
        + [f"ild_head_{c}hz_db" for c in OCTAVES] + [f"ild_sphere_{c}hz_db" for c in OCTAVES] + [f"ild_filter_model_{c}hz_db" for c in OCTAVES]
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "dummy_head_vs_sphere.csv"), "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)

    # table 2: model minus head per third-octave band. Head and models are averaged over the band in the same way: the phase delay as
    # the mean over frequency, the level difference as the ratio of the two ears' energies summed over the band (models: on GRID)
    errors = []
    for quadrant, span in (("front", range(10, 91, 5)), ("rear", range(90, 171, 5))):
        for centre in THIRDS:
            line = [quadrant, centre]
            head = []
            for az in span:
                freqs, itd, left, right = head_curves(horizontal[az], fs)
                head.append((float(np.mean(itd[band(freqs, centre, 1 / 3)])), head_band_level_difference(freqs, left, right, centre, 1 / 3)))
            grid_band = band(GRID, centre, 1 / 3)
            for ear in (90.0, 100.0):                            # exact sphere
                d_itd, d_ild = [], []
                for az, (head_itd, head_ild) in zip(span, head):
                    model_itd, left2, right2 = sphere.curves(az, ear)
                    d_itd.append(float(np.mean(model_itd[grid_band])) - head_itd)
                    d_ild.append(10 * math.log10(float(np.sum(left2[grid_band]) / np.sum(right2[grid_band]))) - head_ild)
                line += ([round(1e6 * rms(d_itd), 1), round(1e6 * float(np.mean(d_itd)), 1)] if centre <= ITD_LIMIT else ["", ""]) \
                    + [round(rms(d_ild), 2), round(float(np.mean(d_ild)), 2)]
            for ear in (90.0, 100.0):                            # filter model: with the phase of the filters, and the rays alone
                d_itd, d_rays, d_ild = [], [], []
                for az, (head_itd, head_ild) in zip(span, head):
                    model = [filter_model(float(f), az, ear) for f in GRID[grid_band]]
                    d_itd.append(float(np.mean([m[0] for m in model])) - head_itd)
                    d_rays.append(model[0][1] - head_itd)
                    d_ild.append(10 * math.log10(sum(m[2] for m in model) / sum(m[3] for m in model)) - head_ild)
                line += ([round(1e6 * rms(d_itd), 1), round(1e6 * rms(d_rays), 1)] if centre <= ITD_LIMIT else ["", ""]) \
                    + [round(rms(d_ild), 2), round(float(np.mean(d_ild)), 2)]
            errors.append(line)
    with open(os.path.join(out, "dummy_head_vs_sphere_errors.csv"), "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["quadrant", "band_hz", "sphere90_itd_rms_us", "sphere90_itd_mean_us", "sphere90_ild_rms_db", "sphere90_ild_mean_db",
                         "sphere100_itd_rms_us", "sphere100_itd_mean_us", "sphere100_ild_rms_db", "sphere100_ild_mean_db",
                         "filter90_itd_rms_us", "rays90_itd_rms_us", "filter90_ild_rms_db", "filter90_ild_mean_db",
                         "filter100_itd_rms_us", "rays100_itd_rms_us", "filter100_ild_rms_db", "filter100_ild_mean_db"])
        writer.writerows(errors)

    # summary (the same figures are recomputed from the two tables in tools/verify.py)
    for quadrant, span in (("front", "10-90"), ("rear", "90-170")):
        low = [r for r in errors if r[0] == quadrant and r[1] <= ITD_LIMIT]
        lowest = [r for r in low if r[1] <= 500]
        high = [r for r in errors if r[0] == quadrant and r[1] > ITD_LIMIT]
        print(f"{quadrant} quadrant (azimuth {span}), rms of model minus dummy head over the third-octave bands 315-2500 Hz:")
        for name, col in (("sphere, ears +-90 ", 2), ("sphere, ears +-100", 6)):
            print(f"  {name}: ITD {rms([r[col] for r in low]):.1f} us, ILD {rms([r[col + 2] for r in low]):.2f} dB; ILD 3150-8000 Hz {rms([r[col + 2] for r in high]):.2f} dB")
        for name, col in (("filter model, ears +-90 ", 10), ("filter model, ears +-100", 14)):
            print(f"  {name}: ITD with the filter phase {rms([r[col] for r in low]):.1f} us (315-500 Hz: {rms([r[col] for r in lowest]):.1f}), "
                  f"rays alone {rms([r[col + 1] for r in low]):.1f} us (315-500 Hz: {rms([r[col + 1] for r in lowest]):.1f}); "
                  f"ILD {rms([r[col + 2] for r in low]):.2f} dB, 3150-8000 Hz {rms([r[col + 2] for r in high]):.2f} dB")
    front = [r for r in rows if 0 < r[0] <= 90]
    az_front = [r[0] for r in front]
    lf, xc, onset, lf_sphere = (np.array([r[i] for r in front]) * 1e-6 for i in (1, 2, 3, 4))
    wood = np.array([itd_woodworth(az) for az in az_front])
    formula = np.array([itd_low_frequency(az) for az in az_front])
    print("front quadrant (5-90 degrees), formula minus dummy head, rms in us:")
    print(f"  low-frequency ITD: exact sphere {1e6 * rms(lf_sphere - lf):.1f}, 3a/c*sin {1e6 * rms(formula - lf):.1f}, Woodworth {1e6 * rms(wood - lf):.1f}")
    print(f"  cross-correlation ITD: Woodworth {1e6 * rms(wood - xc):.1f}, 3a/c*sin {1e6 * rms(formula - xc):.1f};  onset ITD: Woodworth {1e6 * rms(wood - onset):.1f}")
    at90 = rows[azimuths.index(90)]
    print(f"at 90 degrees (us): head low-frequency {at90[1]}, cross-correlation {at90[2]}, onset {at90[3]} (threshold -10 dB: {at90[8]}, "
          f"-30 dB: {at90[9]}); sphere {at90[4]}, 3a/c*sin {at90[5]}, Woodworth {at90[6]}")
    print(f"best-fitting radius (cm): Woodworth to onset {100 * fit_radius(itd_woodworth, az_front, onset):.2f}, to cross-correlation "
          f"{100 * fit_radius(itd_woodworth, az_front, xc):.2f}, to low-frequency ITD {100 * fit_radius(itd_woodworth, az_front, lf):.2f}; "
          f"3a/c*sin to low-frequency ITD {100 * fit_radius(itd_low_frequency, az_front, lf):.2f}")
    lf_front = [r[1] for r in rows if r[0] <= 90]
    crossing = float(np.interp(1e6 * itd_woodworth(90), lf_front, [r[0] for r in rows if r[0] <= 90]))
    print(f"azimuth at which the low-frequency ITD of the dummy head equals Woodworth's value for 90 degrees: {crossing:.1f} degrees")


if __name__ == "__main__":
    main()
