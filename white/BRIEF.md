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