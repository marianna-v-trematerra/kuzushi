import pytest

from compare import ComparisonError, compare

MAPPING = """ingredient,cod,insa_name,match,note
frango,11,"Frango, peito sem pele, cru",exact,
arroz,402,Arroz agulha cru,exact,
ovos,83,"Ovo de galinha inteiro, cru",close,
tomate,615,Tomate cru,exact,
sal,,,negligible,0 kcal
"""

# Monday lunch: frango 200 g + arroz 100 g
#   true kcal  = 108*2   + 347   = 563
#   true prot  = 24.1*2  + 6.7   = 54.9
#   true carbs = 0       + 78.1  = 78.1
#   true fat   = 1.2*2   + 0.4   = 2.8
# Monday dinner: ovos 100 g + tomate 100 g + sal 1 g (negligible, skipped)
#   true kcal  = 143  + 21  = 164
#   true prot  = 12.6 + 0.8 = 13.4
#   true carbs = 0.5  + 3.1 = 3.6
#   true fat   = 10.1 + 0.3 = 10.4
# "  Tomate " and "ARROZ" check the lowercase/strip matching.
INGREDIENTS = """day,meal,dish,ingredient,grams_per_portion,is_staple
Monday,lunch,Frango com arroz,frango,200,no
Monday,lunch,Frango com arroz,ARROZ,100,yes
Monday,dinner,Ovos com tomate,ovos,100,no
Monday,dinner,Ovos com tomate,  Tomate ,100,no
Monday,dinner,Ovos com tomate,sal,1,yes
"""

MEALS = """day,meal,dish,hands_on_minutes,kcal_per_portion,protein_g,carbs_g,fat_g,cost_eur_per_portion
Monday,lunch,Frango com arroz,20,600,50,78.1,4,1.00
Monday,dinner,Ovos com tomate,10,164,13.4,4,10.4,1.00
"""


def write_plan(tmp_path, ingredients=INGREDIENTS, meals=MEALS, mapping=MAPPING):
    paths = {}
    for name, text in [("ingredients", ingredients), ("meals", meals), ("mapping", mapping)]:
        p = tmp_path / f"{name}.csv"
        p.write_text(text, encoding="utf-8")
        paths[name] = p
    return paths["ingredients"], paths["meals"], paths["mapping"]


def test_ingredient_missing_from_mapping_raises(tmp_path):
    ingredients = INGREDIENTS + "Monday,dinner,Ovos com tomate,queijo,30,no\n"
    with pytest.raises(ComparisonError, match="missing from mapping.csv: 'queijo'"):
        compare(*write_plan(tmp_path, ingredients=ingredients))


def test_ingredient_with_no_cod_and_not_negligible_raises(tmp_path):
    mapping = MAPPING + "queijo,,,close,\n"
    ingredients = INGREDIENTS + "Monday,dinner,Ovos com tomate,queijo,30,no\n"
    with pytest.raises(ComparisonError, match="no cod in mapping.csv and not negligible: 'queijo'"):
        compare(*write_plan(tmp_path, ingredients=ingredients, mapping=mapping))


def test_two_meal_fixture(tmp_path):
    lunch, dinner = compare(*write_plan(tmp_path))

    # (nutrient, model, true, pct_diff, pass)
    expected_lunch = [
        ("kcal", 600, 563, (600 - 563) / 563 * 100, True),  # +6.6%
        ("protein_g", 50, 54.9, (50 - 54.9) / 54.9 * 100, True),  # -8.9%
        ("carbs_g", 78.1, 78.1, 0.0, True),
        ("fat_g", 4, 2.8, (4 - 2.8) / 2.8 * 100, False),  # +42.9%
    ]
    expected_dinner = [
        ("kcal", 164, 164, 0.0, True),
        ("protein_g", 13.4, 13.4, 0.0, True),
        ("carbs_g", 4, 3.6, (4 - 3.6) / 3.6 * 100, False),  # +11.1%
        ("fat_g", 10.4, 10.4, 0.0, True),
    ]
    for result, expected in [(lunch, expected_lunch), (dinner, expected_dinner)]:
        for nutrient, model, true, pct, passed in expected:
            v = result[nutrient]
            assert v["model"] == pytest.approx(model), (result["meal"], nutrient)
            assert v["true"] == pytest.approx(true, abs=1e-6), (result["meal"], nutrient)
            assert v["pct_diff"] == pytest.approx(pct, abs=1e-6), (result["meal"], nutrient)
            assert v["pass"] is passed, (result["meal"], nutrient)

    assert (lunch["day"], lunch["meal"], lunch["dish"]) == ("Monday", "lunch", "Frango com arroz")
    assert lunch["close_mappings"] == []
    assert dinner["close_mappings"] == ["ovos -> Ovo de galinha inteiro, cru"]
