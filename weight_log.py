"""體重紀錄：記錄每次體重，並計算每週減重速度。

用法：
    python3 weight_log.py add 19.6      記一筆（今天）
    python3 weight_log.py show          顯示紀錄與最近一次的每週減重 %
"""
import csv
import os
import sys
from datetime import date

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weights.csv")


def weekly_rate(prev_date, prev_kg, cur_date, cur_kg):
    """每週減重百分比（減輕為正）。"""
    weeks = (cur_date - prev_date).days / 7
    return (prev_kg - cur_kg) / prev_kg * 100 / weeks


def advice(rate):
    if rate > 2:
        return "減太快（>2%/週）：可能掉肌肉，建議把熱量加回一點"
    if rate <= 0:
        return "沒掉或變重：檢查零食與份量，或把熱量降 10% 左右"
    if rate < 0.5:
        return "偏慢：再觀察 2 週，沒進展就把熱量降 10% 左右"
    return "速度正常（0.5～2%/週）"


def read_log():
    if not os.path.exists(LOG):
        return []
    with open(LOG, newline="", encoding="utf-8") as f:
        return [(date.fromisoformat(r["date"]), float(r["kg"])) for r in csv.DictReader(f)]


def add(kg, day=None):
    day = day or date.today()
    new = not os.path.exists(LOG)
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "kg"])
        w.writerow([day.isoformat(), kg])


def show():
    rows = read_log()
    for d, kg in rows:
        print(d, f"{kg} kg")
    if len(rows) >= 2:
        (d0, k0), (d1, k1) = rows[-2], rows[-1]
        rate = weekly_rate(d0, k0, d1, k1)
        print(f"最近一次：每週 {rate:.1f}% → {advice(rate)}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "add":
        add(float(sys.argv[2]))
        show()
    elif len(sys.argv) == 2 and sys.argv[1] == "show":
        show()
    else:
        print(__doc__)
