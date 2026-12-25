"""Shared formulas of the knowledge base. Each function names the entry ID it implements.

Pure Python 3, standard library only. Imported by generate_tables.py and verify.py.
"""
import cmath
import math

# ---------------------------------------------------------------- hearing models and scales (HM)

def erb_hz(f):                      # HM-020
    return 24.7 * (4.37 * f / 1000.0 + 1.0)

def erb_number(f):                  # HM-021
    return 21.4 * math.log10(4.37 * f / 1000.0 + 1.0)

def erb_number_to_hz(e):            # HM-021
    return (10.0 ** (e / 21.4) - 1.0) * 1000.0 / 4.37

BARK_EDGES = [20, 100, 200, 300, 400, 510, 630, 770, 920, 1080, 1270, 1480, 1720, 2000, 2320, 2700,
              3150, 3700, 4400, 5300, 6400, 7700, 9500, 12000, 15500]            # HM-023
BARK_CENTRES = [50, 150, 250, 350, 450, 570, 700, 840, 1000, 1170, 1370, 1600, 1850, 2150, 2500, 2900,
                3400, 4000, 4800, 5800, 7000, 8500, 10500, 13500]

def bark_zwicker_terhardt(f):       # HM-024
    k = f / 1000.0
    return 13.0 * math.atan(0.76 * k) + 3.5 * math.atan((k / 7.5) ** 2)

def cbw_zwicker_terhardt(f):        # HM-024
    k = f / 1000.0
    return 25.0 + 75.0 * (1.0 + 1.4 * k * k) ** 0.69

def bark_traunmueller(f):           # HM-025
    return 26.81 * f / (1960.0 + f) - 0.53

def bark_traunmueller_inv(z):       # HM-025 (algebraic inverse)
    return 1960.0 * (z + 0.53) / (26.28 - z)

def bark_voelk(f):                  # HM-026
    return 32.12 * (1.0 - (1.0 + (f / 873.47) ** 1.18) ** -0.4)

def bark_voelk_inv(z):              # HM-026
    return 873.47 * ((32.12 / (32.12 - z)) ** 2.5 - 1.0) ** (1.0 / 1.18)

def cbw_voelk(f):                   # HM-026
    k = f / 1000.0
    return cbw_zwicker_terhardt(f) * (1.0 - 1.0 / ((38.73 * k) ** 2 + 1.0))

def mel_htk(f):                     # HM-028
    return 2595.0 * math.log10(1.0 + f / 700.0)

def mel_slaney(f):                  # HM-028
    f_sp = 200.0 / 3.0
    if f < 1000.0:
        return f / f_sp
    return 1000.0 / f_sp + math.log(f / 1000.0) / (math.log(6.4) / 27.0)

def greenwood_hz(x, A=165.4, a=2.1, K=0.88):   # HM-029, x = fraction of length from the apex
    return A * (10.0 ** (a * x) - K)

ECMA_DF0, ECMA_C = 81.9289, 0.1618  # HM-030

def ecma_centre_hz(z):              # HM-030
    return ECMA_DF0 / ECMA_C * math.sinh(ECMA_C * z)

def ecma_bandwidth_hz(z):           # HM-030
    return math.sqrt(ECMA_DF0 ** 2 + (ECMA_C * ecma_centre_hz(z)) ** 2)

def threshold_quiet_terhardt(f):    # HM-015, dB SPL
    k = f / 1000.0
    return 3.64 * k ** -0.8 - 6.5 * math.exp(-0.6 * (k - 3.3) ** 2) + 1.0e-3 * k ** 4

def a_weighting_db(f):              # HM-090
    f2 = f * f
    ra = (12194.0 ** 2 * f2 * f2) / ((f2 + 20.6 ** 2) * math.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194.0 ** 2))
    return 20.0 * math.log10(ra) + 2.00

def c_weighting_db(f):              # HM-090
    f2 = f * f
    rc = (12194.0 ** 2 * f2) / ((f2 + 20.6 ** 2) * (f2 + 12194.0 ** 2))
    return 20.0 * math.log10(rc) + 0.06

K48_STAGE1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585])   # HM-081
K48_STAGE2 = ([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621])

K_PROTO = dict(shelf_f0=1681.974450955533, shelf_gain_db=3.999843853973347, shelf_q=0.7071752369554196,
               shelf_vb_exponent=0.4996667741545416, hp_f0=38.13547087602444, hp_q=0.5003270373238773)           # HM-082

def k_weighting_coeffs(fs):         # HM-082: any sampling rate
    p = K_PROTO
    K = math.tan(math.pi * p["shelf_f0"] / fs)
    vh = 10.0 ** (p["shelf_gain_db"] / 20.0)
    vb = vh ** p["shelf_vb_exponent"]     # the band gain of this shelf form; with vb = sqrt(vh) it would be another filter (HM-082)
    q = p["shelf_q"]
    a0 = 1.0 + K / q + K * K
    s1 = ([(vh + vb * K / q + K * K) / a0, 2.0 * (K * K - vh) / a0, (vh - vb * K / q + K * K) / a0],
          [1.0, 2.0 * (K * K - 1.0) / a0, (1.0 - K / q + K * K) / a0])
    K = math.tan(math.pi * p["hp_f0"] / fs)
    q = p["hp_q"]
    a0 = 1.0 + K / q + K * K
    s2 = ([1.0, -2.0, 1.0], [1.0, 2.0 * (K * K - 1.0) / a0, (1.0 - K / q + K * K) / a0])
    return s1, s2

