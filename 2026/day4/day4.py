# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 11:30:46 2026

@author: diana
"""

import numpy as np

with open("input.txt", "r") as f:
    day4 = f.read().split()

instructions = 0
for row in day4:
    idx = np.arange(len(row))

    for L in range(1, len(row)+1):
        idx_modL = idx % L

        chars = []
        for i in range(len(idx_modL)):
            shared_idx = np.where(idx_modL == idx_modL[i])[0]
            chars.append(set(row[j] for j in shared_idx if row[j] != "?"))
            
        if all(len(i) <= 1 for i in chars):
            instructions += L
            break
        
print(f"Part 1: {instructions}")

long_barcode = "".join(day4)
for L in range(1, len(long_barcode)+1):

    for i in range(L):
        chars = set(long_barcode[i::L]) - {"?"}

        if len(chars) > 1:
            cond = False
            break
        else:
            cond = True

    if cond:
        instructions = L
        break

print(f"Part 2: {instructions}")
