# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:16 p.m.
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
