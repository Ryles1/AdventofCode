from collections import Counter
from math import prod

with open('2026/input/day1.txt') as f:
    ids = f.read().strip().split('\n')

id_counts = Counter(ids)

print(id_counts.most_common(3))

most_common = [int(x[0]) for x in id_counts.most_common(3)]

answer1 = prod(most_common)

print(answer1)

sorted_values = sorted(id_counts.items(), key= lambda x: int(x[1]))
print(sorted_values[:20])

answer2 = 0
least_common = []
for element in sorted_values[:3]:
    least_common.append(int(element[0]))
print(least_common)

answer2 = prod(least_common)

print(answer2)