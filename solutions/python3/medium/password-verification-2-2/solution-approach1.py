# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/password-verification-2-2/problem?isFullScreen=true
# Problem     Password verification 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:30 p.m.
# Technique   boolean-predicate-validation
# Time        O(n)
# Space       O(1)
# Insight     The implementation validates the password by checking length, starting character, forbidden symbols, and the presence of required character types using short-circuiting logical operators.
# Interview   Before: "How would you validate these password constraints?" After: "I check the length, starting character, and character composition in O(n) time. The key is ensuring the first character is not a digit and that no spaces or slashes exist, as these are specific invalidating conditions."
# Pitfalls    (1) Failing to check the starting character constraint, which explicitly forbids a numeric digit at index zero.  (2) Overlooking the requirement to exclude both spaces and slashes, as both are explicitly forbidden in the password string.  (3) Assuming the password must contain only alphanumeric characters, whereas the problem only restricts specific characters and requires at least one digit and one capital letter.
# ──────────────────────────────────────────────────

s = input().rstrip("\r\n")
if (
    len(s) >= 4
    and not s[0].isdigit()
    and " " not in s
    and "/" not in s
    and any(c.isdigit() for c in s)
    and any(c.isupper() for c in s)
):
    print("Your Password is Valid")
else:
    print("Your Password is Invalid")