def biquad_mag_db(b, a, f, fs):
    z = cmath.exp(-2j * math.pi * f / fs)
    h = (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)
    return 20.0 * math.log10(abs(h))

def k_weighting_db(f, fs=48000.0):
    s1, s2 = k_weighting_coeffs(fs)
    return biquad_mag_db(*s1, f, fs) + biquad_mag_db(*s2, f, fs)

LOUDNESS_OFFSET_DB = -0.691         # HM-080: constant of the loudness formula of BS.1770
SURROUND_WEIGHT = 1.41              # HM-080: channel weight of Ls and Rs; L, R and C have 1.0, the LFE channel is left out

def k_weighted_sine_power(peak_dbfs, weights=(1.0, 1.0), f_hz=1000.0, fs=48000.0):   # HM-080, HM-081
    """Sum over the channels of weight * mean square after K-weighting, for one sine tone played in every channel (steady state).
    peak_dbfs: peak level of the sine re full scale, one number for all channels or one number per channel."""
    peaks = [peak_dbfs] * len(weights) if isinstance(peak_dbfs, (int, float)) else list(peak_dbfs)
    if len(peaks) != len(weights):
        raise ValueError("one peak level per channel is needed")
    gain_db = k_weighting_db(f_hz, fs)
    return sum(w * 0.5 * 10.0 ** ((p + gain_db) / 10.0) for w, p in zip(weights, peaks))   # 0.5 = mean square of a sine of peak 1

def power_to_lkfs(power):           # HM-080: loudness of a K-weighted, channel-weighted mean power
    return LOUDNESS_OFFSET_DB + 10.0 * math.log10(power) if power > 0.0 else -math.inf

def window_powers(sections, window_s=0.4, step_s=0.1):   # HM-080 (400 ms blocks, 75 % overlap), HM-084, HM-085 (3 s windows)
    """Mean power of every complete rectangular window of a signal whose power is constant inside each section.
    sections: [(duration_s, power), ...]. Only windows that lie completely inside the signal are returned.
    The switching transients of the K-weighting filter at the section borders are left out: the power is taken to jump."""
    starts, energies = [0.0], [0.0]                    # start time of each section and energy (power * time) before it
    for duration, power in sections:
        starts.append(starts[-1] + duration)
        energies.append(energies[-1] + duration * power)

    def energy_until(t):
        for i, (duration, power) in enumerate(sections):
            if t <= starts[i + 1]:
                return energies[i] + (t - starts[i]) * power
        return energies[-1]

    count = math.floor((starts[-1] - window_s) / step_s + 1e-9) + 1        # 1e-9: 20 s is not to lose its last window by rounding
    return [max(energy_until(k * step_s + window_s) - energy_until(k * step_s), 0.0) / window_s for k in range(max(count, 0))]

def gated_loudness_lkfs(block_powers, absolute_gate=-70.0, relative_gate_lu=-10.0):   # HM-080: integrated loudness
    """Loudness of the mean power of the blocks above both gates. The relative gate lies relative_gate_lu below the loudness of the
    blocks above the absolute gate. Minus infinity if no block passes."""
    loud = [p for p in block_powers if power_to_lkfs(p) > absolute_gate]
    if not loud:
        return -math.inf
    gate = max(power_to_lkfs(sum(loud) / len(loud)) + relative_gate_lu, absolute_gate)
    kept = [p for p in loud if power_to_lkfs(p) > gate]
    return power_to_lkfs(sum(kept) / len(kept))

def loudness_range_lu(short_term_powers, absolute_gate=-70.0, relative_gate_lu=-20.0, low_pct=10.0, high_pct=95.0):   # HM-085
    """Loudness range: difference of two percentiles of the short-term loudness after an absolute and a relative gate; values at a gate
    are kept. Percentile p of n sorted values = value number round((n - 1) * p / 100 + 1), counted from 1, halves rounded up.
    0 if no value passes the absolute gate."""
    loud = [p for p in short_term_powers if power_to_lkfs(p) >= absolute_gate]
    if not loud:
        return 0.0
    gate = power_to_lkfs(sum(loud) / len(loud)) + relative_gate_lu
    levels = sorted(v for v in map(power_to_lkfs, loud) if v >= gate)

    def percentile(pct):
        return levels[math.floor((len(levels) - 1) * pct / 100.0 + 1.0 + 0.5) - 1]

    return percentile(high_pct) - percentile(low_pct)

def iso226_spl(af, lu, tf, ln, ar=0.300, tr=2.4):   # HM-011
    x = (4.0e-10) ** (ar - af) * (10.0 ** (ar * ln / 10.0) - 10.0 ** (ar * tr / 10.0)) + 10.0 ** (af * (tf + lu) / 10.0)
    return 10.0 / af * math.log10(x) - lu

THIRD_OCT = [10, 12.5, 16, 20, 25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000,
             1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000, 20000]

# ---------------------------------------------------------------- air (DP-AIR)

def speed_of_sound(t_c):            # DP-AIR-001, dry air, m/s
    return 331.3 * math.sqrt(1.0 + t_c / 273.15)

