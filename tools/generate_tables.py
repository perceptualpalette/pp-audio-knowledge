#!/usr/bin/env python3
"""Generate every formula-based table in data/. Run from anywhere: python3 tools/generate_tables.py

Tables that hold literature values (not formulas) are written by hand and listed in data/README.md.
"""
import cmath
import csv
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ppk  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


def write_csv(name, header, rows):
    path = os.path.join(DATA, name)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {name}: {len(rows)} rows")


def erb_bands():
    """HM-021. Bands between integer ERB numbers, 20 Hz .. 20 kHz."""
    edges = [20.0]
    k = int(ppk.erb_number(20.0)) + 1
    while ppk.erb_number_to_hz(k) < 20000.0:
        edges.append(ppk.erb_number_to_hz(k))
        k += 1
    edges.append(20000.0)
    rows = []
    for i in range(len(edges) - 1):
        lo, hi = edges[i], edges[i + 1]
        mid = ppk.erb_number_to_hz(0.5 * (ppk.erb_number(lo) + ppk.erb_number(hi)))
        rows.append([i + 1, f"{ppk.erb_number(lo):.3f}", f"{lo:.2f}", f"{mid:.2f}", f"{hi:.2f}", f"{ppk.erb_hz(mid):.2f}"])
    write_csv("erb_bands.csv", ["band", "erb_number_low", "f_low_hz", "f_centre_hz", "f_high_hz", "erb_at_centre_hz"], rows)


def bark_bands():
    """HM-023 .. HM-026."""
    rows = []
    for i in range(24):
        lo, hi, fc = ppk.BARK_EDGES[i], ppk.BARK_EDGES[i + 1], ppk.BARK_CENTRES[i]
        rows.append([i + 1, lo, fc, hi, hi - lo, f"{ppk.bark_zwicker_terhardt(hi):.3f}", f"{ppk.bark_traunmueller(hi):.3f}",
                     f"{ppk.bark_voelk(hi):.3f}", f"{ppk.cbw_zwicker_terhardt(fc):.1f}", f"{ppk.cbw_voelk(fc):.1f}",
                     f"{ppk.erb_hz(fc):.1f}"])
    write_csv("bark_bands.csv",
              ["band", "f_low_hz", "f_centre_hz", "f_high_hz", "bandwidth_hz_zwicker1961", "z_at_high_edge_zwicker_terhardt",
               "z_at_high_edge_traunmueller", "z_at_high_edge_voelk", "cbw_at_centre_zwicker_terhardt_hz",
               "cbw_at_centre_voelk_hz", "erb_at_centre_hz"], rows)


def ecma_bands():
    """HM-030: the 53 bands of the Sottek hearing model."""
    rows = [[i, f"{0.5 * i:.1f}", f"{ppk.ecma_centre_hz(0.5 * i):.2f}", f"{ppk.ecma_bandwidth_hz(0.5 * i):.2f}"] for i in range(1, 54)]
    write_csv("ecma418_2_bands.csv", ["band", "z_bark_hms", "f_centre_hz", "bandwidth_hz"], rows)


def weighting_curves():
    """HM-081/082/090: A, C and K weighting at the 1/3-octave frequencies; threshold in quiet HM-015."""
    rows = []
    for f in ppk.THIRD_OCT:
        rows.append([f, f"{ppk.a_weighting_db(f):.2f}", f"{ppk.c_weighting_db(f):.2f}", f"{ppk.k_weighting_db(f):.2f}",
                     f"{ppk.threshold_quiet_terhardt(f):.1f}" if f >= 20 else ""])
    write_csv("weighting_curves.csv", ["f_hz", "a_weighting_db", "c_weighting_db", "k_weighting_db_48k",
                                       "threshold_in_quiet_terhardt_db_spl"], rows)


