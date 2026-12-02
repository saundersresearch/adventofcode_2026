from collections import defaultdict

### Part 1
with open("input.txt", "r") as f:
    instructions = f.read().strip()

waypoint_dict = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
position = 0
total_distance = 0

for instruction in instructions:
    target = waypoint_dict[instruction]
    distance = target - position
    distance = distance if distance > 0 else distance + len(waypoint_dict)
    position = target
    total_distance += distance

print(f"Part 1: {total_distance}")

### Part 2
total_instructions = defaultdict(int)
for instruction in instructions:
    total_instructions[waypoint_dict[instruction]] += 1

# Loop over all instructions and choose farthest one
position = 0
total_distance = 0
while sum(total_instructions.values()) > 0:
    for i in range(len(total_instructions)):
        target = (position - i) % len(waypoint_dict)
        if total_instructions[target] > 0:
            distance = target - position
            distance = distance if distance > 0 else distance + len(waypoint_dict)
            position = target
            total_distance += distance
            total_instructions[target] -= 1
            break

print(f"Part 2: {total_distance}")
