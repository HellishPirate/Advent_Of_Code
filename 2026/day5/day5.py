# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 10:22:27 2026

@author: diana
"""

from itertools import product
import re
from collections import deque

with open("input.txt", "r") as f:
    day4 = f.read().split()
    
def calc_button(curr_val, button):
    # curr_val is int, button is str
    
    if re.search(r"\*\d", button):
        result = curr_val * int(re.search(r"\d+", button).group())
        
    elif re.search(r"\/\d", button):
        result = curr_val // int(re.search(r"\d+", button).group())
        
    elif re.search("->", button):
        replacement_num = re.findall(r"\d+", button)[-1]
        replaced_num = re.findall(r"\d+", button)[0]
        result = int(re.sub(replaced_num, replacement_num, str(curr_val)))
        
    elif re.search("oct", button):
        result = int(format(curr_val, "o"))
        
    elif re.search("bksp", button):
        result = curr_val // 10
        
    else:
        digit = int(re.search(r"\d+", button).group())
        result = curr_val * 10 + digit
        
    return result
        
max_buttons = 3
distinct_nums = set()
for r in range(1, max_buttons+1):
    for i in product(day4, repeat=r):
        num = 0
        for j in i:
            num = calc_button(num, j)
        distinct_nums.add(num)

part1_ans = sum(distinct_nums)
print(f"Part 1: {part1_ans}")

queue = deque([0])
visited = {0}

while queue:
    num = queue.popleft()
    for button in day4:
        new_num = calc_button(num, button)
        if len(str(new_num)) > 4:
            new_num = num 
        if new_num not in visited:
            visited.add(new_num)
            queue.append(new_num)

part2_ans = sum(visited)
print(f"Part 2: {part2_ans}")
