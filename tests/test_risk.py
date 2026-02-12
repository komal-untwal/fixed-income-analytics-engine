from fixed_income.instruments.bond import Bond
from fixed_income.curves.yield_curve import YieldCurve
from fixed_income.pricings.bond_pricer import price_bond
from fixed_income.risk.dv01 import dv01_parallel, key_rate_dv01
from fixed_income.scenarios.rate_shocks import steepen_curve, flatten_curve


def test_dv01_parallel_positive():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    curve = YieldCurve({1: 0.04, 2: 0.04, 3: 0.04, 4: 0.04, 5: 0.04})

    dv01 = dv01_parallel(bond, curve, bump_bps=1.0)
    assert dv01 > 0


def test_key_rate_dv01_positive():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    curve = YieldCurve({1: 0.04, 2: 0.04, 3: 0.04, 4: 0.04, 5: 0.04})

    krdv01 = key_rate_dv01(bond, curve, key_year=5, bump_bps=1.0)
    assert krdv01 > 0


def test_steepen_flatten_reprice_changes_price():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    curve = YieldCurve({1: 0.04, 2: 0.042, 3: 0.044, 4: 0.046, 5: 0.048})

    base = price_bond(bond, curve)
    steep = price_bond(bond, steepen_curve(curve, short_bps=-10, long_bps=+10))
    flat = price_bond(bond, flatten_curve(curve, short_bps=+10, long_bps=-10))

    assert steep != base
    assert flat != base
