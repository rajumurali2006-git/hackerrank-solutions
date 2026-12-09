# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:11 p.m.
# ──────────────────────────────────────────────────

import math
data = list(map(int, input().split()))
n = data[0]
arr = data[1:n + 1]
while len(arr) < n:
    arr.extend(map(int, input().split()))
squares = [x for x in arr if x >= 0 and math.isqrt(x) ** 2 == x]
print("The Perfect Square Values are", *squares)
print(f"The Number of Perfect Squares are {len(squares)}")
print(f"The Sum of Perfect Square is {sum(squares)}")
