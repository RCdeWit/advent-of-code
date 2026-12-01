import argparse
import logging
import sys

from collections import defaultdict


def parse_input(input: list):
    puzzle_input = defaultdict(int)

    for key in input:
        puzzle_input[int(key)] += 1

    return puzzle_input

def solve_1(input: list) -> int:
    puzzle_input = parse_input(input)
    # logging.info(puzzle_input)
    puzzle_input = sorted(puzzle_input.items(), key=lambda kv: kv[1], reverse=True)
    return puzzle_input[0][0] * puzzle_input[1][0] * puzzle_input[2][0]


def solve_2(input: list) -> int:
    puzzle_input = parse_input(input)
    # logging.info(puzzle_input)
    puzzle_input = sorted(puzzle_input.items(), key=lambda kv: kv[1], reverse=False)
    return puzzle_input[0][0] * puzzle_input[1][0] * puzzle_input[2][0]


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
