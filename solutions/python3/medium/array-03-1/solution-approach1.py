# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/array-03-1/problem?isFullScreen=true
# Problem     Array-03
# Difficulty  Medium
# Subdomain   N/A
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-09, 03:23 p.m.
# Technique   built-in-max-function
# Time        O(n)
# Space       O(n)
# Insight     The program reads n integers into a list and utilizes the built-in max function to identify the largest value.
# Interview   Before: "I would iterate through the array manually to find the maximum." After: "Using Python's built-in max function is more idiomatic and efficient, achieving O(n) time complexity while handling the input size n provided in the first line."
# Pitfalls    (1) The input format requires reading n separate lines for the array elements, which may fail if the input is provided on a single line.  (2) The code assumes n is a positive integer and will crash if n is zero or negative due to the range function behavior.
# ──────────────────────────────────────────────────

n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
a=max(arr)
print(f"Max={a}")
