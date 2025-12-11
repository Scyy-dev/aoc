import time
from aoc_utility import input_file

# Max number length of 10
# each 'factor' is number of chars repeated
repeat_map: dict[int, list[int]] = {
    2: [1],
    3: [1],
    4: [1, 2],
    5: [1],
    6: [1, 2, 3],
    7: [1],
    8: [1, 2, 4],
    9: [1, 3],
    10: [1, 2, 5],
}


def is_silly(num: str):
    num_length = len(num)

    # char length of 1 can never be silly
    if num_length == 1:
        return False

    char_lengths = repeat_map[num_length]
    for length in char_lengths:
        # Only need to use first chars for comparing
        compare = num[:length]
        matches_required = num_length // length

        matches = 0

        # Iterate the number of 'repeats' (e.g. 8 number length with 2 chars = 4)
        # Skip the first iteration as we don't need to compare the first 'length' chars
        for counter in range(1, matches_required):
            start = length * counter
            end = length * (counter + 1)
            # If we don't match, we're not silly for this char length
            if num[start:end] != compare:
                break
            matches += 1

        if matches + 1 == matches_required:
            return True

    return False


def solution() -> object:
    with input_file(2) as f:
        text = f.readline()

    raw_ranges = text.strip().split(",")
    ranges: list[list[str]] = []
    for id_range in raw_ranges:
        ranges.append(id_range.split("-"))

    silly_nums = []

    for id_range in ranges:
        # +1 as end needs to be inclusive
        for raw_number in range(int(id_range[0]), int(id_range[1]) + 1):
            if is_silly(str(raw_number)):
                silly_nums.append(int(raw_number))

    return sum(silly_nums)


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken_millis = int((end_time - start_time) * 1000)
    print("Solution:", result, "Solved in", time_taken_millis, "milliseconds")


repeat_map: dict[int, list[int]] = {
    2: [1],
    3: [1],
    4: [1, 2],
    5: [1],
    6: [1, 2, 3],
    7: [1],
    8: [1, 2, 4],
    9: [1, 3],
    10: [1, 2, 5],
}


def test():
    # 2
    assert is_silly("11")
    # 3
    assert is_silly("111")
    # 4
    assert is_silly("1212")
    assert is_silly("1111")
    # 5
    assert is_silly("11111")
    # 6
    assert is_silly("123123")
    assert is_silly("121212")
    assert is_silly("111111")
    # 7
    assert is_silly("1111111")
    # 8
    assert is_silly("12341234")
    assert is_silly("12121212")
    assert is_silly("11111111")
    # 9
    assert is_silly("123123123")
    assert is_silly("111111111")
    # 10
    assert is_silly("1234512345")
    assert is_silly("1212121212")
    assert is_silly("1111111111")
    # Edge cases
    assert not is_silly("1231231")
    assert not is_silly("12312312")
    assert not is_silly("11111112")

    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
