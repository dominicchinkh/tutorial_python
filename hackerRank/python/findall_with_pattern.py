#!/bin/python3

# Task
#   You are given a string S. It consists of alphanumeric characters, spaces and symbols(+,-).
#   Your task is to find all the substrings of S that contains 2 or more vowels.
#   Also, these substrings must lie in between 2 consonants and should contain vowels only.
#
# Note :
#   Vowels are defined as: AEIOU and aeiou.
#   Consonants are defined as: QWRTYPSDFGHJKLZXCVBNM and qwrtypsdfghjklzxcvbnm.
#
# Input Format
#   A single line of input containing string S.
#
# Constraints
#   0 < len(S) < 100
#
# Output Format
#   Print the matched substrings in their order of occurrence on separate lines.
#   If no match is found, print -1.
#
# Sample Input
#   rabcdeefgyYhFjkIoomnpOeorteeeeet
#
# Sample Output
#   ee
#   Ioo
#   0eo
#   eeeee

# python3 findall_with_pattern.py

import re

if __name__ == '__main__':
    s = input()
    
    CONS    = r"[QWRTYPSDFGHJKLZXCVBNMqwrtypsdfghjklzxcvbnm]"
    VOWEL   = r"[AEIOUaeiou]"
    pattern = rf"(?<={CONS}){VOWEL}{{2,}}(?={CONS})"
    
    matches = re.findall(pattern, s)
    
    if re.findall(pattern, s):
        print(*matches, sep="\n")
    else:
        print("-1")
