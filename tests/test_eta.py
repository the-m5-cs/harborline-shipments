from datetime import datetime

import pytest

from shipments import eta


def test_express_next_day_on_weekday():
    tue = datetime(2026, 3, 3, 9, 0)
    assert eta.estimate_delivery("express", 1, 2, now=tue).date().isoformat() == "2026-03-04"


def test_weekend_rolls_to_monday():
    fri = datetime(2026, 3, 6, 9, 0)
    assert eta.estimate_delivery("express", 1, 1, now=fri).weekday() == 0


def test_default_now_is_used():
    result = eta.estimate_delivery("ground", 1, 8)
    assert result.weekday() < 5


def test_unknown_service():
    with pytest.raises(ValueError):
        eta.estimate_delivery("drone", 1, 1)

def test_default_now_is_timezone_aware():
    assert eta.estimate_delivery("express", 1, 1).tzinfo is not None

