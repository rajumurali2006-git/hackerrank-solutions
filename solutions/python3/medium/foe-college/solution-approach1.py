# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/foe-college/problem?isFullScreen=true
# Problem     FOE college
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:21 p.m.
# ──────────────────────────────────────────────────

cse = int(input())
ece = int(input())
mech = int(input())

if cse < 0 or ece < 0 or mech < 0:
    print("Input is Invalid")
elif cse == ece and ece == mech:
    print("None of the department has got the highest placement")
else:
    highest = cse
    if ece > highest:
        highest = ece
    if mech > highest:
        highest = mech

    print("Highest Placement:")
    if cse == highest:
        print("CSE")
    if ece == highest:
        print("ECE")
    if mech == highest:
        print("MECH")
