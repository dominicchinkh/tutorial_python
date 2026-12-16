#!/bin/python3

# Given an array of strings of digits, find the occurrence of a given pattern of digits.
# In the grid (G) and pattern (P) arrays, each string represents a row.
#
# Function Description:
# Complete gridSearch(G, P) to return "YES" if the pattern P exists in grid G,
# or "NO" otherwise.
#
# Parameters:
# - G[R]: list of strings representing the grid to search (R rows, C columns)
# - P[r]: list of strings representing the pattern to search for (r rows, c columns)
#
# Input Format:
# - First line: t (number of test cases, 1 <= t <= 5)
# - Each test case:
#   - R C (grid rows and column length, 1 <= R, r, C, c <= 1000; 1 <= r <= R; 1 <= c <= C)
#   - R lines of length C strings representing G
#   - r c (pattern rows and column length)
#   - r lines of length c strings representing P
#
# Returns:
# - str: "YES" or "NO"
#
# Sample Input:
# 2
# 10 10
# 7283455864
# 6731158619
# 8988242643
# 3830589324
# 2229505813
# 5633845374
# 6473530293
# 7053106601
# 0834282956
# 4607924137
# 3 4
# 9505
# 3845
# 3530
# 15 15
# 400453592126560
# 114213133098692
# 474386082879648
# 522356951189169
# 887109450487496
# 252802633388782
# 502771484966748
# 075975207693780
# 511799789562806
# 404007454272504
# 549043809916080
# 962410809534811
# 445893523733475
# 768705303214174
# 650629270887160
# 2 2
# 99
# 99
#
# Sample Output:
# YES
# NO

# OUTPUT_PATH=/dev/stdout python3 grid_search.py

import os

def gridSearch(G: list[str], P: list[str]) -> str:
    R, C = len(G), len(G[0])
    r, c = len(P), len(P[0])

    # Only rows up to R - r can start a full pattern of height r
    for i in range(R - r + 1):
        start = 0
        
        # Find every column j where the first pattern row appears
        while True:
            j = G[i].find(P[0], start)
            if j == -1 or j > C - c:
                break

            # Check remaining r - 1 rows aligned at column j
            if all(G[i + k][j : j + c] == P[k] for k in range(1, r)):
                return "YES"

            start = j + 1

    return "NO"

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:

        t = int(input().strip())

        for t_itr in range(t):
            R, C = map(int, input().rstrip().split())
            G = []

            for _ in range(R):
                G_item = input()
                G.append(G_item)

            r, c = map(int, input().rstrip().split())
            P = []

            for _ in range(r):
                P_item = input()
                P.append(P_item)

            result = gridSearch(G, P)
            fptr.write(result + '\n')
