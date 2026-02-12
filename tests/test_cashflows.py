from fixed_income.instruments.bond import Bond


def test_bond_cashflows_basic():
    bond = Bond(face_value=1000, coupon_rate=0.05, maturity_years=5, frequency=1)
    flows = bond.cashflows()

    assert len(flows) == 5
    assert flows[0] == 50
    assert flows[-1] == 1050
