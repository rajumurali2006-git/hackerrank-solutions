# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/deleting-vowels/problem?isFullScreen=true
# Problem     Deleting-Vowels
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:36 p.m.
# ──────────────────────────────────────────────────

s = input().strip()
result = ""
for ch in s:
  if ch not in "AEIOUaeiou":
    result += ch
print(result)
