from collections import defaultdict
from functools import reduce
from operator import mul

### Part 1
totals = defaultdict(int)
with open("input.txt", "r") as f:
    lines = f.readlines()

    for line in lines:
        totals[int(line.strip())] += 1

# Find max of totals' keys
top_keys = sorted(totals.items(), key=lambda item: item[1], reverse=True)[:3]
top_keys = [top_keys[i][0] for i in range(len(top_keys))]
print(f"Part 1: {reduce(mul, top_keys, 1)}")

### Part 2
# Find min of totals' keys
bottom_keys = sorted(totals.items(), key=lambda item: item[1])[:3]
bottom_keys = [bottom_keys[i][0] for i in range(len(bottom_keys))]
print(f"Part 2: {reduce(mul, bottom_keys, 1)}")
