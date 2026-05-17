#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)
for fields in reader:
    if not fields or fields[0] == "product_id":
        continue
    if len(fields) >= 3:
        category = fields[2].split("|")[0].strip()
        if category:
            print(f"{category}\t1")
