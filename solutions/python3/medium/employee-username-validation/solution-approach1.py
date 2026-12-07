# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/employee-username-validation/problem?isFullScreen=true
# Problem     Employee Username Validation
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 01:55 p.m.
# Technique   membership-operator-check
# Time        O(N)
# Space       O(N)
# Insight     The program determines username validity by checking for the existence of a space character within the input string using the membership operator.
# Interview   Before: "How would you validate a string for forbidden characters?" After: "I would use the membership operator to check for the presence of a space in O(N) time, where N is the string length, ensuring the username meets the company's requirement of no spaces."
# Pitfalls    (1) Failing to account for the input containing only spaces, which is correctly identified as invalid by the membership operator.  (2) Assuming the input might contain other whitespace characters like tabs or newlines, which are not explicitly defined as invalid by the problem statement.
# ──────────────────────────────────────────────────

s = input()
if " " in s:
  print("Invalid Username")
else:
  print("Valid Username")
