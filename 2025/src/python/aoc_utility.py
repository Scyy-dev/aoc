from pathlib import Path

from typing import Literal


def input_file(day: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]):
    """
    Returns a file object for the input file of the given day.

    :param day: Day of challenge
    :type day: int
    """
    input_path = Path(__file__).parent.parent.parent / "resources" / f"day_{day}.txt"
    return open(input_path)
