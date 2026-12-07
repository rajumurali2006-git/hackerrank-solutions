# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/difference-of-the-character/problem?isFullScreen=true
# Problem     Difference of the character
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 08:29 p.m.
# ──────────────────────────────────────────────────

s = input()

a = s.count('*')
b = s.count('#')

d = a - b

if d == 0:
    result = "0"
elif abs(d) % 2 == 0:
    result = str(abs(d)).zfill(2)
else:
    result = str(abs(d)).zfill(3)

if d < 0:
    result = "-" + result

print("The Difference of the character in the given string:", result)
