import argparse
import logging
from operator import concat
import sys


def parse_input(input: list):
    return input

def test_pattern(line: str, period: int):

    def is_valid(position: str, color: str):
        return position == "?" or position == color

    slots = [None] * period

    x = 0
    while x < len(line):
        slot = x % period
        if slots[slot] is None:
            if line[x] != "?":
                slots[slot] = line[x]
        elif not is_valid(line[x], slots[slot]):
            return False
        x += 1

    return True

def solve_1(input: list) -> int:
    puzzle_input = parse_input(input)
    logging.info(puzzle_input)

    total = 0
    for line in puzzle_input:
        period = 1
        while not test_pattern(line, period):
            period += 1
        total += period

    return total


def solve_2(input: list) -> int:
    puzzle_input = parse_input(input)

    puzzle_input = ''.join(puzzle_input)
    logging.info(puzzle_input)

    period = 1
    while not test_pattern(puzzle_input, period):
        period += 1
    return period


if __name__ == "__main__":
    # Parse CLI arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-q", "--question", required=True)
    parser.add_argument("-i", "--input", required=False, default="input.txt")
    args = parser.parse_args()

    input_file = args.input
    question = args.question

    # Read input
    with open(input_file) as f:
        input = list(f.read().splitlines())

    # Set up logging
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)
    root.addHandler(handler)

    logging.info(f"Question {question} with input {input_file}")

    if question == "1":
        solution = solve_1(input)
        logging.info(f"Found solution: {solution}")
    elif question == "2":
        solution = solve_2(input)
        logging.info(f"Found solution: {solution}")
    else:
        logging.error("Select either question 1 or 2")
