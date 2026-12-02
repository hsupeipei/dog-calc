"""狗狗減重熱量計算器：目標體重 -> 每日熱量與食量"""
import json
import os

FACTOR = 1.0  # 減重係數（狗約 0.8～1.0），之後 demo 合併衝突就改這一行


def load_breeds():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "breeds.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def rer(weight_kg):
    """靜止能量需求 (kcal/天) = 70 * 體重^0.75"""
    return 70 * weight_kg ** 0.75


def daily_kcal(target_kg, factor=FACTOR):
    return rer(target_kg) * factor


def daily_grams(target_kg, kcal_per_100g, factor=FACTOR):
    return daily_kcal(target_kg, factor) / kcal_per_100g * 100


def recipe_density(items, cooked_g):
    """自製食物的熱量密度 (kcal/100g)。items = [(名稱, 克數, kcal/100g)]，cooked_g = 煮好後總重"""
    total_kcal = sum(g * d / 100 for _, g, d in items)
    return total_kcal / cooked_g * 100


def plan_meals(total_kcal, base_density, extras, meals, snack_pct=10):
    """主食吃剩下的熱量。extras = [(名稱, 每日克數, kcal/100g)]。
    回傳 (零食熱量, 額外食物熱量, 主食每餐克數)"""
    snack = total_kcal * snack_pct / 100
    extra_kcal = sum(g * d / 100 for _, g, d in extras)
    base_kcal = total_kcal - snack - extra_kcal
    return snack, extra_kcal, base_kcal / base_density * 100 / meals


def ask_items(prompt):
    items = []
    while True:
        name = input(f"{prompt}名稱 (Enter 結束): ").strip()
        if not name:
            return items
        grams = float(input(f"  {name} 每日克數: "))
        kcal = float(input(f"  {name} 熱量 (kcal/100g): "))
        items.append((name, grams, kcal))


if __name__ == "__main__":
    ideal = None
    breed = input("品種 (可略過，例如 柴犬): ").strip()
    if breed:
        info = load_breeds().get(breed)
        if info:
            sex = input("公或母 (m/f): ").strip().lower()
            ideal = info["male_kg"] if sex in ("m", "公") else info["female_kg"]
            print(f"{breed}理想體重約 {ideal} kg（{info['source']}）")
        else:
            print("breeds.json 裡還沒有這個品種，請自行輸入目標體重")

    hint = f"，Enter 使用 {ideal}" if ideal else ""
    target = float(input(f"目標體重 (kg{hint}): ") or ideal)

    base = input("主食熱量 (kcal/100g，自製食物輸入 r): ").strip().lower()
    if base == "r":
        items = []
        while True:
            name = input("食材名稱 (Enter 結束): ").strip()
            if not name:
                break
            items.append((name, float(input("  重量 g: ")), float(input("  熱量 kcal/100g: "))))
        cooked = float(input("煮好後總重 g: "))
        density = recipe_density(items, cooked)
        print(f"這份食物熱量密度: {density:.0f} kcal/100g")
    else:
        density = float(base)

    extras = ask_items("額外食物（如濕食、蔬菜）")
    meals = int(input("每天幾餐 (預設 2): ") or 2)
    snack_pct = float(input("零食佔熱量 % (預設 10，不給填 0): ") or 10)

    total = daily_kcal(target)
    snack, extra_kcal, base_per_meal = plan_meals(total, density, extras, meals, snack_pct)
    print(f"每日熱量: {total:.0f} kcal；零食上限: {snack:.0f} kcal")
    if base_per_meal <= 0:
        print("額外食物已超過每日熱量，請減少份量")
    else:
        print(f"每餐主食: {base_per_meal:.0f} g（共 {meals} 餐）")
        for name, g, d in extras:
            print(f"每餐{name}: {g / meals:.0f} g")
