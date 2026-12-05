#!/bin/python3

# HackerRank - Between Two Sets (getTotalX)
#
# Task:
# Given two integer arrays a[n] and b[m], count how many integers x satisfy
# both conditions:
#   1. Every element of `a` is a factor of x (x % a[i] == 0 for all i).
#   2. x is a factor of every element of `b` (b[j] % x == 0 for all j).
#
# Example:
#   a = [2, 6]
#   b = [24, 36]
#   Valid numbers between the sets: 6 and 12 (count = 2)
#   - For 6:  6%2=0, 6%6=0, 24%6=0, 36%6=0
#   - For 12: 12%2=0, 12%6=0, 24%12=0, 36%12=0
#
# Function Signature:
#   getTotalX(a: list[int], b: list[int]) -> int
#
# Input Format:
#   Line 1: two space-separated integers n and m
#   Line 2: n space-separated integers a[i] (0 <= i < n)
#   Line 3: m space-separated integers b[j] (0 <= j < m)
#
# Constraints:
#   - 1 <= n, m <= 10
#   - 1 <= a[i] <= 100
#   - 1 <= b[j] <= 100
#
# Output Format:
#   Print a single integer: the count of numbers between the two sets.
#
# Sample Input:
#   2 3
#   2 4
#   16 32 96
#
# Sample Output:
#   3

# python3 between_two_sets.py

import math
from functools import reduce

# Why LCM + GCD Works:
# A candidate integer x satisfies both conditions if and only if:
#   1. Every element of a divides x <=> x is a multiple of L = lcm(a).
#   2. x divides every element of b <=> x is a divisor of G = gcd(b).
#
# Therefore, valid numbers x are the multiples of L that divide G—which only
# exist when G % L == 0, and every such x is a multiple of L dividing G
# (equivalently, a divisor of G // L).

def lcm(x: int, y: int) -> int:
    return math.lcm(x, y)

def getTotalX(a: list[int], b: list[int]) -> int:
    lcm_a = reduce(lcm, a)
    gcd_b = reduce(math.gcd, b)

    if gcd_b % lcm_a != 0:
        return 0

    count = 0
    multiple = lcm_a
    
    while multiple <= gcd_b:
        if gcd_b % multiple == 0:
            count += 1
        multiple += lcm_a

    return count


if __name__ == "__main__":
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    print(getTotalX(a, b))
