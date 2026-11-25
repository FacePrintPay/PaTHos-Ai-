#!/usr/bin/env python3
import sys
import os

if len(sys.argv) < 2:
    print("Usage: python script.py <filename>")
    sys.exit(1)

filename = sys.argv[1]
if not os.path.exists(filename):
    print(f"Error: File '{filename}' not found")
    sys.exit(1)

with open(filename, 'r') as f:
    content = f.read()
    print(content)
    print(f"\n[Read {len(content)} characters from {filename}]")

