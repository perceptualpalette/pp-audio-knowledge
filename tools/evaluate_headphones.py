#!/usr/bin/env python3
"""Own evaluation behind SP-075: how much the frequency responses of headphones differ from model to model.

    python3 tools/evaluate_headphones.py <clone of AutoEq>/measurements [output folder, default: data] [--without SOURCE ...]

--without leaves the curves of a measurement source out (name as in the tables), for example where its terms do not allow reuse.

Needs numpy. It is not run by the automatic checks, because the measurements are NOT part of this repository. They are the
files measurements/<source>/data/<form>[/<rig>]/<model>.csv of the project AutoEq (github.com/jaakkopasanen/AutoEq; the commit
that was evaluated is named in SOURCES.md): one raw response per file with the columns `frequency` (Hz) and `raw` (dB), as
published by the measurement sources named in the folder names. The level of such a curve is arbitrary and its shape contains
the ear simulator or coupler, so every figure here is a level DIFFERENCE inside one curve:

    bass       mean level 40-150 Hz   minus the mids (mean level 300-1000 Hz)
    upper_mid  mean level 2-5 kHz     minus the mids   (contains the resonance of the ear simulator, so it depends on the rig)
    treble     mean level 5-10 kHz    minus the mids   (same remark; nothing above 10 kHz, where couplers are least reliable)

Means are taken over the logarithmic frequency axis (the curve is integrated exactly between its points). A "group" is one
source, one rig and one form (`over-ear`, which in this collection includes on-ear models, `in-ear`, `earbud`). Curves of
different groups are never compared directly: across groups each figure is first referred to the median of its own group. A
curve that one source files under two model names is counted once in the statistics of its group. The unit is the curve, not the
model: many file names carry a variant in brackets (noise cancelling on or off, nozzle, pads, sample); one scope below repeats the
pooled figures with one value per model name (file name without its brackets, variants averaged).

Writes  headphone_spread.csv   column `scope` says what a row is:
            curves read                                           number of curves per group (all groups)
            group, level re mids                                  percentiles over the models of one group (groups from 15 models on)
            maker in group, distance from the group median        the same for five makers (from 5 models on)
            all groups pooled, distance from the group median     spread between curves per form, all makers and per maker
            all groups pooled, one value per model name, ...      the same with the variants of one model name averaged
            two curves of one group, absolute difference          how far two curves of the same group differ (all pairs)
            same model in two groups, absolute difference ...     how far two sources disagree on one model
            share of curves within the limit ...                  percent of the curves of a form whose distance from the group median
                                                                  stays inside +-4 dB (in-ear: +-3.5 dB), per band and in all three
                                                                  bands at once (column share_pct)
            curves whose file name carries a variant in brackets  their number and share of all curves read (column share_pct)
        headphone_models.csv   one row per measurement of the five makers: the three figures and their distance from the group median
"""
import collections
import csv
import hashlib
import math
import os
import re
import sys

import numpy as np

BANDS = collections.OrderedDict([("bass", (40.0, 150.0)), ("upper_mid", (2000.0, 5000.0)), ("treble", (5000.0, 10000.0))])
MIDS = (300.0, 1000.0)
MAKERS = collections.OrderedDict([("shure", "Shure"), ("beyerdynamic", "beyerdynamic"), ("sony", "Sony"), ("akg", "AKG"),
                                  ("audio-technica", "Audio-Technica")])   # first word of the model name -> name in the tables
SOURCE_NAMES = {"rtings": "Rtings"}   # the collection keeps one source in two folders that differ only in letter case; no model is in both
MIN_GROUP = 15                        # groups with fewer models are not reported on their own and are left out of pooled figures
MIN_MAKER = 5                         # a maker is reported from this many measurements on
SCOPE_COUNT = "curves read"
SCOPE_GROUP = "group, level re mids"
SCOPE_MAKER = "maker in group, distance from the group median"
SCOPE_POOLED = "all groups pooled, distance from the group median"
SCOPE_NAMES = "all groups pooled, one value per model name, distance from the group median"
SCOPE_WITHIN = "two curves of one group, absolute difference"
SCOPE_PAIRS = "same model in two groups, absolute difference of the distances"
SCOPE_SHARE = "share of curves within the limit of the group median"
SCOPE_VARIANTS = "curves whose file name carries a variant in brackets"
SHARE_LIMIT_DB = {"over-ear": 4.0, "in-ear": 3.5}    # the limits named in SP-075


def band_mean(freq, level, lo, hi):
    """Mean level between lo and hi over the logarithmic frequency axis. The curve is taken as straight lines between its points
    (on log f) and integrated exactly, with the two band edges interpolated."""
    x, x_lo, x_hi = np.log(freq), math.log(lo), math.log(hi)
    inside = (x > x_lo) & (x < x_hi)
    xs = np.concatenate(([x_lo], x[inside], [x_hi]))
    ys = np.concatenate(([np.interp(x_lo, x, level)], level[inside], [np.interp(x_hi, x, level)]))
    return float(np.sum((ys[1:] + ys[:-1]) * np.diff(xs)) / 2.0 / (x_hi - x_lo))


