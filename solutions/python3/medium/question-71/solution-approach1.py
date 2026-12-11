# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/question-71/problem?isFullScreen=true
# Problem     Fuel Consumption
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:18 p.m.
# ──────────────────────────────────────────────────

liters = float(input())
distance = float(input())

if liters <= 0 or distance <= 0:
    print("Invalid Input")
else:
    l100 = (liters / distance) * 100
    mpg = (distance * 0.6214) / (liters * 0.2642)
    print("Liters/100KM")
    print(f"{l100:.2f}")
    print("Miles/gallons")
    print(f"{mpg:.2f}")
