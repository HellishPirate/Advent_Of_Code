# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 12:45:27 2026

@author: diana
"""

from collections import Counter

with open("input.txt", "r") as f:
    day1in = f.readlines()
    
day1in_int = [int(i) for i in day1in]
    
frequency = Counter(day1in_int)
most_common = frequency.most_common(3)
part1_ans = int(most_common[0][0]) * int(most_common[1][0]) \
    * int(most_common[2][0])
print(part1_ans)

all_commons = frequency.most_common()
N = len(all_commons)
part2_ans = int(all_commons[-1][0]) * int(all_commons[N-2][0]) \
    * int(all_commons[N-3][0])
    
print(part2_ans)
