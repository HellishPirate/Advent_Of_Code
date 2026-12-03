# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 18:00:04 2026

@author: diana
"""

import numpy as np

with open("input.txt", "r") as f:
    day3 = f.readlines()
    
day3 = [row.strip() for row in day3]
grid = np.array([[char == "#" for char in row] for row in day3], dtype=bool)

count = 0
for i in range(len(grid)):
    tree_idx = np.where(grid[i,:])[0]
    for j in range(len(tree_idx)-1):
        lengths = tree_idx[j+1:] - tree_idx[j]
        for k in lengths:
            if (i + k < len(grid) and 
                grid[i+k, tree_idx[j]] and
                grid[i+k, tree_idx[j] + k]):
                count += 1

print(f"Part 1: {count}")

trees = np.argwhere(grid)
idx1, idx2 = np.triu_indices(len(trees), k=1)
squares = set()

for i in range(len(idx1)):
    A = trees[idx1[i]]
    B = trees[idx2[i]]
    AB = B - A
    
    AB_p90 = np.array([-AB[1], AB[0]])
    AB_m90 = np.array([AB[1], -AB[0]])
    
    for AB in [AB_p90, AB_m90]:
        C = A + AB
        D = B + AB
        
        if (0 <= C[0] < len(grid) and
            0 <= C[1] < len(grid) and
            0 <= D[0] < len(grid) and
            0 <= D[1] < len(grid)):
            
            if grid[C[0], C[1]] and grid[D[0], D[1]]:
                squares.add(tuple(sorted([tuple(A), tuple(B), tuple(C),\
                                          tuple(D)])))
    
print(f"Part 2: {len(squares)}")