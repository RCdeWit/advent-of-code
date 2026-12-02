import argparse
import logging
import sys


def parse_input(input: list):
    return list(map(lambda x: x, input[0]))

def calculate_step_size(start: int, end: int):
    if start < end:
        return end - start
    elif start == end:
        return 6
    else:
        return 6 + (end - start)

def translate_position(color: str):
    match color:
        case 'r':
            return 0
        case 'o':
            return 1
        case 'y':
            return 2
        case 'g':
            return 3
        case 'b':
            return 4
        case 'v':
            return 5

def move_pos(start: str, end: str):
    start = translate_position(start)
    end = translate_position(end)

    return calculate_step_size(start, end)

def optimise_program(input: list):
    result = []
    result.extend(input.count('r') * ['r'])
    result.extend(input.count('v') * ['v'])
    result.extend(input.count('b') * ['b'])
    result.extend(input.count('g') * ['g'])
    result.extend(input.count('y') * ['y'])
    result.extend(input.count('o') * ['o'])
    return result

def solve_1(input: list) -> int:
    puzzle_input = parse_input(input)
    logging.info(puzzle_input)

    start = 'r'
    result = 0
    for c in puzzle_input:
        delta = move_pos(start, c)
        result += delta
        logging.info(f'Move {delta} from {start} to {c}')
        start = c

    return result

def solve_2(input: list) -> int:
    puzzle_input = parse_input(input)

    puzzle_input = optimise_program(puzzle_input)
    logging.info(puzzle_input)

    start = 'r'
    result = 0
    for c in puzzle_input:
        delta = move_pos(start, c)
        result += delta
        logging.info(f'Move {delta} from {start} to {c}')
        start = c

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
