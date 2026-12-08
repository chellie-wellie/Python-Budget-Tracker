# Updated Personal Budget & Expense Calculator (Python)
A command line personal finance tool built in Python to track income, categorize expenses, and calculate budget.

## Overview
This application prompts users to enter five core income and expense categories along with their allocated dollar amounts. Once all entries are recorded, the program computes total income, total expenses, and outputs a final budget score.

## Current Features
* **Structured Category Tracking:** Collects and pairs 5 distinct income and expense categories with user-defined dollar amounts using `for` loops and lists/arrays.
* **Automated Budget Scoring:** Calculates overall cash flow and provides an immediate financial summary in the terminal.
* **Lightweight & Fast:** Runs directly in any standard Python 3 terminal with zero external dependencies.

## Technologies Used
* **Python 3**

## How to Run Locally
1. Clone or download this repository to your computer.
2. Open the project folder in your terminal or VS Code.
3. Run the script using:
   ```bash
   python VERY-BASIC-budget-tracker.py
   ```

## Planned Upgrades (Roadmap)
* **Dynamic Category Entry:** Upgrade from fixed 5-category `for` loops to a flexible `while` loop so users can log an unlimited number of custom categories.

* **Graphical User Interface (GUI):** Build an interactive desktop interface (using Python `Tkinter` or `Streamlit`) to replace terminal text prompts.

* **Data Visualization:** Generate side-by-side pie charts (using `Matplotlib`) to visually break down where income originates and where expenses are allocated.

* **Focus Mode Audio:** Add optional background lo-fi/ambient music playback
