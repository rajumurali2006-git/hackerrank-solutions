# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Second largest element
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:44 p.m.
# ──────────────────────────────────────────────────

n = int(input())
a = []
while len(a) < n:
    a += list(map(int, input().split()))
m = max(a)
s = max(x for x in a if x < m)
print("The Second Largest Number is", s)
