#!/bin/python3

# Parses n lines of HTML input using a custom HTMLParser subclass to print
# start tags, end tags, empty/self-closing start-end tags, attributes
# (formatted as '-> name > value'), and single-line or multi-line comments

# python3 html_parser.py

from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f"{tag}")
        self.print_attr(attrs)

    def handle_endtag(self, tag):
        print(f"{tag}")
        
    def handle_startendtag(self, tag, attrs):
        print(f"{tag}")
        self.print_attr(attrs)

    def handle_comment(self, data):
        if "\n" in data:
            print(">>> Multi-line Comment")
        else:
            print(">>> Single-line Comment")
        print(data)
        
    def print_attr(self, attrs):
        for attr in attrs:
            print(f"-> {attr[0]} > {attr[1]}")

if __name__ == "__main__":
    n = int(input())
    
    html = '\n'.join([input() for _ in range(n)])
    parser = MyHTMLParser()
    parser.feed(html)
    parser.close()
