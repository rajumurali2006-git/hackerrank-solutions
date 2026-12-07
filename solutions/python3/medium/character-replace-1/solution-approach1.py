# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/character-replace-1/problem?isFullScreen=true
# Problem     Character replace 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:29 p.m.
# ──────────────────────────────────────────────────

s = input().strip()
c1 = input().strip()
c2 = input().strip()
out = ""
for ch in s:
  if (ch == c1):
    out += c2
  elif (ch == c2):
    out += c1
  else:
    out += ch
print(out)
