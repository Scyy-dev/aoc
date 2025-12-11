import time
from aoc_utility import input_file


class CoordDistance:
    def __init__(
        self,
        distance: float,
        coord_1: tuple[int, int, int],
        coord_2: tuple[int, int, int],
    ) -> None:
        self.distance = distance
        self.coord_1 = coord_1
        self.coord_2 = coord_2

    def __repr__(self) -> str:
        return (
            "("
            + str(self.distance)
            + ", "
            + str(self.coord_1)
            + ", "
            + str(self.coord_2)
            + ")"
        )


def as_distance_list(coords: list[tuple[int, int, int]]) -> list[CoordDistance]:
    distances: list[CoordDistance] = []

    # Determine smallest distances
    for coord in coords:
        for coord_to_check in coords:
            if coord == coord_to_check:
                continue

            x1, y1, z1 = coord
            x2, y2, z2 = coord_to_check

            distance = (abs(x2 - x1) + abs(y2 - y1) + abs(z2 - z1)) ** 2
            distances.append(CoordDistance(distance, coord, coord_to_check))

    distances.sort(key=lambda x: x.distance)
    return distances


def in_circuit(
    circuits: list[set[tuple[int, int, int]]],
    coord_1: tuple[int, int, int],
    coord_2: tuple[int, int, int],
):
    for circuit in circuits:
        coord_1_found = False
        coord_2_found = False
        for coord in circuit:
            if coord == coord_1:
                coord_1_found = True
                if coord_2_found:
                    break
            elif coord == coord_2:
                coord_2_found = True
                if coord_1_found:
                    break
        if coord_1_found and coord_2_found:
            return True
    return False


def closest_coords(distance_list: list[CoordDistance]) -> list[int]:
    connection_dict: dict[tuple[int, int, int], list[tuple[int, int, int]]] = {}

    for coord_distance in distance_list[:1000]:
        coord_1 = coord_distance.coord_1
        coord_2 = coord_distance.coord_2
        if coord_1 not in connection_dict:
            connection_dict[coord_1] = []

        connections = connection_dict[coord_1]
        connections.append(coord_2)
        connection_dict[coord_1] = connections

    circuits: list[set[tuple[int, int, int]]] = []
    for coord in connection_dict:
        # Check if this coord is already part of a circuit
        in_circuit = False
        for circuit in circuits:
            if coord in circuit:
                in_circuit = True
                break

        if in_circuit:
            continue

        # This coord is not in an established circuit
        # create a new one with all of it's known connections
        new_circuit = set(connection_dict[coord])
        new_circuit.add(coord)

    # Find the 3 longest circuits
    longest = [0, 0, 0]
    for circuit in circuit:
        circuit_length = len(circuit)

        # Manually check each 3
        if circuit_length > longest[0]:
            longest[2] = longest[1]
            longest[1] = longest[0]
            longest[0] = circuit_length
            continue
        if circuit_length > longest[1]:
            longest[2] = longest[1]
            longest[1] = circuit_length
            continue
        if circuit_length > longest[2]:
            longest[2] = circuit_length
            continue

    return longest


def solution() -> object:
    boxes: list[tuple[int, int, int]] = []

    with input_file(8) as f:
        for line in f:
            raw_box = line.strip().split(",")
            boxes.append((int(raw_box[0]), int(raw_box[1]), int(raw_box[2])))

    distance_list = as_distance_list(boxes)
    closest_boxes = closest_coords(distance_list)
    return closest_boxes


def main():
    start_time = time.time()
    result = solution()
    end_time = time.time()
    time_taken = end_time - start_time
    print("Solution:", result, "Solved in", time_taken, "seconds")


def test():
    print("All assertions passed")


if __name__ == "__main__":
    test()
    # main()
