#!/bin/python3

# HackerRank - Picking Numbers (pickingNumbers)
#
# Task:
# Given an array of integers `a`, find the maximum length of a chosen subset/
# multiset of elements where the absolute difference between any two chosen
# elements is less than or equal to 1 (|x - y| <= 1).
#
# Example:
#   a = [1, 1, 2, 2, 4, 4, 5, 5, 5]
#   Valid groups: [1, 1, 2, 2] (length 4) and [4, 4, 5, 5, 5] (length 5).
#   Maximum length = 5.
#
# Function Description:
#   pickingNumbers(a: list[int]) -> int
#   - a[n]: an array of integers
#   Returns: int: the length of the longest subarray/multiset meeting the
#   criterion.
#
# Input Format:
#   Line 1: integer n, the size of array a
#   Line 2: n space-separated integers a[i]
#
# Constraints:
#   - 2 <= n <= 100
#   - 0 < a[i] < 100
#   - The answer will be >= 2.
#
# Sample Input 0:
#   6
#   4 6 5 3 3 1
#
# Sample Output 0:
#   3

# OUTPUT_PATH=/dev/stdout python3 picking_numbers.py

import os

from collections import Counter

def pickingNumbers(a: list[int]) -> int:
    
    # Count how many times each integer appears in `a`.
    freq = Counter(a)

    # Any group of elements with diff <= 1 can only use at most two neighboring
    # numbers (like `x` and `x + 1`), because `x` and `x + 2` are 2 apart.
    # Summing counts of `x` and `x + 1` finds the largest group starting at `x`
    # (and when we hit `x - 1`, it checks the group ending at `x`)
    
    best = 0
    
    for x, count in freq.items():
        best = max(best, count + freq.get(x + 1, 0))

    return best

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        n = int(input().strip())
        a = list(map(int, input().rstrip().split()))

        result = pickingNumbers(a)
        fptr.write(str(result) + '\n')
