import time
from aoc_utility import input_file

# "optimal" solution would store a number and it's direction
# I don't know how to "merge" these in a nice way without brute force

# This solution is brute force.


def is_fresh(fresh_list: list[tuple[int, int]], num: int):
    for fresh_range in fresh_list:
        low = fresh_range[0]
        high = fresh_range[1]
        if low <= num and num <= high:
            return 1
    return 0


def solution() -> object:
    fresh_list: list[tuple[int, int]] = []
    num_list = []
    range_mode = True
    with input_file(5) as f:
        for line in f:
            line = line.strip()

            if line == "":
                range_mode = False
                continue

            if range_mode:
                low, high = line.split("-")
                fresh_list.append((int(low), int(high)))
            else:
                num_list.append(int(line))

    fresh_count = 0
    for num in num_list:
        fresh_count += is_fresh(fresh_list, num)

    return fresh_count


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    # Given example
    fresh_list = [(3, 5), (10, 14), (16, 20), (12, 18)]
    assert is_fresh(fresh_list, 1) == 0
    assert is_fresh(fresh_list, 2) == 0
    assert is_fresh(fresh_list, 5) == 1
    assert is_fresh(fresh_list, 6) == 0
    assert is_fresh(fresh_list, 8) == 0
    assert is_fresh(fresh_list, 11) == 1
    assert is_fresh(fresh_list, 17) == 1

    # Edge cases
    fresh_list = [(2, 3), (6, 6), (8, 10), (9, 11)]
    assert is_fresh(fresh_list, 1) == 0
    assert is_fresh(fresh_list, 2) == 1
    assert is_fresh(fresh_list, 3) == 1
    assert is_fresh(fresh_list, 4) == 0
    assert is_fresh(fresh_list, 5) == 0
    assert is_fresh(fresh_list, 6) == 1
    assert is_fresh(fresh_list, 7) == 0
    assert is_fresh(fresh_list, 8) == 1
    assert is_fresh(fresh_list, 9) == 1
    assert is_fresh(fresh_list, 10) == 1
    assert is_fresh(fresh_list, 11) == 1
    assert is_fresh(fresh_list, 12) == 0
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
