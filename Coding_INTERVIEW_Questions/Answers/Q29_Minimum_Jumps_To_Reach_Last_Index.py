# Q29. Find the Minimum Number of Jumps to Reach the Last Index
jump_lengths = [2, 3, 1, 1, 4]

if len(jump_lengths) <= 1:
    minimum_jumps = 0
else:
    minimum_jumps = 0
    current_end = 0
    farthest_reachable = 0
    possible = True

    for index in range(len(jump_lengths) - 1):
        if index > farthest_reachable:
            possible = False
            break

        farthest_reachable = max(
            farthest_reachable, index + jump_lengths[index]
        )

        if index == current_end:
            if farthest_reachable == current_end:
                possible = False
                break
            minimum_jumps += 1
            current_end = farthest_reachable

    if not possible or current_end < len(jump_lengths) - 1:
        minimum_jumps = None

if minimum_jumps is None:
    print("Last index cannot be reached")
else:
    print("Minimum jumps:", minimum_jumps)
