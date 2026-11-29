#!/bin/python3

# Task
#   You are given a space separated list of integers. If all the integers are positive, then you need to check if any
#   integer is a palindromic integer.
#
# Input Format
#   The first line contains an integer N. N is the total number of integers in the list.
#   The second line contains the space separated list of N integers.
#
# Constraints
#   0 < N < 100
#
# Output Format
#   Print True if all the conditions of the problem statement are satisfied. Otherwise, print False.
#
# Sample Input
#   5
#   12 9 61 5 14
#
# Sample Output
#   True

# python3 any_or_all.py

if __name__ == '__main__':
    _ = int(input())
    l = list(map(int, input().split()))
    
    if all([i > 0 for i in l]) and any([i == i[::-1] for i in map(str, l)]):
        print('True')
    else:
        print('False')
