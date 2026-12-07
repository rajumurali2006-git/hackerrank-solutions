# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/score-of-string/problem?isFullScreen=true
# Problem     Score of String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:03 p.m.
# ──────────────────────────────────────────────────

s = input().strip()
b = 0
for i in range(len(s) - 1):
  b += abs(ord(s[i]) - ord(s[i + 1]))
print(b)
