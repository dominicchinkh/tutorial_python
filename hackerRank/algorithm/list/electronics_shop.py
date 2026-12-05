#!/bin/python3

# HackerRank - Electronics Shop (getMoneySpent)
#
# Task:
# Given keyboard prices (`keyboards[n]`), USB drive prices (`drives[m]`), and
# a budget `b`, find the maximum total cost of buying one keyboard and one USB
# drive without exceeding `b`. Return -1 if no valid pair can be afforded.
#
# Example:
#   b = 60
#   keyboards = [40, 50, 60]
#   drives = [5, 8, 12]
#   Affordable pairs: 40 + 12 = 52 and 50 + 8 = 58.
#   Maximum spend = 58.
#
# Function Description:
#   getMoneySpent(keyboards: list[int], drives: list[int], b: int) -> int
#   - keyboards[n]: keyboard prices
#   - drives[m]: USB drive prices
#   - b: budget
#   Returns: maximum amount spent, or -1 if buying both is impossible.
#
# Input Format:
#   Line 1: three space-separated integers b, n, and m
#   Line 2: n space-separated integers keyboard[i]
#   Line 3: m space-separated integers drives[j]
#
# Constraints:
#   - 1 <= n, m <= 1000
#   - 1 <= b <= 10^6
#   - Item prices are in [1, 10^6]
#
# Sample Input 0:
#   10 2 3
#   3 1
#   5 2 8
#
# Sample Output 0:
#   9

# Sorted two-pointer scan: Sort keyboards ascending and drives descending. Start
# i = 0 (cheapest keyboard) and j = 0 (most expensive drive):
# - If k + d > b: advance j to try a cheaper drive.
# - If k + d <= b: update best = max(best, k + d) and advance i to try a more
#   expensive keyboard (since any cheaper drive with the current keyboard would
#   give a smaller sum).

# OUTPUT_PATH=/dev/stdout python3 electronics_shop.py

import os

def getMoneySpent(keyboards: list[int], drives: list[int], b: int) -> int:
    keyboards_sorted = sorted(keyboards)
    drives_sorted    = sorted(drives, reverse=True)

    best = -1
    i = 0
    j = 0

    while i < len(keyboards_sorted) and j < len(drives_sorted):
        total = keyboards_sorted[i] + drives_sorted[j]
        if total > b:
            j += 1
        else:
            if total > best:
                best = total
            i += 1

    return best

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        b, n, m   = map(int, input().split())
        keyboards = list(map(int, input().rstrip().split()))
        drives    = list(map(int, input().rstrip().split()))

        moneySpent = getMoneySpent(keyboards, drives, b)
        fptr.write(str(moneySpent) + '\n')
