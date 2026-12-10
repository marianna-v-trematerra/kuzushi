# White belt: meal planner

`nutrition.py` computes kcal, protein, carbohydrate and fat for one portion
from the INSA food composition table (`data/insa_tca.xlsx`), given a list of
(Cod, grams). Unknown codes and missing values are reported as errors, never
counted as 0.

```
python nutrition.py 11:150 402:75 550:150 395:10 8:5
```

`compare.py` checks the model's per-meal nutrition (`plan/meals.csv`) against
INSA values computed from `plan/ingredients.csv` + `plan/mapping.csv`, and
writes `plan/comparison.csv` and `plan/comparison_summary.md`:

```
cd white
python compare.py
```

`cost_compare.py` checks the model's cost per portion against real prices
(`plan/price_map.csv`, non-staples only) and writes `plan/cost_comparison.csv`
and `plan/cost_summary.md`:

```
cd white
python cost_compare.py
```

## Run the tests

From the repository root:

```
venv\Scripts\python -m pytest white -v
```

Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de
Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026.
