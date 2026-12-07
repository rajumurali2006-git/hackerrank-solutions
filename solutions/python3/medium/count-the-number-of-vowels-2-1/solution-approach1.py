# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/count-the-number-of-vowels-2-1/problem?isFullScreen=true
# Problem     Count the Number of Vowels 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:46 p.m.
# ──────────────────────────────────────────────────

a = input()
count = 0
for ch in a:
  if (ch in "AEIOUaeiou"):
    count += 1
print(count)
