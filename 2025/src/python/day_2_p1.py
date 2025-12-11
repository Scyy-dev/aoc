import time
from aoc_utility import input_file


def is_silly(num: str):
    length = len(num)

    if length % 2 != 0:
        return False

    half = length // 2

    return num[:half] == num[half:]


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


def test():
    assert is_silly("123123")
    assert not is_silly("1231231")
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
