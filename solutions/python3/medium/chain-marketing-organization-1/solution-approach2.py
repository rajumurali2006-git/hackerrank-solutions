# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true
# Problem     Chain Marketing Organization 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 02:23 p.m.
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
