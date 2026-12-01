#!/bin/python3

# HackerRank - Matrix Script
# https://www.hackerrank.com/challenges/matrix-script/problem
#
# Task:
# Given an N x M matrix of strings containing alphanumeric characters [A-Z, a-z, 0-9],
# spaces, and symbols (!, @, #, $, %, &):
#   1. Read column by column from top to bottom, left to right, and join characters.
#   2. Replace any symbols or spaces that appear *between* two alphanumeric
#      characters with a single space (' ').
#   3. Keep trailing symbols/spaces after the last alphanumeric character intact.
#
# Input Format:
#   Line 1: space-separated integers N (rows) and M (columns)
#   Next N lines: each row string of length M
#
# Sample Input:
#   7 3
#   Tsi
#   h%x
#   i #
#   sM
#   $a
#   #t%
#   ir!
#
# Sample Output:
#   This is Matrix# %!

# python3 matrix.py

import re

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    m = int(first_multiple_input[1])

    matrix = []

    for _ in range(n):
        matrix_item = input()
        matrix.append(matrix_item)

    print(
        re.sub(
            r"(?<=[A-Za-z0-9])[!@#$%& ]+(?=[A-Za-z0-9])", 
            ' ', 
            # ''.join([''.join(l) for l in (zip(*matrix))])
            ''.join(map(''.join, zip(*matrix)))
        )
    )
