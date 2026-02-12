from fixed_income.curves.yield_curve import YieldCurve
from fixed_income.instruments.bond import Bond


def price_bond(bond: Bond, curve: YieldCurve) -> float:
    price = 0.0
    cashflows = bond.cashflows()

    for i, cf in enumerate(cashflows):
        t_years = i + 1  # assumes annual periods for v1
        r = curve.get_rate(t_years)
        price += cf / ((1 + r) ** t_years)

    return price
