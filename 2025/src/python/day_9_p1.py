import time
from aoc_utility import input_file


def largest_rectangle(coords: list[tuple[int, int]]) -> int:
    largest = 0
    for coord_1 in coords:
        for coord_2 in coords:
            if coord_1 == coord_2:
                continue
            x1 = coord_1[0]
            y1 = coord_1[1]
            x2 = coord_2[0]
            y2 = coord_2[1]
            size = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
            if size > largest:
                largest = size
    return largest


def solution() -> object:
    pairs = []
    with input_file(9) as f:
        for line in f:
            raw_pair = line.strip().split(",")
            pairs.append((int(raw_pair[0]), int(raw_pair[1])))

    return largest_rectangle(pairs)


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    data = [
        (7, 1),
        (11, 1),
        (11, 7),
        (9, 7),
        (9, 5),
        (2, 5),
        (2, 3),
        (7, 3),
    ]
    assert largest_rectangle(data) == 50
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
