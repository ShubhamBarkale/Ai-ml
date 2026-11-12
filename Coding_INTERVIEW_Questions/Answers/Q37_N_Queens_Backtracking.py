# Q37. Solve the N-Queens Problem Using Backtracking
n = 4
board = [-1] * n
solutions = []


def place_queen(row):
    if row == n:
        solutions.append(
            ["." * column + "Q" + "." * (n - column - 1) for column in board]
        )
        return

    for column in range(n):
        safe = True

        for earlier_row in range(row):
            earlier_column = board[earlier_row]
            if (
                earlier_column == column
                or abs(earlier_column - column) == row - earlier_row
            ):
                safe = False
                break

        if safe:
            board[row] = column
            place_queen(row + 1)


place_queen(0)

print("Number of solutions:", len(solutions))
print("First solution:", solutions[0] if solutions else "No solution")
