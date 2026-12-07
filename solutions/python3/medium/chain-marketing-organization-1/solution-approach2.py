# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:23 p.m.
# Technique   conditional-string-parsing
# Time        O(N)
# Space       O(N)
# Insight     The implementation calculates commissions based on the number of child members, applying a 10% rate per child for the parent and a flat 5% rate for each child.
# Interview   Before: "How do I handle the varying commission logic for parent and child members?" After: "The logic uses a conditional branch to determine if the parent has children, calculating O(N) commission based on the input list size, where N is the number of child members."
# Pitfalls    (1) The code assumes comma-separated input for children, which fails if the user provides extra spaces or different delimiters.  (2) The output format for 'Total Members' and 'Comission Details' is inconsistent between the 'Y' and 'N' branches, potentially causing test failures.  (3) The logic assumes exactly 5000 as the base amount, which is hardcoded and not derived from the input.
# ──────────────────────────────────────────────────

p = input().strip()
ch = input().strip()
if (ch == "Y"):
  names = input().split(",")
  print(f"TOTAL MEMBERS:{1 + len(names)}")
  print("COMISSION DETAILS")
  print(f"{p}: {500 * len(names)} INR")
  for n in names:
    print(f"{n.strip()}: 250 INR")
else:
  print("Total Members: 1")
  print("Comission Details")
  print(f"{p}: 250 INR")
