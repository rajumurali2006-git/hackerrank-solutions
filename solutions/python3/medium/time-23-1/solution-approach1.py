# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-03-conditional-statement/challenges/time-23-1/problem?isFullScreen=true
# Problem     Time 23
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 04:19 p.m.
# ──────────────────────────────────────────────────

hours = int(input())
minutes = int(input())
seconds = int(input())
minutes = minutes + (seconds // 60)
seconds = seconds % 60
hours = hours + (minutes // 60)
minutes = minutes % 60
print("Total Number of hours is", hours)
print("Total Number of minutes is", minutes)
print("Total Number of seconds is", seconds)
