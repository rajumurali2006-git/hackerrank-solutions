# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/monthly-savings-calculation/problem?isFullScreen=true
# Problem     Monthly Savings Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:45 p.m.
# ──────────────────────────────────────────────────

salary, rent, food, transport = map(int, input().split())
total_expenses = rent + food + transport
monthly_savings = salary - total_expenses
annual_savings = monthly_savings * 12
print(f"Total Expenses: {total_expenses}")
print(f"Monthly Savings: {monthly_savings}")
print(f"Annual Savings: {annual_savings}")
