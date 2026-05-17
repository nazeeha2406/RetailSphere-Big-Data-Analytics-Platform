#!/usr/bin/env python3
import sys

current_category = None
total = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    category, count = line.split("\t")
    count = int(count)
    if current_category == category:
        total += count
    else:
        if current_category:
            print(f"{current_category}\t{total}")
        current_category = category
        total = count

if current_category:
    print(f"{current_category}\t{total}")
