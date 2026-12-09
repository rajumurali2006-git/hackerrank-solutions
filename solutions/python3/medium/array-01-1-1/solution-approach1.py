# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:38 p.m.
# ──────────────────────────────────────────────────

n = int(input())
even = 0
odd = 0
for i in range(n):
    x = int(input())
    if x % 2 == 0:
        even += 1
    else:
        odd += 1
print("Odd:", odd)
print("Even:", even)
