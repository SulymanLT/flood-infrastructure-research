"""Check saved numerical results with Python 3.10+ and the standard library."""
from pathlib import Path
import csv
from math import isclose

ROOT = Path(__file__).resolve().parent


def read(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def water():
    rows = read("lokoja-water/data/monthly_water_accounting.csv")
    monthly = {(int(r["year"]), int(r["month"])): float(r["P_mm"]) - float(r["AETI_mm"]) for r in rows}
    check(len(rows) == len(monthly) == 84, "Missing or duplicate months")
    for months, expected, rank in [(range(1, 13), 258.09, 1), (range(7, 11), 425.36, 4)]:
        totals = {y: sum(monthly[y, m] for m in months) for y in range(2018, 2025)}
        check(round(totals[2022], 2) == expected and sorted(totals, key=totals.get).index(2022)+1 == rank, "Water balance")
        print(f"2022 months {months[0]}–{months[-1]}: {totals[2022]:.2f} mm, rank {rank}/7")


def vegetation():
    rows = read("lokoja-cropland/data/monthly_anomaly_sensitivity.csv")
    values = {(int(r["month"]), int(r["threshold_dB"]), r["group"]): float(r["NPP_anomaly_mean"]) for r in rows}
    check(len(rows) == len(values) == 36, "Monthly comparisons")
    for month in [9, 10]:
        for threshold in [-2, -3, -4]:
            delta = values[month, threshold, "candidate_inundated"] - values[month, threshold, "low_candidate_fraction"]
            if month == 10:
                check(delta < 0, "October NPP contrast")
            if threshold == -3:
                check(round(delta, 2) == {9: -15.23, 10: -15.01}[month], "NPP gap")
                print(f"Month {month}: NPP difference {delta:.2f} g C/m²")


def productivity():
    rows = read("ilorin/data/sensitivity.csv")
    means = {(float(r["crop_fraction_threshold"]), float(r["carbon_fraction"])): float(r["WP_mean"]) for r in rows}
    check(len(means) == 9 and round(means[.6, .45], 3) == 1.893, "Biomass productivity")
    check([round(f(means.values()), 3) for f in (min, max)] == [1.691, 2.141], "Sensitivity range")
    print(f"Ilorin: {means[.6, .45]:.3f} kg/m³ in the central case (nine combinations checked)")


def publications():
    rows = read("publications/Table01_treatment_free_point_performance.csv")
    for h in "123":
        group = {r["MODEL"]: float(r["MAE"]) for r in rows if r["HORIZON"] == h}
        check(group["P2"] < group["persistence"], "Pavement MAE comparison")
        print(f"Horizon {h}: P2 MAE {group['P2']:.5f}, persistence {group['persistence']:.5f}")
    rows = read("publications/model_metrics_pooled_oof.csv")
    for r in rows:
        tn, fp, fn, tp = (int(r[k]) for k in ("tn", "fp", "fn", "tp"))
        check(tn+fp+fn+tp == int(r["n"]), "Sample count")
        check(isclose(2*tp/(2*tp+fp+fn), float(r["f1"]), abs_tol=1e-8), "Railway F1")
    check(len(rows) > 0, "Empty railway table")
    print(f"Railway: checked {len(rows)} confusion matrices")


if __name__ == "__main__":
    water()
    vegetation()
    productivity()
    publications()
