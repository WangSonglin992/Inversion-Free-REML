"""Prepare the ssGBLUP phenotype for one CAU benchmark data set."""

import argparse
import csv
from pathlib import Path


MODELS = {
    "CAU001": ("CG_HYSS", ("AGE", "BF")),
    "CAU002": ("CG_HYSS", ("AGE", "BF")),
    "CAU003": ("CG_HYSS", ("AGE", "BF")),
    "CAU004": ("CG_YS", ("AGE", "BF")),
    "CAU005": ("CG_YS", ("TNB", "NBA", "LBW")),
    "CAU006": ("CG_YS", ("AGE", "BF", "TNB", "NBA", "LBW")),
    "CAU007": ("CG_HYS", ("AGE", "BF")),
}


def prepare(directory: Path) -> dict[str, int]:
    group, traits = MODELS[directory.name]
    counts = dict.fromkeys(traits, 0)
    output = directory / "phenotype.ssgblup.csv"
    temporary = output.with_suffix(".csv.tmp")
    seen = set()
    try:
        with (
            (directory / "phenotype.csv").open(encoding="utf-8-sig", newline="") as phenotype,
            (directory / "groups.csv").open(encoding="utf-8-sig", newline="") as groups,
            (directory / "eligibility.csv").open(encoding="utf-8-sig", newline="") as eligibility,
            temporary.open("w", encoding="utf-8", newline="") as target,
        ):
            rows = csv.DictReader(phenotype)
            columns = rows.fieldnames
            if not columns or columns[0] != "id" or group in columns:
                raise ValueError("Expected original phenotype columns with id first")
            writer = csv.DictWriter(target, [*columns, group], lineterminator="\n")
            writer.writeheader()
            joined = zip(rows, csv.DictReader(groups), csv.DictReader(eligibility), strict=True)
            for position, (row, derived, mask) in enumerate(joined, start=1):
                key = (row["record_id"], row["id"])
                if (
                    not key[0] or key[0] in seen
                    or key != (derived["record_id"], derived["id"])
                    or key != (mask["record_id"], mask["id"])
                    or position != int(mask["source_row_1based"])
                ):
                    raise ValueError(f"Record alignment failed at data row {position}")
                seen.add(key[0])
                row[group] = derived[group]
                for trait in traits:
                    flag = mask[f"eligible_{trait}"]
                    if flag == "0":
                        row[trait] = "NA"
                    elif flag == "1" and row[trait] not in {"", "NA"}:
                        counts[trait] += 1
                    else:
                        raise ValueError(f"Invalid {trait} response or eligibility at data row {position}")
                writer.writerow(row)
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="CAU001 through CAU007 input directory")
    directory = parser.parse_args().directory
    if directory.name not in MODELS:
        parser.error("directory name must be CAU001 through CAU007")
    counts = prepare(directory)
    print(f"{directory.name} " + ", ".join(f"{trait}={count}" for trait, count in counts.items()))


if __name__ == "__main__":
    main()
