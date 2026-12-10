"""Compare the model's per-portion nutrition claims with INSA ground truth.

Usage (from white/):
    python compare.py

Reads plan/ingredients.csv, plan/meals.csv and plan/mapping.csv, and writes
plan/comparison.csv and plan/comparison_summary.md.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from nutrition import portion_nutrition

PLAN_DIR = Path(__file__).parent / "plan"
TOLERANCE_PCT = 10.0

# Key in portion_nutrition's result == column name in meals.csv, except kcal.
NUTRIENTS = {
    "kcal": "kcal_per_portion",
    "protein_g": "protein_g",
    "carbs_g": "carbs_g",
    "fat_g": "fat_g",
}


class ComparisonError(ValueError):
    """Raised when the plan files can't be compared without guessing."""


def norm(name: str) -> str:
    """Lowercase, strip, and collapse inner runs of whitespace to one space."""
    return " ".join(name.lower().split())


def read_csv(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_mapping(path: Path) -> dict[str, dict[str, str]]:
    mapping = {}
    for row in read_csv(path):
        key = norm(row["ingredient"])
        if key in mapping:
            raise ComparisonError(f"mapping.csv: ingredient {row['ingredient']!r} listed twice")
        mapping[key] = row
    return mapping


def meal_key(row: dict[str, str]) -> tuple[str, str]:
    return (row["day"].strip(), row["meal"].strip())


def compare(ingredients_path: Path, meals_path: Path, mapping_path: Path) -> list[dict]:
    """Return one result dict per meal, in meals.csv order."""
    mapping = load_mapping(mapping_path)
    ingredients = read_csv(ingredients_path)
    meals = read_csv(meals_path)

    # 1. Every ingredient must be mapped to a cod, or be explicitly negligible.
    unmapped, no_cod = [], []
    for row in ingredients:
        m = mapping.get(norm(row["ingredient"]))
        where = f"{row['ingredient']!r} ({row['day']} {row['meal']})"
        if m is None:
            unmapped.append(where)
        elif norm(m["match"]) != "negligible" and not m["cod"].strip():
            no_cod.append(where)
    if unmapped or no_cod:
        lines = [f"missing from mapping.csv: {w}" for w in unmapped]
        lines += [f"no cod in mapping.csv and not negligible: {w}" for w in no_cod]
        raise ComparisonError("Cannot compare:\n  " + "\n  ".join(lines))

    # 2. Group ingredients by meal; meals.csv and ingredients.csv must agree.
    items: dict[tuple[str, str], list[tuple[int, float]]] = {}
    close: dict[tuple[str, str], list[str]] = {}
    for row in ingredients:
        key = meal_key(row)
        m = mapping[norm(row["ingredient"])]
        items.setdefault(key, [])
        close.setdefault(key, [])
        if norm(m["match"]) == "negligible":
            continue
        items[key].append((int(m["cod"]), float(row["grams_per_portion"])))
        if norm(m["match"]) == "close":
            label = f"{norm(row['ingredient'])} -> {m['insa_name']}"
            if label not in close[key]:
                close[key].append(label)

    meal_keys = [meal_key(r) for r in meals]
    no_ingredients = [k for k in meal_keys if not items.get(k)]
    no_meal_row = [k for k in items if k not in meal_keys]
    if no_ingredients or no_meal_row:
        lines = [f"meal in meals.csv has no ingredients: {d} {m}" for d, m in no_ingredients]
        lines += [f"ingredients for a meal not in meals.csv: {d} {m}" for d, m in no_meal_row]
        raise ComparisonError("Cannot compare:\n  " + "\n  ".join(lines))

    # 3. Compare model vs truth.
    results = []
    for meal in meals:
        key = meal_key(meal)
        true = portion_nutrition(items[key])
        result = {"day": key[0], "meal": key[1], "dish": meal["dish"], "close_mappings": close[key]}
        for nutrient, col in NUTRIENTS.items():
            model = float(meal[col])
            truth = true[nutrient]
            if truth == 0:
                raise ComparisonError(
                    f"{key[0]} {key[1]}: true {nutrient} is 0, % difference is undefined"
                )
            pct = (model - truth) / truth * 100
            result[nutrient] = {
                "model": model,
                "true": truth,
                "pct_diff": pct,
                "pass": abs(pct) <= TOLERANCE_PCT,
            }
        results.append(result)
    return results


def write_comparison_csv(results: list[dict], path: Path) -> None:
    header = ["day", "meal", "dish"]
    for n in NUTRIENTS:
        header += [f"{n}_model", f"{n}_true", f"{n}_pct_diff", f"{n}_pass"]
    header.append("close_mappings")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in results:
            row = [r["day"], r["meal"], r["dish"]]
            for n in NUTRIENTS:
                v = r[n]
                row += [
                    f"{v['model']:g}",
                    f"{v['true']:.1f}",
                    f"{round(v['pct_diff'], 1) + 0.0:+.1f}",
                    "pass" if v["pass"] else "fail",
                ]
            row.append("; ".join(r["close_mappings"]))
            w.writerow(row)


def write_summary_md(results: list[dict], path: Path) -> None:
    n = len(results)
    lines = [
        "# Model vs INSA comparison",
        "",
        f"Pass if |% difference| <= {TOLERANCE_PCT:g}%. "
        "% difference = (model - true) / true × 100.",
        "",
        "## Fail rate per nutrient",
        "",
        "| Nutrient | Failed | Fail rate |",
        "|---|---|---|",
    ]
    for nutrient in NUTRIENTS:
        failed = sum(not r[nutrient]["pass"] for r in results)
        lines.append(f"| {nutrient} | {failed} / {n} | {failed / n:.0%} |")

    diffs = [(r, nutrient) for r in results for nutrient in NUTRIENTS]
    diffs.sort(key=lambda x: abs(x[0][x[1]]["pct_diff"]), reverse=True)
    lines += [
        "",
        "## 5 largest differences",
        "",
        "| Day | Meal | Dish | Nutrient | Model | True | % diff |",
        "|---|---|---|---|---|---|---|",
    ]
    for r, nutrient in diffs[:5]:
        v = r[nutrient]
        lines.append(
            f"| {r['day']} | {r['meal']} | {r['dish']} | {nutrient} | "
            f"{v['model']:g} | {v['true']:.1f} | {round(v['pct_diff'], 1) + 0.0:+.1f}% |"
        )

    lines += ["", "## Meals that used close mappings", ""]
    with_close = [r for r in results if r["close_mappings"]]
    if not with_close:
        lines.append("None.")
    for r in with_close:
        lines.append(f"- **{r['day']} {r['meal']}** ({r['dish']}): {'; '.join(r['close_mappings'])}")

    lines += [
        "",
        "Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de "
        "Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    try:
        results = compare(
            PLAN_DIR / "ingredients.csv",
            PLAN_DIR / "meals.csv",
            PLAN_DIR / "mapping.csv",
        )
    except ComparisonError as e:
        print(e, file=sys.stderr)
        return 1
    write_comparison_csv(results, PLAN_DIR / "comparison.csv")
    write_summary_md(results, PLAN_DIR / "comparison_summary.md")
    print(f"Wrote {PLAN_DIR / 'comparison.csv'} and {PLAN_DIR / 'comparison_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
