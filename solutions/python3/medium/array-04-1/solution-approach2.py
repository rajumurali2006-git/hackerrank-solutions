# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Second largest element
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:56 p.m.
# Technique   sorting-based-selection
# Time        O(N log N)
# Space       O(N)
# Insight     The algorithm sorts the input array in ascending order and selects the second-to-last element to identify the second-largest value.
# Interview   Before: "I would iterate through the array twice to find the maximum and then the second maximum." After: "Sorting the array in O(N log N) time allows for a simple index-based retrieval of the second-largest element, assuming the input size is at least two."
# Pitfalls    (1) The code fails if the input array contains fewer than two elements, causing an IndexError.  (2) The solution assumes the second-largest element is distinct from the largest, which may not hold if the array contains duplicate maximum values.
# ──────────────────────────────────────────────────

n = int(input())
arr = [int(input()) for _ in range(n)]
arr.sort()
print("The Second Largest Number is", arr[-2])
