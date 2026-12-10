# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-04-1/problem?isFullScreen=true
# Problem     Second largest element
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 01:56 p.m.
# ──────────────────────────────────────────────────

n = int(input())
arr = [int(input()) for _ in range(n)]
arr.sort()
print("The Second Largest Number is", arr[-2])