def read_curve(path):
    freq, level = [], []
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            freq.append(float(row["frequency"]))
            level.append(float(row["raw"]))
    return np.array(freq), np.array(level)


def percentiles(values):
    return [round(float(np.percentile(np.asarray(values, dtype=float), p)), 2) for p in (10, 25, 50, 75, 90)]


def model_name(file_name):
    """File name without the variants in brackets at its end: 'X (ANC on) (sample 2)' -> 'X'."""
    name = file_name
    while True:
        shorter = re.sub(r"\s*\([^()]*\)\s*$", "", name)
        if shorter == name or not shorter:
            return name
        name = shorter


def read_collection(root, without=()):
    """One record per curve that covers 40 Hz to 10 kHz: where it comes from and its three level differences."""
    records = []
    for dirpath, _, files in sorted(os.walk(root)):
        parts = os.path.relpath(dirpath, root).split(os.sep)
        if len(parts) < 3 or parts[1] != "data":
            continue
        source, form, rig = SOURCE_NAMES.get(parts[0], parts[0]), parts[2], (parts[3] if len(parts) > 3 else "")
        if source in without:
            continue
        for name in sorted(files):
            if not name.endswith(".csv"):
                continue
            freq, level = read_curve(os.path.join(dirpath, name))
            if freq[0] > 40.0 or freq[-1] < 10000.0 or not np.all(np.isfinite(level)):
                continue
            model = name[:-4]
            mids = band_mean(freq, level, *MIDS)
            record = {"source": source, "form": form, "rig": rig, "model": model, "maker": MAKERS.get(model.split(" ")[0].lower()),
                      "curve": hashlib.sha1(level.tobytes()).hexdigest()}
            for name_of_band, (lo, hi) in BANDS.items():
                record[name_of_band] = band_mean(freq, level, lo, hi) - mids
            records.append(record)
    return records


