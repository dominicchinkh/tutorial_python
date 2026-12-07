#!/bin/python3

# HackerRank - Non-Divisible Subset (nonDivisibleSubset)
#
# Task:
# Given a set `S` of `n` distinct integers and a divisor `k`, find the size
# of a maximal subset S' of `S` such that the sum of any two distinct elements
# in S' is NOT evenly divisible by `k` ((a + b) % k != 0).
#
# Example:
#   S = [19, 10, 12, 10, 24, 25, 22], k = 4
#   Valid subsets include [10, 12, 25] and [19, 22, 24].
#   Maximal subset size = 3.
#
# Function Description:
#   nonDivisibleSubset(k: int, s: list[int]) -> int
#   - s[n]: an array of integers
#   - k: the divisor
#   Returns: int: the length of the longest subset of `S` meeting the criteria.
#
# Input Format:
#   Line 1: two space-separated integers n and k
#   Line 2: n space-separated integers S[i], the unique values of the set
#
# Constraints:
#   - 1 <= n <= 10^5
#   - 1 <= k <= 100
#   - 1 <= S[i] <= 10^9
#   - All of the given numbers are distinct.
#
# Sample Input:
#   4 3
#   1 7 2 4
#
# Sample Output:
#   3

# python3 non_divisible_subset.py

import os

# When a problem has a pairwise condition f(a, b) and large n, ask two quick
# questions before touching sums or combinations:
#
# 1. Can I collapse elements into equivalence classes? Here, two numbers with
#    the same x % k behave identically for divisibility by k.
#
# 2. Which buckets are allowed together, and which are mutually exclusive? Once
#    you group by remainder 0..k-1, it stops being a combinatorics/sum problem
#    and turns into picking from non-conflicting buckets.

# Tracing Sample Input:
# - k = 3, s = [1, 7, 2, 4]:
#   - Remainders mod 3: 1 % 3 = 1, 7 % 3 = 1, 2 % 3 = 2, 4 % 3 = 1
#     -> rem_count = [0, 3, 1].
#   - Remainder 0: 0 added.
#   - r = 1 (complements 1 and 2): max(3, 1) = 3 added.
#   - k is odd, so no middle remainder.
#   - Result: 3 (e.g., picking 7, 2, 4 avoids any pair summing to a multiple
#     of 3).

def nonDivisibleSubset(k: int, s: list[int]) -> int:
    
    # Edge case: if k == 1, any sum is divisible by 1, so only 1 element can be picked.
    if k == 1:
        return 1

    # Count how many elements in `s` fall into each remainder bucket 0..k-1.
    rem_count = [0] * k
    for num in s:
        rem_count[num % k] += 1

    # At most one element with remainder 0 can be included (0 + 0 is divisible by k).
    total = 1 if rem_count[0] > 0 else 0

    # For complementary remainders `r` and `k - r`, pick whichever bucket is larger.
    for r in range(1, (k + 1) // 2):
        total += max(rem_count[r], rem_count[k - r])

    # When `k` is even, remainder `k // 2` pairs with itself to sum to `k`,
    # so at most one element from that bucket can be included.
    if k % 2 == 0 and rem_count[k // 2] > 0:
        total += 1

    return total

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        n, k = map(int, input().rstrip().split())
        s = list(map(int, input().rstrip().split()))

        result = nonDivisibleSubset(k, s)
        fptr.write(str(result) + '\n')
