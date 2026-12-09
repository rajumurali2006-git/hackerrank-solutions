# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-02-1-1/problem?isFullScreen=true
# Problem     Array-02
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 02:40 p.m.
# Technique   reverse-index-iteration
# Time        O(n)
# Space       O(n)
# Insight     The program reads n integers into a list and iterates backwards from index n-1 to 0 to print the elements in reverse order.
# Interview   Before: "How would you reverse an array?" After: "I would iterate from the last index down to zero, which takes O(n) time and O(n) space to store the input array, ensuring the output matches the required format."
# Pitfalls    (1) The loop range(n - 1, -1, -1) correctly includes index 0, but using range(n - 1, 0, -1) would incorrectly omit the first element.  (2) The input format requires reading n separate lines for array elements, which fails if the input provides all elements on a single line.
# ──────────────────────────────────────────────────

n = int(input())
arr = []
for i in range(n):
    arr.append(int(input()))
print("Reversed array is:")
for i in range(n - 1, -1, -1):
    print(arr[i])