def k_weighting_json():
    out = {"entry": "HM-081, HM-082", "source": "ITU-R BS.1770-5 Table 1 and 2 (48 kHz); analogue prototype as in libebur128",
           "fs_48000": {"stage1_shelf": {"b": ppk.K48_STAGE1[0], "a": ppk.K48_STAGE1[1]},
                        "stage2_rlb_highpass": {"b": ppk.K48_STAGE2[0], "a": ppk.K48_STAGE2[1]}},
           "analogue_prototype": ppk.K_PROTO, "derived": {}}
    for fs in (44100, 88200, 96000, 176400, 192000, 352800, 384000, 768000):
        s1, s2 = ppk.k_weighting_coeffs(float(fs))
        out["derived"][str(fs)] = {"stage1_shelf": {"b": s1[0], "a": s1[1]}, "stage2_rlb_highpass": {"b": s2[0], "a": s2[1]}}
    with open(os.path.join(DATA, "k_weighting.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote k_weighting.json")


def air_absorption():
    """DP-AIR-010: ISO 9613-1 pure-tone absorption, dB per 100 m, sea-level pressure."""
    freqs = [63, 125, 250, 500, 1000, 2000, 4000, 8000, 12500, 16000, 20000]
    rows = []
    for t in (-20, -10, 0, 10, 20, 30, 40):
        for rh in (10, 20, 30, 50, 70, 90):
            rows.append([t, rh, f"{ppk.speed_of_sound(t):.1f}"] + [f"{100.0 * ppk.air_absorption_db_per_m(f, t, rh):.3f}" for f in freqs])
    write_csv("air_absorption_db_per_100m.csv", ["temp_c", "rel_humidity_pct", "c_dry_air_m_s"] + [f"{f}_hz" for f in freqs], rows)


def itd_table():
    """SP-010/011: ITD of a rigid sphere of radius 8.75 cm, ray-tracing (high-frequency) and low-frequency limit."""
    rows = []
    for th in range(0, 91, 10):
        rows.append([th, f"{1e6 * ppk.itd_woodworth(th):.0f}", f"{1e6 * ppk.itd_low_frequency(th):.0f}"])
    write_csv("itd_spherical_head.csv", ["azimuth_deg", "itd_hf_us_a8.75cm", "itd_lf_us_a8.75cm"], rows)


def speaker_drivers_derived():
    """Derived from the collected table data/speaker_drivers.csv (DP-SPK-013): impedance peak, closed-box values, self-consistency."""
    rows = []
    with open(os.path.join(DATA, "speaker_drivers.csv"), encoding="utf-8", newline="") as fh:
        for d in csv.DictReader(fh):
            def f(k):
                try:
                    return float(d[k])
                except ValueError:
                    return None
            rec = ppk.driver_recomputed(d)[0]
            zpk = ppk.impedance_peak_ohm(f("re_ohm"), f("qms"), f("qes")) if f("re_ohm") and f("qms") and f("qes") else None
            box = []
            for vb in (25.0, 50.0, 100.0):
                if f("fs_hz") and f("qts") and f("vas_l"):
                    box += [f"{ppk.closed_box_fc(f('fs_hz'), f('vas_l'), vb):.1f}", f"{ppk.closed_box_qtc(f('qts'), f('vas_l'), vb):.2f}"]
                else:
                    box += ["", ""]
            if zpk is None and not rec and not any(box):
                continue
            flag = "; ".join(ppk.driver_flags(d))
            rows.append([d["brand"], d["model"], d["nominal_diameter_in"], d["impedance_ohm"], "" if zpk is None else f"{zpk:.1f}"] + box
                        + [f"{rec[k]:.3g}" if k in rec else "" for k in ("qts", "fs", "qes", "vas")] + [flag])
    write_csv("speaker_drivers_derived.csv",
              ["brand", "model", "nominal_diameter_in", "impedance_ohm", "z_peak_free_air_ohm",
               "fc_hz_25l", "qtc_25l", "fc_hz_50l", "qtc_50l", "fc_hz_100l", "qtc_100l",
               "qts_recomputed", "fs_recomputed_hz", "qes_recomputed", "vas_recomputed_l", "flag"], rows)


def cabinets_derived():
    """Derived from the collected table data/cabinets.csv (DP-SPK-034): outer volume, outer volume per driver, weight per litre."""
    import statistics
    with open(os.path.join(DATA, "cabinets.csv"), encoding="utf-8", newline="") as fh:
        cabs = list(csv.DictReader(fh))
    def f(d, k):
        try:
            return float(d[k])
        except ValueError:
            return None
    vol = {}
    for i, d in enumerate(cabs):
        if f(d, "height_mm") and f(d, "width_mm") and f(d, "depth_mm"):
            vol[i] = f(d, "height_mm") * f(d, "width_mm") * f(d, "depth_mm") / 1e6
    groups = {}
    for i, v in vol.items():
        groups.setdefault((cabs[i]["application"], cabs[i]["type"], cabs[i]["configuration"]), []).append(v)
    rows = []
    for i, d in enumerate(cabs):
        if i not in vol:
            continue
        g = groups[(d["application"], d["type"], d["configuration"])]
        med = statistics.median(g)
        flag = f"outer volume {vol[i] / med:.2f} x the median of its group" if len(g) >= 5 and not 0.6 <= vol[i] / med <= 1.4 else ""
        n = f(d, "speaker_count")
        rows.append([d["brand"], d["model"], d["application"], d["type"], d["configuration"], f"{vol[i]:.1f}",
                     f"{vol[i] / n:.1f}" if n else "", f"{f(d, 'weight_kg') / vol[i]:.3f}" if f(d, "weight_kg") else "", flag])
    write_csv("cabinets_derived.csv", ["brand", "model", "application", "type", "configuration", "outer_volume_l",
                                       "outer_volume_per_driver_l", "weight_per_litre_kg", "flag"], rows)


def cabinets_estimated():
    """ESTIMATE (DP-SPK-035): inner dimensions = outer dimensions minus twice the published wall thickness, for the rows of
    data/cabinets.csv that publish one. Gross internal volume and first axial modes f = c/(2 L), c = 343 m/s. Where the loaded
    driver is in data/speaker_drivers.csv with fs, Qts and Vas and the back is closed, the closed-box resonance is added."""
    with open(os.path.join(DATA, "cabinets.csv"), encoding="utf-8", newline="") as fh:
        cabs = list(csv.DictReader(fh))
    with open(os.path.join(DATA, "speaker_drivers.csv"), encoding="utf-8", newline="") as fh:
        drivers = [d for d in csv.DictReader(fh) if d["fs_hz"] and d["qts"] and d["vas_l"]]
    with open(os.path.join(DATA, "cabinets_derived.csv"), encoding="utf-8", newline="") as fh:
        size_flag = {(x["brand"], x["model"]): x["flag"] for x in csv.DictReader(fh)}
    def f(d, k):
        try:
            return float(d[k])
        except ValueError:
            return None
    rows = []
    for d in cabs:
        t = f(d, "wall_thickness_mm")
        if not (t and f(d, "height_mm") and f(d, "width_mm") and f(d, "depth_mm")):
            continue
        inner = [f(d, k) - 2.0 * t for k in ("height_mm", "width_mm", "depth_mm")]
        vol = inner[0] * inner[1] * inner[2] / 1e6
        outer = f(d, "height_mm") * f(d, "width_mm") * f(d, "depth_mm") / 1e6
        n = f(d, "speaker_count")
        modes = [343.0 / (2.0 * x / 1000.0) for x in inner]
        box = ["", "", ""]
        hits = [x for x in drivers if (x["brand"] + " " + x["model"]).lower() in d["speakers_loaded"].lower()]
        if len(hits) == 1 and d["back"] == "closed" and n:
            vb = vol / n
            box = [hits[0]["brand"] + " " + hits[0]["model"] + " " + hits[0]["impedance_ohm"] + " ohm",
                   f"{ppk.closed_box_fc(float(hits[0]['fs_hz']), float(hits[0]['vas_l']), vb):.0f}",
                   f"{ppk.closed_box_qtc(float(hits[0]['qts']), float(hits[0]['vas_l']), vb):.2f}"]
        rows.append([d["brand"], d["model"], d["application"], d["type"], d["configuration"], d["back"], d["axes"], f"{t:g}",
                     f"{inner[0]:.0f}", f"{inner[1]:.0f}", f"{inner[2]:.0f}", f"{vol:.1f}", f"{vol / n:.1f}" if n else "",
                     f"{vol / outer:.3f}", f"{modes[0]:.0f}", f"{modes[1]:.0f}", f"{modes[2]:.0f}"] + box + [size_flag.get((d["brand"], d["model"]), "")])
    write_csv("cabinets_estimated.csv",
              ["brand", "model", "application", "type", "configuration", "back", "axes", "wall_thickness_mm",
               "est_inner_height_mm", "est_inner_width_mm", "est_inner_depth_mm", "est_gross_inner_volume_l",
               "est_gross_inner_volume_per_driver_l", "est_inner_to_outer_volume", "est_first_mode_height_hz",
               "est_first_mode_width_hz", "est_first_mode_depth_hz", "driver_matched", "est_closed_box_fc_hz", "est_closed_box_qtc", "outer_size_flag"], rows)


# Data-sheet rows that do not print all electrode voltages: what the row and its remark print, as far as it is needed to work the
# missing voltages out (DP-TUBE-016). Key: family, sheet maker, operation, printed plate or supply voltage, printed grid voltage,
# printed cathode resistor ("" where the row prints none).
#   rk_tubes  cathode bias: number of tubes whose cathode current flows through the printed resistor; the grid sits at minus the
#             voltage across it
#   plate     "printed": the printed voltage is the plate-to-cathode voltage; "supply": it is the supply voltage, the plate sits at
#             supply minus cathode voltage (minus the drop in a plate resistor, if one is named); a number: the remark prints that
#             voltage (to_ground=True: measured to ground, so the cathode voltage is subtracted)
#   rg2_ohm   screen resistor shared by all tubes of the row and fed from the supply; the screen sits at supply minus its drop minus
#             the cathode voltage (absent: the screen voltage is printed, or the tube is triode connected)
#   supply_v  the supply voltage, where the remark prints it beside a printed plate voltage
DERIVED_POINTS = {
    ("EF86", "Svetlana", "single-ended class A, RC coupled", "250", "", "3900"):
        dict(rk_tubes=1, plate="supply", plate_resistor_ohm=220000.0,
             basis="cathode bias; 250 V taken as the supply (the sheet's remark allows it); plate = supply - 220 kohm * 0.65 mA - cathode voltage"),
    ("EL34", "Ei (Nis)", "push-pull class AB, two tubes", "375", "", "130"):
        dict(rk_tubes=2, plate=355.0, to_ground=True, rg2_ohm=470.0,
             basis="cathode bias; resistor taken as shared by both tubes (half of the 260 ohm per tube that another maker prints for this "
                   "point); plate 355 V to ground as printed; screen = supply - 470 ohm * screen current of both tubes - cathode voltage (the screen is taken "
                   "as fed from the 375 V supply; fed from the 355 V of the plate side the model would give 78 mA instead of 99 mA)"),
    ("EL34", "Mullard", "push-pull, two tubes, cathode bias", "375", "", "260"):
        dict(rk_tubes=1, plate="supply", rg2_ohm=470.0,
             basis="cathode bias, resistor per tube as printed; plate = supply - cathode voltage (drop in the transformer ignored); "
                   "screen = supply - 470 ohm * screen current of both tubes - cathode voltage"),
    ("EL34", "Mullard", "push-pull, two tubes, cathode bias", "450", "", "465"):
        dict(rk_tubes=1, plate="supply", rg2_ohm=1000.0,
             basis="cathode bias, resistor per tube as printed; plate = supply - cathode voltage (drop in the transformer ignored); "
                   "screen = supply - 1 kohm * screen current of both tubes - cathode voltage"),
    ("EL34", "Mullard", "push-pull, two tubes, cathode bias, Rk bypassed", "430", "", "440"):
        dict(rk_tubes=1, plate=400.0,
             basis="cathode bias, resistor per tube: cathode voltage 30.8 V = 440 ohm * 70 mA (the supply of 430 V less the printed plate voltage of 400 V gives 30 V); plate 400 V as printed"),
    ("EL34", "Mullard", "push-pull, two tubes, cathode bias, Rk unbypassed", "430", "", "440"):
        dict(rk_tubes=1, plate=400.0,
             basis="cathode bias, resistor per tube: cathode voltage 30.8 V = 440 ohm * 70 mA (the supply of 430 V less the printed plate voltage of 400 V gives 30 V); plate 400 V as printed"),
    ("EL34", "Mullard", "single-ended class A", "250", "", "106"):
        dict(rk_tubes=1, plate="printed", basis="cathode bias; plate and screen voltage as printed; grid voltage = -(plate + screen current) * 106 ohm"),
    ("EL34", "Mullard", "single-ended class A", "300", "", "190"):
        dict(rk_tubes=1, plate="printed", basis="cathode bias; plate and screen voltage as printed; grid voltage = -(plate + screen current) * 190 ohm"),
    ("EL34", "Ei (Nis)", "single-ended class A", "250", "-14.5", ""):
        dict(plate="printed", supply_v=265.0, rg2_ohm=2000.0, basis="grid and plate voltage as printed; screen = supply 265 V - 2 kohm * screen current"),
    ("EL34", "Ei (Nis)", "single-ended class A", "250", "-13.5", ""):
        dict(plate="printed", supply_v=265.0, rg2_ohm=0.0, basis="grid and plate voltage as printed; screen at the supply of 265 V (screen resistor 0 ohm)"),
    ("EL34", "Mullard", "push-pull, two tubes, fixed bias", "375", "-33", ""):
        dict(plate="supply", rg2_ohm=600.0,
             basis="grid voltage as printed; plate at the supply (drop in the transformer ignored); screen = supply - 600 ohm * screen current of both tubes"),
    ("EL34", "Mullard", "push-pull, two tubes, fixed bias", "400", "-36", ""):
        dict(plate="supply", rg2_ohm=800.0,
             basis="grid voltage as printed; plate at the supply (drop in the transformer ignored); screen = supply - 800 ohm * screen current of both tubes"),
}


def derived_point(d, tubes):
    """Electrode voltages of a row that does not print all of them, from DERIVED_POINTS.
    Returns (plate, screen or None, grid, text for the column derived_from), all voltages relative to the cathode, or None."""
    recipe = DERIVED_POINTS.get((d["family"], d["sheet_maker"], d["operation"], d["va_v"], d["vg1_v"], d["rk_ohm"]))
    if recipe is None:
        return None
    plate_ma, screen_ma = float(d["ia_ma"]), float(d["ig2_ma"] or 0.0)      # of all tubes of the row; triode connected: plate plus screen
    cathode_v = float(d["rk_ohm"]) * (plate_ma + screen_ma) / tubes * recipe["rk_tubes"] / 1000.0 if "rk_tubes" in recipe else 0.0
    grid_v = float(d["vg1_v"]) if d["vg1_v"] else -cathode_v
    supply_v = recipe.get("supply_v", float(d["va_v"]))
    if recipe["plate"] == "printed":
        plate_v = float(d["va_v"])
    elif recipe["plate"] == "supply":
        plate_v = supply_v - cathode_v - recipe.get("plate_resistor_ohm", 0.0) * (plate_ma + screen_ma) / 1000.0
    else:
        plate_v = recipe["plate"] - (cathode_v if recipe.get("to_ground") else 0.0)
    if "rg2_ohm" in recipe:
        screen_v = supply_v - recipe["rg2_ohm"] * screen_ma / 1000.0 - cathode_v
    else:
        screen_v = float(d["vg2_v"]) if d["vg2_v"] else None
    return plate_v, screen_v, grid_v, recipe["basis"]


def solved_plate_current(d, tubes, p, triode, scale):
    """Plate current (mA, of all tubes of the sheet row) of a worked-out point when the stage is solved with the model's own currents:
    the electrode voltages follow from the currents through the printed resistors (derived_point), the currents follow from the model
    at these voltages. A damped fixed point that starts at the currents of the sheet."""
    ia, ig2 = float(d["ia_ma"]), float(d["ig2_ma"] or 0.0)
    for _ in range(3000):
        va, vg2, vg1, _text = derived_point(dict(d, ia_ma=repr(ia), ig2_ma="" if triode else repr(ig2)), tubes)
        m = ppk.koren_point(p, va, vg1, None if triode else vg2, scale)
        ia, ig2 = ia + 0.05 * (m["ia_ma"] * tubes - ia), ig2 + 0.05 * (m.get("ig2_ma", 0.0) * tubes - ig2)
    return ia


def tube_model_check():
    """Evaluates every published Koren-type parameter set (data/tube_model_sets.csv) at the points that the data sheets of the same tube
    family print with their electrode voltages and plate current (data/tube_datasheet_points.csv) and lists model value against sheet
    value (DP-TUBE-016). Used rows: "characteristics ..." and typical operation of single-ended and push-pull stages. A push-pull row
    prints the currents of two tubes; they are halved here (column tubes_in_sheet_row). A set for a pentode or beam tetrode is used at
    pentode-connected rows with a screen voltage; a triode set is used at triodes and at rows for the triode-connected tube.
    Rows that print a cathode resistor instead of a grid voltage, or a screen resistor instead of a screen voltage, are used where
    DERIVED_POINTS says how their electrode voltages follow from what is printed; these rows carry the derivation in the column
    derived_from, and the voltages listed for them are worked out, not printed; the model is evaluated at these voltages. For these
    rows the last column, ia_solved_deviation_pct, gives the deviation of the plate current from the sheet when the stage is instead
    solved with the model's own currents (solved_plate_current). Left out: other rows with a missing voltage,
    ultralinear rows, and sheets that are filed under a family without describing its type (DP-TUBE-015)."""
    not_of_the_family = {("6550", "6550C")}
    pts_path, sets_path = os.path.join(DATA, "tube_datasheet_points.csv"), os.path.join(DATA, "tube_model_sets.csv")
    if not (os.path.exists(pts_path) and os.path.exists(sets_path)):
        return
    with open(pts_path, encoding="utf-8", newline="") as fh:
        points = [d for d in csv.DictReader(fh) if d["operation"].startswith(("characteristics", "single-ended", "push-pull"))]
    with open(sets_path, encoding="utf-8", newline="") as fh:
        sets = [d for d in csv.DictReader(fh) if d["model_family"] in ("koren_triode", "koren_triode_half_scale", "koren_pentode")]

    def f(d, k):
        try:
            return float(d[k])
        except ValueError:
            return None

    def pct(model, sheet):
        return "" if model is None or not sheet else f"{100.0 * (model / sheet - 1.0):+.0f}"

    def per_tube(d, k, tubes):        # a printed current of the row, for one tube; the printed text is kept where nothing is divided
        return d[k] if tubes == 1 or f(d, k) is None else f"{f(d, k) / tubes:.4g}"
    rows = []
    for s in sets:
        p = ppk.model_parameters(s["parameters"])
        if not all(k in p for k in ("MU", "EX", "KG1", "KP", "KVB")):
            continue
        triode = s["model_family"] != "koren_pentode"
        scale = 0.5 if s["model_family"] == "koren_triode_half_scale" else 1.0
        for d in points:
            if d["family"] != s["family"] or f(d, "va_v") is None or f(d, "ia_ma") is None or (d["family"], d["tube"]) in not_of_the_family:
                continue
            connection = d["connection"].lower()
            as_triode = d["element"] == "triode" or connection in ("triode", "triode connected")
            if triode != as_triode or (not triode and ("triode" in connection or "ultralinear" in connection)):
                continue
            tubes = 2 if "two tubes" in d["operation"] or "currents are for two tubes" in d["note"] else 1
            if f(d, "vg1_v") is not None and (triode or f(d, "vg2_v") is not None):   # all voltages printed
                va, vg2, vg1, derived = f(d, "va_v"), f(d, "vg2_v"), f(d, "vg1_v"), ""
                va_text, vg2_text, vg1_text, solved = d["va_v"], d["vg2_v"], d["vg1_v"], ""
            else:                                                 # a resistor is printed instead of a voltage: worked out, if a recipe exists
                point = derived_point(d, tubes)
                if point is None or (not triode and point[1] is None):
                    continue
                va, vg2, vg1, derived = point
                va_text, vg2_text, vg1_text = f"{va:.4g}", "" if triode else f"{vg2:.4g}", f"{vg1:.4g}"
                solved = f"{100.0 * (solved_plate_current(d, tubes, p, triode, scale) / f(d, 'ia_ma') - 1.0):+.1f}"
            ia, ig2 = per_tube(d, "ia_ma", tubes), per_tube(d, "ig2_ma", tubes)
            m = ppk.koren_point(p, va, vg1, None if triode else vg2, scale)
            rows.append([s["family"], s["tube"], s["author"], s["year"], s["model_family"], d["tube"], d["sheet_maker"], va_text, vg2_text, vg1_text,
                         ia, f"{m['ia_ma']:.3g}", pct(m["ia_ma"], float(ia)),
                         d["gm_ma_per_v"], f"{m['gm_ma_per_v']:.3g}", pct(m["gm_ma_per_v"], f(d, "gm_ma_per_v")),
                         d["mu"], f"{m['mu']:.3g}" if "mu" in m else "", pct(m.get("mu"), f(d, "mu")),
                         ig2, f"{m['ig2_ma']:.3g}" if "ig2_ma" in m else "", pct(m.get("ig2_ma"), float(ig2) if ig2 else None), d["doubt"],
                         d["operation"], d["connection"], tubes, derived, solved])
    write_csv("tube_model_check.csv",
              ["family", "set_for_tube", "set_author", "set_year", "model_family", "sheet_tube", "sheet_maker", "va_v", "vg2_v", "vg1_v",
               "ia_sheet_ma", "ia_model_ma", "ia_deviation_pct", "gm_sheet_ma_per_v", "gm_model_ma_per_v", "gm_deviation_pct",
               "mu_sheet", "mu_model", "mu_deviation_pct", "ig2_sheet_ma", "ig2_model_ma", "ig2_deviation_pct", "sheet_doubt",
               "sheet_operation", "sheet_connection", "tubes_in_sheet_row", "derived_from", "ia_solved_deviation_pct"], rows)


def tube_loads():
    """Rows of data/tube_datasheet_points.csv that print a load resistance and an output power (DP-XFMR-008)."""
    path = os.path.join(DATA, "tube_datasheet_points.csv")
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8", newline="") as fh:
        rows = [[d[k] for k in ("family", "tube", "sheet_maker", "operation", "connection", "va_v", "vg2_v", "vg1_v", "rk_ohm", "load_ohm",
                                "load_definition", "pout_w", "thd_pct", "doubt")] for d in csv.DictReader(fh) if d["load_ohm"] and d["pout_w"]]
    write_csv("tube_loads.csv", ["family", "tube", "sheet_maker", "operation", "connection", "va_v", "vg2_v", "vg1_v", "rk_ohm", "load_ohm",
                                 "load_definition", "pout_w", "thd_pct", "doubt"], rows)


def amp_table(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def taper(name, default):   # resistance fraction of a control at 5: half of the track (linear) or 10 % (logarithmic)
    return 0.1 if (name or default) == "log" else 0.5


def amp_tone_stack_curves():
    """Response of every row of data/amp_tone_stacks.csv with all controls at 5, and the range of each control (DP-AMP-061)."""
    out = []
    grid = [20.0 * 1000.0 ** (k / 400.0) for k in range(401)]
    for r in amp_table("amp_tone_stacks.csv"):
        t, b, m = taper(r["taper_treble"], "lin"), taper(r["taper_bass"], "log"), taper(r["taper_middle"], "lin")
        g = lambda f, t=t, b=b, m=m: ppk.tone_stack_db(f, r, t, b, m)
        level, notch = min((g(f), f) for f in grid if 100 < f < 5000)
        fixed = r["middle"] == "fixed"
        out.append([r["id"], t, b, "" if fixed else m] + [f"{g(f):.1f}" for f in (50, 100, 200, 400, 800, 1600, 3200, 6400, 10000)]
                   + [f"{notch:.0f}", f"{level:.1f}", f"{g(100, b=0.0):.1f}", f"{g(100, b=1.0):.1f}", f"{g(5000, t=0.0):.1f}", f"{g(5000, t=1.0):.1f}"]
                   + (["", ""] if fixed else [f"{g(500, m=0.0):.1f}", f"{g(500, m=1.0):.1f}"]))
    write_csv("amp_tone_stack_curves.csv", ["id", "treble_fraction", "bass_fraction", "middle_fraction"]
              + [f"db_{f}hz" for f in (50, 100, 200, 400, 800, 1600, 3200, 6400, 10000)]
              + ["notch_hz", "notch_db", "bass_0_db_100hz", "bass_10_db_100hz", "treble_0_db_5khz", "treble_10_db_5khz", "middle_0_db_500hz", "middle_10_db_500hz"], out)


# best published set per type at the data-sheet points (DP-TUBE-016): type -> (tube name, author) in data/tube_model_sets.csv
PREAMP_SETS = {"12AX7": ("7025", "Koren"), "12AT7": ("12AT7", "Reefman"), "12AY7": ("12AY7", "Reefman"), "12AU7": ("12AU7", "Koren")}


def preamp_set(kind):
    tube, author = PREAMP_SETS[kind]
    for d in amp_table("tube_model_sets.csv"):
        if d["family"] == kind and d["tube"] == tube and author in d["author"] and d["model_family"].startswith("koren_triode"):
            return ppk.model_parameters(d["parameters"]), 0.5 if d["model_family"].endswith("half_scale") else 1.0
    raise KeyError(kind)


def amp_preamp_tubes():
    """The same two stages with four tube types (DP-AMP-055), 300 V supply."""
    out = []
    for kind in PREAMP_SETS:
        parameters, scale = preamp_set(kind)
        for ra, rk in ((100e3, 1500.0), (220e3, 1800.0)):
            q = ppk.triode_operating_point(parameters, scale, 300.0, ra, rk)
            rp = q["ra_kohm"] * 1e3
            full, bare = ppk.triode_stage_gain(q["mu"], rp, ra), ppk.triode_stage_gain(q["mu"], rp, ra, rk)
            out.append([kind, f"{ra:.0f}", f"{rk:.0f}", f"{q['ia_ma']:.2f}", f"{q['plate_v']:.0f}", f"{q['cathode_v']:.2f}", f"{q['mu']:.0f}", f"{q['gm_ma_per_v']:.2f}",
                        f"{q['ra_kohm']:.0f}", f"{full:.0f}", f"{20 * math.log10(full):.1f}", f"{20 * math.log10(bare):.1f}", f"{rp * ra / (rp + ra) / 1e3:.0f}"])
    write_csv("amp_preamp_tubes.csv", ["tube", "ra_load_ohm", "rk_ohm", "ia_ma", "plate_v", "cathode_v", "mu", "gm_ma_per_v", "rp_kohm", "gain_bypassed",
                                       "gain_bypassed_db", "gain_unbypassed_db", "output_impedance_kohm"], out)


def amp_stage_check():
    """Computed against printed voltages of makers' drawings (DP-AMP-056)."""
    out = []
    for r in amp_table("amp_stage_voltages.csv"):
        parameters, scale = preamp_set(r["tube"])
        q = ppk.triode_operating_point(parameters, scale, float(r["supply_v"]), float(r["ra_ohm"]), float(r["rk_ohm"]), int(r["triodes_on_rk"]))
        out.append([r["stage"], r["tube"], r["plate_v"], f"{q['plate_v']:.0f}", f"{100 * (q['plate_v'] / float(r['plate_v']) - 1):.0f}",
                    r["cathode_v"], f"{q['cathode_v']:.2f}", f"{100 * (q['cathode_v'] / float(r['cathode_v']) - 1):.0f}"])
    write_csv("amp_stage_check.csv", ["stage", "tube", "plate_v_printed", "plate_v_computed", "plate_dev_pct", "cathode_v_printed", "cathode_v_computed",
                                      "cathode_dev_pct"], out)


def frequency_dl_model():
    """Frequency difference limen of pure tones from the model of Micheyl, Xiao & Oxenham 2012 (HM-169): typical listener, d' = 1.
    The grid stays inside the range of the data the model was fitted to."""
    rows = []
    for f in (125, 250, 500, 1000, 2000, 4000, 8000):
        for d in (10, 20, 50, 100, 200, 500):
            for sl in (10, 20, 40, 80):
                dl = ppk.frequency_dl_hz(f, d, sl)
                rows.append([f, d, sl, f"{dl:.4g}", f"{100 * dl / f:.3g}", f"{1200 * math.log2(1 + dl / f):.3g}"])
    write_csv("frequency_dl_model.csv", ["f_hz", "duration_ms", "level_db_sl", "dl_hz", "dl_percent", "dl_cents"], rows)


def eeg_band_tempo_rates():
    """Arithmetic only (NE-055): the rate in Hz of a note value at a tempo, and the EEG band of the glossary (NE-020) into whose limits that
    number falls. Nothing here says that the sound drives that band (NE-056); every row repeats that in its last column."""
    values = (("bar of four beats", 0.25), ("half note", 0.5), ("quarter note (beat)", 1), ("eighth note", 2), ("eighth-note triplet", 3),
              ("sixteenth note", 4), ("sixteenth-note triplet", 6), ("thirty-second note", 8))
    rows = []
    for tempo in range(40, 241, 10):
        for name, per_beat in values:
            rate = round(per_beat * tempo / 60.0, 6)
            rows.append([tempo, name, per_beat, f"{rate:.4g}", ppk.eeg_band(rate), NO_EFFECT])
    write_csv("eeg_band_tempo_rates.csv", ["tempo_bpm", "note_value", "events_per_beat", "rate_hz", "band_by_number", "meaning"], rows)


def eeg_band_low_pitches():
    """Arithmetic only (NE-055): the equal-tempered pitches from the lowest MIDI note to E2 with their frequency for A4 = 440 Hz, and the
    EEG band (NE-020) into whose limits that number falls. Every row repeats in its last column that no effect is implied."""
    names = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
    rows = []
    for midi in range(0, 41):
        name = f"{names[midi % 12]}{midi // 12 - 1}"
        f440 = ppk.note_hz(name)
        rows.append([midi, name, f"{f440:.2f}", ppk.eeg_band(f440), NO_EFFECT])
    write_csv("eeg_band_low_pitches.csv", ["midi_note", "pitch", "hz_a440", "band_by_number", "meaning"], rows)


NO_EFFECT = "a number inside the limits of a band: no effect implied (NE-056)"
NO_OCTAVE_EFFECT = "arithmetic on a number: no effect of the tone, the tempo or the colour is implied (README, grade F)"
SECONDS = {"s": 1.0, "h": 3600.0, "d": 86400.0}
# Periods as NASA prints them (NASA-FACTSHEETS: fact sheets of the planets; NASA-ECLIPSE: pages on the orbit of the Moon and on eclipse cycles).
CYCLES = [("Earth", "mean solar day", 24.0, "h", "NASA-FACTSHEETS", ""), ("Earth", "sidereal rotation", 23.9345, "h", "NASA-FACTSHEETS", ""),
          ("Earth", "tropical year", 365.242, "d", "NASA-FACTSHEETS", ""), ("Earth", "sidereal year", 365.256, "d", "NASA-FACTSHEETS", ""),
          ("Earth", "precession as the teaching counts it (25 920 tropical years)", 25920 * 365.242, "d", "PLANETWARE-OCTAVE",
           "round number of the teaching, 12 times 2160 years"),
          ("Earth", "precession of the equinoxes at the present rate (25 772 years of 365.25 days)", 25772 * 365.25, "d", "WIKI-PRECESSION",
           "the rate changes with time, so this is the present rate written as a period"),
          ("Moon", "synodic month", 29.530589, "d", "NASA-ECLIPSE", ""), ("Moon", "sidereal month", 27.32166, "d", "NASA-ECLIPSE", ""),
          ("Moon", "anomalistic month", 27.554550, "d", "NASA-ECLIPSE", ""), ("Moon", "draconic month", 27.212221, "d", "NASA-ECLIPSE", ""),
          ("Moon", "Saros of 223 synodic months", 6585.3223, "d", "NASA-ECLIPSE", "the book of the teaching prints 231.56 Hz in one chapter and 241.56 Hz elsewhere"),
          ("Moon", "interval between two culminations, from the sidereal rotation of the Earth and the sidereal month", 1.0 / (1.0 / 23.9345 - 1.0 / (27.32166 * 24.0)), "h",
           "NASA-FACTSHEETS NASA-ECLIPSE", "computed here from the two periods"),
          ("Moon", "Metonic cycle taken as 235 synodic months", 235 * 29.530589, "d", "NASA-ECLIPSE", "the count of 235 months is the one the teaching uses"),
          ("Moon", "regression of the nodes (18.5996 years of 365.25 days)", 18.5996 * 365.25, "d", "WIKI-MOON-ORBIT", "the teaching uses 6793.3951 d"),
          ("Moon", "rotation of the line of apsides", 3232.6054, "d", "WIKI-MOON-ORBIT", ""),
          ("Sun", "sidereal rotation at 16 degrees of latitude", 609.12, "h", "NASA-FACTSHEETS", "not used by the teaching; the Sun does not rotate as a rigid body"),
          ("Sun", "construction of the teaching: light circling a point of one solar mass at the distance GM/c^2", 2 * math.pi * 1.32712e20 / ppk.C_LIGHT_M_S ** 3, "s",
           "NASA-FACTSHEETS", "not a cycle of the Sun; GM = 132 712 x 10^6 km^3/s^2")]
PLANETS = [("Mercury", 87.969, 115.88, 1407.6, ""), ("Venus", 224.701, 583.92, 5832.6, ""), ("Mars", 686.980, 779.94, 24.6229, ""),
           ("Jupiter", 4332.589, 398.88, 9.9250, ""), ("Saturn", 10755.699, 378.09, 10.656, "the teaching prints 147.85 Hz from a period of 10 759.21 d"),
           ("Uranus", 30685.400, 369.66, 17.24, ""), ("Neptune", 60189.018, 367.49, 16.11, "the teaching prints 211.44 Hz from a period of 60 187.64 d"),
           ("Pluto", 90560.0, 366.73, 153.2928, "the teaching prints 140.64 Hz from a period of 90 487.277 d, and 140.25 Hz in its book")]
# Bands as the pages of the teaching print them (PLANETWARE-MOLECULES); none of the pages read names the source of its spectrum.
MOLECULE_BANDS = [("LSD", "1/cm", [(750, "very strong"), (776, "strong"), (850, "medium"), (937, "weak"), (996, "medium")]),
                  ("THC", "1/cm", [(1580, "rank 1"), (1040, "rank 2"), (1620, "rank 3"), (1180, "rank 4"), (1130, "rank 5"), (1050, "rank 6")]),
                  ("CBD", "1/cm", [(3521.42, ""), (2924.54, ""), (1581.65, ""), (1443.75, ""), (1215.06, "")]),
                  ("psilocybin", "1/cm", [(752, ""), (789, ""), (806, ""), (858, ""), (925, "")]),
                  ("MDMA", "nm", [(234, ""), (285, ""), (274, "")])]


def sphere_near_field():
    """SP-019: the rigid sphere (radius 8.75 cm, ears at +/-100 degrees) at 62.4 Hz, where mu = 0.1, for a distant source and for sources
    100, 5, 2 and 1.5 radii from the centre (closer than 1.5 radii the series converges too slowly): the largest level difference of
    the two ears over the azimuths 0 to 180 degrees in steps of 5, and the phase delay between the ears for a source at 90 degrees."""
    a, f, ear = 0.0875, 62.4, 100.0
    far = cmath.phase(ppk.sphere_interaural(f, 90, ear, a, None))
    rows = []
    for radii in (None, 100, 5, 2, 1.5):
        r = None if radii is None else radii * a
        ild, az = max((20 * math.log10(abs(ppk.sphere_interaural(f, az, ear, a, r))), az) for az in range(0, 181, 5))
        phase = cmath.phase(ppk.sphere_interaural(f, 90, ear, a, r))
        rows.append(["distant" if radii is None else f"{radii:g}", "" if radii is None else f"{r:.3f}", f"{ild:.2f}", az,
                     f"{1e6 * phase / (2 * math.pi * f):.1f}", f"{phase / far:.3f}"])
    write_csv("sphere_near_field.csv", ["distance_radii", "distance_m_a8.75cm", "ild_lf_max_db", "azimuth_of_max_deg", "itd_lf_90deg_us",
                                        "itd_lf_90deg_re_distant"], rows)


def dummy_head_summary():
    """SP-036: the figures over bands and azimuths, worked out from the two tables that tools/evaluate_dummy_head.py wrote (those two are
    not regenerated here): the rms of model minus manikin over groups of third-octave bands; the ITD formulas against the three
    read-offs of the manikin over the azimuths 5 to 90 degrees, and the radius that fits each read-off best; the manikin's
    low-frequency ITD relative to Woodworth's formula."""
    paths = [os.path.join(DATA, name) for name in ("dummy_head_vs_sphere.csv", "dummy_head_vs_sphere_errors.csv")]
    if not all(os.path.exists(p) for p in paths):
        return
    tables = []
    for p in paths:
        with open(p, encoding="utf-8", newline="") as fh:
            tables.append(list(csv.DictReader(fh)))
    dh, dhe = tables

    def rms(values):
        return math.sqrt(sum(v * v for v in values) / len(values))
    span = {"front": "10-90", "rear": "90-170"}
    model = {"sphere": "exact sphere", "filter": "ray delay and head-shadow filter with its phase", "rays": "ray delay alone"}
    rows = []
    for quadrant, column, lo, hi in (
            ("front", "sphere90_itd_rms_us", 315, 2500), ("front", "sphere90_ild_rms_db", 315, 2500),
            ("front", "sphere100_itd_rms_us", 315, 2500), ("front", "sphere100_ild_rms_db", 315, 2500),
            ("rear", "sphere90_itd_rms_us", 315, 2500), ("rear", "sphere90_ild_rms_db", 315, 2500),
            ("rear", "sphere100_itd_rms_us", 315, 2500), ("rear", "sphere100_ild_rms_db", 315, 2500),
            ("front", "sphere90_ild_rms_db", 3150, 8000), ("front", "sphere100_ild_rms_db", 3150, 8000),
            ("rear", "sphere90_ild_rms_db", 3150, 8000), ("rear", "sphere100_ild_rms_db", 3150, 8000),
            ("front", "filter90_itd_rms_us", 315, 2500), ("front", "rays90_itd_rms_us", 315, 2500),
            ("front", "filter90_itd_rms_us", 315, 500), ("front", "rays90_itd_rms_us", 315, 500),
            ("front", "filter90_ild_rms_db", 315, 2500), ("front", "filter90_ild_rms_db", 3150, 8000),
            ("front", "filter100_itd_rms_us", 315, 2500), ("front", "rays100_itd_rms_us", 315, 2500),
            ("front", "filter100_ild_rms_db", 315, 2500), ("front", "filter100_ild_rms_db", 3150, 8000)):
        name, ears, kind, unit = re.fullmatch(r"(sphere|filter|rays)(90|100)_(itd|ild)_rms_(us|db)", column).groups()
        value = rms([float(d[column]) for d in dhe if d["quadrant"] == quadrant and lo <= int(d["band_hz"]) <= hi])
        rows.append([f"{kind}_rms_error", span[quadrant], f"{lo}-{hi}", model[name], ears, "", f"{value:.1f}" if unit == "us" else f"{value:.2f}",
                     "us" if unit == "us" else "dB", f"rms over the bands of the column {column}, quadrant {quadrant}, of the table of errors"])
    front = [d for d in dh if 0 < int(d["azimuth_deg"]) <= 90]
    read_off = {"itd_onset_head_us": "onset at -20 dB of the peak", "itd_xcorr_head_us": "lag of the largest cross-correlation below 1.5 kHz",
                "itd_lf_head_us": "low-frequency phase delay (200-500 Hz)"}
    woodworth, low = ("Woodworth's formula", ppk.itd_woodworth), ("3(a/c)sin", ppk.itd_low_frequency)
    for (label, formula), column in ((woodworth, "itd_onset_head_us"), (woodworth, "itd_xcorr_head_us"), (woodworth, "itd_lf_head_us"), (low, "itd_lf_head_us")):
        unit = [formula(int(d["azimuth_deg"]), 1.0) for d in front]      # the formulas are proportional to the radius
        fit = 100 * sum(u * 1e-6 * float(d[column]) for u, d in zip(unit, front)) / sum(u * u for u in unit)
        rows.append(["best_fitting_radius", "5-90", "", label, "", read_off[column], f"{fit:.2f}", "cm", f"least squares against the column {column}"])
    for (label, formula), column in ((low, "itd_lf_head_us"), (woodworth, "itd_lf_head_us"), (woodworth, "itd_xcorr_head_us"), (woodworth, "itd_onset_head_us")):
        value = rms([1e6 * formula(int(d["azimuth_deg"]), 0.0875) - float(d[column]) for d in front])
        rows.append(["itd_rms_difference", "5-90", "", label + " with a = 8.75 cm", "", read_off[column], f"{value:.1f}", "us", f"formula minus the column {column}"])
    value = rms([float(d["itd_lf_sphere_us"]) - float(d["itd_lf_head_us"]) for d in front])
    rows.append(["itd_rms_difference", "5-90", "", model["sphere"], "90", read_off["itd_lf_head_us"], f"{value:.1f}", "us", "column itd_lf_sphere_us minus the column itd_lf_head_us"])
    for az in (15, 30, 90):
        d = dh[az // 5]
        rows.append(["itd_lf_over_woodworth", az, "", "manikin", "", read_off["itd_lf_head_us"], f"{float(d['itd_lf_head_us']) / float(d['itd_woodworth_us']):.2f}", "ratio",
                     "column itd_lf_head_us over the column itd_woodworth_us"])
    target = 1e6 * ppk.itd_woodworth(90)
    below = max(i for i in range(19) if float(dh[i]["itd_lf_head_us"]) <= target)       # the two rows that bracket Woodworth's value for 90 degrees
    lo, hi = float(dh[below]["itd_lf_head_us"]), float(dh[below + 1]["itd_lf_head_us"])
    rows.append(["azimuth_where_itd_lf_reaches_woodworth_at_90", "", "", "manikin", "", read_off["itd_lf_head_us"], f"{5 * below + 5 * (target - lo) / (hi - lo):.1f}", "deg",
                 "interpolated between two rows of the column itd_lf_head_us"])
    write_csv("dummy_head_vs_sphere_summary.csv", ["quantity", "azimuth_deg", "bands_hz", "model", "ears_deg", "read_off_of_the_manikin", "value", "unit", "worked_out_from"], rows)


def octave_row(hz):   # the three octaves of one frequency under the fixed rules of EF-001
    tone, n_tone = ppk.octave_shift(hz, 125.0)
    note, cents = ppk.nearest_note(tone)
    bpm, n_bpm = ppk.tone_tempo_bpm(hz)
    nm, n_col = ppk.tone_colour_nm(hz)
    return [n_tone, f"{tone:.2f}", note, f"{cents:+.1f}", f"{ppk.concert_pitch_for(tone):.2f}", n_bpm, f"{bpm:.2f}", n_col, f"{nm:.0f}"]


OCTAVE_COLUMNS = ["octaves_to_tone", "tone_hz", "nearest_note_a440", "cents_from_note", "a4_for_this_tone_hz", "octaves_to_tempo", "tempo_bpm",
                  "octaves_to_colour", "colour_nm"]


def cosmic_octave_tones():
    """EF-010...012: periods of Earth, Moon and planets as NASA prints them, raised by octaves under three fixed rules: tone 125 Hz to under
    250 Hz, tempo 60 to under 120 beats per minute, colour 380 nm to under 760 nm. Own computation; the teaching's tables are not copied."""
    cycles = list(CYCLES)
    for name, orbit_d, synodic_d, rotation_h, remark in PLANETS:
        cycles.append((name, "sidereal orbit", orbit_d, "d", "NASA-FACTSHEETS", remark))
    for name, orbit_d, synodic_d, rotation_h, remark in PLANETS:
        cycles.append((name, "synodic period", synodic_d, "d", "NASA-FACTSHEETS", ""))
    for name, orbit_d, synodic_d, rotation_h, remark in PLANETS:
        cycles.append((name, "sidereal rotation (sense of rotation left out)", rotation_h, "h", "NASA-FACTSHEETS", ""))
    rows = []
    for body, cycle, value, unit, source, remark in cycles:
        seconds = value * SECONDS[unit]
        rows.append([body, cycle, f"{value:.10g}", unit, source, f"{seconds:.10g}"] + octave_row(1.0 / seconds) + [remark, NO_OCTAVE_EFFECT])
    write_csv("cosmic_octave_tones.csv", ["body", "cycle", "period", "unit", "period_source", "period_s"] + OCTAVE_COLUMNS + ["remark", "meaning"], rows)


def octave_note_colours():
    """EF-030: the twelve notes of the octave above middle C at A4 = 440 Hz and the wavelength of the octave of each that falls into 380 nm to
    under 760 nm. Own computation; colour names and colour values of the teaching are not copied."""
    rows = []
    for name in ("C4", "C#4", "D4", "D#4", "E4", "F4", "F#4", "G4", "G#4", "A4", "A#4", "B4"):
        hz = ppk.note_hz(name)
        nm, n = ppk.tone_colour_nm(hz)
        rows.append([name, f"{hz:.2f}", n, f"{hz * 2.0 ** n:.4g}", f"{nm:.0f}", NO_OCTAVE_EFFECT])
    write_csv("octave_note_colours.csv", ["note", "hz_a440", "octaves_to_colour", "light_hz", "colour_nm", "meaning"], rows)


def molecule_octave_tones():
    """EF-041: absorption bands of substances, lowered by octaves under the fixed rules of EF-001. A band says at which frequency a bond of the
    molecule vibrates or an electron is excited; it says nothing about what the substance does in a body, and a tone at an octave of it
    does not act like the substance. The choice of bands is the source's, not ours; another choice gives other tones."""
    rows = []
    for substance, unit, bands in MOLECULE_BANDS:
        for value, strength in bands:
            hz = ppk.wavenumber_hz(value) if unit == "1/cm" else ppk.C_LIGHT_M_S / (value * 1e-9)
            rows.append([substance, f"{value:g}", unit, strength, "PLANETWARE-MOLECULES", "none named by the pages read", f"{hz:.5g}"]
                        + octave_row(hz) + [NO_OCTAVE_EFFECT])
    collected = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "ir_bands_collected.csv")   # sourced bands, collected by hand
    with open(collected, encoding="utf-8", newline="") as fh:
        for band in csv.DictReader(fh):
            hz = ppk.wavenumber_hz(float(band["wavenumber_per_cm"]))
            rows.append([band["substance"], f"{float(band['wavenumber_per_cm']):g}", "1/cm", band["strength_as_stated"], band["source_key"],
                         band["sample_form"] + "; " + band["how_read"], f"{hz:.5g}"] + octave_row(hz) + [NO_OCTAVE_EFFECT])
    collected_uv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "uv_bands_collected.csv")   # sourced ultraviolet maxima
    with open(collected_uv, encoding="utf-8", newline="") as fh:
        for band in csv.DictReader(fh):
            hz = ppk.C_LIGHT_M_S / (float(band["wavelength_nm"]) * 1e-9)
            rows.append([band["substance"], f"{float(band['wavelength_nm']):g}", "nm", band["strength_as_stated"], band["source_key"],
                         band["sample_form"] + "; " + band["how_read"], f"{hz:.5g}"] + octave_row(hz) + [NO_OCTAVE_EFFECT])
    write_csv("molecule_octave_tones.csv", ["substance", "band", "unit", "strength_as_printed", "band_source", "spectrum_source", "frequency_hz"]
              + OCTAVE_COLUMNS + ["meaning"], rows)


STIMULATION_SECTIONS_07 = ('## Brain rhythms ("brainwaves")', "## Rhythm, beat and tempo in the brain",
                           "## Steady-state responses to sound, light and touch", "## Popular claims on tempo, tuning and brain states",
                           "## Popular claims on music, noise and hidden messages", "## Music and reward",
                           "## Sound stimulation: beats and steady-state responses", "## Sound stimulation: rhythm, music and brain regions",
                           "## Sound in sleep, low-frequency sound and infrasound")
RHYTHM_WORDS = (("slow oscillations", r"slow[- ]oscillat|slow[- ]wave"), ("delta", r"\bdelta\b(?![- ]?9)"), ("theta", r"\btheta\b(?![- ]burst)"),
                ("alpha", r"\balpha\b(?!-syn)"), ("mu", r"\bmu rhythm"), ("spindles", r"spindle|\bsigma\b"),
                ("beta", r"(?<!amyloid )\bbeta\b(?!-endorphin|-amyloid| ?block)"), ("gamma", r"\bgamma\b(?!-amino)"),
                ("steady-state or following response", r"steady-state|\bSSVEP|photic driving|entrain|phase[- ]lock"),
                ("signal diversity", r"diversity|Lempel|entropy"), ("connectivity or synchrony", r"connectivity|synchron|coherence"),
                ("evoked potentials", r"evoked|event-related|mismatch"))
REGION_WORDS = (("brainstem", r"brain ?stem|midbrain|collicul|coeruleus|raphe|olivary"), ("thalamus", r"(?<!hypo)(?<!sub)thalam"),
                ("hypothalamus", r"hypothalam"), ("auditory cortex or temporal lobe", r"auditory cort|Heschl|temporal (lobe|cort|gyr)|superior temporal"),
                ("frontal", r"frontal"), ("parietal", r"parietal|precuneus|angular gyrus"), ("occipital or visual cortex", r"occipital|visual cort"),
                ("motor or somatosensory", r"motor cort|sensorimotor|somatosensory|motor area"), ("cingulate", r"cingulate"), ("insula", r"\binsula"),
                ("hippocampus", r"hippocamp"), ("amygdala", r"amygdal"), ("basal ganglia", r"striat|putamen|caudate|accumbens|basal ganglia|subthalamic"),
                ("cerebellum", r"cerebell"), ("olfactory areas", r"olfactory (bulb|cort|area)|piriform"), ("default-mode network", r"default[- ]mode"))
METHOD_WORDS = (("EEG", r"\bEEG\b|electroencephal"), ("MEG", r"\bMEG\b"), ("MRI", r"\bf?MRI\b|\bASL\b|grey[- ]matter|white matter"),
                ("PET or SPECT", r"\bPET\b|\bSPECT\b"), ("animals", r"(?i:\bmice\b|\bmouse\b|\brats?\b|\bmonkeys?\b|\banimals?\b)"))
STIMULATION_INDEX_NOTE = ("index of the words in the entry: a rhythm or region named here may be reported as raised, lowered or unchanged, "
                          "or only as claimed (first tag F); read the entry")


def plain(text):   # write_csv writes in the encoding of the platform: keep this table to ASCII
    for a, b in (("–", "-"), ("—", "-"), ("−", "-"), ("…", "..."), ("’", "'"), ("“", '"'), ("”", '"'), ("µ", "u"), ("≈", "about "), ("·", "*"),
                 ("°", " deg"), ("×", "x"), ("é", "e"), ("è", "e"), ("ö", "o"), ("ü", "u"), ("ä", "a"), ("ß", "ss"), ("±", "+/-"), ("≥", ">="),
                 ("≤", "<="), ("→", "->"), ("²", "2"), ("‘", "'")):
        text = text.replace(a, b)
    return text.encode("ascii", "ignore").decode("ascii")


def words_named(words, text, flags):
    return "; ".join(label for label, pattern in words if re.search(pattern, text, flags))


def stimulation_index():
    """NE-020 and following, ST-…: which entry on brain rhythms, popular claims and stimulation names which EEG rhythm, which brain
    region and which method (of file 07 every section but the hearing pathway and the two on other senses). Made from the
    text of the knowledge files, so that a session can find the entries for a rhythm or a region; it states no result of its own."""
    know = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "knowledge")
    rows = []
    for name, wanted in (("07-auditory-neuroscience-crossmodal.md", STIMULATION_SECTIONS_07), ("14-stimulation-other-routes-substances.md", None)):
        route = None
        with open(os.path.join(know, name), encoding="utf-8") as fh:
            for line in fh:
                line = line.rstrip("\n")
                if line.startswith("## "):
                    route = None
                    if wanted is None:
                        route = re.sub(r"^## [A-Z]\. ", "", line).lower()
                    elif line in wanted:
                        route = line[3:].lower()
                    continue
                m = re.match(r"- \*\*([A-Z]{2}-\d{3})\*\* \[([A-Z])\] (.*)$", line)
                if not m or route is None:
                    continue
                text = re.sub(r"`[^`]*`", " ", m.group(3))                           # names of rows and files are not words of the entry
                text = re.sub(r"[A-Z][A-Z0-9']*(?:-[A-Z0-9']+)+", " ", text)          # nor are source keys and entry numbers
                about = re.sub(r"^(Fringe|Esoteric): ", "", m.group(3))
                if len(about) > 100:
                    about = about[:100].rsplit(" ", 1)[0] + " ..."
                rows.append([m.group(1), m.group(2), name[:2], route, plain(about), words_named(RHYTHM_WORDS, text, re.I),
                             words_named(REGION_WORDS, text, re.I), words_named(METHOD_WORDS, text, 0), STIMULATION_INDEX_NOTE])
    write_csv("stimulation_index.csv", ["id", "first_tag", "file", "route", "about", "rhythms_named", "regions_named", "methods_named", "meaning"], rows)


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    erb_bands()
    bark_bands()
    ecma_bands()
    weighting_curves()
    k_weighting_json()
    air_absorption()
    itd_table()
    sphere_near_field()
    dummy_head_summary()
    speaker_drivers_derived()
    cabinets_derived()
    cabinets_estimated()
    tube_model_check()
    tube_loads()
    frequency_dl_model()
    amp_tone_stack_curves()
    amp_preamp_tubes()
    amp_stage_check()
    eeg_band_tempo_rates()
    eeg_band_low_pitches()
    cosmic_octave_tones()
    octave_note_colours()
    molecule_octave_tones()
    stimulation_index()
