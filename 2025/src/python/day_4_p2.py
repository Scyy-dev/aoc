import time
from aoc_utility import input_file

# . count: 6317
# @ count: 11908


# Algorithm aware of the edges
def can_access_edge_aware(grid: list[list[str]], x_coord: int, y_coord: int) -> int:
    roll_count = -1
    grid_size_y = len(grid)
    grid_size_x = len(grid[0])
    for y in range(y_coord - 1, y_coord + 2):
        # Outside grid, we're at a .
        if y < 0 or y >= grid_size_y:
            continue

        for x in range(x_coord - 1, x_coord + 2):
            # Outside grid, we're at a .
            if x < 0 or x >= grid_size_x:
                continue

            if grid[y][x] == "@":
                roll_count += 1

    if roll_count < 4:
        return 1
    else:
        return 0


def solution() -> object:
    with input_file(4) as f:
        grid = [list(line.strip()) for line in f]

    grid_size_x = len(grid[0])
    grid_size_y = len(grid)

    removed_rolls = 0
    rolls_to_change = []
    can_change_rolls = True

    while can_change_rolls:
        # Process this batch of rolls
        for y in range(0, grid_size_y):
            for x in range(0, grid_size_x):
                cell = grid[y][x]
                if cell == "@":
                    can_access = can_access_edge_aware(grid, x, y)
                    if can_access:
                        removed_rolls += can_access
                        rolls_to_change.append((x, y))

        # Room for optimisation
        #  string modification algorithm
        #  only reprocessing 'affected' rolls from a change (check 3x3 grid on affected rolls)
        for coord in rolls_to_change:
            grid[coord[1]][coord[0]] = "."

        if len(rolls_to_change) == 0:
            can_change_rolls = False

        rolls_to_change = []

    return removed_rolls


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    # Corners
    assert can_access_edge_aware([["@", "@"], ["@", "@"]], 0, 0) == 1
    assert can_access_edge_aware([["@", "@"], ["@", "@"]], 0, 1) == 1
    assert can_access_edge_aware([["@", "@"], ["@", "@"]], 1, 0) == 1
    assert can_access_edge_aware([["@", "@"], ["@", "@"]], 1, 1) == 1

    # Lines - filled
    assert (
        can_access_edge_aware([["@", "@", "@"], ["@", "@", "@"], ["@", "@", "@"]], 1, 0)
        == 0
    )
    assert (
        can_access_edge_aware([["@", "@", "@"], ["@", "@", "@"], ["@", "@", "@"]], 2, 1)
        == 0
    )
    assert (
        can_access_edge_aware([["@", "@", "@"], ["@", "@", "@"], ["@", "@", "@"]], 1, 2)
        == 0
    )
    assert (
        can_access_edge_aware([["@", "@", "@"], ["@", "@", "@"], ["@", "@", "@"]], 0, 1)
        == 0
    )

    # Lines - not filled
    assert (
        can_access_edge_aware([[".", "@", "."], ["@", ".", "@"], ["@", "@", "@"]], 1, 0)
        == 1
    )
    assert (
        can_access_edge_aware([["@", "@", "."], ["@", ".", "@"], ["@", "@", "."]], 2, 1)
        == 1
    )
    assert (
        can_access_edge_aware([["@", "@", "@"], ["@", ".", "@"], [".", "@", "."]], 1, 2)
        == 1
    )
    assert (
        can_access_edge_aware([[".", "@", "@"], ["@", ".", "@"], [".", "@", "@"]], 0, 1)
        == 1
    )
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
