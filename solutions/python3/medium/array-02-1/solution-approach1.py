# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:11 p.m.
# Technique   list-comprehension-isqrt-filter
# Time        O(N)
# Space       O(N)
# Insight     The implementation identifies perfect squares by verifying that the square of the integer square root of each non-negative element equals the original value.
# Interview   Before: "How would you identify perfect squares in an array?" After: "I would iterate through the array and use math.isqrt to check if the square of the root matches the original value, achieving O(N) time complexity and O(N) space complexity to store the results."
# Pitfalls    (1) Failing to handle negative numbers, which would cause math.isqrt to raise a ValueError.  (2) Assuming the input array is provided on a single line, ignoring the while loop that handles multi-line input.  (3) Misinterpreting the problem as requiring the square root to be present in the array, rather than identifying the perfect squares themselves.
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
