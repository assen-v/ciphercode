#!/usr/bin/env python3
import sys

shift = int(sys.argv[1])

letters = []
for line in sys.stdin:
    for ch in line:
        if ch.isalpha():
            ch = ch.upper()
            encoded = chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            letters.append(encoded)

blocks = []
for i in range(0, len(letters), 5):
    blocks.append(''.join(letters[i:i+5]))

lines = []
for i in range(0, len(blocks), 10):
    lines.append(' '.join(blocks[i:i+10]))

print('\n'.join(lines))
