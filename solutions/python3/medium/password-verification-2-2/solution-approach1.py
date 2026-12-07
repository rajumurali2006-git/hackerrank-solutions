# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/password-verification-2-2/problem?isFullScreen=true
# Problem     Password verification 2
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 12:30 p.m.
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
