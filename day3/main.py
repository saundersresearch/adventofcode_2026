from itertools import product

### Part 1
tree_positions = []
with open("example.txt", "r") as f:
    tree_map = [list(line.strip()) for line in f.readlines()]
    lines = f.readlines()
    for i, row in enumerate(lines):
        for j, col in enumerate(row.strip()):
            if col == "#":
                tree_positions.append((i, j))

# Loop through positions and check all possible other corners
total_squares = 0
max_dist = len(tree_map[0])
for i, row in enumerate(tree_map):
    for j, col in enumerate(row):
        if col == "#":
            max_square_dist = min(max_dist - i, max_dist - j)
            for k in range(1, max_square_dist):
                # Only check going forward so we don't double count
                if (
                    tree_map[i][j + k] == "#"
                    and tree_map[i + k][j + k] == "#"
                    and tree_map[i + k][j] == "#"
                ):
                    total_squares += 1

print(f"Part 1: {total_squares}")


### Part 2
total_squares = 0
max_dist = len(tree_map[0])
for i, row in enumerate(tree_map):
    for j, col in enumerate(row):
        max_square_dist = min(max_dist - i, max_dist - j)
        for k in range(1, max_square_dist):
            # Check all possible diagonals going right and down
            for di in range(k):
                dj = di
                A, B, C, D = (
                    (i, j + dj),
                    (i + k - di, j),
                    (i + k, j + k - dj),
                    (i + di, j + k),
                )

                # Need to be orthogonal
                if (
                    tree_map[A[0]][A[1]] == "#"
                    and tree_map[B[0]][B[1]] == "#"
                    and tree_map[C[0]][C[1]] == "#"
                    and tree_map[D[0]][D[1]] == "#"
                ):
                    AB = (A[0] - B[0], A[1] - B[1])
                    AD = (A[0] - D[0], A[1] - D[1])
                    dot_product = AB[0] * AD[0] + AB[1] * AD[1]
                    width_manhattan = abs(AB[0]) + abs(AB[1])
                    height_manhattan = abs(AD[0]) + abs(AD[1])
                    if dot_product == 0 and width_manhattan == height_manhattan:
                        total_squares += 1

print(f"Part 2: {total_squares}")
