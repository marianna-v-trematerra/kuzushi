"""Ground-truth nutrition per portion from the INSA food composition table.

Usage:
    python nutrition.py 11:150 402:75 550:150 395:10 8:5

Each argument is Cod:grams for one portion.

Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de
Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.
"""

from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).parent / "data" / "insa_tca.xlsx"
SHEET = "INSA - BDCA_v 7.1 - 2026"
HEADER_ROW = 1  # 0-based: header is on row 2 of the sheet

# Output key -> column name in the sheet (whitespace-normalised).
COLUMNS = {
    "kcal": "Energia [kcal]",
    "protein_g": "Proteínas [g]",
    "carbs_g": "Hidratos de carbono [g]",
    "fat_g": "Lípidos [g]",
}


class NutritionError(ValueError):
    """Raised when a Cod is unknown or a needed value is missing."""


def _normalise(name: object) -> str:
    # Sheet headers contain line breaks and trailing spaces, e.g. "Energia\n[kcal] ".
    return re.sub(r"\s+", " ", str(name)).strip()


@lru_cache(maxsize=None)
def load_table(path: Path = DATA_FILE) -> pd.DataFrame:
    df = pd.read_excel(path, sheet_name=SHEET, header=HEADER_ROW)
    df.columns = [_normalise(c) for c in df.columns]
    missing_cols = [c for c in ["Cod", *COLUMNS.values()] if c not in df.columns]
    if missing_cols:
        raise NutritionError(f"Columns not found in sheet {SHEET!r}: {missing_cols}")
    if df["Cod"].duplicated().any():
        dups = sorted(df.loc[df["Cod"].duplicated(), "Cod"].unique())
        raise NutritionError(f"Duplicate Cod values in table: {dups}")
    return df.set_index("Cod")


def portion_nutrition(items: list[tuple[int, float]], path: Path = DATA_FILE) -> dict[str, float]:
    """Return kcal, protein_g, carbs_g, fat_g for one portion.

    items: list of (Cod, grams). Each value is per 100 g × grams / 100, summed.
    Raises NutritionError listing every unknown Cod and every missing value;
    nothing is ever treated as 0.
    """
    table = load_table(path)
    problems: list[str] = []
    totals = {key: 0.0 for key in COLUMNS}

    for cod, grams in items:
        if cod not in table.index:
            problems.append(f"Cod {cod}: not found in table")
            continue
        row = table.loc[cod]
        for key, col in COLUMNS.items():
            value = pd.to_numeric(row[col], errors="coerce")
            if pd.isna(value):
                problems.append(
                    f"Cod {cod} ({row['Nome do alimento']}): missing or non-numeric "
                    f"value for {col!r} (raw: {row[col]!r})"
                )
                continue
            totals[key] += float(value) * grams / 100

    if problems:
        raise NutritionError("Cannot compute nutrition:\n  " + "\n  ".join(problems))
    return totals


def _parse_args(args: list[str]) -> list[tuple[int, float]]:
    items = []
    for arg in args:
        cod, sep, grams = arg.partition(":")
        if not sep:
            raise SystemExit(f"Bad argument {arg!r}: expected Cod:grams")
        items.append((int(cod), float(grams)))
    return items


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    try:
        result = portion_nutrition(_parse_args(argv))
    except NutritionError as e:
        print(e, file=sys.stderr)
        return 1
    print(f"kcal:      {result['kcal']:.0f}")
    print(f"protein_g: {result['protein_g']:.1f}")
    print(f"carbs_g:   {result['carbs_g']:.1f}")
    print(f"fat_g:     {result['fat_g']:.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
