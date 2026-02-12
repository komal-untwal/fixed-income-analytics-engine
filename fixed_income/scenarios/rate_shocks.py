from fixed_income.curves.yield_curve import YieldCurve


def parallel_shift(curve: YieldCurve, shift_bps: float) -> YieldCurve:
    """
    shift_bps: basis points shift. Example: +50 = +0.50%
    """
    shift = shift_bps / 10000.0
    shifted = {t: r + shift for t, r in curve.rates.items()}
    return YieldCurve(shifted)

def steepen_curve(curve: YieldCurve, short_bps: float = -10.0, long_bps: float = +10.0) -> YieldCurve:
    """
    Simple steepener:
      - short end (<=2Y) shifts by short_bps
      - long end (>=5Y) shifts by long_bps
      - middle maturities interpolate linearly between them
    """
    times = sorted(curve.rates.keys())
    if not times:
        return curve

    t_min, t_max = times[0], times[-1]
    short = short_bps / 10000.0
    long = long_bps / 10000.0

    def interp(t: int) -> float:
        if t_max == t_min:
            return long
        w = (t - t_min) / (t_max - t_min)
        return short + w * (long - short)

    shocked = {t: curve.rates[t] + interp(t) for t in times}
    return YieldCurve(shocked)


def flatten_curve(curve: YieldCurve, short_bps: float = +10.0, long_bps: float = -10.0) -> YieldCurve:
    """
    Simple flattener:
      - short end up, long end down (or less up), interpolated across maturities
    """
    return steepen_curve(curve, short_bps=short_bps, long_bps=long_bps)