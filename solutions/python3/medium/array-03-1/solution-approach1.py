# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-03-1/problem?isFullScreen=true
# Problem     Array-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:23 p.m.
# ──────────────────────────────────────────────────

n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
a=max(arr)
print(f"Max={a}")
