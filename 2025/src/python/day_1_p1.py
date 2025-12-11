import time
from aoc_utility import input_file

checkpoint = 0
start = 50

start_time = time.time()

with input_file(1) as f:
    lines = f.readlines()

# Brute force approach
current = start
zero_count = 0
for line in lines:
    direction = line[0]
    amount = int(line[1:].strip())

    if direction == "L":
        current = (current - amount) % 100
    else:
        current = (current + amount) % 100

    if current == checkpoint:
        zero_count += 1

end_time = time.time()

time_taken_millis = int((end_time - start_time) * 1000)

print(zero_count, "calculated in", time_taken_millis, "milliseconds")
