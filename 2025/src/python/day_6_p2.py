import time
from aoc_utility import input_file


def calculator(data: list[list[str]]) -> int:
    total = 0
    for problem_idx in range(len(data[0])):
        operation = data[4][problem_idx]
        if operation == "*":
            running_total = 1
        else:
            running_total = 0
        for idx in range(4):
            if operation == "+":
                running_total += int(data[idx][problem_idx])
            else:
                running_total *= int(data[idx][problem_idx])
        total += running_total

    return total


def solution() -> object:
    work = []
    with input_file(6) as f:
        for line in f:
            work.append(line.strip().split())
    return calculator(work)


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    data = [
        ["1", "1"],
        ["2", "2"],
        ["3", "3"],
        ["4", "4"],
        ["+", "*"],
    ]
    assert calculator(data) == 34
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
