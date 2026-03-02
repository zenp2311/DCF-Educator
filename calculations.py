import numpy_financial as npf
import pandas as pd

def calculate_dcf(initial_fcf, growth_rate, discount_rate, years=5, terminal_growth=0.02):
    """
    Basic DCF calculation.
    """
    projections = []
    current_fcf = initial_fcf
    
    for year in range(1, years + 1):
        current_fcf *= (1 + growth_rate)
        pv = current_fcf / ((1 + discount_rate) ** year)
        projections.append({
            'Year': year,
            'FCF': round(current_fcf, 2),
            'PV': round(pv, 2)
        })
    
    df = pd.DataFrame(projections)
    
    # Terminal Value (Gordon Growth)
    last_fcf = df['FCF'].iloc[-1]
    terminal_value = (last_fcf * (1 + terminal_growth)) / (discount_rate - terminal_growth)
    terminal_pv = terminal_value / ((1 + discount_rate) ** years)
    
    intrinsic_value = df['PV'].sum() + terminal_pv
    
    return {
        'df': df,
        'terminal_value': round(terminal_value, 2),
        'terminal_pv': round(terminal_pv, 2),
        'intrinsic_value': round(intrinsic_value, 2)
    }

def generate_sensitivity_matrix(initial_fcf, r_range, g_range, years=5, terminal_growth=0.02):
    """
    Generates data for a sensitivity heatmap.
    """
    results = []
    for r in r_range:
        row = []
        for g in g_range:
            val = calculate_dcf(initial_fcf, g, r, years, terminal_growth)['intrinsic_value']
            row.append(val)
        results.append(row)
def calculate_wacc(cost_of_equity, cost_of_debt, tax_rate, equity_weight):
    """
    Simple WACC calculation.
    """
    debt_weight = 1 - equity_weight
    after_tax_debt = cost_of_debt * (1 - tax_rate)
    wacc = (equity_weight * cost_of_equity) + (debt_weight * after_tax_debt)
    return round(wacc, 4)

def calculate_capm(risk_free_rate, beta, equity_risk_premium):
    """
    Cost of Equity using CAPM.
    """
    cost_of_equity = risk_free_rate + (beta * equity_risk_premium)
    return round(cost_of_equity, 4)

def calculate_multi_stage_dcf(initial_fcf, stage1_growth, stage2_growth, discount_rate, stage1_years=5, terminal_growth=0.02):
    """
    DCF with two growth stages.
    """
    projections = []
    current_fcf = initial_fcf
    
    # Stage 1
    for year in range(1, stage1_years + 1):
        current_fcf *= (1 + stage1_growth)
        pv = current_fcf / ((1 + discount_rate) ** year)
        projections.append({'Year': year, 'FCF': round(current_fcf, 2), 'PV': round(pv, 2), 'Stage': 'Growth Stage 1'})
    
    # Stage 2 (Transition)
    for year in range(stage1_years + 1, stage1_years + 6): # Assumed 5 years of stage 2
        current_fcf *= (1 + stage2_growth)
        pv = current_fcf / ((1 + discount_rate) ** year)
        projections.append({'Year': year, 'FCF': round(current_fcf, 2), 'PV': round(pv, 2), 'Stage': 'Transition Stage'})
        
    df = pd.DataFrame(projections)
    
    # Terminal Value
    last_fcf = df['FCF'].iloc[-1]
    terminal_value = (last_fcf * (1 + terminal_growth)) / (discount_rate - terminal_growth)
    terminal_pv = terminal_value / ((1 + discount_rate) ** (stage1_years + 5))
    
    return {
        'df': df,
        'terminal_value': round(terminal_value, 2),
        'terminal_pv': round(terminal_pv, 2),
        'intrinsic_value': round(df['PV'].sum() + terminal_pv, 2)
    }
