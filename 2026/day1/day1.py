# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 12:45:27 2026

@author: diana
"""

from collections import Counter

with open("input.txt", "r") as f:
    day1in = f.read().split()
    
day1in_int = [int(i) for i in day1in]
    
frequency = Counter(day1in_int)
sorted_freq = frequency.most_common()
part1_ans = sorted_freq[0][0] * sorted_freq[1][0] \
    * sorted_freq[2][0]
    
print(part1_ans)

N = len(sorted_freq)
part2_ans = sorted_freq[-1][0] * sorted_freq[N-2][0] \
    * sorted_freq[N-3][0]
    
print(part2_ans)
