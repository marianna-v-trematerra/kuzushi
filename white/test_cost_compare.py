import pytest

from cost_compare import CostError, compare_costs

PRICE_MAP = """ingredient,eur_per_kg,source,note
frango,5.00,test,
"""

# azeite is a staple, so it needs no price; queijo is not, and has none.
INGREDIENTS = """day,meal,dish,ingredient,grams_per_portion,is_staple
Monday,lunch,Frango com queijo,frango,200,no
Monday,lunch,Frango com queijo,azeite,10,yes
Monday,lunch,Frango com queijo,queijo,30,no
"""

MEALS = """day,meal,dish,hands_on_minutes,kcal_per_portion,protein_g,carbs_g,fat_g,cost_eur_per_portion
Monday,lunch,Frango com queijo,20,500,40,10,20,1.50
"""


def test_missing_non_staple_ingredient_raises(tmp_path):
    paths = []
    for name, text in [("ingredients", INGREDIENTS), ("meals", MEALS), ("price_map", PRICE_MAP)]:
        p = tmp_path / f"{name}.csv"
        p.write_text(text, encoding="utf-8")
        paths.append(p)

    with pytest.raises(CostError, match="missing from price_map.csv") as exc:
        compare_costs(*paths)
    assert "'queijo' (Monday lunch)" in str(exc.value)
    assert "azeite" not in str(exc.value)  # staples don't need a price