def air_absorption_db_per_m(f, t_c=20.0, rh=50.0, p_kpa=101.325):   # DP-AIR-010, ISO 9613-1 formula
    """Pure-tone atmospheric absorption coefficient in dB/m."""
    T = t_c + 273.15
    T0, T01, pr = 293.15, 273.16, 101.325
    pa = p_kpa / pr
    psat = pr * 10.0 ** (-6.8346 * (T01 / T) ** 1.261 + 4.6151)
    h = rh * (psat / pr) / pa                                   # molar concentration of water vapour, %
    fro = pa * (24.0 + 4.04e4 * h * (0.02 + h) / (0.391 + h))
    frn = pa * (T / T0) ** -0.5 * (9.0 + 280.0 * h * math.exp(-4.170 * ((T / T0) ** (-1.0 / 3.0) - 1.0)))
    return 8.686 * f * f * (1.84e-11 / pa * (T / T0) ** 0.5
                            + (T / T0) ** -2.5 * (0.01275 * math.exp(-2239.1 / T) / (fro + f * f / fro)
                                                  + 0.1068 * math.exp(-3352.0 / T) / (frn + f * f / frn)))

def shock_distance_m(spl_db, f, beta=1.2, rho=1.204, c=343.0):   # DP-AIR-021, plane wave, sine of level spl_db (rms re 20 uPa)
    p0 = 20e-6 * 10.0 ** (spl_db / 20.0) * math.sqrt(2.0)
    return rho * c ** 3 / (beta * 2.0 * math.pi * f * p0)

def goldberg_number(spl_db, f, t_c=20.0, rh=50.0):     # DP-AIR-023: attenuation length over shock distance
    alpha_np = air_absorption_db_per_m(f, t_c, rh) / 8.686
    return 1.0 / (alpha_np * shock_distance_m(spl_db, f))

def rh_of_max_absorption(f, t_c=20.0):                 # DP-AIR-011: relative humidity (%) at which absorption peaks
    return max((air_absorption_db_per_m(f, t_c, rh / 10.0), rh / 10.0) for rh in range(5, 1000))[1]

# ---------------------------------------------------------------- loudspeakers (DP-SPK)

def ts_small_signal(mms_kg, cms_m_per_n, re_ohm, bl_tm, qms):     # DP-SPK-001: fs, Qes, Qts from the lumped parameters
    fs = 1.0 / (2.0 * math.pi * math.sqrt(mms_kg * cms_m_per_n))
    qes = 2.0 * math.pi * fs * mms_kg * re_ohm / bl_tm ** 2
    return fs, qes, qes * qms / (qes + qms)

def impedance_peak_ohm(re_ohm, qms, qes):              # DP-SPK-002: impedance at resonance in free air
    return re_ohm * (1.0 + qms / qes)

def closed_box_fc(fs, vas, vb):                        # DP-SPK-032: system resonance in a sealed box (same units for vas, vb)
    return fs * math.sqrt(1.0 + vas / vb)

def closed_box_qtc(qts, vas, vb):                      # DP-SPK-032: total Q in a sealed box
    return qts * math.sqrt(1.0 + vas / vb)

def vas_litres(sd_cm2, cms_mm_per_n):                  # DP-SPK-001: Vas = gamma * P0 * Sd^2 * Cms (gamma * P0 = 141 855 Pa)
    return 141855.0 * (sd_cm2 * 1e-4) ** 2 * (cms_mm_per_n * 1e-3) * 1e3

DRIVER_TOLERANCE = {"qts": 0.04, "fs": 0.05, "qes": 0.10, "vas": 0.10}   # DP-SPK-013: allowed disagreement of a published set

def driver_recomputed(row):
    """Recomputes the parts of a published small-signal set from each other. row: dict of data/speaker_drivers.csv."""
    def f(k):
        try:
            return float(row[k])
        except (ValueError, KeyError):
            return None
    out = {}
    if f("qes") and f("qms"):
        out["qts"] = f("qes") * f("qms") / (f("qes") + f("qms"))
    if f("mms_g") and f("cms_mm_per_n"):
        out["fs"] = 1.0 / (2.0 * math.pi * math.sqrt(f("mms_g") * 1e-3 * f("cms_mm_per_n") * 1e-3))
    if f("fs_hz") and f("mms_g") and f("re_ohm") and f("bl_tm"):
        out["qes"] = 2.0 * math.pi * f("fs_hz") * f("mms_g") * 1e-3 * f("re_ohm") / f("bl_tm") ** 2
    if f("sd_cm2") and f("cms_mm_per_n"):
        out["vas"] = vas_litres(f("sd_cm2"), f("cms_mm_per_n"))
    published = {"qts": f("qts"), "fs": f("fs_hz"), "qes": f("qes"), "vas": f("vas_l")}
    dev = {k: out[k] / published[k] - 1.0 for k in out if published[k]}

    def u(k):                       # relative half step of a printed figure: "0.1" can stand for 0.05 to 0.15
        s = (row.get(k) or "").strip()
        dec = len(s.split(".")[1]) if "." in s else 0
        return 0.5 * 10.0 ** -dec / abs(float(s)) if f(k) else 0.0
    unc = {"qts": u("qes") + u("qms") + u("qts"), "fs": 0.5 * (u("mms_g") + u("cms_mm_per_n")) + u("fs_hz"),
           "qes": u("fs_hz") + u("mms_g") + u("re_ohm") + 2.0 * u("bl_tm") + u("qes"), "vas": 2.0 * u("sd_cm2") + u("cms_mm_per_n") + u("vas_l")}
    return out, dev, {k: unc[k] for k in dev}


