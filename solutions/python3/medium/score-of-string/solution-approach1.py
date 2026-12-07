# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/score-of-string/problem?isFullScreen=true
# Problem     Score of String
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:06 p.m.
# Technique   linear-scan-adjacent-difference
# Time        O(n)
# Space       O(1)
# Insight     The algorithm iterates through the string once, accumulating the absolute difference of ASCII values between each character and its immediate successor.
# Interview   Before: "How would you calculate the total score of a string based on adjacent character differences?" After: "I iterate through the string once, calculating the absolute difference of ASCII values for each pair, resulting in O(n) time and O(1) space complexity, which handles the minimum length of 2 correctly."
# Pitfalls    (1) Accessing index i+1 without limiting the range to len(s)-1 causes an IndexError.  (2) Failing to use the absolute value function results in incorrect scores when the second character has a lower ASCII value.
# ──────────────────────────────────────────────────

s = input().strip()
b = 0
for i in range(len(s) - 1):
  b += abs(ord(s[i]) - ord(s[i + 1]))
print(b)
