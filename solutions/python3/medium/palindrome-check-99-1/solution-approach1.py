# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/palindrome-check-99-1/problem?isFullScreen=true
# Problem     Palindrome Check 99
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 08:37 p.m.
# ──────────────────────────────────────────────────

s = input().strip()
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
