# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/employee-salary-calculation-5/problem?isFullScreen=true
# Problem     Employee Salary Calculation 5
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:40 p.m.
# ──────────────────────────────────────────────────

import sys
tokens = sys.stdin.read().split()
if len(tokens) >= 4:
    basic = int(tokens[0])
    hra = int(tokens[1])
    da = int(tokens[2])
    tax = int(tokens[3])
    gross_salary = basic + hra + da
    net_salary = gross_salary - tax
    print(f"Gross Salary: {gross_salary} ")
    print(f"Net Salary: {net_salary}")
