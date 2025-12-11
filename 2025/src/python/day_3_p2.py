import time
from aoc_utility import input_file


def largest_joltage(bank: str) -> str:
    largest = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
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

        # print("found", bank[largest_found])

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
    assert largest_joltage("987654321111111") == "987654321111"
    assert largest_joltage("811111111111119") == "811111111119"
    assert largest_joltage("234234234234278") == "434234234278"
    assert largest_joltage("818181911112111") == "888911112111"
    print("All assertions passed")


if __name__ == "__main__":
    test()
    main()
