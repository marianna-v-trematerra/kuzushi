import pytest

from nutrition import NutritionError, portion_nutrition

# Expected values computed by hand from the INSA table (v 7.1 - 2026).
MEALS = [
    pytest.param(
        [(11, 150), (402, 75), (550, 150), (395, 10), (8, 5)],
        (564, 46.5, 61.4, 13.3),
        id="meal1",
    ),
    pytest.param(
        [(966, 180), (585, 200), (600, 100), (597, 50), (395, 10)],
        (454, 37.7, 44.4, 12.6),
        id="meal2",
    ),
    pytest.param(
        [(537, 70), (597, 60), (600, 80), (612, 80), (615, 100), (83, 55), (395, 10)],
        (468, 27.7, 44.2, 16.9),
        id="meal3",
    ),
]


@pytest.mark.parametrize("items, expected", MEALS)
def test_meal_matches_hand_calculation(items, expected):
    kcal, protein, carbs, fat = expected
    result = portion_nutrition(items)
    assert result["kcal"] == pytest.approx(kcal, abs=1)
    assert result["protein_g"] == pytest.approx(protein, abs=0.2)
    assert result["carbs_g"] == pytest.approx(carbs, abs=0.2)
    assert result["fat_g"] == pytest.approx(fat, abs=0.2)


def test_unknown_cod_is_reported_not_zero():
    with pytest.raises(NutritionError, match="Cod 999999: not found"):
        portion_nutrition([(11, 150), (999999, 100)])
