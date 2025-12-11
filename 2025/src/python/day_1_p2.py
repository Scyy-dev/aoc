import time
from aoc_utility import input_file

start = 50

test_sample = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

# Expect 5
test_sample_2 = ["L50", "L100", "R100", "L1", "R1", "L1", "R2", "R799", "L801"]

start_time = time.time()


def test_modulo():
    # Left
    out, clicks = christmas_modulo(0, -1)
    assert clicks == 0

    out, clicks = christmas_modulo(0, -10)
    assert clicks == 0

    out, clicks = christmas_modulo(0, -100)
    assert clicks == 1

    out, clicks = christmas_modulo(1, -1)
    assert clicks == 1

    out, clicks = christmas_modulo(1, -2)
    assert clicks == 1

    out, clicks = christmas_modulo(1, -101)
    assert clicks == 2

    # Right
    out, clicks = christmas_modulo(0, 1)
    assert clicks == 0

    out, clicks = christmas_modulo(0, 100)
    assert clicks == 1

    out, clicks = christmas_modulo(99, 1)
    assert clicks == 1

    out, clicks = christmas_modulo(99, 2)
    assert clicks == 1

    out, clicks = christmas_modulo(99, 101)
    assert clicks == 2


def christmas_modulo(current: int, amount: int):
    clicks = 0
    shifted = current + amount
    if amount < 0:
        shifted -= 1
        if current == 0:
            clicks -= 1

    clicks += abs(shifted // 100)

    return (current + amount) % 100, clicks


def main():
    with input_file(1) as f:
        lines = f.readlines()

    # Brute force approach
    current = start
    total_clicks = 0
    for line in lines:
        direction = line[0]
        amount = int(line[1:].strip())
        if direction == "L":
            amount *= -1
        current, clicks = christmas_modulo(current, amount)
        total_clicks += clicks

    end_time = time.time()

    time_taken = end_time - start_time

    print(total_clicks, "calculated in", time_taken, "seconds")


if __name__ == "__main__":
    main()
