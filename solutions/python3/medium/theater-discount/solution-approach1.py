# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/theater-discount/problem?isFullScreen=true
# Problem     Theater Discount
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:16 p.m.
# ──────────────────────────────────────────────────

import sys

parts = sys.stdin.read().split()
tickets = int(parts[0])
refreshment = parts[1]
coupon = parts[2]
ticket_type = parts[3]

if tickets < 5 or tickets > 40:
    print("Minimum of 5 and Maximum of 40 tickets")
elif ticket_type != "k" and ticket_type != "q":
    print("Invalid Input")
else:
    if ticket_type == "k":
        cost = tickets * 75
    else:
        cost = tickets * 150

    if tickets > 20:
        cost = cost - (cost * 0.10)

    if coupon == "y":
        cost = cost - (cost * 0.02)

    if refreshment == "y":
        cost = cost + (tickets * 50)

    print(f"Ticket cost:{cost:.2f}")
