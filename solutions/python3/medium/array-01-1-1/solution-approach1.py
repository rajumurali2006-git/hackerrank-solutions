# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 01:38 p.m.
# Technique   single-pass-counter
# Time        O(n)
# Space       O(1)
# Insight     The algorithm iterates through the input stream exactly n times, incrementing separate counters based on the parity of each integer.
# Interview   Before: "How would you count parity in a stream?" After: "I would use two counters and a single pass, resulting in O(n) time and O(1) space, which handles the input size n efficiently."
# Pitfalls    (1) The input format requires reading n integers individually, which fails if the input is provided as a single space-separated line instead of separate lines.  (2) The code assumes n is non-negative, which may cause issues if the input size is negative or malformed.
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