def driver_flags(row):
    """Flags of a row of data/speaker_drivers.csv: disagreement beyond tolerance plus rounding, Re far from the nominal impedance."""
    _, dev, unc = driver_recomputed(row)
    flags = [f"{k} {100 * dev[k]:+.0f}%" for k in ("qts", "fs", "qes", "vas") if k in dev and abs(dev[k]) > DRIVER_TOLERANCE[k] + unc[k]]
    try:
        ratio = float(row["re_ohm"]) / float(row["impedance_ohm"])
        if not 0.55 <= ratio <= 1.05:
            flags.append(f"Re is {ratio:.2f} of the nominal impedance")
    except (ValueError, KeyError):
        pass
    return flags

def amp_load_imprint_db(z_ohm, z_mid_ohm, rout_ohm):   # DP-SPK-030: level at impedance z relative to the mid-band minimum
    return 20.0 * math.log10(z_ohm / (z_ohm + rout_ohm)) - 20.0 * math.log10(z_mid_ohm / (z_mid_ohm + rout_ohm))

# ---------------------------------------------------------------- tubes (DP-TUBE)

def _softplus(x):
    return max(x, 0.0) + math.log1p(math.exp(-abs(x)))

def koren_triode_ia(va, vg, mu, ex, kg1, kp, kvb, vct=0.0):          # DP-TUBE-002; plate current in A
    """Koren's triode equation. vct (contact potential, added to the grid voltage) belongs to his optimised sets of 2001."""
    e1 = va / kp * _softplus(kp * (1.0 / mu + (vg + vct) / math.sqrt(kvb + va * va)))
    return 2.0 * e1 ** ex / kg1 if e1 > 0.0 else 0.0

def koren_pentode_ia(va, vg1, vg2, mu, ex, kg1, kp, kvb, vct=0.0):   # DP-TUBE-003; plate current in A
    e1 = vg2 / kp * _softplus(kp * (1.0 / mu + (vg1 + vct) / vg2))
    return 2.0 * e1 ** ex / kg1 * math.atan(va / kvb) if e1 > 0.0 else 0.0

def koren_screen_ig2(vg1, vg2, mu, ex, kg2):                         # DP-TUBE-003; screen current in A
    u = vg1 + vg2 / mu
    return u ** ex / kg2 if u > 0.0 else 0.0

def spice_number(text):
    """'2.3P' -> 2.3e-12, '2K' -> 2000.0, '1MEG' -> 1e6, plain numbers unchanged; None if it is not a number."""
    t = text.strip().upper().replace(" ", "")
    for suffix, factor in (("MEG", 1e6), ("K", 1e3), ("M", 1e-3), ("U", 1e-6), ("N", 1e-9), ("P", 1e-12)):
        if t.endswith(suffix):
            try:
                return float(t[:-len(suffix)]) * factor
            except ValueError:
                return None
    try:
        return float(t)
    except ValueError:
        return None

def model_parameters(text):
    """'MU=100;EX=1.4;KG1=1060' -> {'MU': 100.0, 'EX': 1.4, 'KG1': 1060.0}; entries that are not plain numbers are left out."""
    out = {}
    for part in text.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            n = spice_number(v)
            if n is not None:
                out[k.strip().upper()] = n
    return out

def koren_point(parameters, va, vg1, vg2=None, scale=1.0):
    """Plate current (mA), transconductance (mA/V), amplification factor and plate resistance (kOhm) of a Koren set at one point.
    Triode when vg2 is None, else pentode (mu and ra are then not computed). Derivatives by central differences.
    scale = 0.5 for sets fitted with the variant of the equation that has no factor 2 (DP-TUBE-016)."""
    p = parameters
    args = (p["MU"], p["EX"], p["KG1"], p["KP"], p["KVB"], p.get("VCT", 0.0))
    if vg2 is None:
        f = lambda a, g: scale * koren_triode_ia(a, g, *args)
    else:
        f = lambda a, g: scale * koren_pentode_ia(a, g, vg2, *args)
    ia = f(va, vg1)
    gm = (f(va, vg1 + 0.01) - f(va, vg1 - 0.01)) / 0.02
    ga = (f(va + 0.5, vg1) - f(va - 0.5, vg1)) / 1.0
    out = {"ia_ma": 1e3 * ia, "gm_ma_per_v": 1e3 * gm}
    if vg2 is None and ga > 0.0:
        out["mu"] = gm / ga
        out["ra_kohm"] = 1e-3 / ga
    if vg2 is not None and "KG2" in p:
        out["ig2_ma"] = 1e3 * koren_screen_ig2(vg1, vg2, p["MU"], p["EX"], p["KG2"])
    return out

TUBE_FAMILY = {"ECC83": "12AX7", "7025": "12AX7", "12AX7A": "12AX7", "ECC81": "12AT7", "ECC82": "12AU7", "12AU7A": "12AU7", "12AU7-A": "12AU7",
               "6CA7": "EL34", "6BQ5": "EL84", "5AR4": "GZ34", "6V6GT": "6V6", "6V6GTA": "6V6", "6L6GB": "6L6GC", "5U4G": "5U4GB", "6CA4": "EZ81"}

def tube_family(name):
    """Canonical type for comparing sheets and model sets of electrically equivalent tubes (first name of 'A / B' entries)."""
    n = name.strip().upper().split("/")[0].split("(")[0].strip().replace(" ", "")
    return TUBE_FAMILY.get(n, n)

