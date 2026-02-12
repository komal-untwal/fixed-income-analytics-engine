# Fixed Income Analytics Engine

A Python-based fixed income analytics library that models bond cash flows, prices bonds using a yield curve, and performs interest rate risk analysis (DV01) and curve shape scenarios (steepening / flattening).

This project is designed to mirror real-world quant engineering workflows: deterministic analytics, clean abstractions (instruments/curves/pricing), and test coverage.

---

## Features

- **Bond cash flow modeling**
- **Yield-curve discounting bond valuation**
- **Scenario analysis**
  - Parallel shifts (e.g., +50bps)
  - Curve steepening / flattening
- **Risk**
  - Parallel DV01 (finite-difference bump)
  - Key-rate DV01 (single maturity bump)
- **Test suite (pytest)**

---

## Project Structure

```text
fixed_income/
  instruments/     # Bond definitions and cash flows
  curves/          # Yield curve abstraction
  pricing/         # Pricing functions
  scenarios/       # Rate shock scenarios
  risk/            # DV01 calculations
tests/             # pytest suite
