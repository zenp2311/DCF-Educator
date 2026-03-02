# Research: DCF Educational App

## Existing Foundations

### Libraries for Calculations
- **numpy-financial**: The standard for basic financial math (NPV, IRR, PV, FV). Highly reliable and well-documented.
- **dcf**: Dedicated library for cash flow generation, compounding, and discounting. Useful if we want to handle more complex scenarios like variable interest rates.
- **pandas**: Essential for structuring financial statements and historical data.

### UI & Visualization
- **Streamlit**: Perfect for rapid development of interactive data apps.
- **Plotly**: Best for interactive charts (sensitivity analysis, cash flow projections, waterfall charts).
- **Custom CSS**: Can be used to "hide" the basic Streamlit look and create a premium, brand-focused experience.

### Educational Design
- **Interactive Scaffolding**: Start with a simple 1-stage DCF, then introduce WACC components, then terminal value, then multi-stage growth.
- **Sensitivity Analysis**: Allowing users to see how $g$ (growth) and $r$ (discount rate) affect valuation in real-time.
- **Gamification/Interactive Learning**: Quizzes that require the user to "fix" a broken DCF model or predict the outcome before running the calculation.

## My Read
We should use **Streamlit** as the core UI because it allows for "Show Don't Tell" iteration. For education, we'll implement a **"Learning Path"** sidebar that unlocks new modules/parameters as the user completes simpler ones.

The "Professional Look" will be achieved through:
1. A curated color palette (Dark mode with financial "accent" colors like emerald or deep blue).
2. Clean topography (Inter or Roboto).
3. Custom Plotly themes matching the app UI.
