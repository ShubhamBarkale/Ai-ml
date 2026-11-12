# Q33. Find the Number of Islands in a 2D Matrix Using DFS
grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]

visited_grid = [row[:] for row in grid]
island_count = 0

for row in range(len(visited_grid)):
    for column in range(len(visited_grid[row])):
        if visited_grid[row][column] == "1":
            island_count += 1
            cells_to_visit = [(row, column)]
            visited_grid[row][column] = "0"

            while cells_to_visit:
                current_row, current_column = cells_to_visit.pop()

                for row_change, column_change in (
                    (-1, 0), (1, 0), (0, -1), (0, 1)
                ):
                    next_row = current_row + row_change
                    next_column = current_column + column_change

                    if (
                        0 <= next_row < len(visited_grid)
                        and 0 <= next_column < len(visited_grid[next_row])
                        and visited_grid[next_row][next_column] == "1"
                    ):
                        visited_grid[next_row][next_column] = "0"
                        cells_to_visit.append((next_row, next_column))

print("Number of islands:", island_count)
