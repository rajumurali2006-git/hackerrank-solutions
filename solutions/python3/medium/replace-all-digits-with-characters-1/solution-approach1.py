# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/replace-all-digits-with-characters-1/problem?isFullScreen=true
# Problem     Replace All Digits with Characters 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 11:49 a.m.
# Technique   string-builder-iteration
# Time        O(n)
# Space       O(n)
# Insight     The algorithm iterates through the string, appending characters at even indices directly and calculating the shifted character for odd indices by adding the integer value of the digit to the preceding character's ASCII code.
# Interview   Before: "How would you replace digits in a string based on their preceding character?" After: "I iterate through the string in O(n) time, using the ASCII value of the character at index i-1 plus the digit at index i to compute the new character, ensuring the result never exceeds 'z'."
# Pitfalls    (1) Failing to convert the character digit at s[i] to an integer using int() before performing the addition.  (2) Incorrectly assuming the input string length is always even, though the logic handles odd-length strings by processing only even-indexed characters at the end.
# ──────────────────────────────────────────────────

s = input().strip()
result = ""
for i in range(len(s)):
  if (i % 2 == 0):
    result += s[i]
  else:
    result += chr(ord(s[i - 1]) + int(s[i]))
print(result)
