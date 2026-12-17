#!/usr/bin/env python3
"""Rebuild the pointwise continuum-interval comparison from saved S1 and S6."""
import csv
from collections import Counter
from decimal import Decimal, localcontext
from pathlib import Path


TABLES = Path(__file__).resolve().parent
S1 = "Table_S1_run_inventory.csv"
S6 = "Table_S6_added_gap_build_comparison.csv"
OUTPUT = "bound_check_46_points.csv"
DIRECTION = {"parallel": "along", "perpendicular": "across",
             "Kyy": "along", "Kxx": "across"}


def records(filename):
    with (TABLES / filename).open(newline="", encoding="utf-8") as stream:
        yield from enumerate(csv.DictReader(stream), 1)


def compare(record, table, record_number, cohort, direction, k):
    h = Decimal(record["h_nm"])
    d = Decimal(record["d_nm"])
    gap, deep = h.scaleb(-9), (h + d).scaleb(-9)
    lower, deep_plate = gap**3 / 12, deep**3 / 12
    if direction == "along":
        upper = (lower + deep_plate) / 2
    else:
        upper = 2 * lower * deep_plate / (lower + deep_plate)
    return {
        "run_id": record.get("run_id", record.get("case")),
        "cohort": cohort, "direction": direction,
        "h_nm": h, "d_nm": d, "dx_nm": record["dx_nm"],
        "K_openlb_m3": k,
        "lower_h_cubed_over_12_m3": f"{lower:.16e}",
        "upper_local_cubic_law_m3": f"{upper:.16e}",
        "inside_interval": str(lower <= k <= upper).lower(),
        "source_table": table, "source_data_record": record_number,
    }


def main():
    with localcontext() as context:
        context.prec = 40
        points = [
            compare(row, S1, number, row["group"], DIRECTION[row["direction"]],
                    Decimal(row["K_m3"]))
            for number, row in records(S1) if row["group"] in {"main", "refinement"}
        ]
        points.extend(
            compare(row, S6, number, "added_gap", DIRECTION[row["component"]],
                    Decimal(row["K_LB_m3"]))
            for number, row in records(S6)
            if Decimal(row["h_nm"]) == 100 and Decimal(row["d_nm"]) == 100
            and Decimal(row["dx_nm"]) == 5
        )
    expected = {"main": 36, "refinement": 8, "added_gap": 2}
    if Counter(point["cohort"] for point in points) != expected:
        raise ValueError("Unexpected S1/S6 cohort sizes")
    if len({point["run_id"] for point in points}) != 46:
        raise ValueError("Expected 46 distinct run identifiers")
    with (TABLES / OUTPUT).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(points[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(points)
    inside = sum(point["inside_interval"] == "true" for point in points)
    print(f"{inside}/{len(points)} saved values within the corresponding continuum intervals")


if __name__ == "__main__":
    main()
