# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Second largest element
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:44 p.m.
# Technique   max-filtering-comprehension
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies the global maximum and then performs a second pass to find the largest value strictly less than that maximum.
# Interview   Before: "I would sort the array and pick the second to last element." After: "Sorting takes O(n log n), but we can achieve O(n) by finding the maximum first, then filtering for the largest value smaller than it, which handles duplicates correctly."
# Pitfalls    (1) The code fails if all elements in the array are identical, as the generator expression for the second maximum will be empty.  (2) The input reading logic assumes the total count of integers provided across multiple lines will eventually reach n, which may hang if input is insufficient.
# ──────────────────────────────────────────────────

n = int(input())
a = []
while len(a) < n:
    a += list(map(int, input().split()))
m = max(a)
s = max(x for x in a if x < m)
print("The Second Largest Number is", s)
