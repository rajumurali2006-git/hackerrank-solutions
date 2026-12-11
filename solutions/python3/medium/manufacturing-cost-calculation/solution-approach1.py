# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/manufacturing-cost-calculation/problem?isFullScreen=true
# Problem     Manufacturing Cost Calculation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:51 p.m.
# ──────────────────────────────────────────────────

quantity, raw_material, labour, packaging = map(int, input().split())
cost_per_product = raw_material + labour + packaging
total_cost = cost_per_product * quantity
print(f"Cost Per Product: {cost_per_product}") 
print(f"Total Manufacturing Cost: {total_cost}")
