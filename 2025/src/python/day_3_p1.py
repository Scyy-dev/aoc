import time
from aoc_utility import input_file


def largest_joltage(bank: str) -> str:
    largest = [0, 1]
    leftmost_index = 0

    bank_size = len(bank)
    largest_offset = len(largest)

    # Create a set of offsets to look through
    for largest_idx in range(len(largest)):
        largest_found = leftmost_index

        # Update our current 'largest' to be on to the right
        # of the most recent 'largest'
        largest[largest_idx] = leftmost_index

        # Ignore the end of the bank as not enough space to form the number
        bank_size_offset = bank_size - largest_offset + largest_idx + 1

        # Restrict the search to only 'possible' chars
        for idx in range(leftmost_index, bank_size_offset):
            char = bank[idx]
            current_largest = largest[largest_idx]

            # Never a bigger number than 9
            if char == "9":
                largest[largest_idx] = idx
                largest_found = idx
                break

            # Current char is bigger than our 'saved' biggest
            if char > bank[current_largest]:
                largest[largest_idx] = idx
                largest_found = idx

        leftmost_index = largest_found + 1

    return "".join(bank[largest[idx]] for idx in range(len(largest)))


def solution() -> object:
    with input_file(3) as f:
        lines = f.readlines()

    total = 0

    for line in lines:
        bank = line.strip()
        raw_num = largest_joltage(bank)
        total += int(raw_num)

    return total


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    assert largest_joltage("711111111116175") == "77"
    assert largest_joltage("987654321111111") == "98"
    assert largest_joltage("811111111111119") == "89"
    assert largest_joltage("911111111111119") == "99"
    assert largest_joltage("711111111111118") == "78"
    assert largest_joltage("234234234234278") == "78"
    assert largest_joltage("818181911112111") == "92"
    assert largest_joltage("717171811112111") == "82"
    assert largest_joltage("911111111111118") == "98"
    assert largest_joltage("111111111111119") == "19"
    assert largest_joltage("911111111111111") == "91"
    assert largest_joltage("111111111111118") == "18"
    assert largest_joltage("811111111111111") == "81"
    assert largest_joltage("817111111111118") == "88"
    assert largest_joltage("111119911111111") == "99"
    assert largest_joltage("111119191111111") == "99"
    assert largest_joltage("111119181111111") == "98"
    assert largest_joltage("111117181111111") == "81"
    assert largest_joltage("111118191111111") == "91"
    assert largest_joltage("111117811111111") == "81"
    assert largest_joltage("111118711111111") == "87"
    assert largest_joltage("171111111111195") == "95"

    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