# ---------------------------------------------------------------- spatial hearing (SP)

def triode_stage_gain(mu, ra, r_load, rk_unbypassed=0.0):   # DP-TUBE-006, DP-AMP-042: unloaded common-cathode stage
    return mu * r_load / (r_load + ra + rk_unbypassed * (mu + 1))


def rc_hz(r, c):                      # DP-AMP-042, DP-AMP-044: corner frequency of one resistor and one capacitor
    return 1.0 / (2 * math.pi * r * c)


def kaiser_group_delay_s(atten_db, transition_hz, fs):   # AU-061, DP-AMP-021: group delay of one linear-phase filter
    return (atten_db - 8.0) / (2.285 * 2 * math.pi * transition_hz / fs) / 2.0 / fs


def network_db(f, parts, out, r_source=0.0):
    """Level at node `out` of a passive network driven by 1 V behind r_source (nodal analysis). DP-AMP-043, DP-AMP-061.
    parts: (kind, node, node, value) with kind 'R' or 'C'; nodes are names, 'in' is the driven node, 'gnd' is ground."""
    s = 2j * math.pi * f
    names = sorted({n for _, a, b, _ in parts for n in (a, b)} - {"gnd"})
    idx = {n: i for i, n in enumerate(names)}
    n = len(names)
    y = [[0j] * (n + 1) for _ in range(n)]
    for kind, a, b, v in parts:
        g = 1.0 / max(v, 1e-2) if kind == "R" else s * v
        for p, q in ((a, b), (b, a)):
            if p != "gnd":
                y[idx[p]][idx[p]] += g
                if q != "gnd":
                    y[idx[p]][idx[q]] -= g
    gs = 1.0 / max(r_source, 1e-3)
    y[idx["in"]][idx["in"]] += gs
    y[idx["in"]][n] += gs
    for col in range(n):                       # Gauss-Jordan with pivoting
        piv = max(range(col, n), key=lambda r: abs(y[r][col]))
        y[col], y[piv] = y[piv], y[col]
        d = y[col][col]
        y[col] = [v / d for v in y[col]]
        for r in range(n):
            if r != col and y[r][col] != 0:
                k = y[r][col]
                y[r] = [v - k * w for v, w in zip(y[r], y[col])]
    return 20 * math.log10(abs(y[idx[out]][n]))


def tone_stack_parts(topology, t, b, m, r_slope, c_t, c_b, c_m, r_t, r_b, r_m, r_load, middle_fixed=False, middle_rheostat=False):
    """Parts list of a tone stack (DP-AMP-061). t, b, m = resistance fractions 0...1, i.e. after the taper of the control."""
    if topology == "hiwatt":                   # further fixed parts as on the drawing of 1995 (DP-AMP-062)
        return [("C", "in", "a", 1000e-12), ("C", "a", "tt", c_t), ("R", "a", "j", 220e3), ("R", "tt", "w", r_t * (1 - t)), ("R", "w", "j", r_t * t),
                ("R", "j", "mt", 22e3), ("R", "mt", "d", r_m * m), ("C", "mt", "d", 1000e-12), ("R", "d", "gnd", r_b * b),
                ("R", "in", "s", r_slope), ("C", "s", "d", c_b), ("C", "s", "gnd", c_m), ("R", "w", "gnd", r_load)]
    if topology == "baxandall":                # Ampeg SVT and B-15-N: c_b and c_m lie across the two parts of the bass control (DP-AMP-067)
        return [("R", "in", "a", r_slope), ("R", "a", "bw", r_b * (1 - b)), ("C", "a", "bw", c_b), ("R", "bw", "c", r_b * b), ("C", "bw", "c", c_m), ("R", "c", "gnd", r_m),
                ("R", "bw", "w", 120e3), ("C", "in", "tt", c_t), ("R", "tt", "w", r_t * (1 - t)), ("R", "w", "tb", r_t * t), ("C", "tb", "gnd", 4.7e-9), ("R", "w", "gnd", r_load)]
    parts = [("C", "in", "tt", c_t), ("R", "in", "s", r_slope), ("R", "tt", "w", r_t * (1 - t)), ("R", "w", "j", r_t * t), ("R", "w", "gnd", r_load),
             ("C", "s", "j", c_b), ("R", "j", "k", r_b * b)]
    if topology == "top_boost":                # wiper of the bass control on the junction of c_m and the fixed resistor; other end grounded
        return parts + [("C", "s", "k", c_m), ("R", "k", "gnd", r_m), ("R", "k", "gnd", r_b * (1 - b))]
    if middle_fixed:
        return parts + [("C", "s", "k", c_m), ("R", "k", "gnd", r_m)]
    if middle_rheostat:                       # Mesa Mark: the control is a variable resistor, c_m sits on its upper end
        return parts + [("C", "s", "k", c_m), ("R", "k", "gnd", r_m * m)]
    return parts + [("R", "k", "mw", r_m * (1 - m)), ("C", "s", "mw", c_m), ("R", "mw", "gnd", r_m * m)]


