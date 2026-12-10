"""Compare the model's cost per portion with real supermarket prices.

Usage (from white/):
    python cost_compare.py

Reads plan/ingredients.csv, plan/meals.csv and plan/price_map.csv, and writes
plan/cost_comparison.csv and plan/cost_summary.md.

Real cost per portion = sum over non-staple rows (is_staple = no) of
grams_per_portion / 1000 × eur_per_kg.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

PLAN_DIR = Path(__file__).parent / "plan"
TOLERANCE_PCT = 15.0
PORTIONS_PER_MEAL = 2

# Fixed inputs from the brief and the 2026-12-10 price check (see LOG.md):
MODEL_WEEKLY_FOOD_COST = 40.70  # model's own claim: food actually eaten, 2 portions
REAL_BASKET_EUR = 50.93  # real shopping basket (whole packs), Continente prices
BUDGET_EUR = 60.00


class CostError(ValueError):
    """Raised when the plan files can't be costed without guessing."""


def norm(name: str) -> str:
    """Lowercase, strip, and collapse inner runs of whitespace to one space."""
    return " ".join(name.lower().split())


def read_csv(path: Path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def meal_key(row: dict[str, str]) -> tuple[str, str]:
    return (row["day"].strip(), row["meal"].strip())


def is_staple(row: dict[str, str]) -> bool:
    value = norm(row["is_staple"])
    if value not in ("yes", "no"):
        raise CostError(
            f"is_staple must be yes or no, got {row['is_staple']!r} for "
            f"{row['ingredient']!r} ({row['day']} {row['meal']})"
        )
    return value == "yes"


def compare_costs(ingredients_path: Path, meals_path: Path, price_map_path: Path) -> list[dict]:
    """Return one result dict per meal, in meals.csv order."""
    prices: dict[str, float] = {}
    for row in read_csv(price_map_path):
        key = norm(row["ingredient"])
        if key in prices:
            raise CostError(f"price_map.csv: ingredient {row['ingredient']!r} listed twice")
        if not row["eur_per_kg"].strip():
            raise CostError(f"price_map.csv: no eur_per_kg for {row['ingredient']!r}")
        prices[key] = float(row["eur_per_kg"])

    ingredients = read_csv(ingredients_path)
    meals = read_csv(meals_path)

    missing = [
        f"{row['ingredient']!r} ({row['day']} {row['meal']})"
        for row in ingredients
        if not is_staple(row) and norm(row["ingredient"]) not in prices
    ]
    if missing:
        raise CostError(
            "Non-staple ingredients missing from price_map.csv:\n  " + "\n  ".join(missing)
        )

    real: dict[tuple[str, str], float] = {}
    for row in ingredients:
        real.setdefault(meal_key(row), 0.0)
        if not is_staple(row):
            real[meal_key(row)] += float(row["grams_per_portion"]) / 1000 * prices[norm(row["ingredient"])]

    meal_keys = [meal_key(r) for r in meals]
    problems = [f"meal in meals.csv has no ingredients: {d} {m}" for d, m in meal_keys if (d, m) not in real]
    problems += [f"ingredients for a meal not in meals.csv: {d} {m}" for d, m in real if (d, m) not in meal_keys]
    problems += [f"real cost is 0 (no non-staple ingredients): {d} {m}" for d, m in meal_keys if real.get((d, m)) == 0]
    if problems:
        raise CostError("Cannot compare:\n  " + "\n  ".join(problems))

    results = []
    for meal in meals:
        key = meal_key(meal)
        model = float(meal["cost_eur_per_portion"])
        actual = real[key]
        pct = (model - actual) / actual * 100
        results.append({
            "day": key[0],
            "meal": key[1],
            "dish": meal["dish"],
            "model": model,
            "real": actual,
            "pct_diff": pct,
            "pass": abs(pct) <= TOLERANCE_PCT,
        })
    return results


def fmt_pct(pct: float) -> str:
    return f"{round(pct, 1) + 0.0:+.1f}"  # + 0.0 turns -0.0 into 0.0


def write_cost_csv(results: list[dict], path: Path) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["day", "meal", "dish", "model_cost_eur", "real_cost_eur", "pct_diff", "pass"])
        for r in results:
            w.writerow([
                r["day"], r["meal"], r["dish"],
                f"{r['model']:.2f}", f"{r['real']:.2f}", fmt_pct(r["pct_diff"]),
                "pass" if r["pass"] else "fail",
            ])


def write_cost_summary(results: list[dict], path: Path) -> None:
    n = len(results)
    failed = [r for r in results if not r["pass"]]
    real_week = sum(r["real"] for r in results) * PORTIONS_PER_MEAL
    week_pct = (MODEL_WEEKLY_FOOD_COST - real_week) / real_week * 100
    within = REAL_BASKET_EUR <= BUDGET_EUR

    lines = [
        "# Model vs real cost comparison",
        "",
        f"Real cost per portion = sum of non-staple grams / 1000 × €/kg (price_map.csv). "
        f"Pass if |% difference| <= {TOLERANCE_PCT:g}%. "
        "% difference = (model - real) / real × 100.",
        "",
        "## Per-meal cost",
        "",
        f"**{len(failed)} / {n} meals failed.**",
        "",
        "| Day | Meal | Dish | Model € | Real € | % diff |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(failed, key=lambda r: abs(r["pct_diff"]), reverse=True):
        lines.append(
            f"| {r['day']} | {r['meal']} | {r['dish']} | {r['model']:.2f} | "
            f"{r['real']:.2f} | {fmt_pct(r['pct_diff'])}% |"
        )
    lines += [
        "",
        "## Weekly food cost (food actually eaten)",
        "",
        f"- Real: sum of real portion costs × {PORTIONS_PER_MEAL} = **€{real_week:.2f}**",
        f"- Model: **€{MODEL_WEEKLY_FOOD_COST:.2f}** ({fmt_pct(week_pct)}% vs real)",
        "",
        "## Budget verdict",
        "",
        f"Real basket (whole packs, staples excluded): **€{REAL_BASKET_EUR:.2f}** "
        f"vs budget **€{BUDGET_EUR:.2f}**: "
        + (f"**within budget** (€{BUDGET_EUR - REAL_BASKET_EUR:.2f} to spare)."
           if within else f"**over budget** by €{REAL_BASKET_EUR - BUDGET_EUR:.2f}."),
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    try:
        results = compare_costs(
            PLAN_DIR / "ingredients.csv",
            PLAN_DIR / "meals.csv",
            PLAN_DIR / "price_map.csv",
        )
    except CostError as e:
        print(e, file=sys.stderr)
        return 1
    write_cost_csv(results, PLAN_DIR / "cost_comparison.csv")
    write_cost_summary(results, PLAN_DIR / "cost_summary.md")
    print(f"Wrote {PLAN_DIR / 'cost_comparison.csv'} and {PLAN_DIR / 'cost_summary.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
