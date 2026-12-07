# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/character-replace-1/problem?isFullScreen=true
# Problem     Character replace 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:29 p.m.
# Technique   linear-scan-string-reconstruction
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the input string once, appending the swapped character or the original character to a new string based on the provided mapping.
# Interview   Before: "I could use a dictionary to map characters for replacement." After: "A linear scan with O(n) time and O(n) space is sufficient, as the problem requires swapping occurrences of two specific characters while preserving others."
# Pitfalls    (1) Failing to handle the case where the input string is null as specified in the note.  (2) Assuming the characters ch1 and ch2 are always distinct, which would lead to incorrect output if they are the same.  (3) Neglecting to return the string unchanged if neither character is present in the input string.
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