def tone_stack_db(f, row, t, b, m, r_source=None):
    """Level of a row of data/amp_tone_stacks.csv relative to the unloaded driving stage."""
    v = lambda k: float(row[k])
    parts = tone_stack_parts(row["topology"], t, b, m, v("r_slope_ohm"), v("c_treble_f"), v("c_bass_f"), v("c_middle_f"), v("r_treble_ohm"),
                             v("r_bass_ohm"), v("r_middle_ohm"), v("r_load_ohm"), row["middle"] == "fixed", row["middle"] == "rheostat")
    if row.get("extra_parts"):                 # further parts of the drawing: "R node node ohm; C node node farad"
        parts += [(k, a, c, float(x)) for k, a, c, x in (p.split() for p in row["extra_parts"].split(";"))]
    return network_db(f, parts, "w", v("r_source_ohm") if r_source is None else r_source)


def triode_operating_point(parameters, scale, supply, ra, rk, triodes_on_rk=1):   # DP-AMP-055: plate and cathode voltage, small-signal values
    lo, hi = 0.0, supply / ra
    for _ in range(80):
        i = (lo + hi) / 2
        vk = i * triodes_on_rk * rk
        if supply - i * ra - vk > 0 and koren_point(parameters, supply - i * ra - vk, -vk, scale=scale)["ia_ma"] / 1e3 > i:
            lo = i
        else:
            hi = i
    vk = lo * triodes_on_rk * rk
    point = koren_point(parameters, supply - lo * ra - vk, -vk, scale=scale)
    point.update(plate_v=supply - lo * ra, cathode_v=vk)
    return point


def analog_group_delay_s(zeros, poles, w):   # AU-043: group delay in s of a rational transfer function at w (rad/s)
    """Sum over the poles minus sum over the zeros of sigma / (sigma^2 + (w - w0)^2), with a root at -sigma + j*w0.
    Zeros at the origin add nothing; a zero in the right half-plane adds delay (all-pass)."""
    gd = 0.0
    for p in poles:
        gd += -p.real / (p.real ** 2 + (w - p.imag) ** 2)
    for z in zeros:
        if z != 0:
            gd -= -z.real / (z.real ** 2 + (w - z.imag) ** 2)
    return gd


def second_order_roots(w0, damping):          # roots of s^2 + damping*w0*s + w0^2
    d = damping
    if d * d < 4.0:
        im = math.sqrt(1.0 - d * d / 4.0)
        return [complex(-d / 2.0, im) * w0, complex(-d / 2.0, -im) * w0]
    r = math.sqrt(d * d / 4.0 - 1.0)
    return [complex(-d / 2.0 + r, 0.0) * w0, complex(-d / 2.0 - r, 0.0) * w0]


def allpass2_group_delay_s(f, f0, q):         # AU-043: second-order all-pass; the zeros mirror the poles
    poles = second_order_roots(2 * math.pi * f0, 1.0 / q)
    return analog_group_delay_s([-p.conjugate() for p in poles], poles, 2 * math.pi * f)


def bell_group_delay_s(f, f0, gain_db, q):    # AU-043: analogue prototype of the peaking equaliser,
    a = 10.0 ** (gain_db / 40.0)              # H(s) = (s^2 + s*A/Q + 1) / (s^2 + s/(A*Q) + 1), s normalised to w0
    w0 = 2 * math.pi * f0
    return analog_group_delay_s(second_order_roots(w0, a / q), second_order_roots(w0, 1.0 / (a * q)), 2 * math.pi * f)


def butterworth_highpass_group_delay_s(f, fc, order):   # AU-043: zeros at the origin, poles on a circle of radius 2*pi*fc
    wc = 2 * math.pi * fc
    poles = [wc * cmath.exp(1j * math.pi * (2 * k + order + 1) / (2 * order)) for k in range(order)]
    return analog_group_delay_s([], poles, 2 * math.pi * f)


def peak_on_log_grid(fn, lo, hi, n=4000):     # largest value of fn(f) for f on a logarithmic grid from lo to hi
    return max(fn(lo * (hi / lo) ** (i / (n - 1.0))) for i in range(n))


def itd_woodworth(theta_deg, a=0.0875, c=343.0):      # SP-010, high-frequency (ray) ITD, seconds
    th = math.radians(theta_deg)
    return a / c * (th + math.sin(th))

def itd_low_frequency(theta_deg, a=0.0875, c=343.0):  # SP-011, low-frequency limit (Kuhn), seconds
    return 3.0 * a / c * math.sin(math.radians(theta_deg))


def itd_slope_per_degree(theta_deg, a=0.0875, c=343.0):   # SP-114, derivative of the Woodworth ITD, seconds per degree
    return (a / c) * (1.0 + math.cos(math.radians(theta_deg))) * math.pi / 180.0


def itd_lf_slope_per_degree(theta_deg, a=0.0875, c=343.0):   # SP-114, derivative of the low-frequency ITD (SP-011)
    return 3.0 * (a / c) * math.cos(math.radians(theta_deg)) * math.pi / 180.0


def head_shadow_filter(f_hz, incidence_deg, a=0.0875, c=343.0):   # SP-013: one-pole, one-zero head-shadow filter, complex response
    alpha = 1.05 + 0.95 * math.cos(math.radians(1.2 * incidence_deg))
    x = 1j * 2 * math.pi * f_hz * a / (2 * c)
    return (1 + alpha * x) / (1 + x)


