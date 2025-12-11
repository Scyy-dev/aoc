import time
from aoc_utility import input_file


def count_ranges(ranges: list[tuple[int, int]]) -> int:
    total = 0
    for solution_range in ranges:
        total += (solution_range[1] - solution_range[0]) + 1

    return total


def fresh_merge(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    merged = []
    while len(ranges) != 0:
        to_be_removed = []
        low, high = ranges[0]
        for idx in range(1, len(ranges)):
            possible_overlap = ranges[idx]
            a = possible_overlap[0]
            b = possible_overlap[1]
            tagged = False

            # No overlap - move to the next set
            if b < low or a > high:
                continue

            # lower will be 'consumed' by an existing range
            if a <= low and low <= b:
                low = a
                tagged = True

            # upper will be 'consumed' by an existing range
            if a <= high and high <= b:
                high = b
                tagged = True

            if tagged:
                to_be_removed.append(idx)

        # No merges made - add it to our solution
        if len(to_be_removed) == 0:
            merged.append((low, high))
            del ranges[0]
            continue

        # Reverse to ensure we don't shift the list as we delete
        for idx in reversed(to_be_removed):
            del ranges[idx]

        # Remove the first item we checked and add the new 'merged' item back to the end
        del ranges[0]
        ranges.append((low, high))

    return merged


def solution() -> object:
    ranges: list[tuple[int, int]] = []
    with input_file(5) as f:
        while True:
            line = f.readline().strip()

            if line == "":
                break

            low, high = line.split("-")
            ranges.append((int(low), int(high)))

    solution = fresh_merge(ranges)
    return count_ranges(solution)


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    assert count_ranges([(3, 5), (7, 7)]) == 4

    # lists
    data_1 = [
        (6, 7),
        # Case 1: behind
        (4, 5),
        # Case 2: in front
        (12, 13),
        # Case 3: in the middle
        (9, 10),
    ]
    data_1_actual = fresh_merge(data_1)
    assert len(data_1_actual) == 4
    assert data_1_actual[0][0] == 6
    assert data_1_actual[0][1] == 7
    assert data_1_actual[1][0] == 4
    assert data_1_actual[1][1] == 5
    assert data_1_actual[2][0] == 12
    assert data_1_actual[2][1] == 13
    assert data_1_actual[3][0] == 9
    assert data_1_actual[3][1] == 10

    data_2 = [
        (6, 9),
        # lower range
        (5, 7),
        # higher range
        (8, 10),
    ]

    data_2_actual = fresh_merge(data_2)
    assert len(data_2_actual) == 1
    assert data_2_actual[0][0] == 5
    assert data_2_actual[0][1] == 10

    data_3 = [(6, 7), (6, 7)]
    data_3_actual = fresh_merge(data_3)
    assert len(data_3_actual) == 1
    assert data_3_actual[0][0] == 6
    assert data_3_actual[0][1] == 7

    data_4 = [(6, 7), (5, 6), (7, 8)]
    data_4_actual = fresh_merge(data_4)
    assert len(data_4_actual) == 1
    assert data_4_actual[0][0] == 5
    assert data_4_actual[0][1] == 8

    data_5 = [(6, 7), (4, 8)]
    data_5_actual = fresh_merge(data_5)
    assert len(data_5_actual) == 1
    assert data_5_actual[0][0] == 4
    assert data_5_actual[0][1] == 8

    data_6 = [(6, 7), (8, 9)]
    data_6_actual = fresh_merge(data_6)
    assert len(data_6_actual) == 2
    assert data_6_actual[0][0] == 6
    assert data_6_actual[0][1] == 7
    assert data_6_actual[1][0] == 8
    assert data_6_actual[1][1] == 9

    sample_data = [(3, 5), (10, 14), (16, 20), (12, 18)]
    sample_data_actual = fresh_merge(sample_data)
    assert len(sample_data_actual) == 2
    assert sample_data_actual[0][0] == 3
    assert sample_data_actual[0][1] == 5
    assert sample_data_actual[1][0] == 10
    assert sample_data_actual[1][1] == 20

    day_5_sample_data = [
        (97596706806002, 98423100350630),
        (95411255234103, 95836383127226),
        (309758712692320, 309758712692320),
        (95172104725993, 95615699348893),
    ]
    day_5_sample_data_actual = fresh_merge(day_5_sample_data)
    print(day_5_sample_data_actual)
    assert len(day_5_sample_data_actual) == 3
    assert day_5_sample_data_actual[0][0] == 97596706806002
    assert day_5_sample_data_actual[0][1] == 98423100350630
    assert day_5_sample_data_actual[1][0] == 309758712692320
    assert day_5_sample_data_actual[1][1] == 309758712692320
    assert day_5_sample_data_actual[2][0] == 95172104725993
    assert day_5_sample_data_actual[2][1] == 95836383127226


if __name__ == "__main__":
    test()
    main()
