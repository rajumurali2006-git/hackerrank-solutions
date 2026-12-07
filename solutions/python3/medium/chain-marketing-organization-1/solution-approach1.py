# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:16 p.m.
# Technique   conditional-branching-string-parsing
# Time        O(N)
# Space       O(N)
# Insight     The implementation calculates commissions based on the number of child members, applying a 10% rate per child for the parent and a flat 5% rate for each child.
# Interview   Before: "How do you handle the commission logic for different hierarchy sizes?" After: "I use a conditional branch to distinguish between a single member and a parent-child structure, ensuring O(N) time complexity to process the comma-separated child list."
# Pitfalls    (1) The code assumes the input format strictly follows the comma-separated structure when choice is Y, which may fail if the input contains unexpected whitespace or empty strings.  (2) The output format for the header and commission details varies between the Y and N branches, which might cause issues if the grading system expects case-sensitive consistency.
# ──────────────────────────────────────────────────

parent = input().strip()
choice = input().strip()
if (choice == "Y"):
  children = [c.strip() for c in input().split(",")]
  total_members = 1 + len(children)
  parent_comm = 500 * len(children)
  print(f"TOTAL MEMBERS:{total_members}")
  print("COMISSION DETAILS")
  print(f"{parent}: {parent_comm} INR")
  for c in children:
    print(f"{c}: 250 INR")
else:
  print("Total Members: 1")
  print("Comission Details")
  print(f"{parent}: 250 INR")
