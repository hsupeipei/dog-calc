from datetime import date

from weight_log import advice, weekly_rate


def test_weekly_rate_one_percent():
    # 20 kg -> 19.8 kg in 7 days = 1%
    assert round(weekly_rate(date(2026, 12, 1), 20, date(2026, 12, 8), 19.8), 2) == 1.0


def test_advice_levels():
    assert "太快" in advice(2.5)
    assert "沒掉" in advice(0)
    assert "偏慢" in advice(0.3)
    assert "正常" in advice(1.0)
