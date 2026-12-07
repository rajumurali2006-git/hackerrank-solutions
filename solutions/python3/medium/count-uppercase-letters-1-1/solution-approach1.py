# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-uppercase-letters-1-1/problem?isFullScreen=true
# Problem     Count Uppercase Letters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:52 p.m.
# ──────────────────────────────────────────────────

a=input()
count = 0
for ch in a:
    if ch.isupper():
        count += 1
print(count)
