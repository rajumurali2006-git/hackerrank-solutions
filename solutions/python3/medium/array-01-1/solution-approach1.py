# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-01-1/problem?isFullScreen=true
# Problem     Array-01
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 11:59 a.m.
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
