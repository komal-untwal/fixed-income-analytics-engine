from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Bond:
    face_value: float
    coupon_rate: float
    maturity_years: int
    frequency: int = 1  # payments per year

    def cashflows(self) -> List[float]:
        coupon = self.face_value * self.coupon_rate / self.frequency
        total_periods = self.maturity_years * self.frequency

        flows: List[float] = []
        for period in range(1, total_periods + 1):
            if period == total_periods:
                flows.append(coupon + self.face_value)
            else:
                flows.append(coupon)
        return flows
