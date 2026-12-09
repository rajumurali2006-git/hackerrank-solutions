# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:40 p.m.
# ──────────────────────────────────────────────────

n = int(input())
arr = []
for i in range(n):
    arr.append(int(input()))
print("Reversed array is:")
for i in range(n - 1, -1, -1):
    print(arr[i])
