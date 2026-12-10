# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-05/problem?isFullScreen=true
# Problem     Array Mean
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:00 p.m.
# ──────────────────────────────────────────────────

n = int(input())
arr = list(map(int, input().split()))
mean = sum(arr) / n
print(f"Mean:{mean:.2f}")
