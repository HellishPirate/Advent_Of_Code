# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 10:10:39 2026

@author: diana
"""

with open("input.txt", "r") as f:
    day2in = f.readlines()
    
program = day2in[0].strip()
wp_series = "roygbv"

def calculate_total_dist(program, series):

    distances = []
    wp_pointer = 0
    for i in range(len(program)):
        distance = (series.index(program[i]) - wp_pointer) % 6
        if distance == 0:
            distance = len(series)
        wp_pointer = series.index(program[i])
        distances.append(distance)
    
    return sum(distances)

part1_ans = calculate_total_dist(program, wp_series)
print(f"Part 1: {part1_ans}")

wp_series_sorted = "rvbgyo"
sorted_program_dict = {key: 0 for key in wp_series_sorted}
for i in program:
    sorted_program_dict[i] += 1

sorted_program = ''.join(key*sorted_program_dict[key] \
                         for key in sorted_program_dict)
part2_ans = calculate_total_dist(sorted_program, wp_series)
print(f"Part 2: {part2_ans}")