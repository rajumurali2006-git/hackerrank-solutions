# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/age-calculation-2/problem?isFullScreen=true
# Problem     Age Calculation 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:43 p.m.
# ──────────────────────────────────────────────────

age = int(input())
months = age * 12
weeks = age * 52
days = age * 365
print(f"Age in Months: {months}") 
print(f"Age in Weeks: {weeks}") 
print(f"Age in Days: {days}")
