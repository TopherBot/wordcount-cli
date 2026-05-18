#!/usr/bin/env python3
"""wordcount-cli – a tiny reimplementation of the Unix `wc` command.

Usage:
  python wordcount.py <path|->
  If <path> is '-', read from standard input.

The script prints: lines words characters [filename]
"""
import sys

def count_text(text: str):
    """Return (lines, words, characters) for the given string."""
    lines = text.count('\n') + (0 if text.endswith('\n') or not text else 1)
    words = len(text.split())
    chars = len(text)
    return lines, words, chars

def main():
    if len(sys.argv) != 2:
        sys.stderr.write("Usage: python wordcount.py <file|->\n")
        sys.exit(1)

    source = sys.argv[1]
    if source == '-':
        data = sys.stdin.read()
        lines, words, chars = count_text(data)
        print(f"{lines} {words} {chars}")
    else:
        try:
            with open(source, 'r', encoding='utf-8') as f:
                data = f.read()
        except OSError as e:
            sys.stderr.write(f"Error opening file: {e}\n")
            sys.exit(1)
        lines, words, chars = count_text(data)
        print(f"{lines} {words} {chars} {source}")

if __name__ == "__main__":
    main()
