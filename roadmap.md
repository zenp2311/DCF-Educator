# Roadmap

Building on: **Streamlit**, **numpy-financial**, **Plotly**, and **uv**.

## Sections

### 1. Environment & App Shell
Set up the `uv` environment and create the professional Streamlit multi-page layout with navigation.

### 2. Module 1: Basic DCF Interactive
Implement a single-stage DCF with sliders for basic inputs and an interactive Plotly projection chart.

### 3. Module 2: WACC & Multi-stage Growth
Add a calculator for Cost of Equity/Debt and implement terminal value logic using the Gordon Growth Model.

### 4. Module 3: Sensitivity Explorer
Create the dynamic heatmap matrix showing how valuation changes across a range of growth and discount rates.

## Dependencies

```mermaid
graph TD
    S1[Section 1: App Shell] --> S2[Section 2: Basic DCF]
    S2 --> S3[Section 3: Advanced Calc]
    S3 --> S4[Section 4: Sensitivity Matrix]
```

_Build order: Start with Section 1 (App Shell). Each section will be demo-ready._