def sphere_terms(f_hz, a=0.0875, r=None, c=343.0):   # SP-019: the factors of the series that do not depend on the angle
    """Rigid sphere of radius a (m), point source at distance r (m) from its centre, or a plane wave if r is None.
    Returns the list t_m with  p / p_free = sum_m t_m * P_m(cos incidence)  (see sphere_pressure).
    t_m = -(rho/mu) * e^(i*mu*rho) * (2m+1) * h_m(mu*rho) / h_m'(mu),  mu = 2*pi*f*a/c,  rho = r/a,  h_m = spherical Hankel function
    of the second kind (time factor e^(+i*w*t)); plane wave: t_m = -i^(m+1) * (2m+1) / (mu^2 * h_m'(mu)).
    h_m is built by upward recurrence from h_0 and h_1, which is accurate for this ratio; the series stops when two successive
    terms are below 1e-15 of the largest one. Meant for audio frequencies and sources at 1.5 radii or more."""
    mu = 2 * math.pi * f_hz * a / c
    if r is not None and r < 1.5 * a:
        raise ValueError("source closer than 1.5 radii: the series converges too slowly")

    def first_two(x):                 # h_0 and h_1 of the second kind
        e = cmath.exp(-1j * x)
        return 1j / x * e, -(1 - 1j / x) / x * e

    near_prev, near = first_two(mu)   # h_(m-1) and h_m at the surface
    if r is not None:
        rho = r / a
        far_prev, far = first_two(mu * rho)
        front = -(rho / mu) * cmath.exp(1j * mu * rho)
    terms, largest, small = [], 0.0, 0
    for m in range(2000):
        if m == 0:
            h_near, dh = near_prev, -near           # h_0' = -h_1
            h_far = far_prev if r is not None else None
        else:
            if m > 1:                               # h_m = (2m-1)/x * h_(m-1) - h_(m-2)
                near_prev, near = near, (2 * m - 1) / mu * near - near_prev
                if r is not None:
                    far_prev, far = far, (2 * m - 1) / (mu * rho) * far - far_prev
            h_near, dh = near, near_prev - (m + 1) / mu * near   # h_m' = h_(m-1) - (m+1)/x * h_m
            h_far = far if r is not None else None
        term = front * (2 * m + 1) * h_far / dh if r is not None else -(1j ** (m + 1)) * (2 * m + 1) / (mu * mu * dh)
        if not math.isfinite(abs(term)):            # the recurrence left the range of floating-point numbers before the series converged
            raise ValueError("sphere series overflowed: frequency too low for a source this close")
        terms.append(term)
        largest = max(largest, abs(term))
        small = small + 1 if abs(term) < 1e-15 * largest else 0
        if small == 2 and m >= 3:
            return terms
    raise ValueError("sphere series did not converge")


def sphere_pressure(f_hz, incidence_deg, a=0.0875, r=None, c=343.0, terms=None):   # SP-019
    """Complex pressure at a point on a rigid sphere relative to the free-field pressure at the place of its centre.
    incidence_deg: angle between the direction of the source and the direction of the point, both seen from the centre
    (0 = the point faces the source). A positive phase means: earlier than at the centre. Pass terms=sphere_terms(...) to reuse them."""
    if terms is None:
        terms = sphere_terms(f_hz, a, r, c)
    x = math.cos(math.radians(incidence_deg))
    p_prev, p, total = 1.0, x, terms[0]
    for m in range(1, len(terms)):                  # Legendre polynomials by recurrence: (m+1) P_(m+1) = (2m+1) x P_m - m P_(m-1)
        total += terms[m] * p
        p_prev, p = p, ((2 * m + 1) * x * p - m * p_prev) / (m + 1)
    return total


def sphere_interaural(f_hz, azimuth_deg, ear_deg=90.0, a=0.0875, r=None, c=343.0):   # SP-019: ratio left ear / right ear
    """Complex ratio of the pressures at two ears placed at +-ear_deg from the front on the horizontal great circle of the sphere,
    source at azimuth_deg (0 = front, positive towards the left ear). angle / (2*pi*f) is the interaural phase delay as long as the
    phase stays below half a cycle (unwrap it over frequency above that); 20*log10(abs) is the interaural level difference."""
    terms = sphere_terms(f_hz, a, r, c)

    def incidence(ear):
        return abs((azimuth_deg - ear + 180.0) % 360.0 - 180.0)

    return sphere_pressure(f_hz, incidence(ear_deg), a, r, c, terms) / sphere_pressure(f_hz, incidence(-ear_deg), a, r, c, terms)


def pa_to_db(p_pa):                   # HH-005, level re 20 uPa
    return 20.0 * math.log10(p_pa / 20e-6)


def dose_percent(level_dba, hours, criterion=85.0, exchange=3.0, base_hours=8.0):   # HH-005
    """Noise dose in percent. exchange=3 is the equal-energy rule (EU, NIOSH); exchange=5 with criterion=90 is OSHA."""
    return 100.0 * (hours / base_hours) * 2.0 ** ((level_dba - criterion) / exchange)


def permitted_hours(level_dba, criterion=85.0, exchange=3.0, base_hours=8.0):       # HH-005
    return base_hours / 2.0 ** ((level_dba - criterion) / exchange)


def sound_exposure_pa2h(level_dba, hours):   # HH-006, A-weighted sound exposure in Pa^2 h
    return (20e-6 * 10.0 ** (level_dba / 20.0)) ** 2 * hours


def ebu_listening_level(n_channels):  # LP-004, dB(A) per loudspeaker
    return 85.0 - 10.0 * math.log10(n_channels)


