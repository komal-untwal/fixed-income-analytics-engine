from fixed_income.instruments.bond import Bond
from fixed_income.curves.yield_curve import YieldCurve
from fixed_income.pricings.bond_pricer import price_bond


def test_bond_prices_at_par_when_coupon_equals_yield():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    curve = YieldCurve({1: 0.05, 2: 0.05, 3: 0.05, 4: 0.05, 5: 0.05})

    price = price_bond(bond, curve)
    assert abs(price - 1000) < 1e-6