def main():
    args = sys.argv[1:]
    without = []
    while "--without" in args:
        i = args.index("--without")
        without.append(args[i + 1])
        del args[i:i + 2]
    root = args[0]
    out = args[1] if len(args) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
    records = read_collection(root, tuple(without))

    everything = collections.defaultdict(list)             # group -> all its curves
    for r in records:
        everything[(r["source"], r["rig"], r["form"])].append(r)
    groups = {}                                            # group -> its curves, each distinct curve once
    for key, members in everything.items():
        seen = set()
        groups[key] = [m for m in members if not (m["curve"] in seen or seen.add(m["curve"]))]
        for band in BANDS:                                 # distance of every curve from the median of its group
            median = float(np.median([m[band] for m in groups[key]]))
            for m in members:
                m[band + "_vs_group"] = m[band] - median
    large = [m for members in groups.values() if len(members) >= MIN_GROUP for m in members]
    forms = sorted({m["form"] for m in large})

    spread = []
    for (source, rig, form), members in sorted(everything.items()):
        spread.append([SCOPE_COUNT, form, source, rig, "all", "", len(members), "", "", "", "", "", ""])
    with_variant = sum(1 for r in records if model_name(r["model"]) != r["model"])
    spread.append([SCOPE_VARIANTS, "all", "all", "", "all", "", with_variant, "", "", "", "", "", round(100.0 * with_variant / len(records), 1)])
    for (source, rig, form), members in sorted(groups.items()):
        if len(members) < MIN_GROUP:
            continue
        for band in BANDS:
            spread.append([SCOPE_GROUP, form, source, rig, "all", band, len(members)] + percentiles([m[band] for m in members]) + [""])
        for maker in MAKERS.values():
            own = [m for m in members if m["maker"] == maker]
            if len(own) >= MIN_MAKER:
                for band in BANDS:
                    spread.append([SCOPE_MAKER, form, source, rig, maker, band, len(own)] + percentiles([m[band + "_vs_group"] for m in own]) + [""])
    for form in forms:
        for band in BANDS:
            pooled = [m[band + "_vs_group"] for m in large if m["form"] == form]
            spread.append([SCOPE_POOLED, form, "all", "", "all", band, len(pooled)] + percentiles(pooled) + [""])
        for maker in MAKERS.values():
            for band in BANDS:
                own = [m[band + "_vs_group"] for m in large if m["form"] == form and m["maker"] == maker]
                if len(own) >= MIN_MAKER:
                    spread.append([SCOPE_POOLED, form, "all", "", maker, band, len(own)] + percentiles(own) + [""])
    for form in forms:                                     # one value per model name: variants of a name averaged inside each group
        pooled = {band: [] for band in BANDS}
        for (_, _, form_of_group), members in sorted(groups.items()):
            if form_of_group != form or len(members) < MIN_GROUP:
                continue
            by_name = collections.defaultdict(list)
            for m in members:
                by_name[model_name(m["model"]).lower()].append(m)
            for band in BANDS:
                values = [float(np.mean([m[band] for m in variants])) for variants in by_name.values()]
                median = float(np.median(values))
                pooled[band] += [v - median for v in values]
        for band in BANDS:
            spread.append([SCOPE_NAMES, form, "all", "", "all", band, len(pooled[band])] + percentiles(pooled[band]) + [""])
    for form in forms:                                     # two curves of the same group: all pairs
        for band in BANDS:
            differences = []
            for (_, _, form_of_group), members in sorted(groups.items()):
                if form_of_group != form or len(members) < MIN_GROUP:
                    continue
                values = np.array([m[band] for m in members])
                i, j = np.triu_indices(len(values), 1)
                differences.append(np.abs(values[i] - values[j]))
            differences = np.concatenate(differences)
            spread.append([SCOPE_WITHIN, form, "all", "", "all", band, len(differences)] + percentiles(differences) + [""])
    by_model = collections.defaultdict(dict)               # (form, model name) -> one curve per group that has the model
    for m in large:
        by_model[(m["form"], m["model"].lower())].setdefault((m["source"], m["rig"]), m)
    for form in forms:
        for band in BANDS:
            differences = []
            for (form_of_model, _), per_group in by_model.items():
                if form_of_model != form:
                    continue
                curves = list(per_group.values())
                for i in range(len(curves)):
                    for j in range(i + 1, len(curves)):
                        differences.append(abs(curves[i][band + "_vs_group"] - curves[j][band + "_vs_group"]))
            if len(differences) >= MIN_GROUP:
                spread.append([SCOPE_PAIRS, form, "all", "", "all", band, len(differences)] + percentiles(differences) + [""])
    for form, limit in SHARE_LIMIT_DB.items():             # how many curves stay inside the limit named in SP-075
        curves = [m for m in large if m["form"] == form]
        if not curves:
            continue
        inside = {band: [abs(m[band + "_vs_group"]) <= limit for m in curves] for band in BANDS}
        for band in BANDS:
            spread.append([SCOPE_SHARE, form, "all", "", "all", band, len(curves), "", "", "", "", "", round(100.0 * sum(inside[band]) / len(curves), 1)])
        all_three = [all(inside[band][k] for band in BANDS) for k in range(len(curves))]
        spread.append([SCOPE_SHARE, form, "all", "", "all", "all three", len(curves), "", "", "", "", "", round(100.0 * sum(all_three) / len(curves), 1)])

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "headphone_spread.csv"), "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["scope", "form", "source", "rig", "maker", "band", "n", "p10_db", "p25_db", "median_db", "p75_db", "p90_db", "share_pct"])
        writer.writerows(spread)
    with open(os.path.join(out, "headphone_models.csv"), "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["maker", "model", "form", "source", "rig", "group_size", "bass_db", "upper_mid_db", "treble_db",
                         "bass_vs_group_db", "upper_mid_vs_group_db", "treble_vs_group_db"])
        for m in sorted((m for m in records if m["maker"]), key=lambda m: (m["maker"].lower(), m["model"].lower(), m["source"].lower(), m["rig"])):
            size = len(groups[(m["source"], m["rig"], m["form"])])
            writer.writerow([m["maker"], m["model"], m["form"], m["source"], m["rig"], size] + [round(m[band], 2) for band in BANDS]
                            + [round(m[band + "_vs_group"], 2) if size >= MIN_GROUP else "" for band in BANDS])

    print(f"curves read: {len(records)} from {len({r['source'] for r in records})} sources in {len(groups)} groups; "
          f"{sum(1 for g in groups.values() if len(g) >= MIN_GROUP)} groups with at least {MIN_GROUP} curves; "
          f"{len(records) - sum(len(g) for g in groups.values())} curves filed twice under two names")
    print("per form:", dict(collections.Counter(r["form"] for r in records)))
    print("measurements per maker:", {maker: sum(1 for r in records if r["maker"] == maker) for maker in MAKERS.values()},
          "distinct model names:", {maker: len({r["model"].lower() for r in records if r["maker"] == maker}) for maker in MAKERS.values()})
    if without:
        print("left out:", ", ".join(without))
    print(f"file names with a variant in brackets: {with_variant} of {len(records)} ({100.0 * with_variant / len(records):.1f} %)")
    for row in spread:
        if row[0] in (SCOPE_POOLED, SCOPE_NAMES, SCOPE_WITHIN, SCOPE_PAIRS) and row[4] == "all":
            print(f"  {row[0][:44]:44s} | {row[1]:8s} | {row[5]:9s} | n {row[6]:7d} | p10 p25 median p75 p90: {row[7:12]}")
        if row[0] == SCOPE_SHARE:
            print(f"  share inside +-{SHARE_LIMIT_DB[row[1]]} dB | {row[1]:8s} | {row[5]:9s} | n {row[6]:7d} | {row[12]} %")


if __name__ == "__main__":
    main()
