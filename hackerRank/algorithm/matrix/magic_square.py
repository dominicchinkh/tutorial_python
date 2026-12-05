#!/bin/python3

# HackerRank - Forming a Magic Square (formingMagicSquare)
#
# Task:
# A magic square of size n x n contains distinct positive integers from 1 to n^2
# such that every row, column, and main diagonal has the same sum (the magic
# constant). Given a 3x3 matrix `s` of integers in [1, 9], convert it into a
# 3x3 magic square with distinct digits in [1, 9] at minimal cost, where
# changing digit `a` to `b` costs |a - b|.
#
# Example:
#   s = [[5, 3, 4],
#        [1, 5, 8],
#        [6, 4, 2]]
#   Converted magic square:
#       [[8, 3, 4],
#        [1, 5, 9],
#        [6, 7, 2]]
#   Cost = |5 - 8| + |8 - 9| + |4 - 7| = 3 + 1 + 3 = 7.
#
# Function Description:
#   formingMagicSquare(s: list[list[int]]) -> int
#   - s[3][3]: 3x3 array of integers
#   Returns: minimal total cost of converting `s` into a magic square.
#
# Input Format:
#   3 lines, each containing 3 space-separated integers of row s[i].
#
# Constraints:
#   - s[i][j] in [1, 9]
#
# Sample Input 0:
#   4 9 2
#   3 5 7
#   8 1 5
#
# Sample Output 0:
#   1

# OUTPUT_PATH=/dev/stdout python3 magic_square.py

import os

def formingMagicSquare(s):
    # All 8 possible 3x3 magic squares using digits 1..9 (magic sum = 15).
    magic_squares = [
        [[8, 1, 6], [3, 5, 7], [4, 9, 2]],
        [[6, 1, 8], [7, 5, 3], [2, 9, 4]],
        [[4, 9, 2], [3, 5, 7], [8, 1, 6]],
        [[2, 9, 4], [7, 5, 3], [6, 1, 8]],
        [[8, 3, 4], [1, 5, 9], [6, 7, 2]],
        [[4, 3, 8], [9, 5, 1], [2, 7, 6]],
        [[6, 7, 2], [1, 5, 9], [8, 3, 4]],
        [[2, 7, 6], [9, 5, 1], [4, 3, 8]],
    ]

    min_cost = float("inf")

    for square in magic_squares:
        cost = sum(
            abs(s[r][c] - square[r][c])
            for r in range(3)
            for c in range(3)
        )
        if cost < min_cost:
            min_cost = cost

    return min_cost

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        s = []

        for _ in range(3):
            s.append(list(map(int, input().rstrip().split())))

        result = formingMagicSquare(s)
        fptr.write(str(result) + '\n')
