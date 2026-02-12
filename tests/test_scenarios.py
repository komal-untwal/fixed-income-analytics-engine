from fixed_income.instruments.bond import Bond
from fixed_income.curves.yield_curve import YieldCurve
from fixed_income.pricings.bond_pricer import price_bond
from fixed_income.scenarios.rate_shocks import parallel_shift


def test_price_decreases_when_rates_go_up():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    base_curve = YieldCurve({1: 0.04, 2: 0.04, 3: 0.04, 4: 0.04, 5: 0.04})
    up_curve = parallel_shift(base_curve, shift_bps=50)

    base_price = price_bond(bond, base_curve)
    up_price = price_bond(bond, up_curve)

    assert up_price < base_price
