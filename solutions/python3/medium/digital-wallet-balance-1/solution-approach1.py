# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-02/challenges/digital-wallet-balance-1/problem?isFullScreen=true
# Problem     Digital Wallet Balance 1
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-11, 03:48 p.m.
# ──────────────────────────────────────────────────

balance, t1, t2, t3 = map(int, input().split())
total_transactions = t1 + t2 + t3
remaining_balance = balance - total_transactions
print(f"Total Transactions: {total_transactions}") 
print(f"Remaining Balance: {remaining_balance}")
