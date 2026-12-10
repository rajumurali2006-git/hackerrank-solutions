# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/third-largest-element-4-3/problem?isFullScreen=true
# Problem     Third Largest Element 4
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 02:46 p.m.
# ──────────────────────────────────────────────────

n = int(input())
a = sorted(set(map(int, input().split())))
if (len(a) >= 3):
    print(a[-3])
else:
    print(-1)
