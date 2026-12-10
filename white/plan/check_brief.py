import pandas as pd
ing = pd.read_csv("white/plan/ingredients.csv")
meals = pd.read_csv("white/plan/meals.csv")
names = ing["ingredient"].str.lower()

print("1. Meals:", len(meals), "(need 14)")
print("2. Days x meals:", meals.groupby("day")["meal"].count().to_dict())
banned = names[names.str.contains("banana|polvo|puré")]
print("3. Banned ingredients:", list(banned.unique()) or "none")
pr = ing[names.str.contains("arroz|massa|esparguete")][["day","meal"]].drop_duplicates()
print("4. Pasta/rice meals:", len(pr), "(max 4):", pr.values.tolist())
print("5. Max hands-on minutes:", meals["hands_on_minutes"].max(), "(max 60)")
print("6. Missing grams:", ing["grams_per_portion"].isna().sum())
print("7. Required columns present:",
      set(["day","meal","dish","ingredient","grams_per_portion","is_staple"]) <= set(ing.columns),
      set(["day","meal","dish","hands_on_minutes","kcal_per_portion","protein_g","carbs_g","fat_g","cost_eur_per_portion"]) <= set(meals.columns))