# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04/problem?isFullScreen=true
# Problem     Array-04
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 12:04 p.m.
# ──────────────────────────────────────────────────

n = int(input())
a = [int(x) for x in input().split() if 10 <= int(x) <= 99]
print(f"The rose he chose from the box is {max(a)}" if a else "Roses are not Found")
