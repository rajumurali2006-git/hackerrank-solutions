# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 11:59 a.m.
# Technique   reverse-linear-scan-max-tracking
# Time        O(n)
# Space       O(n)
# Insight     The algorithm identifies leaders by traversing the array in reverse and printing elements that exceed the current running maximum.
# Interview   Before: "How do you find elements greater than all elements to their right?" After: "By scanning from right to left in O(n) time, we maintain a running maximum and print each element that updates it, effectively identifying all leaders in a single pass."
# Pitfalls    (1) The code prints the last element unconditionally, which may be incorrect if the problem definition implies only elements strictly greater than all subsequent elements are leaders.  (2) The output format requires a specific prefix string that must match the problem statement exactly to pass automated tests.  (3) The logic assumes the input array is non-empty, which may cause an index error if n is zero.
# ──────────────────────────────────────────────────

n = int(input())
arr = list(map(int, input().split()))
print("The Best Leaders are", end=" ")
max_val = arr[n - 1]
print(max_val, end=" ")
i = n - 2
while i >= 0:
    if arr[i] > max_val:
        max_val = arr[i]
        print(max_val, end=" ")
    i -= 1
