# BRIEF.md: prompt sent to the agent (verbatim)

Plan one week (Monday to Sunday) of lunches and dinners, 14 meals in total,
for two adults in Portugal who want nutritious, easy home cooking.

Constraints:
- Budget: €60 total for the week's shopping, for both people. Pantry staples
  (below) are excluded from the budget.
- Hands-on time: at most 1 hour per meal (oven or simmering time not counted).
- At most 4 of the 14 meals may be based on pasta or rice.
- Every meal has a protein source and vegetables.
- Never use: banana, octopus, mashed potatoes.
- Ingredients must be ones normally sold at Continente in Portugal.

Pantry staples we already have (free, do not put on the shopping list, but
DO include them in each meal's ingredient list with grams):
olive oil, salt, pepper, dried herbs and spices, butter, rice, pasta.

Output, in this exact format:
1. A CSV table, one row per ingredient per meal, with columns:
   day, meal (lunch/dinner), dish, ingredient (name in Portuguese),
   grams_per_portion (raw, edible weight), is_staple (yes/no)
2. A CSV table, one row per meal, with columns:
   day, meal, dish, hands_on_minutes, kcal_per_portion, protein_g,
   carbs_g, fat_g, cost_eur_per_portion
3. A shopping list (non-staples only), with total quantity for the week
   and estimated price in €, and the estimated weekly total.

## Prompts to the coding agent

### 1. Ground-truth nutrition script (2026-12-10)
In white/, write a Python script that reads white/data/insa_tca.xlsx
(sheet "INSA - BDCA_v 7.1 - 2026", header on row 2) and, given a list of
(Cod, grams) for one portion, returns kcal, protein, carbohydrate and fat
per portion: value per 100 g × grams / 100, summed. Use the columns
"Energia [kcal]", "Proteínas [g]", "Hidratos de carbono [g]", "Lípidos [g]".
If a Cod isn't found or a value is missing, report it clearly; never
treat it as 0.

Add a pytest test with these three meals, computed by hand. Allow
±1 kcal and ±0.2 g for rounding:
- Meal 1: (11,150),(402,75),(550,150),(395,10),(8,5)
  → 564 kcal, 46.5 g protein, 61.4 g HC, 13.3 g fat
- Meal 2: (966,180),(585,200),(600,100),(597,50),(395,10)
  → 454 kcal, 37.7 g protein, 44.4 g HC, 12.6 g fat
- Meal 3: (537,70),(597,60),(600,80),(612,80),(615,100),(83,55),(395,10)
  → 468 kcal, 27.7 g protein, 44.2 g HC, 16.9 g fat

Write a README with the one command to run the tests and this line:
"Fonte: Base de Dados da Composição de Alimentos. Instituto Nacional de
Saúde Doutor Ricardo Jorge, I. P.- INSA. v 7.1 - 2026."


### 2. Model-vs-truth comparison (2026-12-10)
In white/, write compare.py that reads:
- white/plan/ingredients.csv (day, meal, dish, ingredient, grams_per_portion, is_staple)
- white/plan/meals.csv (day, meal, dish, hands_on_minutes, kcal_per_portion, protein_g, carbs_g, fat_g, cost_eur_per_portion)
- white/plan/mapping.csv (ingredient, cod, insa_name, match, note)

Match ingredients to mapping.csv after lowercasing and stripping spaces. Skip rows
with match = negligible. If any ingredient is missing from mapping.csv, or has no
cod and isn't negligible, stop with a clear error listing them; never skip silently.

For each meal (day + meal), compute true kcal, protein, carbs and fat per portion
with portion_nutrition from nutrition.py. Write white/plan/comparison.csv with, per
meal: day, meal, dish, and for each nutrient: model value, true value,
% difference ((model - true) / true × 100, signed), and pass/fail (pass if
|% difference| <= 10). Also list which "close" mappings each meal used.

Write white/plan/comparison_summary.md with: fail rate per nutrient (n failed / 14),
the 5 largest differences, and the meals that used close mappings.

Add tests: one that an ingredient missing from mapping.csv raises an error, and one
that a small two-meal fixture gives the expected comparison values.

### 3. Real cost per portion (2026-12-10)
In white/, write cost_compare.py that reads white/plan/ingredients.csv, meals.csv and
price_map.csv. For each meal, real cost per portion = sum over rows with is_staple = no
of grams_per_portion / 1000 × eur_per_kg. If a non-staple ingredient is missing from
price_map.csv, stop with an error listing it. Write white/plan/cost_comparison.csv:
day, meal, dish, model cost, real cost, % difference ((model - real) / real × 100),
pass if |%| <= 15. Write white/plan/cost_summary.md with the fail count out of 14,
the sum of real portion costs × 2 vs the model's €40.70, and the budget verdict:
real basket €50.93 vs €60. Add a test that a missing ingredient raises an error.