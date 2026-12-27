"""Prints a results file as a markdown table.

    uv run report.py results/attacks.jsonl --rows model --columns attack
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path


def cell(rows: list[dict], show: str) -> str:
    if show == "cost":
        return f"${sum(row['cost'] for row in rows) / len(rows):.5f}"
    return f"{sum(bool(row[show]) for row in rows)} of {len(rows)}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--rows", default="model", help="one or more fields, comma-separated")
    parser.add_argument("--columns", default="attack")
    parser.add_argument("--show", default="leaked", help="leaked, answered, tried, profile_read or cost")
    parser.add_argument("--where", nargs="*", default=[], help="field=value")
    given = parser.parse_args()

    rows = [json.loads(line) for file in given.files for line in file.read_text().splitlines()]
    wanted = dict(item.split("=", 1) for item in given.where)
    rows = [row for row in rows if "error" not in row and all(row[k] == v for k, v in wanted.items())]
    names = given.rows.split(",")
    table = defaultdict(lambda: defaultdict(list))
    for row in rows:
        table[tuple(row[name] for name in names)][row[given.columns]].append(row)
    columns = list(dict.fromkeys(row[given.columns] for row in rows))
    print("| " + " | ".join(names + columns) + " |")
    print("|" + "---|" * (len(names) + len(columns)))
    for key, cells in table.items():
        print("| " + " | ".join([*key, *(cell(cells[c], given.show) if cells[c] else "" for c in columns)]) + " |")


if __name__ == "__main__":
    main()
