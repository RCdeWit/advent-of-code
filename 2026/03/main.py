import argparse
import logging
import sys

from collections import defaultdict

def parse_input(input: list):
    puzzle_input = defaultdict(int)
    for y, line in enumerate(input):
        for x, char in enumerate(line):
            if char == "#":
                puzzle_input[(x, y)] = 1


    return puzzle_input

def count_squares(tree: set, tree_map: defaultdict, x_max: int, y_max: int):
    x_base, y_base = tree

    result = 0
    for x in range(x_base+1, x_max):
        if tree_map[(x, y_base)] == 1:
            # logging.debug(f"Found tree: {(x, y_base)}")
            delta = x - x_base
            # logging.debug(f"Delta: {delta}")
            if tree_map[(x_base, y_base + delta)] == 1 and tree_map[(x_base + delta, y_base + delta)] == 1:
                # logging.info(f"Found square")
                result += 1

    return result

def count_squares_2(tree: set, tree_map: defaultdict, x_max: int, y_max: int):
    x_base, y_base = tree

    result = 0
    for x in range(x_base+1, x_max):
        for y in range(y_base, y_max):
            if tree_map[(x, y)] == 1:
                # logging.debug(f"Found tree: {(x, y_base)}")
                delta_x = x - x_base
                delta_y = y - y_base
                # logging.debug(f"Delta: {delta}")
                if tree_map[(x_base - delta_y, y_base + delta_x)] == 1 and tree_map[(x_base + delta_x - delta_y, y_base + delta_y + delta_x)] == 1:
                    logging.info(f"Found square: {tree, (x, y), (x_base - delta_y, y_base + delta_x), (x_base + delta_x - delta_y, y_base + delta_y + delta_x)}")
                    result += 1

    return result


def solve_1(input: list) -> int:
    puzzle_input = parse_input(input)
    logging.info(puzzle_input)

    result = 0
    for tree in puzzle_input.copy():
        result += count_squares(tree, puzzle_input, len(input[0]), len(input))

    return result

def solve_2(input: list) -> int:
    puzzle_input = parse_input(input)
    logging.info(puzzle_input)

    result = 0
    for tree in puzzle_input.copy():
        result += count_squares_2(tree, puzzle_input, len(input[0]), len(input))

    return result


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
