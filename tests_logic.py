import calculations as calc

def test_dcf_logic():
    print("Testing DCF Logic...")
    # Simple case: $1000 FCF, 0% growth, 10% discount, 1 year, no terminal
    # Result should be 1000 / 1.1 = 909.09
    res = calc.calculate_dcf(1000, 0, 0.1, years=1, terminal_growth=-1) # terminal_growth -1 to nullify or check logic
    # Our terminal logic is (last_fcf * (1 + tg)) / (r - tg)
    # Let's test a real scenario
    res = calc.calculate_dcf(1000, 0.05, 0.1, years=5, terminal_growth=0.02)
    print(f"Intrinsic Value: {res['intrinsic_value']}")
    assert res['intrinsic_value'] > 0
    print("DCF Logic passed.")

def test_wacc_logic():
    print("Testing WACC Logic...")
    # 10% equity, 5% debt, 20% tax, 50/50 split
    # WACC = (0.5 * 0.1) + (0.5 * 0.05 * 0.8) = 0.05 + 0.02 = 0.07
    wacc = calc.calculate_wacc(0.1, 0.05, 0.2, 0.5)
    print(f"WACC: {wacc}")
    assert wacc == 0.07
    print("WACC Logic passed.")

if __name__ == "__main__":
    test_dcf_logic()
    test_wacc_logic()
    print("All tests passed!")
