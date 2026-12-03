import pytest

from shipments import pricing


def test_ground_same_zone():
    assert pricing.quote("ground", 10, 3, 3) == round((6.50 + 8.5) * 1.12, 2)


def test_zone_surcharge_applies_per_zone():
    near = pricing.quote("express", 5, 1, 2)
    far = pricing.quote("express", 5, 1, 6)
    assert far > near


def test_minimum_billable_weight():
    assert pricing.quote("ground", 0.1, 1, 1) == pricing.quote("ground", 0.5, 1, 1)


@pytest.mark.parametrize("args", [("drone", 1, 1, 1), ("ground", 0, 1, 1), ("ground", 1, 0, 9)])
def test_invalid_inputs(args):
    with pytest.raises(ValueError):
        pricing.quote(*args)
