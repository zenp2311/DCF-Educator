# Product Overview: DCF Scholar

## The Problem
Undergraduate finance students often struggle with the "mental model" of DCF. Excel spreadsheets can be overwhelming and opaque, hiding the relationship between inputs and outputs behind cell formulas. There is a need for an interactive, progressive tool that reveals the mechanics of valuation.

## Success Looks Like
- **Smooth Interaction**: Real-time updates of valuations and charts without lag.
- **Professional Aesthetics**: A premium feel that inspires confidence in the data.
- **Educational Progression**: A "Learning Path" that starts with simple inputs (FCF, $g$, $r$) and gradually introduces WACC, Terminal Value, and Multi-stage growth.
- **Demonstrable Learning**: Users can visualize sensitivity analysis and understand how "Value" responds to "Assumptions."

## How We'd Know We're Wrong
- Users find the app "too simple" and don't learn the specifics (e.g., WACC calculation details).
- The transition between educational levels feels jarring or poorly explained.

## Building On (Existing Foundations)
- **Streamlit**: Core UI framework for interactivity.
- **Plotly**: For professional, interactive visualization of cash flows and sensitivity.
- **numpy-financial**: For standardized financial calculations.
- **uv**: For modern, fast Python package and environment management.

## The Unique Part
- **Progressive Disclosure**: Features and complexity unlock as the user interacts with the app, preventing cognitive overload.
- **Dynamic Sensitivity Matrix**: A real-time heatmap showing how changes in growth and discount rates affect intrinsic value.

## Tech Stack
- **UI**: Streamlit
- **Calculations**: Python (numpy-financial, pandas)
- **Package Management**: uv (to be installed)
- **Visualization**: Plotly

## System Context

```mermaid
graph LR
    User[Student] --> App[DCF Scholar]
    App --> Calc[Valuation Engine]
    App --> UI[Interactive Dashboard]
    Calc --> NP[numpy-financial]
    UI --> Plotly[Dynamic Charts]
```
