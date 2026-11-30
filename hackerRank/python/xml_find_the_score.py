#!/bin/python3

# You are given a valid XML document, and you have to print its score. The score is calculated by the
# sum of the score of each element. For any element, the score is equal to the number of attributes it
# has.
#
# Input Format
#   The first line contains N, the number of lines in the XML document.
#   The next N lines follow containing the XML document.
#
# Output Format
#   Output a single line, the integer score of the given XML document.
#
# Sample Input
#   6
#   <feed xml:lang='en'>
#       <title>HackerRank</title>
#       <subtitle lang='en'>Programming challenges</subtitle>
#       <link rel='alternate' type='text/html' href='http://hackerrank.com/'/>
#       <updated>2013-12-25T12:00:00</updated>
#   </feed>
#
# Sample Output
#   5

# python3 xml_find_the_score.py

import xml.etree.ElementTree as etree

def get_attr_number(elem: etree.Element) -> int:
    return len(elem.attrib) + sum(get_attr_number(child) for child in elem)

if __name__ == "__main__":
    n = int(input())

    xml_data = '\n'.join([input() for _ in range(n)])
    tree = etree.ElementTree(etree.fromstring(xml_data))
    
    root = tree.getroot()
    print(get_attr_number(root))
