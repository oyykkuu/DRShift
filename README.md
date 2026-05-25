# DRShift — F1 Race Strategy Analysis Platform

**DRShift** is a data-driven F1 race strategy analysis platform built to replicate the analytical workflow of a real race strategy engineer. The platform breaks down real Grand Prix weekends lap by lap — examining qualifying gaps, tyre strategies, pit stop timing, and alternative scenarios — to answer one core question: were the right decisions made, and if not, what should have happened instead?

## What DRShift Does

Each analysis on DRShift follows a structured methodology used by real F1 strategy departments:

- **Qualifying Analysis** — sector-by-sector breakdown of where time was gained or lost
- **Race Strategy Review** — lap time progression, tyre compound performance, and pit stop timing evaluation
- **Scenario Modeling** — Monte Carlo simulation to test alternative strategies across thousands of iterations
- **Data Visualization** — interactive charts built from real telemetry data via the FastF1 API

## Methodology

All telemetry data is sourced via the **FastF1 Python API**, which provides access to official F1 timing data including lap times, sector times, tyre compounds, and pit stop information. Monte Carlo simulations model real-world variability in pit loss time and lap time consistency using normal distributions derived from actual clean stint data.

## Tech Stack

- **Data:** FastF1 API, Python, Pandas, NumPy
- **Simulation:** Monte Carlo
- **Visualization:** Chart.js, Matplotlib
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Hosting:** GitHub Pages

## About

DRShift is a personal project built to demonstrate race strategy analysis skills and data-driven thinking in a motorsport context. New race analyses will be added throughout the season.
