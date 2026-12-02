from dog_calc import daily_grams, daily_kcal, load_breeds, plan_meals, recipe_density, rer


def test_rer_16kg():
    assert round(rer(16)) == 560


def test_daily_kcal_uses_factor():
    assert round(daily_kcal(16, factor=1.0)) == 560
    assert round(daily_kcal(16, factor=0.8)) == 448


def test_daily_grams():
    # 560 kcal / 350 kcal per 100g = 160 g
    assert round(daily_grams(16, 350, factor=1.0)) == 160


def test_breeds_have_shiba():
    shiba = load_breeds()["柴犬"]
    assert shiba["male_kg"] > shiba["female_kg"] > 0


def test_recipe_density():
    items = [("雞胸", 300, 165), ("米飯", 200, 110), ("蔬菜", 200, 35)]
    assert round(recipe_density(items, 700)) == 112


def test_plan_meals_with_extras():
    extras = [("西莎", 100, 80), ("蔬菜", 60, 25)]
    snack, extra_kcal, per_meal = plan_meals(612, 325, extras, 3, snack_pct=0)
    assert snack == 0
    assert round(extra_kcal) == 95
    assert round(per_meal) == 53
