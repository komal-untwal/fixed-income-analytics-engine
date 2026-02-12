from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class YieldCurve:
    # Key: maturity in years (int), Value: annualized rate (float)
    rates: dict[int, float]

    def get_rate(self, maturity_years: int) -> float:
        if maturity_years not in self.rates:
            raise KeyError(f"No rate found for maturity {maturity_years}Y")
        return self.rates[maturity_years]
