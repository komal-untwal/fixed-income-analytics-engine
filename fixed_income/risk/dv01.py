from fixed_income.curves.yield_curve import YieldCurve
from fixed_income.instruments.bond import Bond
from fixed_income.pricings.bond_pricer import price_bond


def dv01_parallel(bond: Bond, curve: YieldCurve, bump_bps: float = 1.0) -> float:
    """
    Parallel DV01 using a finite-difference bump to the entire curve.
    bump_bps=1.0 means +1bp = +0.0001 in rate terms.
    
    Returns a positive DV01 number: approx -dP/dy * 0.0001
    """
    base = price_bond(bond, curve)

    bump = bump_bps / 10000.0
    bumped_curve = YieldCurve({t: r + bump for t, r in curve.rates.items()})

    up = price_bond(bond, bumped_curve)

    # DV01 convention: positive when price falls as rates rise
    return base - up


def key_rate_dv01(bond: Bond, curve: YieldCurve, key_year: int, bump_bps: float = 1.0) -> float:
    """
    Key-rate DV01: bump only one maturity point on the curve.
    Useful to show shape sensitivity.
    """
    base = price_bond(bond, curve)

    bump = bump_bps / 10000.0
    bumped_rates = dict(curve.rates)
    if key_year not in bumped_rates:
        raise KeyError(f"key_year {key_year} not present in curve")
    bumped_rates[key_year] = bumped_rates[key_year] + bump

    up = price_bond(bond, YieldCurve(bumped_rates))
    return base - up
