import streamlit as st
import numpy_financial as npf
import pandas as pd
import plotly.graph_objects as go
import os

# Set page config
st.set_page_config(
    page_title="DCF Scholar | Interactive Valuation",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("styles.css")

# Initialize Session State
if 'learning_progress' not in st.session_state:
    st.session_state.learning_progress = {
        'basics': True,
        'terminal_value': False,
        'wacc': False,
        'sensitivity': False
    }

if 'interactions' not in st.session_state:
    st.session_state.interactions = set()

# Helper to track interaction
def track_interaction(widget_key):
    st.session_state.interactions.add(widget_key)

# Sidebar: Learning Path
st.sidebar.title("🎓 DCF Scholar")
st.sidebar.markdown("---")
st.sidebar.subheader("Your Learning Path")

# Module Navigation
modules = {
    "1. The Basics": st.session_state.learning_progress['basics'],
    "2. Terminal Value": st.session_state.learning_progress['terminal_value'],
    "3. WACC Engine": st.session_state.learning_progress['wacc'],
    "4. Sensitivity Explorer": st.session_state.learning_progress['sensitivity']
}

# Display modules as locked/unlocked
selected_module = st.sidebar.radio(
    "Select a module",
    options=list(modules.keys()),
    index=0
)

# Check if selected module is locked
if not modules[selected_module]:
    st.error(f"🔒 **{selected_module}** is locked. Complete previous modules to unlock!")
    st.stop()

# Helper to unlock next module
def unlock_module(key):
    st.session_state.learning_progress[key] = True

# Content Area
st.title(f"Module: {selected_module}")

import calculations as calc

if selected_module == "1. The Basics":
    st.markdown("""
    ### Interactive Valuation
    Adjust the sliders on the left (or below) to see how the **Intrinsic Value** changes in real-time.
    """)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Assumptions")
        initial_fcf = st.number_input("Starting FCF ($)", value=1000.0, step=100.0, on_change=track_interaction, args=('m1_fcf',))
        growth_rate = st.slider("Forecast Growth Rate (%)", 0.0, 50.0, 10.0, on_change=track_interaction, args=('m1_g',)) / 100
        discount_rate = st.slider("Discount Rate (%)", 1.0, 25.0, 8.0, on_change=track_interaction, args=('m1_r',)) / 100
        years = st.select_slider("Forecast Years", options=[3, 5, 10], value=5, on_change=track_interaction, args=('m1_y',))
        
    # Calculate
    results = calc.calculate_dcf(initial_fcf, growth_rate, discount_rate, years)
    df = results['df']
    
    with col2:
        st.subheader("Valuation Summary")
        m1, m2, m3 = st.columns(3)
        m1.metric("Sum of PV (Forecast)", f"${df['PV'].sum():,.2f}")
        m2.metric("Terminal Value PV", f"${results['terminal_pv']:,.2f}")
        m3.metric("Intrinsic Value", f"${results['intrinsic_value']:,.2f}", 
                  help="The sum of all discounted future cash flows.")
        
        # Plotting
        fig = go.Figure()
        fig.add_trace(go.Bar(x=df['Year'], y=df['FCF'], name='Nominal FCF', marker_color='#334155'))
        fig.add_trace(go.Bar(x=df['Year'], y=df['PV'], name='Present Value', marker_color='#10b981'))
        
        fig.update_layout(
            title="Forecasted Cash Flows vs Present Value",
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.info("💡 **Observation:** Notice how the 'Present Value' (green) gets smaller as we move further into the future. That's the **Time Value of Money** in action.")
    
    m1_requirements = {'m1_fcf', 'm1_g', 'm1_r', 'm1_y'}
    if m1_requirements.issubset(st.session_state.interactions):
        if st.button("I've mastered the basics. Unlock Terminal Value →"):
            unlock_module('terminal_value')
            st.success("Module 2: Terminal Value Unlocked! Select it in the sidebar.")
            st.balloons()
    else:
        remaining = m1_requirements - st.session_state.interactions
        st.warning(f"🛠️ **Interact with all inputs** to unlock the next module. (Items remaining: {len(remaining)})")

elif selected_module == "2. Terminal Value":
    st.markdown("### The Gordon Growth Model")
    st.write("Beyond the forecast period, we assume the company grows at a stable rate forever. This is the **Terminal Value**.")
    
    st.latex(r"TV = \frac{FCF_n \times (1 + g_{terminal})}{r - g_{terminal}}")
    
    st.info("⚠️ **Rule of Thumb:** The terminal growth rate ($g_{terminal}$) should usually not exceed the long-term growth of the economy (GDP growth), typically 2-3%.")
    
    # Mini Interactive TV
    g_term = st.slider("Terminal Growth Rate (%)", 0.0, 5.0, 2.0, on_change=track_interaction, args=('m2_gt',)) / 100
    r = st.slider("Required Return (r) %", 5.0, 15.0, 10.0, on_change=track_interaction, args=('m2_r',)) / 100
    last_fcf = st.number_input("Last Forecasted FCF ($)", value=1500.0, on_change=track_interaction, args=('m2_fcf',))
    
    tv = (last_fcf * (1 + g_term)) / (r - g_term)
    st.metric("Terminal Value Result", f"${tv:,.2f}")
    
    m2_requirements = {'m2_gt', 'm2_r', 'm2_fcf'}
    if m2_requirements.issubset(st.session_state.interactions):
        if st.button("Unlock WACC Engine →"):
            unlock_module('wacc')
            st.success("Module 3: WACC Engine Unlocked!")
    else:
        st.warning("🛠️ **Interact with all inputs** to unlock the next module.")

elif selected_module == "3. WACC Engine":
    st.markdown("### Cost of Capital Calculator")
    st.write("WACC is the weighted average cost of a firm's equity and debt.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Cost of Equity (CAPM)")
        r_f = st.slider("Risk-Free Rate (%)", 0.0, 10.0, 4.0, on_change=track_interaction, args=('m3_rf',)) / 100
        beta = st.slider("Beta (β)", 0.5, 2.0, 1.2, on_change=track_interaction, args=('m3_beta',))
        erp = st.slider("Equity Risk Premium (%)", 3.0, 10.0, 5.5, on_change=track_interaction, args=('m3_erp',)) / 100
        
        cost_of_equity = calc.calculate_capm(r_f, beta, erp)
        st.metric("Cost of Equity ($r_e$)", f"{cost_of_equity*100:.2f}%")

    with col2:
        st.subheader("Cost of Debt")
        r_d = st.slider("Pre-tax Cost of Debt (%)", 1.0, 15.0, 6.0, on_change=track_interaction, args=('m3_rd',)) / 100
        tax = st.slider("Tax Rate (%)", 0.0, 40.0, 21.0, on_change=track_interaction, args=('m3_tax',)) / 100
        
        after_tax_debt = r_d * (1 - tax)
        st.metric("After-Tax Cost of Debt", f"{after_tax_debt*100:.2f}%")
        
    st.markdown("---")
    equity_weight = st.select_slider("Capital Structure (Weight of Equity %)", options=range(0, 101, 5), value=70, on_change=track_interaction, args=('m3_weight',)) / 100
    
    wacc = calc.calculate_wacc(cost_of_equity, r_d, tax, equity_weight)
    st.metric("Final WACC", f"{wacc*100:.2f}%", help="Use this as your Discount Rate (r) in the DCF.")

    m3_requirements = {'m3_rf', 'm3_beta', 'm3_erp', 'm3_rd', 'm3_tax', 'm3_weight'}
    if m3_requirements.issubset(st.session_state.interactions):
        if st.button("Unlock Sensitivity Explorer →"):
            unlock_module('sensitivity')
            st.success("Module 4: Sensitivity Explorer Unlocked!")
    else:
        st.warning("🛠️ **Interact with all inputs** to unlock the next module.")

elif selected_module == "4. Sensitivity Explorer":
    st.markdown("### Sensitivity Analysis Matrix")
    st.write("How does the Intrinsic Value change if your assumptions for **Growth** or **Discount Rate** are slightly off?")

    col1, col2 = st.columns([1, 3])
    
    with col1:
        base_fcf = st.number_input("Base Case FCF ($)", value=1000.0)
        r_step = st.slider("Discount Rate Step (%)", 0.1, 2.0, 0.5) / 100
        g_step = st.slider("Growth Rate Step (%)", 0.1, 2.0, 0.5) / 100
        
        # Base assumptions for the matrix
        base_r = 0.08
        base_g = 0.03
        
        r_range = [base_r + (i * r_step) for i in range(-3, 4)]
        g_range = [base_g + (i * g_step) for i in range(-3, 4)]

    # Generate data
    matrix = calc.generate_sensitivity_matrix(base_fcf, r_range, g_range)
    
    with col2:
        fig = go.Figure(data=go.Heatmap(
            z=matrix,
            x=[f"{g*100:.1f}%" for g in g_range],
            y=[f"{r*100:.1f}%" for r in r_range],
            colorscale='Viridis',
            colorbar=dict(title="Value ($)"),
            hovertemplate="Growth: %{x}<br>Discount: %{y}<br>Intrinsic Value: $%{z:,.0f}<extra></extra>"
        ))
        
        fig.update_layout(
            title="Intrinsic Value Sensitivity (Discount Rate vs. Growth Rate)",
            xaxis_title="Terminal Growth Rate",
            yaxis_title="Discount Rate (WACC)",
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig, use_container_width=True)

    st.success("🎉 **Congratulations!** You've completed the DCF Scholar learning path. You now understand the core mechanics of valuation.")

# Sidebar footer
st.sidebar.markdown("---")