def frequency_dl_hz(f_hz, duration_ms, level_db_sl):   # HM-169: Micheyl, Xiao & Oxenham 2012, model A, maximum-likelihood values
    """Frequency difference limen of a pure tone in Hz for a typical listener at d' = 1.
    Fitted to 583 thresholds from 12 studies; valid for 125 Hz to 8 kHz, 5 to 500 ms and 5 to 80 dB above threshold only."""
    return 10.0 ** (-0.29 + 0.38 * (f_hz / 1000.0) ** 0.82 + 0.33 * (duration_ms / 100.0) ** -0.48
                    + 0.36 * (level_db_sl / 10.0) ** -1.16)


def level_dl_db_jesteadt(level_db_sl):   # HM-160: Jesteadt, Wier & Green 1977 (quoted second-hand), two successive tone bursts
    """Just-noticeable level step in dB from dI/I = 0.463 * (I/I0)^-0.072, I0 = intensity at threshold (level in dB SL)."""
    return 10.0 * math.log10(1.0 + 0.463 * 10.0 ** (-0.0072 * level_db_sl))


def square_wave_peak_after_highpass(half_period_over_tau):   # AU-124: first-order high-pass after a clipper
    """Steady-state peak of a +-1 square wave after a first-order high-pass. The argument is the half period divided by the
    time constant, which equals pi * fc / f. 2 (+6.02 dB) when the corner fc lies far above the fundamental f, 1 when far below."""
    return 2.0 / (1.0 + math.exp(-half_period_over_tau))


def linkwitz_riley_edge(order, db_down):   # GD-028: f/fc at which the low-pass branch is db_down below 0 dB
    """A Linkwitz-Riley low-pass of even order N is a squared Butterworth of order N/2: |H| = 1/(1 + x^N), x = f/fc.
    The high-pass branch mirrors it at 1/x."""
    return (10.0 ** (db_down / 20.0) - 1.0) ** (1.0 / order)


def power_law_delay_ms(f_hz, a_ms, exponent):   # NE-010: fits of the form delay = a * (f in kHz)^exponent, used by table rows of tier 'computed'
    return a_ms * (f_hz / 1000.0) ** exponent


def note_hz(name, a4_hz=440.0):   # equal temperament; name like C4, F#3 or Bb2 (C4 = middle C); used by table rows of tier 'computed'
    semitone = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[name[0]] + name.count("#") - name[1:].count("b")
    midi = 12 * (int(name.lstrip("ABCDEFG#b")) + 1) + semitone
    return a4_hz * 2.0 ** ((midi - 69) / 12.0)


def eeg_band(rate_hz):
    """Name of the EEG band of the IFCN glossary (NE-020) into whose limits a rate in Hz falls, as plain arithmetic (NE-055): delta 0.1 to under 4,
    theta 4 to under 8, alpha 8-13, beta 14-30, gamma above 30 to 80 Hz. The glossary assigns the rates between 13 and 14 Hz to no band.
    Nothing here says that a sound at that rate drives the band (NE-056)."""
    if rate_hz < 0.1:
        return "below delta"
    if rate_hz < 4.0:
        return "delta"
    if rate_hz < 8.0:
        return "theta"
    if rate_hz <= 13.0:
        return "alpha"
    if rate_hz < 14.0:
        return "between alpha and beta"
    if rate_hz <= 30.0:
        return "beta"
    if rate_hz <= 80.0:
        return "gamma"
    return "above gamma"


C_LIGHT_M_S = 299792458.0   # speed of light, defined value


def octave_shift(value, low):
    """EF-001: the value times the power of two that brings it into [low, 2*low); returns (shifted value, exponent n), shifted = value * 2**n.
    This is the arithmetic of the "law of the octave" of an esoteric teaching (grade F). Nothing here says that the shifted value means or
    does anything: a tone, a tempo and a colour that share a number share nothing else."""
    n = math.ceil(math.log2(low / value))
    shifted = value * 2.0 ** n
    if shifted >= 2.0 * low:      # rounding at the upper edge
        n, shifted = n - 1, shifted / 2.0
    if shifted < low:             # rounding at the lower edge
        n, shifted = n + 1, shifted * 2.0
    return shifted, n


def cycle_tone(period_s, low_hz=125.0):          # EF-001: 1/period, raised by octaves into 125 Hz to under 250 Hz
    return octave_shift(1.0 / period_s, low_hz)


def tone_tempo_bpm(hz, low_bpm=60.0):            # EF-001: the same frequency as beats per minute, 60 to under 120
    return octave_shift(hz * 60.0, low_bpm)


def tone_colour_nm(hz, low_nm=380.0):            # EF-030: wavelength of the octave of hz that falls into 380 nm to under 760 nm; (nm, octaves up)
    nm, n = octave_shift(C_LIGHT_M_S / hz * 1e9, low_nm)
    return nm, -n


def nearest_note(hz, a4_hz=440.0):               # nearest note of equal temperament (named as in note_hz) and the deviation of hz from it in cents
    midi = 69.0 + 12.0 * math.log2(hz / a4_hz)
    near = int(round(midi))
    return ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"][near % 12] + str(near // 12 - 1), 100.0 * (midi - near)


def concert_pitch_for(hz):                       # EF-002: the A4 nearest to 440 Hz for which hz is a note of equal temperament
    return 440.0 * 2.0 ** (nearest_note(hz)[1] / 1200.0)


def wavenumber_hz(per_cm):                       # EF-041: frequency of a spectral band given as a wavenumber in 1/cm
    return per_cm * 100.0 * C_LIGHT_M_S
